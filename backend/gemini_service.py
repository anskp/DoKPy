import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API with your API key from environment variable
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use the latest Gemini model
model = genai.GenerativeModel("gemini-pro-latest")

def generate_document(prompt):
    """
    Generate structured document content using Gemini AI
    
    Args:
        prompt (str): The user's prompt for document generation
        
    Returns:
        dict: Structured document data including title and sections
    """
    structured_prompt = f"""
    Generate a technical document.

    Return JSON format:

    {{
      "title": "",
      "sections": [
        {{
          "heading": "",
          "content": "",
          "diagram_mermaid": ""
        }}
      ]
    }}

    Topic: {prompt}
    """

    response = model.generate_content(structured_prompt)
    
    # Try to parse the response as JSON
    try:
        data = json.loads(response.text)
        return data
    except json.JSONDecodeError:
        # If parsing fails, return a fallback structure
        return {
            "title": f"Generated Document: {prompt}",
            "sections": [
                {
                    "heading": "Introduction",
                    "content": f"This document was generated based on the prompt: '{prompt}'. The content was created using AI technology.",
                    "diagram_mermaid": ""
                }
            ]
        }