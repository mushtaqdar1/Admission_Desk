<<<<<<< HEAD
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def export_to_pdf(data, filename="admission_summary.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica", 12)
    y = 800
    c.drawString(100, y, "KCET Kashmir – Admission Summary")
    y -= 40
    for key, value in data.items():
        c.drawString(100, y, f"{key.capitalize()}: {value}")
        y -= 25
=======
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def export_to_pdf(data, filename="admission_summary.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica", 12)
    y = 800
    c.drawString(100, y, "KCET Kashmir – Admission Summary")
    y -= 40
    for key, value in data.items():
        c.drawString(100, y, f"{key.capitalize()}: {value}")
        y -= 25
>>>>>>> e2214972d111e97a1dcd46a0e1c2e53a5ae707b5
    c.save()