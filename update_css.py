import sys
import os

filepath = r'd:\Resume_Project\resume_analyzer_app.py'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

start_tag = '<style>'
end_tag = '</style>'

start_idx = content.find(start_tag)
end_idx = content.find(end_tag)

if start_idx != -1 and end_idx != -1:
    new_css = '''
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
            grid-template-columns: 1fr 1fr;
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
    '''
    
    new_content = content[:start_idx + len(start_tag)] + '\n' + new_css + '\n    ' + content[end_idx:]
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("CSS Updated Successfully")
else:
    print("Tags not found")
