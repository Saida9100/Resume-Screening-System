
# Create the Flask backend with proper resume parsing

flask_app = '''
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
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\\n"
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
        pattern = r'\\b' + re.escape(skill.lower()) + r'\\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    return found_skills

def extract_contact_info(text):
    """Extract contact information"""
    info = {}
    
    # Email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}'
    email_match = re.search(email_pattern, text)
    if email_match:
        info['email'] = email_match.group()
    
    # Phone
    phone_pattern = r'\\b(\\d{3}[-.]?\\d{3}[-.]?\\d{4}|\\+?\\d{1,3}[-.]?\\d{1,4}[-.]?\\d{1,9})\\b'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        info['phone'] = phone_match.group()
    
    return info

@app.route('/')
def index():
    return render_template_string(html_template)

@app.route('/api/analyze', methods=['POST'])
def analyze_resumes():
    """Analyze uploaded resumes"""
    
    if 'files' not in request.files:
        return jsonify({'error': 'No files provided'}), 400
    
    files = request.files.getlist('files')
    skills_data = request.get_json()
    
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
                
                # Calculate overall score
                req_weight = skills_data.get('reqWeight', 70)
                soft_weight = skills_data.get('softWeight', 30)
                total_weight = req_weight + soft_weight
                
                if total_weight > 0:
                    overall_score = round((required_score * req_weight + soft_score * soft_weight) / total_weight)
                else:
                    overall_score = 0
                
                # Extract additional info
                contact_info = extract_contact_info(resume_text)
                
                result = {
                    'filename': filename,
                    'requiredScore': required_score,
                    'softScore': soft_score,
                    'overallScore': overall_score,
                    'foundRequired': found_required,
                    'missingRequired': missing_required,
                    'foundSoft': found_soft,
                    'missingSoft': missing_soft,
                    'contactInfo': contact_info,
                    'textPreview': resume_text[:300]  # First 300 chars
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
'''

# Save Flask app
with open('resume_analyzer_backend.py', 'w') as f:
    f.write(flask_app)

print("✅ Created Flask backend: resume_analyzer_backend.py")
print("\nDependencies needed:")
print("  pip install flask PyPDF2 python-docx")
