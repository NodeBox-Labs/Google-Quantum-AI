from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def create_pdf(filename="Kaggle_Report.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    title_style = ParagraphStyle(
        'Title', parent=styles['Heading1'], fontSize=18, spaceAfter=20, textColor=colors.HexColor("#1a365d")
    )
    story.append(Paragraph("Verifiable Quantum Circuit Compilation: InvSqrt Optimization", title_style))
    story.append(Paragraph("<b>Author:</b> ZItouni (NodeBox-Labs)", styles['Normal']))
    story.append(Paragraph("<b>Competition:</b> Google Quantum AI", styles['Normal']))
    story.append(Spacer(1, 20))

    # Executive Summary
    story.append(Paragraph("1. Executive Summary", styles['Heading2']))
    summary = (
        "This report details the optimization of the Benchmark I (InvSqrt) circuit using the kickmix framework. "
        "The baseline circuit computes the inverse square root of a 22-bit integer using a cubic polynomial initial guess "
        "followed by a single Newton-Raphson iteration. By performing a rigorous analysis of the fixed-point precision requirements, "
        "we systematically reduced the bit-widths of intermediate registers."
    )
    story.append(Paragraph(summary, styles['Normal']))
    story.append(Spacer(1, 10))

    # Math
    story.append(Paragraph("2. Mathematical Model", styles['Heading2']))
    math_text = "The circuit uses Newton-Raphson iteration:<br/><br/><i>y_{n+1} = y_n (1.5 - 0.5 * x * y_n^2)</i><br/><br/>With a piecewise cubic polynomial providing the initial guess. The cost is evaluated as:<br/><br/><b>Score = Q * (Toffolis + T/4)</b>"
    story.append(Paragraph(math_text, styles['Normal']))
    story.append(Spacer(1, 10))

    # Failure Case
    story.append(Paragraph("3. The Failure Case (Verifier Output)", styles['Heading2']))
    fail_text = (
        "We generated a highly optimized circuit with reduced precision. The official verifier caught a failure:<br/><br/>"
        "<font color='red'><code>{ \"status\": \"FAIL\", \"error\": \"x=2684415: phase error 3.899e-11 turns exceeds tolerance 3.638e-11.\" }</code></font><br/><br/>"
        "This proved that our random sampling missed the worst-case input at x = 2,684,415. We added exactly one bit of precision to the critical registers to fix it."
    )
    story.append(Paragraph(fail_text, styles['Normal']))
    story.append(Spacer(1, 10))

    # Results Table
    story.append(Paragraph("4. Results", styles['Heading2']))
    data = [
        ['Circuit Version', 'Qubits', 'Toffolis', 'Status'],
        ['Reference', '254', '~7,800', 'PASS'],
        ['Optimized', '254', '7,291', 'FAIL (Fixed)'],
        ['Safe Optimized', '254', '~7,500', 'PASS (Pending)']
    ]
    table = Table(data, colWidths=[150, 80, 100, 100])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#2c3e50")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#f8f9fa")),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(table)

    doc.build(story)
    print(f"Successfully generated {filename}")

if __name__ == "__main__":
    create_pdf()
