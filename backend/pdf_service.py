from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.colors import HexColor
from reportlab.lib import colors
import os

def create_pdf(data):
    """
    Create a beautiful PDF from structured document data using ReportLab
    with colors, gradients, and mermaid diagrams
    """
    # Ensure the generated directory exists
    os.makedirs("generated", exist_ok=True)

    # Define output path
    output_path = "generated/output.pdf"

    # Create the PDF document
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch,
        title=data.get('title', 'Document')
    )

    # Container for the 'Flowable' objects
    story = []

    # Define styles
    styles = getSampleStyleSheet()

    # Color palette for sections
    section_colors = [
        ('#3b82f6', '#2563eb'),   # Blue
        ('#10b981', '#059669'),   # Emerald
        ('#f59e0b', '#d97706'),   # Amber
        ('#ef4444', '#dc2626'),   # Red
        ('#8b5cf6', '#7c3aed'),   # Violet
        ('#ec4899', '#db2777'),   # Pink
        ('#06b6d4', '#0891b2'),   # Cyan
        ('#f97316', '#ea580c'),   # Orange
    ]

    # Title with gradient background
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=HexColor('#ffffff'),
        spaceAfter=40,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Add title background
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(data.get('title', 'Document'), title_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Horizontal line after title
    line_style = ParagraphStyle(
        'LineStyle',
        parent=styles['Normal'],
        fontSize=1,
        textColor=HexColor('#3b82f6'),
        spaceAfter=30
    )
    story.append(Paragraph("_" * 80, line_style))
    story.append(Spacer(1, 0.2*inch))

    # Add sections with alternating colors
    for idx, section in enumerate(data.get('sections', [])):
        # Get color for this section
        color_pair = section_colors[idx % len(section_colors)]
        
        # Section heading with colored background bar
        heading_style = ParagraphStyle(
            f'CustomHeading_{idx}',
            parent=styles['Heading2'],
            fontSize=18,
            textColor=HexColor(color_pair[0]),
            spaceAfter=15,
            spaceBefore=25,
            fontName='Helvetica-Bold',
            leftIndent=0,
            borderWidth=4,
            borderColor=HexColor(color_pair[0]),
            borderPadding=(10, 10, 10, 10)
        )
        
        heading_text = section.get('heading', '')
        story.append(Paragraph(heading_text, heading_style))

        # Section content with styled box
        content_style = ParagraphStyle(
            f'CustomBody_{idx}',
            parent=styles['Normal'],
            fontSize=11,
            textColor=HexColor('#1f2937'),
            spaceAfter=15,
            leading=18,
            alignment=TA_JUSTIFY,
            leftIndent=10,
            rightIndent=10
        )
        
        content = section.get('content', '')
        story.append(Paragraph(content, content_style))

        # Add diagram if exists
        diagram_mermaid = section.get('diagram_mermaid', '')
        if diagram_mermaid and section.get('diagram'):
            diagram_path = section.get('diagram')
            if os.path.exists(diagram_path):
                story.append(Spacer(1, 0.2*inch))
                try:
                    # Create diagram caption
                    caption_style = ParagraphStyle(
                        'DiagramCaption',
                        parent=styles['Normal'],
                        fontSize=10,
                        textColor=HexColor('#6b7280'),
                        alignment=TA_CENTER,
                        spaceAfter=10
                    )
                    story.append(Paragraph("📊 Diagram", caption_style))
                    
                    # Add the diagram image
                    img = Image(diagram_path, width=6*inch, height=4*inch)
                    img.hAlign = 'CENTER'
                    story.append(img)
                    story.append(Spacer(1, 0.15*inch))
                except Exception as e:
                    diagram_style = ParagraphStyle(
                        'DiagramPlaceholder',
                        parent=styles['Normal'],
                        fontSize=10,
                        textColor=HexColor('#9ca3af'),
                        alignment=TA_CENTER,
                        spaceAfter=15
                    )
                    story.append(Paragraph(f"[Diagram: {diagram_mermaid[:50]}...]", diagram_style))

        # Add subtle separator between sections
        if idx < len(data.get('sections', [])) - 1:
            story.append(Spacer(1, 0.2*inch))
            separator_style = ParagraphStyle(
                'Separator',
                parent=styles['Normal'],
                fontSize=1,
                textColor=HexColor('#e5e7eb'),
                spaceAfter=20
            )
            story.append(Paragraph("_" * 80, separator_style))

    # Build the PDF
    doc.build(story)

    return output_path
