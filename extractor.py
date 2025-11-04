# extractor.py

from openai import AzureOpenAI
import os
import json
from dotenv import load_dotenv
import base64
from PIL import Image
import io

load_dotenv()

def encode_image_to_base64(image: Image.Image) -> str:
    """Convert PIL Image to Base64 string."""
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode('utf-8')

def get_structured_data_from_llm(all_pages: list):
    """
    Sends all pages (text and optional images) to Azure LLM.
    """
    print(" Constructing payload for all pages and sending to Azure...")

    client = AzureOpenAI(
        api_key=os.getenv("OPENAI_OPEN_SOURCE_KEY"),
        azure_endpoint=os.getenv("OPENAI_OPEN_SOURCE_BASE_URL"),
        api_version=os.getenv("OPENAI_OPEN_SOURCE_API_VERSION")
    )

    content_payload = []

    # Merge all page texts
    full_ocr_text = "\n\n--- Page Break ---\n\n".join([page[0] for page in all_pages])

    prompt_text = f"""
You are a world-class data extraction expert. Your ONLY task is to analyze the provided IMAGE files or TEXT and extract the data into the JSON schema.

**CRITICAL INSTRUCTION:** 
- If images are provided, rely on images for accuracy.
- If images are missing (text-based PDF), use the provided text.
- Double-check every number before finalizing.

**JSON Schema to follow:**
{{
  "scores": {{"composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0}},
  "usRank": {{"composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0}},
  "stateRank": {{"composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0}},
  "detailedResults": {{
    "math": {{"preparingForHigherMath": 0, "number&Quantity": 0, "algebra": 0, "functions": 0, "geometry": 0, "statisticsAndProbability": 0, "integratingEssentialSkills": 0, "modeling": 0}},
    "english": {{"productionOfWriting": 0, "knowledgeOfLanguage": 0, "conventionsOfStandardEnglish": 0}},
    "reading": {{"keyIdeasAndDetails": 0, "craftAndStructure": 0, "integrationOfKnowledgeAndIdeas": 0}},
    "science": {{"interpretationOfData": 0, "scientificInvestigation": 0, "evaluationOfModels": 0}},
    "writing": {{"ideasAndAnalysis": 0, "developmentAndSupport": 0, "organization": 0, "languageUseAndConventions": 0}}
  }}
}}

**Full Text/OCR Reference:**
---
{full_ocr_text}
---
"""
    content_payload.append({"type": "text", "text": prompt_text})

    # Add images only if available
    for _, image in all_pages:
        if image is not None:
            base64_image = encode_image_to_base64(image)
            content_payload.append({
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{base64_image}"}
            })

    try:
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=[{"role": "user", "content": content_payload}],
            max_tokens=4096,
            temperature=0.0
        )

        json_string = response.choices[0].message.content
        if "```json" in json_string:
            json_string = json_string.split("```json")[1].split("```")[0].strip()
        return json.loads(json_string)

    except Exception as e:
        print(f" Error during API call: {e}")
        return {"error": str(e)}
