"""Convert Verovio sheet music SVG pages into a downloadable PDF."""

from io import BytesIO

from reportlab.graphics import renderPDF
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from svglib.svglib import svg2rlg

from render_service import composition_pdf_pages


def build_score_pdf(composition):
    output = BytesIO()
    pdf = canvas.Canvas(output, pagesize=A4)
    pdf.setTitle(composition.title)
    width, height = A4
    margin = 36

    for number, svg in enumerate(composition_pdf_pages(composition), start=1):
        drawing = svg2rlg(BytesIO(svg.encode("utf-8")))
        if drawing is None or drawing.width <= 0 or drawing.height <= 0:
            raise ValueError("Invalid sheet music drawing")

        pdf.setFont("Helvetica", 10)
        title = " ".join(composition.title.split())
        while pdf.stringWidth(title, "Helvetica", 10) > width - 2 * margin:
            title = title[:-1]
        pdf.drawString(margin, height - margin, title)
        pdf.drawRightString(width - margin, margin, str(number))

        top = height - margin - 18
        scale = min((width - 2 * margin) / drawing.width, (top - margin - 14) / drawing.height)
        pdf.saveState()
        pdf.translate(margin, top - drawing.height * scale)
        pdf.scale(scale, scale)
        renderPDF.draw(drawing, pdf, 0, 0)
        pdf.restoreState()
        pdf.showPage()

    pdf.save()
    output.seek(0)
    return output
