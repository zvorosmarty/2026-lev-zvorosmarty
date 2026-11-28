import textwrap
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont, TTFError
from reportlab.pdfgen import canvas


def pdf_mentese(mentes_helye, tartalom, cim="Segédprogram műholdvevő programozáshoz - Exportált lista"):
    try:
        pdfmetrics.registerFont(TTFont("Consolas", "C:/Windows/Fonts/consola.ttf"))
        betutipus = "Consolas"
    except (OSError, TTFError):
        betutipus = "Courier"

    c = canvas.Canvas(mentes_helye, pagesize=A4)
    _, magassag = A4
    y = magassag - 40

    c.setFont(betutipus, 12)
    c.drawString(40, y, cim)
    y -= 25
    c.setFont(betutipus, 10)

    for eredeti_sor in tartalom.splitlines():
        tordelt_sorok = textwrap.wrap(eredeti_sor, width=95) or [""]
        for sor in tordelt_sorok:
            if y < 40:
                c.showPage()
                c.setFont(betutipus, 10)
                y = magassag - 40
            c.drawString(40, y, sor)
            y -= 15

    c.save()