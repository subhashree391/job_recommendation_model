from pypdf import PdfReader
import re


def extract_resume_text(pdf_path):
    # Implementation for extracting text from PDF resume
    reader = PdfReader(pdf_path)
    extracted_text = ""
    for page in reader.pages:
        extracted_text += page.extract_text() + "\n"
    return extracted_text

def clean_resume_text(extracted_text):
    extracted_text = extracted_text.strip()  # Remove leading and trailing whitespace
    extracted_text = re.sub(r'\s+', ' ', extracted_text)  # Replace multiple spaces with a single space
    return extracted_text