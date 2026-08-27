import markdown
from weasyprint import HTML, CSS
import os

def convert_md_to_pdf(md_file, pdf_file):
    # Read the markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Convert markdown to HTML
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

    # Add basic CSS for styling
    css_content = """
    @page {
        size: A4;
        margin: 2cm;
    }
    body {
        font-family: serif;
        line-height: 1.6;
        color: #000;
        background-color: #fff;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #2c3e50;
        margin-top: 1.5em;
        margin-bottom: 0.5em;
    }
    h1 {
        font-size: 2.2em;
        text-align: center;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.3em;
    }
    h2 {
        font-size: 1.8em;
        border-left: 4px solid #3498db;
        padding-left: 0.5em;
    }
    h3 {
        font-size: 1.5em;
    }
    p {
        margin-bottom: 1em;
        text-align: justify;
    }
    blockquote {
        background-color: #f8f9fa;
        border-left: 4px solid #ddd;
        margin: 1.5em 0;
        padding: 0.5em 1em;
        font-style: italic;
    }
    ul, ol {
        margin-bottom: 1em;
        padding-left: 2em;
    }
    li {
        margin-bottom: 0.5em;
    }
    pre {
        background-color: #f8f9fa;
        padding: 1em;
        overflow-x: auto;
        border-radius: 4px;
    }
    code {
        background-color: #f1f2f6;
        padding: 0.2em 0.4em;
        border-radius: 3px;
        font-family: monospace;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin-bottom: 1em;
    }
    th, td {
        border: 1px solid #ddd;
        padding: 0.5em;
        text-align: left;
    }
    th {
        background-color: #f2f2f2;
        font-weight: bold;
    }
    .title {
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 0.5em;
    }
    .author {
        text-align: center;
        font-size: 1.5em;
        margin-bottom: 1em;
    }
    .date {
        text-align: center;
        font-size: 1.2em;
        color: #666;
        margin-bottom: 2em;
    }
    .evidence-note {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 4px;
        padding: 1em;
        margin: 1.5em 0;
        font-size: 0.9em;
    }
    """

    # Combine HTML with CSS
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Seagrass Meadows as Localised pH Refugia: A Methodological Approach</title>
        </title>
        <style>
        {css_content}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    # Convert HTML to PDF
    HTML(string=full_html).write_pdf(pdf_file)
    print(f"PDF successfully created: {pdf_file}")

if __name__ == "__main__":
    md_file = r"D:\Palaksh\Ocean\report\REVISED_SEAGRASS_PH_REFUGIA_REPORT.md"
    pdf_file = r"D:\Palaksh\Ocean\report\REVISED_SEAGRASS_PH_REFUGIA_REPORT.pdf"

    convert_md_to_pdf(md_file, pdf_file)