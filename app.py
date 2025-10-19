from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
import markdown
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'mp3', 'mp4', 'docx', 'pptx', 'md'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    youtube_link = request.form.get('youtube_link')

    if file.filename == '' and not youtube_link:
        return redirect(request.url)

    # Handle YouTube link
    if youtube_link:
        return render_template('result.html', youtube_link=youtube_link)

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(filepath)

        file_ext = filename.rsplit('.', 1)[1].lower()
        extracted_text = ""

        # Extract from PDF
        if file_ext == 'pdf':
            reader = PdfReader(filepath)
            extracted_text = "\n".join([page.extract_text() or "" for page in reader.pages])

        # Extract from DOCX
        elif file_ext == 'docx':
            doc = Document(filepath)
            extracted_text = "\n".join([para.text for para in doc.paragraphs if para.text.strip() != ""])

        # Extract from PPTX
        elif file_ext == 'pptx':
            prs = Presentation(filepath)
            slides_text = []
            for slide in prs.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        slides_text.append(shape.text)
            extracted_text = "\n".join(slides_text)

        # Extract from Markdown
        elif file_ext == 'md':
            with open(filepath, 'r', encoding='utf-8') as f:
                md_content = f.read()
                extracted_text = markdown.markdown(md_content)

        # For media/image files
        elif file_ext in ['png', 'jpg', 'jpeg', 'mp3', 'mp4']:
            extracted_text = f"Uploaded {file_ext.upper()} file successfully."

        else:
            extracted_text = "Unsupported file type."

        return render_template('result.html', text=extracted_text, filename=filename)

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
