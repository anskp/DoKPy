# AI PDF Generator

A system that generates professional PDF documents using AI. Users enter a prompt and the system creates a well-formatted document with diagrams using Gemini AI, Mermaid, and WeasyPrint.

## Features

- Generate technical documents using AI
- Automatically create diagrams with Mermaid
- Styled PDF output with clean formatting
- Responsive React frontend
- FastAPI backend with RESTful API

## Tech Stack

### Backend
- **FastAPI**: Web framework for the backend API
- **Google Gemini API**: AI content generation
- **Jinja2**: HTML template engine
- **Mermaid CLI**: Diagram generation
- **WeasyPrint**: PDF generation

### Frontend
- **React**: User interface framework
- **Axios**: HTTP client for API calls
- **Tailwind CSS**: Styling framework

## Project Structure

```
ai-pdf-generator/
├── backend/
│   ├── main.py              # FastAPI controller
│   ├── gemini_service.py    # Gemini AI integration
│   ├── mermaid_service.py   # Mermaid diagram rendering
│   ├── pdf_service.py       # PDF generation
│   ├── templates/           # HTML templates
│   │   └── document.html    # Document template
│   └── generated/           # Generated PDFs
├── DoKPy/                   # React frontend
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   │   └── GeneratorForm.jsx
│   │   ├── pages/           # Page components
│   │   │   └── Home.jsx
│   │   └── App.jsx
│   └── package.json         # Frontend dependencies
└── README.md
```

## Installation

### Prerequisites
- Python 3.10+
- Node.js
- npm

### Backend Setup
```bash
cd backend
pip install fastapi uvicorn google-generativeai jinja2 weasyprint
npm install -g @mermaid-js/mermaid-cli
```

### Frontend Setup
```bash
cd DoKPy
npm install
```

## Usage

1. Start the backend server:
```bash
cd backend
uvicorn main:app --reload
```

2. Start the frontend:
```bash
cd DoKPy
npm run dev
```

3. Visit `http://localhost:5173` to use the application

## API Endpoints

### POST `/generate`
Generate a PDF document from a prompt.

**Request Body:**
```json
{
  "prompt": "Your document topic here"
}
```

**Response:** 
Returns a PDF file as a downloadable attachment.

## How It Works

1. User enters a document topic in the frontend
2. Frontend sends the prompt to the backend `/generate` endpoint
3. Backend uses Gemini AI to generate structured document content
4. For sections with Mermaid diagrams, the backend renders them using Mermaid CLI
5. Backend uses Jinja2 to render an HTML template with the content
6. WeasyPrint converts the HTML to a styled PDF
7. PDF is returned to the user for download

## Example Prompts

- "Cross-chain identity architecture"
- "Blockchain consensus mechanisms"
- "Web application security best practices"
- "Machine learning model deployment guide"

## Future Enhancements

- Support for additional export formats (DOCX, Markdown)
- Enhanced diagram types (charts, flowcharts, sequence diagrams)
- Page layout improvements (cover page, table of contents, footer)
- User authentication and document history
- Cloud storage for generated documents