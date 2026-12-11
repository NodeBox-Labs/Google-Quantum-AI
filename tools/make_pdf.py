from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf():
    doc = SimpleDocTemplate("Kaggle_Report.pdf")
    styles = getSampleStyleSheet()
    story = [Paragraph("Verifiable Quantum Circuit Compilation", styles['Title'])]
    doc.build(story)
