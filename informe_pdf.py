from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

from config import INTEGRANTES, UNIVERSIDAD, CARRERA


def armar_informe(datos, agenda):
    texto = ""

    texto += "INFORME NIDO\n"
    texto += "Agenda infantil temporal\n"
    texto += "====================================\n\n"

    texto += "DATOS DEL NIÑO\n"
    texto += datos
    texto += "\n\n"

    texto += "AGENDA\n"
    texto += agenda
    texto += "\n\n"

    texto += "====================================\n"
    texto += INTEGRANTES + "\n"
    texto += UNIVERSIDAD + " - " + CARRERA + "\n"

    return texto


def generar_pdf(nombre_archivo, texto_informe):
    if nombre_archivo == "":
        nombre_archivo = "informe_nido.pdf"

    if not nombre_archivo.endswith(".pdf"):
        nombre_archivo += ".pdf"

    pdf = canvas.Canvas(nombre_archivo, pagesize=A4)
    ancho, alto = A4

    pdf.setFillColor(colors.HexColor("#B99AD9"))
    pdf.rect(0, alto - 90, ancho, 90, fill=True, stroke=False)

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(50, alto - 55, "INFORME NIDO")

    y = alto - 120

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica", 11)

    lineas = texto_informe.split("\n")

    for linea in lineas:
        if y < 50:
            pdf.showPage()
            y = alto - 50
            pdf.setFont("Helvetica", 11)

        pdf.drawString(50, y, linea[:95])
        y -= 18

    pdf.save()

    return nombre_archivo
