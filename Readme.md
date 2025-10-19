# Smart Multimodal File Uploader

A web application to upload and extract content from **PDFs, Word documents, PowerPoint slides, Markdown files, images, audio (MP3), video (MP4)**, and **YouTube links**.

---

## Features

- Extract text from **PDF, DOCX, PPTX, Markdown** files.
- Extract text from **images** using **EasyOCR**.
- Convert **MP3 audio** to text using **SpeechRecognition**.
- Extract audio from **MP4 videos** and convert to text.
- Accept **YouTube links** and display them.
- Simple and responsive web interface.

---

## Technologies Used

- **Python 3.10+**
- **Flask** – Web framework
- **PyPDF2**, **python-docx**, **python-pptx**, **Markdown** – Document parsing
- **Pillow**, **EasyOCR** – Image processing
- **SpeechRecognition**, **pydub**, **moviepy** – Audio and video processing
- **HTML/CSS** – Frontend

---

## Prerequisites

1. **Python 3.10+** installed.
2. **FFmpeg** installed for audio/video processing.
3. Internet connection for installing Python packages.

---

## Setup Instructions
python -m venv venv
# Activate the environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate


pip install -r requirements.txt


