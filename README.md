#  ACT Score Report Extraction Pipeline  
**Automated Text & Image-Based PDF Data Extraction using Azure OpenAI GPT**

---

##  Project Overview

This project provides a complete end-to-end pipeline for extracting structured data from ACT score report PDFs — whether they are text-based (selectable) or image-based (scanned). It combines PDF parsing, OCR (Optical Character Recognition), and LLM-based data structuring to generate clean, standardized JSON output. The final output includes composite and subject scores, US & State ranks, and detailed subcategory results (Math, English, Reading, Science, Writing).

---

##  Core Capabilities

1. **Automatic PDF Type Detection** – Determines if the PDF contains selectable text or scanned images.  
2. **Text Extraction** – Extracts text from text-based PDFs using `pdfplumber`.  
3. **OCR Processing** – Converts scanned PDFs to high-resolution images using `pdf2image` and reads text using Tesseract OCR.  
4. **LLM-Powered Structuring** – Combines OCR text and images to generate accurate JSON via Azure GPT.  

---

##  Theory Behind the Pipeline

### Text-Based PDFs
Text-based PDFs contain selectable text. The pipeline extracts text directly using `pdfplumber`, which is fast and highly accurate. No OCR is needed for these PDFs.

### Image-Based PDFs (Scanned)
Scanned PDFs contain images of text. Each page is converted to a high-resolution image using `pdf2image`. OCR (`pytesseract`) reads text from these images. Base64-encoded images are sent alongside OCR text to the LLM for cross-validation and accurate structured extraction. This hybrid approach ensures maximum accuracy, even if OCR misreads certain characters.

---


---

## 🧰 Setup Instructions

1. **Clone the repository**:

```bash
git clone https://github.com/<your-username>/KAP_Project.git
cd KAP_Project

2. **Install external tools**:

Tesseract OCR – Recognizes text from images
Poppler – Required by pdf2image to convert PDF pages to images

