import markdown
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import re

def markdown_to_reportlab_elements(md_text):
    """Convert markdown text to reportlab elements"""
    # This is a simplified converter - for complex markdown we'd need more sophisticated parsing
    # For now, we'll handle basic elements

    lines = md_text.split('\n')
    elements = []
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.darkblue
    )

    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=18,
        spaceAfter=12,
        spaceBefore=20,
        textColor=colors.darkblue
    )

    subheading_style = ParagraphStyle(
        'CustomSubheading',
        parent=styles['Heading3'],
        fontSize=16,
        spaceAfter=10,
        spaceBefore=16,
        textColor=colors.darkblue
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        leading=14
    )

    quote_style = ParagraphStyle(
        'CustomQuote',
        parent=styles['Italic'],
        fontSize=10,
        spaceAfter=12,
        leftIndent=20,
        rightIndent=20,
        textColor=colors.grey
    )

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()

        # Skip empty lines
        if not line:
            elements.append(Spacer(1, 6))
            i += 1
            continue

        # Handle headers
        if line.startswith('# '):
            elements.append(Paragraph(line[2:], title_style))
            elements.append(Spacer(1, 12))
        elif line.startswith('## '):
            elements.append(Paragraph(line[3:], heading_style))
            elements.append(Spacer(1, 8))
        elif line.startswith('### '):
            elements.append(Paragraph(line[4:], subheading_style))
            elements.append(Spacer(1, 6))
        # Handle blockquotes
        elif line.startswith('> '):
            quote_text = line[2:]
            elements.append(Paragraph(quote_text, quote_style))
        # Handle horizontal rules
        elif line.startswith('---') or line.startswith('***'):
            elements.append(Spacer(1, 12))
        # Handle lists (simplified)
        elif line.startswith('- ') or line.startswith('* '):
            list_text = line[2:]
            elements.append(Paragraph(f"• {list_text}", body_style))
        elif re.match(r'^\d+\. ', line):
            list_text = re.sub(r'^\d+\. ', '', line)
            elements.append(Paragraph(f"• {list_text}", body_style))
        # Handle regular paragraphs
        else:
            # Handle bold and italic (simplified)
            text = line
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
            elements.append(Paragraph(text, body_style))

        i += 1

    return elements

def create_pdf_from_md(md_file, pdf_file):
    # Read the markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Create the PDF document
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18
    )

    # Convert markdown to elements
    elements = markdown_to_reportlab_elements(md_content)

    # Build the PDF
    doc.build(elements)
    print(f"PDF successfully created: {pdf_file}")

if __name__ == "__main__":
    md_file = r"D:\Palaksh\Ocean\report\REVISED_SEAGRASS_PH_REFUGIA_REPORT.md"
    pdf_file = r"D:\Palaksh\Ocean\report\REVISED_SEAGRASS_PH_REFUGIA_REPORT.pdf"

    create_pdf_from_md(md_file, pdf_file)