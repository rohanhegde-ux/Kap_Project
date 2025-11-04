 Accurately extract the data from the OCR text below. Follow the JSON schema precisely. Make sure no values are missed or incorrectly placed. This is extremely important as each of these are student reports. I want accurate results.

    # **CRITICAL INSTRUCTION:** Be very careful when extracting. The "STEM" score is 19 and the "number&Quantity" value is 60. Correct these if the OCR text seems wrong.

    **JSON Schema to follow:**
    {{
      "scores": {{
        "composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0
      }},
      "usRank": {{
        "composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0
      }},
      "stateRank": {{
        "composite": 0, "math": 0, "science": 0, "stem": 0, "english": 0, "reading": 0, "writing": 0, "ela": 0
      }},
      "detailedResults": {{
        "math": {{
          "preparingForHigherMath": 0, "number&Quantity": 0, "algebra": 0, "functions": 0, 
          "geometry": 0, "statisticsAndProbability": 0, "integratingEssentialSkills": 0, "modeling": 0
        }},
        "english": {{
          "productionOfWriting": 0, "knowledgeOfLanguage": 0, "conventionsOfStandardEnglish": 0
        }},
        "reading": {{
            "keyIdeasAndDetails": 0, "craftAndStructure": 0, "integrationOfKnowledgeAndIdeas": 0
        }},
        "science": {{
            "interpretationOfData": 0, "scientificInvestigation": 0, "evaluationOfModels": 0
        }},
        "writing": {{
            "ideasAndAnalysis": 0, "developmentAndSupport": 0, "organization": 0, "languageUseAndConventions": 0
        }}
      }}
    }}

    **OCR TEXT:**
    