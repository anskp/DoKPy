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
    with mermaid diagrams

    Args:
        prompt (str): The user's prompt for document generation

    Returns:
        dict: Structured document data including title and sections
    """
    structured_prompt = f"""
    Generate a comprehensive technical document about: {prompt}

    Return ONLY valid JSON in this exact format:

    {{
      "title": "Compelling Document Title",
      "sections": [
        {{
          "heading": "Section Heading",
          "content": "Detailed paragraph content with multiple sentences explaining the topic thoroughly...",
          "diagram_mermaid": "graph TD\\n    A[Concept] --> B[Related Idea]\\n    B --> C[Conclusion]"
        }}
      ]
    }}

    Requirements:
    1. Create 4-6 detailed sections
    2. Each section should have substantial content (3-5 sentences)
    3. Include mermaid diagrams where helpful (flowcharts, sequence diagrams, class diagrams, etc.)
    4. Use proper mermaid syntax (graph TD, sequenceDiagram, classDiagram, etc.)
    5. Make the content informative and professional
    6. Ensure the JSON is valid and properly escaped

    Example mermaid diagrams:
    - Flowchart: graph TD\\n    A[Start] --> B[Process]\\n    B --> C[End]
    - Sequence: sequenceDiagram\\n    Alice->>Bob: Hello\\n    Bob-->>Alice: Hi
    - Class: classDiagram\\n    class Animal\\n    Animal : +int age\\n    Animal : +eat()
    
    Generate the document now:
    """

    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "system",
                "content": "You are a technical document generator. Always respond with valid JSON only, no markdown formatting."
            },
            {
                "role": "user",
                "content": structured_prompt
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.7,
        max_tokens=4000
    )

    # Try to parse the response as JSON
    try:
        content = response.choices[0].message.content
        # Remove markdown code blocks if present
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        content = content.strip()
        
        data = json.loads(content)
        
        # Ensure sections have all required fields
        for section in data.get("sections", []):
            if "diagram_mermaid" not in section:
                section["diagram_mermaid"] = ""
        
        return data
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print(f"Raw response: {response.choices[0].message.content[:200]}")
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
    except Exception as e:
        print(f"Unexpected error: {e}")
        return {
            "title": f"Generated Document: {prompt}",
            "sections": [
                {
                    "heading": "Introduction",
                    "content": f"This document was generated based on the prompt: '{prompt}'.",
                    "diagram_mermaid": ""
                }
            ]
        }
