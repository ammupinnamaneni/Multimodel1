from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
import markdown
from PIL import Image
import easyocr
import speech_recognition as sr
from pydub import AudioSegment
from moviepy.editor import VideoFileClip
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'mp3', 'mp4', 'docx', 'pptx', 'md'}

# Initialize EasyOCR once
ocr_reader = easyocr.Reader(['en'])

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files.get('file')
    youtube_url = request.form.get('youtube_url')

    # Handle YouTube URL
    if youtube_url:
        return render_template('result.html', text=f"Received YouTube URL: {youtube_url}", filename="YouTube Link")

    if not file or file.filename == '':
        return redirect(request.url)

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(filepath)

        file_ext = filename.rsplit('.', 1)[1].lower()
        extracted_text = ""

        try:
            # PDF
            if file_ext == 'pdf':
                reader = PdfReader(filepath)
                extracted_text = "\n".join([page.extract_text() or "" for page in reader.pages])

            # DOCX
            elif file_ext == 'docx':
                doc = Document(filepath)
                extracted_text = "\n".join([para.text for para in doc.paragraphs if para.text.strip() != ""])

            # PPTX
            elif file_ext == 'pptx':
                prs = Presentation(filepath)
                slides_text = []
                for slide in prs.slides:
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            slides_text.append(shape.text)
                extracted_text = "\n".join(slides_text)

            # Markdown
            elif file_ext == 'md':
                with open(filepath, 'r', encoding='utf-8') as f:
                    md_content = f.read()
                    extracted_text = markdown.markdown(md_content)

            # Images (EasyOCR)
            elif file_ext in ['png', 'jpg', 'jpeg']:
                result = ocr_reader.readtext(filepath, detail=0)
                extracted_text = "\n".join(result) if result else "No text found in image."

            # Audio (MP3)
            elif file_ext == 'mp3':
                temp_wav = filepath.rsplit('.', 1)[0] + "_temp.wav"
                AudioSegment.from_mp3(filepath).export(temp_wav, format="wav")
                r = sr.Recognizer()
                with sr.AudioFile(temp_wav) as source:
                    audio_data = r.record(source)
                extracted_text = r.recognize_google(audio_data)
                os.remove(temp_wav)

            # Video (MP4)
            elif file_ext == 'mp4':
                temp_wav = filepath.rsplit('.', 1)[0] + "_audio.wav"
                clip = VideoFileClip(filepath)
                clip.audio.write_audiofile(temp_wav, codec='pcm_s16le')
                r = sr.Recognizer()
                with sr.AudioFile(temp_wav) as source:
                    audio_data = r.record(source)
                extracted_text = r.recognize_google(audio_data)
                os.remove(temp_wav)

            else:
                extracted_text = "Unsupported file type."

        except sr.UnknownValueError:
            extracted_text = "Could not understand audio."
        except sr.RequestError:
            extracted_text = "Speech recognition service error."
        except Exception as e:
            extracted_text = f"Error processing file: {str(e)}"

        return render_template('result.html', text=extracted_text, filename=filename)

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
