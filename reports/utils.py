from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def write_simple_pdf(buffer, title, rows):
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50
    c.setFont("Helvetica-Bold", 16); c.drawString(50, y, title); y -= 30
    c.setFont("Helvetica", 11)
    for r in rows:
        c.drawString(50, y, r); y -= 18
        if y < 60: c.showPage(); y = height - 50
    c.save()
