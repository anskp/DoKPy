from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor
import os

def create_pdf(data):
    """
    Create a PDF from structured document data using ReportLab

    Args:
        data (dict): Document data including title and sections

    Returns:
        str: Path to the generated PDF file
    """
    # Ensure the generated directory exists
    os.makedirs("generated", exist_ok=True)

    # Define output path
    output_path = "generated/output.pdf"

    # Create the PDF document
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )

    # Container for the 'Flowable' objects
    story = []

    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor('#111827'),
        spaceAfter=30,
        alignment=TA_LEFT,
        borderWidth=0,
        borderColor=HexColor('#3b82f6'),
        borderPadding=(0, 0, 10, 0),
        borderValign='bottom'
    )

    # Custom heading style
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=HexColor('#374151'),
        spaceAfter=12,
        spaceBefore=20
    )

    # Custom body style
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor('#333333'),
        spaceAfter=15,
        leading=16
    )

    # Add title
    story.append(Paragraph(data.get('title', 'Document'), title_style))
    story.append(Spacer(1, 0.2*inch))

    # Add sections
    for section in data.get('sections', []):
        # Add section heading
        story.append(Paragraph(section.get('heading', ''), heading_style))
        
        # Add section content
        content = section.get('content', '')
        story.append(Paragraph(content, body_style))
        
        # Add diagram if exists
        diagram_mermaid = section.get('diagram_mermaid', '')
        if diagram_mermaid and section.get('diagram'):
            diagram_path = section.get('diagram')
            if os.path.exists(diagram_path):
                story.append(Spacer(1, 0.2*inch))
                try:
                    img = Image(diagram_path, width=6*inch, height=3*inch)
                    img.hAlign = 'CENTER'
                    story.append(img)
                    story.append(Spacer(1, 0.2*inch))
                except Exception as e:
                    story.append(Paragraph(f"[Diagram: {diagram_mermaid[:50]}...]", body_style))
        
        story.append(Spacer(1, 0.3*inch))

    # Build the PDF
    doc.build(story)

    return output_path
