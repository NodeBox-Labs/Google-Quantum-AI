import markdown
from weasyprint import HTML
import os

def md_to_pdf(md_file, pdf_file):
    with open(md_file, "r", encoding="utf-8") as f:
        text = f.read()
        
    # Convert Markdown to HTML (with LaTeX math support)
    html_content = markdown.markdown(text, extensions=['extra', 'codehilite', 'toc'])
    
    # Add basic CSS for nice formatting
    css = """
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }
        h1, h2, h3 { color: #2c3e50; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        code { background-color: #f8f9fa; padding: 2px 4px; border-radius: 4px; }
        pre { background-color: #f8f9fa; padding: 10px; border-radius: 4px; }
    </style>
    """
    
    full_html = f"<html><head>{css}</head><body>{html_content}</body></html>"
    
    # Render to PDF
    HTML(string=full_html).write_pdf(pdf_file)
    print(f"Generated {pdf_file}")

if __name__ == "__main__":
    md_to_pdf("REPORT.md", "Kaggle_Report.pdf")
