# main.py

from preprocessor import process_all_pages, is_text_based_pdf, extract_text_pdf
from extractor import get_structured_data_from_llm
import json

def run_full_pipeline(pdf_path: str):
    # Detect PDF type
    if is_text_based_pdf(pdf_path):
        print(" Detected text-based PDF → extracting text directly...")
        all_pages = extract_text_pdf(pdf_path)
    else:
        print(" Detected image-based PDF → using OCR + images...")
        all_pages = process_all_pages(pdf_path)

    if not all_pages:
        print("\n--- EXTRACTION FAILED: Could not process the PDF. ---")
        return

    # Send pages to LLM
    final_json = get_structured_data_from_llm(all_pages)

    print("\n---  FINAL EXTRACTED JSON  ---")
    print(json.dumps(final_json, indent=2))

if __name__ == "__main__":
    pdf_file_path = r"C:\Users\RHegde\Downloads\KAP_Project\input_pdfs\ACT Score Report_Student.pdf"
    run_full_pipeline(pdf_file_path)
