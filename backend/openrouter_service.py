import openai
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure OpenAI client for OpenRouter
client = openai.OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_document(prompt):
    """
    Generate structured document content using OpenRouter AI

    Args:
        prompt (str): The user's prompt for document generation

    Returns:
        dict: Structured document data including title and sections
    """
    structured_prompt = f"""
    Generate a technical document.

    Return ONLY valid JSON in this exact format:

    {{
      "title": "Document Title",
      "sections": [
        {{
          "heading": "Section Heading",
          "content": "Section content text...",
          "diagram_mermaid": ""
        }}
      ]
    }}

    Topic: {prompt}
    """

    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "system",
                "content": "You are a technical document generator. Always respond with valid JSON."
            },
            {
                "role": "user",
                "content": structured_prompt
            }
        ],
        response_format={"type": "json_object"}
    )

    # Try to parse the response as JSON
    try:
        data = json.loads(response.choices[0].message.content)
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
