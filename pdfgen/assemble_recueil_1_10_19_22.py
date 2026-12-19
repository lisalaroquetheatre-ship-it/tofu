import os
import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
INTER_FONT = os.path.join(FONT_DIR, "Inter-Regular.ttf")
TMP_PRESENTATION = os.path.join(HERE, "_presentation_tmp.pdf")
TMP_SUMMAIRE = os.path.join(HERE, "_sommaire_tmp.pdf")
REFERENCE_SRC = os.environ.get("REFERENCE_SRC", "Recueil_technique_24.pdf")
RECUEIL_SRC = os.environ.get("RECUEIL_SRC", "Recueil_technique_complet.pdf")
CHAPTER22_SRC = os.environ.get("CHAPTER22_SRC", "Chapitre_22_Lois_de_Newton.pdf")
CONDENSATEURS = os.environ.get("CONDENSATEURS_SRC", os.path.join(HERE, "_condensateurs_tmp.pdf"))
OUT = os.environ.get("RECUEIL_OUT", os.path.join(HERE, "Recueil_technique.pdf"))

for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

PAGE_W, PAGE_H = A4
ML = MR = 46
CW = PAGE_W - ML - MR
TEAL_DARK = colors.HexColor("#12383D")
TEAL = colors.HexColor("#1F6B67")
GOLD = colors.HexColor("#D9A33A")
WHITE = colors.white
MINT_LIGHT = colors.HexColor("#CFE1DB")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")

S = {
    "title": ParagraphStyle("t", fontName="Inter-Bold", fontSize=24, leading=28,
                            textColor=INK, spaceAfter=0),
    "num": ParagraphStyle("n", fontName="Inter-Bold", fontSize=11, leading=13, spaceAfter=0),
    "chap": ParagraphStyle("c", fontName="Inter-SemiBold", fontSize=10.2, leading=12.5,
                           textColor=INK, spaceAfter=0),
    "desc": ParagraphStyle("d", fontName="Inter", fontSize=8.2, leading=10.5,
                           textColor=GRAY, spaceAfter=0),
    "note": ParagraphStyle("note", fontName="Inter", fontSize=8.2, leading=10.5,
                           textColor=GRAY, spaceBefore=10),
}

ACCENTS = ["#1F6B67", "#336B8C", "#5A5C99", "#8A5B38", "#A0613A", "#6B6A34",
           "#7B4B7A", "#3E6E50", "#8B5E3C", "#2E6261", "#9A5B34"]

CHAPTERS = [
    ("01", "Circuits électriques", "Grandeurs, lois, générateurs, récepteurs, Millman, puissances"),
    ("02", "Composants séparés", "Conducteurs, résistances, condensateurs, bobines, diodes, transistors"),
    ("03", "Associations et circuits mixtes", "Séries, parallèles, diviseurs, régimes transitoires, résonance"),
    ("04", "Mécanique", "Efforts, moments, travail, énergie, rotation, passerelle électromécanique"),
    ("05", "Thermique, hydraulique et rendement", "Chaleur, changement d'état, pression, débit, pertes et rendements en cascade"),
    ("06", "Géométrie et cinématique", "Distances, trigonométrie, mouvements, demi-tour, arrêt, fonctions"),
    ("07", "Signaux, logique et binaire", "Échantillonnage, algèbre booléenne, portes, transferts, niveaux électriques"),
    ("08", "Outils : organigramme, SysML, algorithme et Python", "Formes, méthodes, pseudo-code, syntaxe et correspondances"),
    ("09", "Innovation et analyse fonctionnelle", "Définitions, distinctions et lecture d'un besoin"),
    ("10", "Conversions exhaustives", "Préfixes, longueurs, masses, temps, angles, énergie, puissance, pression, débit"),
    ("19", "Le mouvement et la cinématique", "Repérage, MRU, MRUV, MRUA, grandeurs globales, demi-tour"),
    ("20", "Les fonctions binaires", "Codage, ET/OU/NON, De Morgan, niveaux électriques d'interface"),
    ("21", "Les fonctions linéaires", "Coefficient directeur, méthodes de calcul, graphique, exercices"),
    ("22", "Les lois de Newton", "Forces, accélération, équilibre, PFD, statique"),
    ("23", "Condensateurs", "Charge, capacité, énergie, associations série/parallèle, régime RC"),
]


def build_presentation(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setFillColor(TEAL_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, 0, 8, PAGE_H, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.rect(PAGE_W - 75, 0, 75, PAGE_H, fill=1, stroke=0)
    c.setFont("Inter-Bold", 8)
    c.setFillColor(GOLD)
    c.drawString(46, PAGE_H - 50, "DOCUMENT TECHNIQUE")
    c.setFont("Inter-Bold", 42)
    c.setFillColor(WHITE)
    c.drawString(46, PAGE_H - 380, "Recueil technique")
    c.setFont("Inter-Bold", 24)
    c.setFillColor(GOLD)
    c.drawString(46, PAGE_H - 415, "Formulaire d’ingénierie")
    c.setFont("Inter", 10)
    c.setFillColor(MINT_LIGHT)
    c.drawString(46, PAGE_H - 445, "Codes, formules, définitions, tableaux et schémas — ordre global croissant")
    lines = [
        "01 Circuits · 02 Composants · 03 Associations · 04 Mécanique · 05 Thermique",
        "06 Géométrie · 07 Signaux · 08 Outils · 09 Innovation · 10 Conversions",
        "19 Cinématique · 20 Fonctions binaires · 21 Fonctions linéaires",
        "22 Newton · 23 Condensateurs",
    ]
    c.setFont("Inter", 8.5)
    y = 190
    for line in lines:
        c.drawString(46, y, line)
        y -= 16
    c.showPage()
    c.save()


def build_sommaire(path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                            topMargin=46, bottomMargin=42,
                            title="Sommaire — Recueil technique")
    story = [Paragraph("Sommaire", S["title"]), Spacer(1, 12)]
    rows = []
    for i, (num, chap, desc) in enumerate(CHAPTERS):
        num_style = ParagraphStyle(f"n{i}", parent=S["num"],
                                   textColor=colors.HexColor(ACCENTS[i % len(ACCENTS)]))
        rows.append([Paragraph(num, num_style), Paragraph(chap, S["chap"]),
                     Paragraph(desc, S["desc"])])
    t = Table(rows, colWidths=[30, 190, CW - 220])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -2), 0.35, colors.HexColor("#D6E4F0")),
    ]))
    story.append(t)
    story.append(Paragraph(
        "Les blocs suivent une progression générique → nommé → cas particulier. "
        "Les formules sont regroupées lorsqu'elles sont équivalentes, afin d'éviter les doublons.",
        S["note"],
    ))

    def decor(canvas_, doc_):
        canvas_.saveState()
        canvas_.setFont("Inter", 7.2)
        canvas_.setFillColor(GRAY)
        canvas_.drawString(ML, PAGE_H - 22, "Recueil technique — formulaire d’ingénierie")
        canvas_.setStrokeColor(colors.HexColor("#D6E4F0"))
        canvas_.setLineWidth(0.6)
        canvas_.line(ML, PAGE_H - 30, PAGE_W - MR, PAGE_H - 30)
        canvas_.setFont("Inter", 7.5)
        canvas_.setFillColor(GRAY_LIGHT)
        canvas_.drawCentredString(PAGE_W / 2, 28, "2")
        canvas_.restoreState()

    doc.build(story, onFirstPage=decor, onLaterPages=decor)


def find_page(doc, needle):
    for i, page in enumerate(doc):
        if needle in page.get_text():
            return i
    raise ValueError(f"Page introuvable : {needle}")


def renumber_page(page, number):
    spans = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                if span["origin"][1] > page.rect.height - 50 and span["text"].strip().isdigit():
                    spans.append(span)
    if not spans:
        raise ValueError(f"Numéro de page introuvable sur la page {number}")
    span = spans[-1]
    rect = pymupdf.Rect(span["bbox"])
    rect.x0 -= 3
    rect.x1 += 3
    rect.y0 -= 2
    rect.y1 += 2
    page.add_redact_annot(rect)
    page.apply_redactions()
    font = pymupdf.Font(fontfile=INTER_FONT)
    text = str(number)
    width = font.text_length(text, fontsize=span["size"])
    origin = ((page.rect.width - width) / 2, span["origin"][1])
    page.insert_text(origin, text, fontname="Inter", fontfile=INTER_FONT,
                     fontsize=span["size"], color=(0.6588, 0.6471, 0.6157))


def main():
    build_presentation(TMP_PRESENTATION)
    build_sommaire(TMP_SUMMAIRE)
    presentation = pymupdf.open(TMP_PRESENTATION)
    sommaire = pymupdf.open(TMP_SUMMAIRE)
    reference = pymupdf.open(REFERENCE_SRC)
    recueil = pymupdf.open(RECUEIL_SRC)
    chapter22 = pymupdf.open(CHAPTER22_SRC)
    condensateurs = pymupdf.open(CONDENSATEURS)
    assert len(presentation) == 1
    assert len(sommaire) == 1, f"Le sommaire doit tenir sur une page (obtenu : {len(sommaire)})"
    reference_start = find_page(reference, "01 Circuits électriques")
    recueil_start = find_page(recueil, "19 Le mouvement et la cinématique")
    out = pymupdf.open()
    out.insert_pdf(presentation)
    out.insert_pdf(sommaire)
    out.insert_pdf(reference, from_page=reference_start, to_page=len(reference) - 1)
    out.insert_pdf(recueil, from_page=recueil_start, to_page=len(recueil) - 1)
    out.insert_pdf(chapter22)
    out.insert_pdf(condensateurs)
    for i in range(2, len(out)):
        renumber_page(out[i], i + 1)
    out.set_metadata({"title": "Recueil technique — Formulaire d'ingénierie",
                      "author": "Recueil technique"})
    out.save(OUT, deflate=True)
    print(f"written {OUT} ({len(out)} pages)")


if __name__ == "__main__":
    main()
