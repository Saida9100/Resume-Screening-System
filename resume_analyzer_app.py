
from flask import Flask, request, jsonify, render_template_string
from werkzeug.utils import secure_filename
import os
import PyPDF2
from docx import Document
import re

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file types
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt'}

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>SkillScope Analyzer - Intelligent Resume Parsing</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.5.28/jspdf.plugin.autotable.min.js"></script>
    <style>

        html {
            font-size: 13px; /* Smaller base font to naturally scale down all rem units */
        }

        :root {
            --primary: #818cf8;
            --primary-hover: #6366f1;
            --primary-light: rgba(129, 140, 248, 0.15);
            --secondary: #f8fafc;
            --background: #0f172a;
            --surface: rgba(30, 41, 59, 0.6);
            --surface-hover: rgba(30, 41, 59, 0.8);
            --text-main: #e2e8f0;
            --text-muted: #94a3b8;
            --success: #10b981;
            --success-light: rgba(16, 185, 129, 0.15);
            --warning: #f59e0b;
            --warning-light: rgba(245, 158, 11, 0.15);
            --danger: #ef4444;
            --danger-light: rgba(239, 68, 68, 0.15);
            --border: rgba(255, 255, 255, 0.08);
            --radius-sm: 6px;
            --radius-md: 10px;
            --radius-lg: 16px;
            --radius-full: 9999px;
            --shadow-sm: 0 2px 4px -1px rgba(0, 0, 0, 0.1);
            --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
            --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
            --transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            --glass-blur: blur(12px);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--background);
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(99, 102, 241, 0.1), transparent 25%),
                radial-gradient(circle at 85% 30%, rgba(16, 185, 129, 0.1), transparent 25%),
                radial-gradient(circle at 50% 100%, rgba(236, 72, 153, 0.08), transparent 30%);
            background-attachment: fixed;
            color: var(--text-main);
            min-height: 100vh;
            padding: 1.5rem 1rem;
            line-height: 1.4;
            overflow-x: hidden;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            position: relative;
            z-index: 1;
            width: 100%;
        }

        .header {
            text-align: center;
            margin-bottom: 2rem;
            animation: fadeInDown 0.6s ease-out forwards;
        }

        .header h1 {
            color: var(--secondary);
            font-size: 2.8rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, #ffffff, #cbd5e1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .header h1 span {
            background: linear-gradient(135deg, #818cf8, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            position: relative;
        }

        .header p {
            color: var(--text-muted);
            font-size: 1rem;
            max-width: 600px;
            margin: 0 auto;
            font-weight: 400;
        }

        .main-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
            margin-bottom: 1.5rem;
            align-items: start; /* Prevent right panel from stretching to match left panel */
            animation: fadeInUp 0.6s ease-out 0.1s forwards;
            opacity: 0;
            animation-fill-mode: forwards;
        }

        .panel {
            background: var(--surface);
            backdrop-filter: var(--glass-blur);
            -webkit-backdrop-filter: var(--glass-blur);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            box-shadow: var(--shadow-md);
            border: 1px solid var(--border);
            position: relative;
            transition: var(--transition);
            display: flex;
            flex-direction: column;
        }
        
        .panel:hover {
            box-shadow: var(--shadow-lg);
            border-color: rgba(255, 255, 255, 0.12);
        }

        .panel::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, var(--primary), transparent);
            opacity: 0.4;
            transition: var(--transition);
        }
        
        .panel:hover::before {
            opacity: 0.8;
        }

        .panel h2 {
            font-size: 1.2rem;
            font-weight: 700;
            color: var(--secondary);
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.6rem;
        }

        .panel h2::before {
            content: '';
            display: block;
            width: 4px;
            height: 20px;
            background: linear-gradient(180deg, #818cf8, #c084fc);
            border-radius: 4px;
        }

        .config-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.75rem;
            margin-bottom: 1rem;
        }

        .config-section {
            background: rgba(15, 23, 42, 0.4);
            padding: 0.85rem;
            border-radius: var(--radius-md);
            border: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            transition: var(--transition);
        }

        .config-section:hover {
            background: rgba(15, 23, 42, 0.6);
            border-color: rgba(255, 255, 255, 0.1);
        }

        .config-section h3 {
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--secondary);
            margin-bottom: 0.5rem;
        }

        .skill-input {
            display: flex;
            gap: 0.4rem;
            margin-bottom: 0.6rem;
        }

        .skill-input input {
            flex: 1;
            padding: 0.4rem 0.6rem;
            border-radius: var(--radius-sm);
            border: 1px solid var(--border);
            background: rgba(0, 0, 0, 0.2);
            color: #fff;
            font-size: 0.8rem;
            font-family: inherit;
            transition: var(--transition);
            outline: none;
        }

        .skill-input input:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 2px var(--primary-light);
            background: rgba(0, 0, 0, 0.3);
        }

        .skill-input button {
            padding: 0.4rem 0.75rem;
            border-radius: var(--radius-sm);
            border: none;
            background: var(--primary);
            color: #fff;
            font-size: 0.8rem;
            font-weight: 600;
            cursor: pointer;
            transition: var(--transition);
        }

        .skill-input button:hover {
            background: var(--primary-hover);
            transform: translateY(-1px);
        }

        .skill-list {
            min-height: 28px;
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem;
        }

        .skill-badge {
            display: inline-flex;
            align-items: center;
            background: var(--primary-light);
            color: #c7d2fe;
            padding: 0.25rem 0.6rem;
            border-radius: var(--radius-full);
            font-size: 0.75rem;
            font-weight: 500;
            border: 1px solid rgba(129, 140, 248, 0.2);
            animation: zoomIn 0.2s ease-out;
            transition: var(--transition);
        }
        
        .skill-badge:hover {
            background: rgba(129, 140, 248, 0.25);
            border-color: rgba(129, 140, 248, 0.4);
        }

        .skill-badge .remove {
            margin-left: 0.4rem;
            cursor: pointer;
            font-weight: 600;
            opacity: 0.6;
            transition: var(--transition);
        }

        .skill-badge .remove:hover {
            opacity: 1;
            color: #fca5a5;
        }

        .hint {
            font-size: 0.7rem;
            color: var(--text-muted);
            margin-top: 0.4rem;
        }

        .upload-area {
            border: 2px dashed rgba(255,255,255,0.15);
            border-radius: var(--radius-lg);
            padding: 1.5rem;
            text-align: center;
            background: rgba(15, 23, 42, 0.3);
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 150px;
            position: relative;
            overflow: hidden;
            margin-bottom: 0.5rem;
        }

        .upload-area::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: radial-gradient(circle at center, var(--primary-light), transparent 70%);
            opacity: 0;
            transition: var(--transition);
        }

        .upload-area:hover, .upload-area.dragover {
            border-color: var(--primary);
            background: rgba(15, 23, 42, 0.5);
        }

        .upload-area:hover::before, .upload-area.dragover::before {
            opacity: 1;
        }

        .upload-icon {
            font-size: 2.2rem;
            margin-bottom: 0.5rem;
            color: var(--primary);
            transition: var(--transition);
            position: relative;
            z-index: 2;
        }

        .upload-area:hover .upload-icon {
            transform: translateY(-4px) scale(1.05);
            filter: drop-shadow(0 8px 12px rgba(99, 102, 241, 0.3));
        }

        .upload-area h3 {
            color: var(--secondary);
            margin-bottom: 0.3rem;
            font-weight: 600;
            font-size: 1rem;
            position: relative;
            z-index: 2;
        }

        .upload-area p {
            font-size: 0.8rem;
            color: var(--text-muted);
            position: relative;
            z-index: 2;
        }

        #fileInput {
            display: none;
        }

        .file-list {
            margin-top: 1rem;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            max-height: 120px;
            overflow-y: auto;
        }
        
        .file-list::-webkit-scrollbar {
            width: 6px;
        }
        .file-list::-webkit-scrollbar-thumb {
            background: rgba(255,255,255,0.1);
            border-radius: 4px;
        }

        .file-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(15, 23, 42, 0.5);
            padding: 0.6rem 0.85rem;
            border-radius: var(--radius-md);
            font-size: 0.85rem;
            border: 1px solid var(--border);
            animation: slideInRight 0.3s ease-out;
            transition: var(--transition);
        }
        
        .file-item:hover {
            background: rgba(15, 23, 42, 0.7);
            border-color: rgba(255,255,255,0.1);
        }

        .file-item span {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: var(--text-main);
            font-weight: 500;
        }

        .file-item button {
            border: none;
            padding: 0.35rem 0.75rem;
            border-radius: var(--radius-sm);
            font-size: 0.75rem;
            background: var(--danger-light);
            color: #fca5a5;
            cursor: pointer;
            font-weight: 600;
            transition: var(--transition);
        }

        .file-item button:hover {
            background: var(--danger);
            color: #fff;
        }

        .btn-row {
            display: flex;
            gap: 0.85rem;
            margin-top: auto; /* Push buttons to the bottom of the container if it stretches, but since we disabled stretch, it just pads nicely */
            padding-top: 1.25rem;
        }

        .btn {
            flex: 1;
            border: none;
            border-radius: var(--radius-md);
            padding: 0.85rem;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            position: relative;
            overflow: hidden;
        }
        
        .btn::after {
            content: '';
            position: absolute;
            top: 50%; left: 50%;
            width: 150%; height: 150%;
            background: rgba(255,255,255,0.1);
            transform: translate(-50%, -50%) rotate(45deg) translateY(100%);
            transition: transform 0.5s ease-in-out;
        }
        
        .btn:hover::after {
            transform: translate(-50%, -50%) rotate(45deg) translateY(-100%);
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--primary), #a855f7);
            color: #fff;
            box-shadow: 0 4px 10px rgba(99, 102, 241, 0.3);
        }

        .btn-primary:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 15px rgba(99, 102, 241, 0.4);
        }

        .btn-secondary {
            background: rgba(30, 41, 59, 0.8);
            color: var(--text-main);
            border: 1px solid var(--border);
        }

        .btn-secondary:hover {
            background: rgba(51, 65, 85, 0.8);
            border-color: rgba(255,255,255,0.15);
            transform: translateY(-1px);
        }

        .weights {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr;
            gap: 0.85rem;
            margin-top: 0.4rem;
        }

        .weight-box {
            display: flex;
            flex-direction: column;
            gap: 0.35rem;
        }

        .weight-box label {
            font-size: 0.8rem;
            font-weight: 500;
            color: var(--text-main);
        }

        .weight-box input {
            padding: 0.45rem;
            border-radius: var(--radius-sm);
            border: 1px solid var(--border);
            font-size: 0.85rem;
            text-align: center;
            font-family: inherit;
            background: rgba(0, 0, 0, 0.2);
            color: #fff;
            transition: var(--transition);
        }
        
        .weight-box input:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 2px var(--primary-light);
        }

        .results {
            background: var(--surface);
            backdrop-filter: var(--glass-blur);
            -webkit-backdrop-filter: var(--glass-blur);
            padding: 2rem;
            border-radius: var(--radius-lg);
            box-shadow: var(--shadow-lg);
            margin-top: 1.5rem;
            border: 1px solid var(--border);
            animation: fadeInUp 0.6s ease-out forwards;
            position: relative;
        }

        .results.hidden {
            display: none;
        }

        .hidden {
            display: none !important;
        }

        .loading {
            text-align: center;
            padding: 3rem;
        }

        .spinner {
            width: 48px;
            height: 48px;
            border: 3px solid rgba(129, 140, 248, 0.2);
            border-top: 3px solid var(--primary);
            border-radius: 50%;
            animation: spin 1s cubic-bezier(0.68, -0.55, 0.26, 1.55) infinite;
            margin: 0 auto 1.25rem;
        }

        .loading p {
            color: var(--text-main);
            font-weight: 500;
            font-size: 1.1rem;
            background: linear-gradient(90deg, #fff, #94a3b8, #fff);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: shine 2.5s linear infinite;
        }

        .results-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border);
            padding-bottom: 1.5rem;
            margin-bottom: 1.5rem;
        }

        .results-header h2 {
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--secondary);
            display: flex;
            align-items: center;
            gap: 0.6rem;
        }

        .results-header select {
            padding: 0.6rem 1.25rem;
            border-radius: var(--radius-md);
            border: 1px solid var(--border);
            font-size: 0.85rem;
            font-weight: 500;
            color: var(--text-main);
            background: rgba(15, 23, 42, 0.8);
            backdrop-filter: blur(8px);
            outline: none;
            cursor: pointer;
            transition: var(--transition);
            appearance: none;
            background-image: url("data:image/svg+xml;charset=UTF-8,%3csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2394a3b8' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3e%3cpolyline points='6 9 12 15 18 9'%3e%3c/polyline%3e%3c/svg%3e");
            background-repeat: no-repeat;
            background-position: right 0.8rem center;
            background-size: 0.9em;
            padding-right: 2.2rem;
        }
        
        .results-header select:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 2px var(--primary-light);
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 1.25rem;
            margin-bottom: 2rem;
        }

        .stat-box {
            background: rgba(15, 23, 42, 0.4);
            border-radius: var(--radius-md);
            padding: 1.5rem;
            text-align: center;
            border: 1px solid var(--border);
            transition: var(--transition);
            position: relative;
            overflow: hidden;
        }

        .stat-box::before {
            content: '';
            position: absolute;
            top: 0; left: 0; width: 100%; height: 100%;
            background: linear-gradient(135deg, rgba(255,255,255,0.05), transparent);
            opacity: 0;
            transition: var(--transition);
        }

        .stat-box:hover {
            transform: translateY(-3px);
            box-shadow: var(--shadow-sm);
            border-color: rgba(129, 140, 248, 0.25);
            background: rgba(15, 23, 42, 0.5);
        }
        
        .stat-box:hover::before {
            opacity: 1;
        }

        .stat-value {
            font-size: 2.25rem;
            font-weight: 800;
            background: linear-gradient(135deg, #818cf8, #e879f9);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.2;
            margin-bottom: 0.4rem;
        }

        .stat-label {
            font-size: 0.85rem;
            color: var(--text-muted);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .view-toggle {
            display: flex;
            gap: 0.4rem;
            margin-bottom: 1.5rem;
            background: rgba(0, 0, 0, 0.2);
            padding: 0.35rem;
            border-radius: var(--radius-md);
            width: fit-content;
            border: 1px solid var(--border);
        }

        .view-btn {
            padding: 0.6rem 1.25rem;
            border-radius: var(--radius-sm);
            border: none;
            background: transparent;
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-muted);
            cursor: pointer;
            transition: var(--transition);
        }

        .view-btn.active {
            background: var(--surface);
            color: var(--primary);
            box-shadow: var(--shadow-sm);
            border: 1px solid rgba(255,255,255,0.05);
        }
        
        .view-btn:not(.active):hover {
            color: var(--text-main);
            background: rgba(255,255,255,0.05);
        }

        .view-section.hidden {
            display: none;
        }

        #cardsContainer {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 1.5rem;
        }

        .card {
            background: rgba(15, 23, 42, 0.5);
            border-radius: var(--radius-lg);
            border: 1px solid var(--border);
            padding: 1.5rem;
            transition: var(--transition);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        .card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 4px;
        }

        .card.high::before { background: linear-gradient(90deg, #10b981, #34d399); }
        .card.medium::before { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
        .card.low::before { background: linear-gradient(90deg, #ef4444, #f87171); }

        .card:hover {
            box-shadow: 0 10px 20px rgba(0,0,0,0.3);
            transform: translateY(-4px);
            border-color: rgba(255,255,255,0.12);
            background: rgba(15, 23, 42, 0.6);
        }

        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 1.5rem;
        }

        .resume-name {
            font-weight: 700;
            font-size: 1.15rem;
            color: var(--secondary);
            word-break: break-word;
            padding-right: 1.25rem;
            line-height: 1.3;
        }

        .score-circle {
            width: 58px;
            height: 58px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.15rem;
            font-weight: 800;
            color: #fff;
            flex-shrink: 0;
            box-shadow: 0 4px 10px rgba(0,0,0,0.25);
            position: relative;
        }
        
        .score-circle::after {
            content: '';
            position: absolute;
            top: -3px; left: -3px; right: -3px; bottom: -3px;
            border-radius: 50%;
            border: 2px solid rgba(255,255,255,0.15);
        }

        .score-circle.high { background: linear-gradient(135deg, #10b981, #059669); }
        .score-circle.high::after { border-color: rgba(16, 185, 129, 0.3); }
        
        .score-circle.medium { background: linear-gradient(135deg, #f59e0b, #d97706); }
        .score-circle.medium::after { border-color: rgba(245, 158, 11, 0.3); }
        
        .score-circle.low { background: linear-gradient(135deg, #ef4444, #dc2626); }
        .score-circle.low::after { border-color: rgba(239, 68, 68, 0.3); }

        .score-label {
            font-size: 0.75rem;
            color: var(--text-muted);
            text-align: center;
            margin-top: 0.6rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .score-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.25rem;
            margin-bottom: 1.5rem;
            padding: 1.25rem;
            background: rgba(0, 0, 0, 0.15);
            border-radius: var(--radius-md);
            border: 1px solid rgba(255,255,255,0.05);
        }

        .score-item-label {
            font-size: 0.8rem;
            color: var(--text-muted);
            font-weight: 600;
            margin-bottom: 0.3rem;
        }

        .score-item-value {
            font-size: 1.1rem;
            font-weight: 800;
            color: var(--secondary);
            margin-bottom: 0.6rem;
        }

        .progress-bar {
            width: 100%;
            height: 6px;
            border-radius: var(--radius-full);
            background: rgba(255,255,255,0.1);
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--primary), #c084fc);
            border-radius: var(--radius-full);
            transition: width 1s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            overflow: hidden;
        }
        
        .progress-fill::after {
            content: '';
            position: absolute;
            top: 0; left: 0; bottom: 0; right: 0;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
            animation: shimmer 2s infinite;
        }

        .skills-block {
            margin-top: 1.25rem;
        }

        .skills-block h4 {
            font-size: 0.85rem;
            color: var(--text-main);
            margin-bottom: 0.6rem;
            font-weight: 700;
        }

        .skill-tag {
            display: inline-block;
            border-radius: var(--radius-sm);
            padding: 0.3rem 0.6rem;
            font-size: 0.75rem;
            font-weight: 600;
            margin: 0.2rem;
            border: 1px solid transparent;
            box-shadow: var(--shadow-sm);
        }

        .skill-found {
            background: var(--success-light);
            color: #34d399;
            border-color: rgba(52, 211, 153, 0.25);
        }

        .skill-missing {
            background: var(--danger-light);
            color: #f87171;
            border-color: rgba(248, 113, 113, 0.25);
        }

        table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            border-radius: var(--radius-lg);
            overflow: hidden;
            border: 1px solid var(--border);
        }

        th, td {
            padding: 1rem 1.25rem;
            text-align: left;
            border-bottom: 1px solid var(--border);
        }

        th {
            background: rgba(15, 23, 42, 0.8);
            color: var(--text-muted);
            font-weight: 700;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        tbody tr {
            transition: var(--transition);
            background: rgba(15, 23, 42, 0.4);
        }

        tbody tr:hover {
            background: rgba(30, 41, 59, 0.6);
            transform: scale(1.005);
            box-shadow: var(--shadow-md);
            position: relative;
            z-index: 10;
        }
        
        tbody tr:last-child td {
            border-bottom: none;
        }

        .rank-badge {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px;
            height: 28px;
            border-radius: 50%;
            font-size: 0.85rem;
            font-weight: 700;
            color: #fff;
            background: var(--surface);
            border: 2px solid rgba(255,255,255,0.1);
        }

        .rank-badge.first { background: linear-gradient(135deg, #fbbf24, #d97706); box-shadow: 0 0 10px rgba(251,191,36,0.3); border-color: transparent; }
        .rank-badge.second { background: linear-gradient(135deg, #9ca3af, #6b7280); border-color: transparent;}
        .rank-badge.third { background: linear-gradient(135deg, #f97316, #c2410c); border-color: transparent;}

        .error {
            background: rgba(239, 68, 68, 0.1);
            color: #fca5a5;
            padding: 1rem;
            border-radius: var(--radius-md);
            margin-top: 1.25rem;
            border: 1px solid rgba(239, 68, 68, 0.25);
            display: flex;
            align-items: center;
            gap: 0.6rem;
            font-weight: 500;
            font-size: 0.9rem;
        }

        @keyframes spin { 100% { transform: rotate(360deg); } }
        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
        @keyframes fadeInUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
        @keyframes fadeInDown { from { opacity: 0; transform: translateY(-20px); } to { opacity: 1; transform: translateY(0); } }
        @keyframes slideInRight { from { opacity: 0; transform: translateX(-15px); } to { opacity: 1; transform: translateX(0); } }
        @keyframes zoomIn { from { opacity: 0; transform: scale(0.9); } to { opacity: 1; transform: scale(1); } }
        @keyframes shimmer { 0% { transform: translateX(-100%); } 100% { transform: translateX(100%); } }
        @keyframes shine { 0% { background-position: 200% center; } 100% { background-position: -200% center; } }

        @media(max-width: 1024px) {
            .main-grid { grid-template-columns: 1fr; gap: 1.5rem;}
            .config-grid { grid-template-columns: 1fr 1fr; }
        }
        
        @media(max-width: 768px) {
            .config-grid { grid-template-columns: 1fr; }
            .weights { grid-template-columns: 1fr; }
            #cardsContainer { grid-template-columns: 1fr; }
            .header h1 { font-size: 2.2rem; }
            .panel { padding: 1.25rem; }
            .score-grid { grid-template-columns: 1fr; }
        }
    
    </style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>SkillScope <span>Analyzer</span></h1>
        <p>Intelligent skill extraction & matching from actual resume files (PDF, DOCX, TXT)</p>
    </div>

    <div class="main-grid">
        <!-- LEFT: Required skills config -->
        <div class="panel">
            <h2>⚙️ Required Skills Configuration</h2>

            <div class="config-grid">

            <div class="config-section">
                <h3>Languages</h3>
                <div class="skill-input">
                    <input id="langInput" placeholder="e.g., Python">
                    <button onclick="addSkill('languages')">Add</button>
                </div>
                <div id="languages" class="skill-list"></div>
                <div class="hint">Default: Python, C++</div>
            </div>

            <div class="config-section">
                <h3>Frameworks</h3>
                <div class="skill-input">
                    <input id="frameworkInput" placeholder="e.g., React">
                    <button onclick="addSkill('frameworks')">Add</button>
                </div>
                <div id="frameworks" class="skill-list"></div>
                <div class="hint">Default: React, Node.js</div>
            </div>

            <div class="config-section">
                <h3>Databases</h3>
                <div class="skill-input">
                    <input id="dbInput" placeholder="e.g., SQL">
                    <button onclick="addSkill('databases')">Add</button>
                </div>
                <div id="databases" class="skill-list"></div>
                <div class="hint">Default: SQL, MongoDB</div>
            </div>

            <div class="config-section">
                <h3>Tools</h3>
                <div class="skill-input">
                    <input id="toolInput" placeholder="e.g., Git">
                    <button onclick="addSkill('tools')">Add</button>
                </div>
                <div id="tools" class="skill-list"></div>
                <div class="hint">Default: Git, Docker</div>
            </div>

            <div class="config-section">
                <h3>Soft Skills (Optional)</h3>
                <div class="skill-input">
                    <input id="softInput" placeholder="e.g., Problem-Solving">
                    <button onclick="addSkill('softskills')">Add</button>
                </div>
                <div id="softskills" class="skill-list"></div>
                <div class="hint">Default: Teamwork, Adaptability</div>
            </div>

            <div class="config-section">
                <h3>Required Experience</h3>
                <div class="skill-input">
                    <input type="number" id="reqExp" value="0" min="0" max="50">
                </div>
                <div class="hint">Minimum years of experience required (Default: 0)</div>
            </div>

            <div class="config-section">
                <h3>Scoring Weights</h3>
                <div class="weights">
                    <div class="weight-box">
                        <label>Tech Skills (%)</label>
                        <input type="number" id="reqWeight" value="70" min="0" max="100" onchange="normalizeWeights()">
                    </div>
                    <div class="weight-box">
                        <label>Soft Skills (%)</label>
                        <input type="number" id="softWeight" value="10" min="0" max="100" onchange="normalizeWeights()">
                    </div>
                    <div class="weight-box">
                        <label>Experience (%)</label>
                        <input type="number" id="expWeight" value="20" min="0" max="100" onchange="normalizeWeights()">
                    </div>
                </div>
                <div class="hint">Total will be normalized to 100% automatically.</div>
            </div>
            
            </div>

            <button class="btn btn-secondary" style="width:100%; margin-top:0.5rem;" onclick="resetConfig()">Reset to Defaults</button>
        </div>

        <!-- RIGHT: Upload & actions -->
        <div class="panel">
            <h2>📄 Upload Resumes</h2>
            <div id="uploadArea" class="upload-area" onclick="fileInput.click()">
                <div class="upload-icon">📁</div>
                <h3>Drop files here or click to browse</h3>
                <p>Supports PDF, DOCX, and TXT files</p>
                <p style="font-size:0.75rem; color:var(--text-muted); margin-top:0.5rem;">The backend will extract actual text from files</p>
            </div>
            <input id="fileInput" type="file" multiple accept=".pdf,.docx,.txt">

            <div id="fileList" class="file-list"></div>

            <div class="btn-row">
                <button class="btn btn-primary" id="analyzeBtn" onclick="analyzeResumes()">
                    <span style="font-size: 1.2rem;">✨</span> Analyze Resumes
                </button>
                <button class="btn btn-secondary" onclick="clearFiles()">Clear</button>
            </div>
        </div>
    </div>

    <!-- RESULTS -->
    <div id="results" class="results hidden">
        <div id="loading" class="loading hidden">
            <div class="spinner"></div>
            <p>Analyzing resumes intelligently... Please wait</p>
        </div>

        <div id="resultsContent" class="hidden">
            <div class="results-header">
                <h2>📊 Analysis Results</h2>
                <div style="display: flex; gap: 1rem; align-items: center;">
                    <button class="btn btn-primary" style="padding: 0.6rem 1.25rem; font-size: 0.85rem; height: 100%; border-radius: 8px;" onclick="downloadPDF()">⬇ Download PDF</button>
                    <select id="sortBy" onchange="updateViews()">
                    <option value="overall">Sort by Overall Score</option>
                    <option value="required">Sort by Required Skills Match</option>
                    <option value="soft">Sort by Soft Skills Match</option>
                    <option value="name">Sort by Name (A–Z)</option>
                </select>
            </div>
            </div>

            <div id="stats" class="stats-grid"></div>

            <div class="view-toggle">
                <button class="view-btn active" onclick="switchView(event,'cards')">Card View</button>
                <button class="view-btn" onclick="switchView(event,'table')">Comparison Table</button>
            </div>

            <div id="cardsView" class="view-section">
                <div id="cardsContainer"></div>
            </div>

            <div id="tableView" class="view-section hidden">
                <div style="overflow-x: auto;">
                    <table>
                        <thead>
                        <tr>
                            <th>Rank</th>
                            <th>Resume</th>
                            <th>Overall</th>
                            <th>Tech Skills</th>
                            <th>Soft Skills</th>
                            <th>Experience</th>
                        </tr>
                        </thead>
                        <tbody id="tableBody"></tbody>
                    </table>
                </div>
            </div>
        </div>

        <div id="errorContainer"></div>
    </div>
</div>

<script>
    const defaultConfig = {
        languages:['Python','C++'],
        frameworks:['React','Node.js'],
        databases:['SQL','MongoDB'],
        tools:['Git','Docker'],
        softskills:['Teamwork','Adaptability'],
        reqWeight:70,
        softWeight:30
    };

    let files = [];
    let results = [];

    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');

    // Init defaults
    window.addEventListener('load', () => {
        resetConfig();
        setupDragDrop();
    });

    function setupDragDrop(){
        uploadArea.addEventListener('dragover', e=>{
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        uploadArea.addEventListener('dragleave', ()=>{
            uploadArea.classList.remove('dragover');
        });
        uploadArea.addEventListener('drop', e=>{
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            handleFiles(e.dataTransfer.files);
        });
        fileInput.addEventListener('change', e=>handleFiles(e.target.files));
    }

    function addSkill(category){
        let inputId;
        if(category==='languages')inputId='langInput';
        else if(category==='frameworks')inputId='frameworkInput';
        else if(category==='databases')inputId='dbInput';
        else if(category==='tools')inputId='toolInput';
        else if(category==='softskills')inputId='softInput';
        const input=document.getElementById(inputId);
        const val=input.value.trim();
        if(!val)return;
        const list=document.getElementById(category);
        const span=document.createElement('span');
        span.className='skill-badge';
        span.innerHTML=val+' <span class="remove" onclick="this.parentElement.remove()">×</span>';
        list.appendChild(span);
        input.value='';
    }

    function getSkillsFromDOM(){
        const getList = id =>
            Array.from(document.querySelectorAll('#'+id+' .skill-badge'))
                .map(el=>el.firstChild.textContent.trim());
        return {
            languages:getList('languages'),
            frameworks:getList('frameworks'),
            databases:getList('databases'),
            tools:getList('tools'),
            softskills:getList('softskills')
        };
    }

    function resetConfig(){
        ['languages','frameworks','databases','tools','softskills'].forEach(id=>{
            document.getElementById(id).innerHTML='';
        });
        const addDefaults = (id,arr)=>{
            const container=document.getElementById(id);
            arr.forEach(skill=>{
                const span=document.createElement('span');
                span.className='skill-badge';
                span.innerHTML=skill+' <span class="remove" onclick="this.parentElement.remove()">×</span>';
                container.appendChild(span);
            });
        };
        addDefaults('languages',defaultConfig.languages);
        addDefaults('frameworks',defaultConfig.frameworks);
        addDefaults('databases',defaultConfig.databases);
        addDefaults('tools',defaultConfig.tools);
        addDefaults('softskills',defaultConfig.softskills);
        document.getElementById('reqWeight').value=70;
        document.getElementById('softWeight').value=10;
        document.getElementById('expWeight').value=20;
        document.getElementById('reqExp').value=0;
    }

    function normalizeWeights(){
        let req=parseInt(document.getElementById('reqWeight').value)||0;
        let soft=parseInt(document.getElementById('softWeight').value)||0;
        let exp=parseInt(document.getElementById('expWeight').value)||0;
        const total=req+soft+exp;
        if(total===0){
            document.getElementById('reqWeight').value=70;
            document.getElementById('softWeight').value=10;
            document.getElementById('expWeight').value=20;
            return;
        }
        document.getElementById('reqWeight').value=Math.round(req/total*100);
        document.getElementById('softWeight').value=Math.round(soft/total*100);
        document.getElementById('expWeight').value=Math.round(exp/total*100);
    }

    function handleFiles(fileList){
        const newFiles = Array.from(fileList);
        newFiles.forEach(newFile => {
            // Prevent exact duplicates by filename
            if (!files.some(f => f.name === newFile.name)) {
                files.push(newFile);
            }
        });
        renderFileList();
    }

    function renderFileList(){
        const list=document.getElementById('fileList');
        list.innerHTML='';
        files.forEach((f,i)=>{
            const div=document.createElement('div');
            div.className='file-item';
            div.innerHTML=`<span>📄 ${f.name}</span>
                           <button onclick="removeFile(${i})">Remove</button>`;
            list.appendChild(div);
        });
    }

    function removeFile(idx){
        files.splice(idx,1);
        renderFileList();
    }

    function clearFiles(){
        files=[];
        fileInput.value='';
        renderFileList();
        document.getElementById('results').classList.add('hidden');
    }

    async function analyzeResumes(){
        if(files.length===0){
            alert('Please upload at least one resume file.');
            return;
        }

        const skills=getSkillsFromDOM();
        const reqWeight=parseInt(document.getElementById('reqWeight').value)||70;
        const softWeight=parseInt(document.getElementById('softWeight').value)||10;
        const expWeight=parseInt(document.getElementById('expWeight').value)||20;
        const reqExp=parseInt(document.getElementById('reqExp').value)||0;

        // Show loading
        document.getElementById('results').classList.remove('hidden');
        document.getElementById('loading').classList.remove('hidden');
        document.getElementById('resultsContent').classList.add('hidden');
        document.getElementById('errorContainer').innerHTML='';

        // Prepare form data
        const formData = new FormData();
        files.forEach(file => {
            formData.append('files', file);
        });

        // Send skills as JSON in a field
        const skillsData = {
            ...skills,
            reqWeight: reqWeight,
            softWeight: softWeight,
            expWeight: expWeight,
            reqExp: reqExp
        };

        try {
            // Send to backend
            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Skills-Data': JSON.stringify(skillsData)
                }
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const data = await response.json();

            if (data.error) {
                document.getElementById('errorContainer').innerHTML = 
                    '<div class="error">Error: ' + data.error + '</div>';
                document.getElementById('loading').classList.add('hidden');
                return;
            }

            results = data.results;

            document.getElementById('loading').classList.add('hidden');
            document.getElementById('resultsContent').classList.remove('hidden');
            updateViews();

        } catch (error) {
            console.error('Error:', error);
            document.getElementById('errorContainer').innerHTML = 
                '<div class="error">Error analyzing resumes: ' + error.message + 
                '<br><small>Make sure the Flask backend is running on http://localhost:5000</small></div>';
            document.getElementById('loading').classList.add('hidden');
        }
    }

    let currentSortedResults = [];

    function updateViews(){
        if(results.length===0) return;
        const sortBy=document.getElementById('sortBy').value;
        let sorted=[...results];
        if(sortBy==='required') sorted.sort((a,b)=>(Number(b.requiredScore)||0)-(Number(a.requiredScore)||0));
        else if(sortBy==='soft') sorted.sort((a,b)=>(Number(b.softScore)||0)-(Number(a.softScore)||0));
        else if(sortBy==='name') sorted.sort((a,b)=>(a.filename||'').localeCompare(b.filename||''));
        else sorted.sort((a,b)=>(Number(b.overallScore)||0)-(Number(a.overallScore)||0));

        currentSortedResults = sorted;

        renderStats(sorted);
        renderCards(sorted);
        renderTable(sorted);
    }

    function downloadPDF() {
        if (!currentSortedResults || currentSortedResults.length === 0) return;
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        
        doc.setFontSize(18);
        doc.text('SkillScope Analyzer - Results', 14, 22);
        
        doc.setFontSize(11);
        doc.setTextColor(100);
        doc.text(`Total Resumes Analyzed: ${currentSortedResults.length}`, 14, 30);
        
        const tableData = currentSortedResults.map((r, i) => [
            i + 1,
            r.filename,
            (r.overallScore || 0) + '%',
            (r.requiredScore || 0) + '%',
            (r.softScore || 0) + '%',
            r.yearsExperience + ' Yrs (' + (r.expScore || 0) + '%)'
        ]);
        
        doc.autoTable({
            startY: 35,
            head: [['Rank', 'Resume', 'Overall Score', 'Tech Skills', 'Soft Skills', 'Experience']],
            body: tableData,
            theme: 'grid',
            styles: { fontSize: 9, cellPadding: 3 },
            headStyles: { fillColor: [99, 102, 241], halign: 'center' },
            columnStyles: {
                0: { halign: 'center', cellWidth: 15 },
                2: { halign: 'center', cellWidth: 26 },
                3: { halign: 'center', cellWidth: 26 },
                4: { halign: 'center', cellWidth: 26 },
                5: { halign: 'center', cellWidth: 28 }
            },
            alternateRowStyles: { fillColor: [245, 247, 250] }
        });
        
        doc.save('Resume_Analysis_Results.pdf');
    }

    function renderStats(list){
        const stats=document.getElementById('stats');
        const n=list.length;
        const avgReq=Math.round(list.reduce((s,r)=>s+(r.requiredScore||0),0)/n);
        const avgSoft=Math.round(list.reduce((s,r)=>s+(r.softScore||0),0)/n);
        const avgExp=Math.round(list.reduce((s,r)=>s+(r.yearsExperience||0),0)/n);
        const avgOverall=Math.round(list.reduce((s,r)=>s+(r.overallScore||0),0)/n);
        stats.innerHTML = `
          <div class="stat-box">
            <div class="stat-value">${n}</div>
            <div class="stat-label">Resumes Analyzed</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgReq}%</div>
            <div class="stat-label">Avg Tech Skills</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgExp}</div>
            <div class="stat-label">Avg Years Exp</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">${avgOverall}%</div>
            <div class="stat-label">Avg Overall Score</div>
          </div>
        `;
    }

    function renderCards(list){
        const container=document.getElementById('cardsContainer');
        container.innerHTML='';
        list.forEach(r=>{
            if(r.error){
                const card=document.createElement('div');
                card.className='card low';
                card.innerHTML=`
                    <div class="resume-name">${r.filename}</div>
                    <div class="error" style="margin-top:.5rem">Error: ${r.error}</div>
                `;
                container.appendChild(card);
                return;
            }
            let level='low';
            if(r.overallScore>=70)level='high';
            else if(r.overallScore>=40)level='medium';
            const card=document.createElement('div');
            card.className='card '+level;
            card.innerHTML=`
              <div class="card-header">
                <div class="resume-name">${r.filename}</div>
                <div>
                  <div class="score-circle ${level}">${r.overallScore}%</div>
                  <div class="score-label">Overall Match</div>
                </div>
              </div>
              <div class="score-grid">
                <div class="score-item">
                  <div class="score-item-label">Tech Skills</div>
                  <div class="score-item-value">${r.requiredScore}%</div>
                  <div class="progress-bar"><div class="progress-fill" style="width:${r.requiredScore}%"></div></div>
                </div>
                <div class="score-item">
                  <div class="score-item-label">Experience</div>
                  <div class="score-item-value">${r.yearsExperience} Yrs</div>
                  <div class="progress-bar"><div class="progress-fill" style="width:${r.expScore}%"></div></div>
                </div>
              </div>
              <div class="skills-block">
                <h4>✅ Found Required Skills (${r.foundRequired.length})</h4>
                <div style="min-height:20px">${r.foundRequired.map(s=>`<span class="skill-tag skill-found">${s}</span>`).join('') || '<span class="hint">None found</span>'}</div>
              </div>
              <div class="skills-block">
                <h4>❌ Missing Required Skills (${r.missingRequired.length})</h4>
                <div style="min-height:20px">${r.missingRequired.slice(0,5).map(s=>`<span class="skill-tag skill-missing">${s}</span>`).join('') || '<span class="hint">All required skills found!</span>'}</div>
                ${r.missingRequired.length > 5 ? `<span class="hint">...and ${r.missingRequired.length - 5} more</span>` : ''}
              </div>
              <div class="skills-block">
                <h4>❤️ Soft Skills Found (${r.foundSoft.length})</h4>
                <div style="min-height:20px">${r.foundSoft.map(s=>`<span class="skill-tag skill-found">${s}</span>`).join('') || '<span class="hint">None found</span>'}</div>
              </div>
            `;
            container.appendChild(card);
        });
    }

    function renderTable(list){
        const tbody=document.getElementById('tableBody');
        tbody.innerHTML='';
        list.forEach((r,i)=>{
            let badgeClass=''; 
            if(i===0)badgeClass='first';
            else if(i===1)badgeClass='second';
            else if(i===2)badgeClass='third';
            const tr=document.createElement('tr');
            tr.innerHTML=`
               <td><span class="rank-badge ${badgeClass}">${i<3 ? (['🥇','🥈','🥉'][i]+' '+(i+1)) : '#'+(i+1)}</span></td>
               <td><strong>${r.filename}</strong></td>
               <td><strong>${r.overallScore || '—'}%</strong></td>
               <td>${r.requiredScore || '—'}%</td>
               <td>${r.softScore || '—'}%</td>
               <td>${r.yearsExperience} Yrs (${r.expScore || 0}%)</td>
            `;
            tbody.appendChild(tr);
        });
    }

    function switchView(ev,view){
        document.getElementById('cardsView').classList.add('hidden');
        document.getElementById('tableView').classList.add('hidden');
        document.querySelectorAll('.view-btn').forEach(b=>b.classList.remove('active'));
        if(view==='cards')document.getElementById('cardsView').classList.remove('hidden');
        else document.getElementById('tableView').classList.remove('hidden');
        ev.target.classList.add('active');
    }
</script>
</body>
</html>
'''

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(filepath):
    """Extract text from PDF file"""
    try:
        text = ""
        with open(filepath, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def extract_text_from_docx(filepath):
    """Extract text from DOCX file"""
    try:
        doc = Document(filepath)
        text = ""
        # Extract text from paragraphs
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        # Extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"
        return text
    except Exception as e:
        return f"Error reading DOCX: {str(e)}"

def extract_text_from_txt(filepath):
    """Extract text from TXT file"""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
            return file.read()
    except Exception as e:
        return f"Error reading TXT: {str(e)}"

def extract_text(filepath, filename):
    """Extract text based on file type"""
    ext = filename.rsplit('.', 1)[1].lower()

    if ext == 'pdf':
        return extract_text_from_pdf(filepath)
    elif ext == 'docx':
        return extract_text_from_docx(filepath)
    elif ext == 'txt':
        return extract_text_from_txt(filepath)

    return ""

def find_skills_in_text(text, skills_list):
    """Find which skills are mentioned in the text"""
    text_lower = text.lower()
    found_skills = []

    for skill in skills_list:
        # Use word boundaries for more accurate matching
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return found_skills

def extract_contact_info(text):
    """Extract contact information"""
    info = {}

    # Email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, text)
    if email_match:
        info['email'] = email_match.group().strip()

    # Phone
    phone_pattern = r'\b(\d{3}[-.]?\d{3}[-.]?\d{4}|\+?\d{1,3}[-.]?\d{1,4}[-.]?\d{1,9})\b'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        info['phone'] = phone_match.group()

    return info

def extract_experience(text):
    """Extract years of experience from text"""
    import re
    # Match patterns like "5 years of experience", "5+ years experience"
    pattern1 = r'\b(\d+)\+?\s*years?(?:\s+of)?\s+experience\b'
    # Match patterns like "Experience: 2 years", "Experience - 5+ years"
    pattern2 = r'\bexperience\b\s*[:-]?\s*(\d+)\+?\s*years?\b'
    
    text_lower = text.lower()
    matches = re.findall(pattern1, text_lower) + re.findall(pattern2, text_lower)
    
    if matches:
        # Get the max years if multiple are found
        return max([int(m) for m in matches])
    return 0

@app.route('/')
def index():
    return render_template_string(html_content)

@app.route('/api/analyze', methods=['POST'])
def analyze_resumes():
    """Analyze uploaded resumes"""

    if 'files' not in request.files:
        return jsonify({'error': 'No files provided'}), 400

    files = request.files.getlist('files')

    # Get skills from header
    skills_data = {}
    try:
        import json
        skills_header = request.headers.get('X-Skills-Data')
        if skills_header:
            skills_data = json.loads(skills_header)
    except:
        pass

    if not skills_data:
        return jsonify({'error': 'No skills data provided'}), 400

    results = []

    for file in files:
        if file and file.filename and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            try:
                # Extract text from resume
                resume_text = extract_text(filepath, filename)

                # Prepare all required skills
                all_required_skills = (
                    skills_data.get('languages', []) +
                    skills_data.get('frameworks', []) +
                    skills_data.get('databases', []) +
                    skills_data.get('tools', [])
                )

                soft_skills = skills_data.get('softskills', [])

                # Find matched skills
                found_required = find_skills_in_text(resume_text, all_required_skills)
                missing_required = [s for s in all_required_skills if s not in found_required]

                found_soft = find_skills_in_text(resume_text, soft_skills)
                missing_soft = [s for s in soft_skills if s not in found_soft]

                # Calculate scores
                required_score = 0
                if len(all_required_skills) > 0:
                    required_score = round((len(found_required) / len(all_required_skills)) * 100)

                soft_score = 0
                if len(soft_skills) > 0:
                    soft_score = round((len(found_soft) / len(soft_skills)) * 100)

                # Experience Score
                required_exp = int(skills_data.get('reqExp', 0))
                found_exp = extract_experience(resume_text)
                exp_score = 0
                if required_exp == 0:
                    exp_score = 100
                elif found_exp >= required_exp:
                    exp_score = 100
                else:
                    exp_score = round((found_exp / required_exp) * 100)

                # Calculate overall score
                req_weight = int(skills_data.get('reqWeight', 70))
                soft_weight = int(skills_data.get('softWeight', 10))
                exp_weight = int(skills_data.get('expWeight', 20))
                total_weight = req_weight + soft_weight + exp_weight

                if total_weight > 0:
                    overall_score = round((required_score * req_weight + soft_score * soft_weight + exp_score * exp_weight) / total_weight)
                else:
                    overall_score = 0

                # Extract additional info
                contact_info = extract_contact_info(resume_text)

                result = {
                    'filename': filename,
                    'overallScore': overall_score,
                    'requiredScore': required_score,
                    'softScore': soft_score,
                    'expScore': exp_score,
                    'yearsExperience': found_exp,
                    'foundRequired': found_required,
                    'missingRequired': missing_required,
                    'foundSoft': found_soft,
                    'missingSoft': missing_soft,
                    'contactInfo': contact_info,
                    'textPreview': resume_text[:300]
                }

                results.append(result)

            except Exception as e:
                print(f"Error processing {filename}: {str(e)}")
                results.append({
                    'filename': filename,
                    'error': str(e)
                })
            finally:
                # Clean up uploaded file
                if os.path.exists(filepath):
                    os.remove(filepath)

    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
