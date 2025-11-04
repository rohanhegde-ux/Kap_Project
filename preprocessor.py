# preprocessor.py

from pdf2image import convert_from_path
from PIL import Image
import pytesseract
import os
import pdfplumber

# Path to Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = r'C:\Users\RHegde\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

POPPLER_BIN = r"C:\poppler-25.07.0\Library\bin"

def is_text_based_pdf(pdf_path: str) -> bool:
    """Check if PDF contains selectable text."""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                return True
    return False

def extract_text_pdf(pdf_path: str):
    """
    Extracts raw text from a text-based PDF without OCR.
    Returns list of tuples: [(page_text, None), ...]
    """
    processed_pages = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            print(f"Extracting text from Page {i+1}...")
            page_text = page.extract_text() or ""
            processed_pages.append((page_text, None))  # No image needed
    print(f" Extracted text from {len(processed_pages)} pages.")
    return processed_pages

def process_all_pages(pdf_path: str):
    """
    Converts EVERY page of a PDF to a high-quality image and gets its OCR text.
    Returns a list of tuples: (page_text, page_image).
    """
    print("--- Converting all PDF pages to images and text ---")
    try:
        images = convert_from_path(pdf_path, poppler_path=POPPLER_BIN, dpi=400)
    except Exception as e:
        print(f"  PDF to image conversion failed: {e}")
        return []

    processed_pages = []
    for i, image in enumerate(images):
        print(f"Processing Page {i+1}...")
        page_text = pytesseract.image_to_string(image)
        processed_pages.append((page_text, image))

    print(f" Successfully processed {len(processed_pages)} pages.")
    return processed_pages
