import os
import sqlite3
from PyPDF2 import PdfReader

DB_PATH = "data.db"

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() or ""
    except Exception as e:
        print("❌ Error reading PDF:", e)
    return text.strip()

def save_to_database(file_name, text):
    """Save extracted text into SQLite database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            "INSERT INTO chunks (file_name, file_type, chunk_text) VALUES (?, ?, ?)",
            (file_name, "pdf", text)
        )
        conn.commit()
        conn.close()
        print(f"✅ Saved {file_name} text to database.")
    except Exception as e:
        print("❌ Error saving to database:", e)

def process_pdf(pdf_path):
    """Main function to extract and store PDF content."""
    if not os.path.exists(pdf_path):
        print("❌ File not found:", pdf_path)
        return
    text = extract_text_from_pdf(pdf_path)
    if text:
        save_to_database(os.path.basename(pdf_path), text)
    else:
        print("⚠️ No text extracted from this PDF.")

if __name__ == "__main__":
    # Example usage
    pdf_path = "Ammu.resume.pdf"
    process_pdf(pdf_path)
