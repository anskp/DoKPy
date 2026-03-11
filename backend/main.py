from fastapi import FastAPI, Body
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from openrouter_service import generate_document
from pdf_service import create_pdf
from mermaid_service import render_mermaid
import os

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate")
def generate(prompt: str = Body(..., embed=True)):
    # Generate document content using OpenRouter
    data = generate_document(prompt)

    # Process sections to handle diagrams
    for section in data.get("sections", []):
        diagram_code = section.get("diagram_mermaid", "")
        if diagram_code:
            # Render the Mermaid diagram (as PNG for PDF compatibility)
            diagram_filename = f"generated/{hash(diagram_code)}.png"
            diagram_path = render_mermaid(diagram_code, diagram_filename)
            if diagram_path:
                section["diagram"] = diagram_filename

    # Create PDF from the data
    pdf_path = create_pdf(data)

    return FileResponse(pdf_path)