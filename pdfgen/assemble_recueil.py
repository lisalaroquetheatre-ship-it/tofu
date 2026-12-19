"""Assemble le recueil technique final à partir des PDF sources d'origine.

Principe : les pages originales sont insérées telles quelles (style, couleurs et
mise en page garantis identiques). Seule la page sommaire (page 2) est régénérée
dans le style d'origine pour ajouter tous les chapitres, puis le chapitre 22
(lois de Newton, pages 52-57) est ajouté en fin de document.

Usage :
    RECUEIL_SRC=recueil.pdf CHAPTER22_SRC=newton.pdf OUT=sortie.pdf \
        python3 pdfgen/assemble_recueil.py
"""
import os

import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
TMP_SUMMAIRE = os.path.join(HERE, "_sommaire_tmp.pdf")

RECUEIL_SRC = os.environ.get("RECUEIL_SRC", "Recueil_technique_complet.pdf")
CHAPTER22_SRC = os.environ.get("CHAPTER22_SRC", "Chapitre_22_Lois_de_Newton.pdf")
OUT = os.environ.get("OUT", os.path.join(HERE, "Recueil_technique.pdf"))

for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

PAGE_W, PAGE_H = A4
ML = MR = 46
CW = PAGE_W - ML - MR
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
}

ACCENTS = ["#1F6B67", "#336B8C", "#5A5C99", "#8A5B38", "#A0613A", "#6B6A34",
           "#7B4B7A", "#3E6E50", "#8B5E3C", "#2E6261", "#9A5B34"]

SOMMAIRE = [
    ("01", "Circuits électriques", "Grandeurs, lois, générateurs, récepteurs, Millman, puissances"),
    ("02", "Composants séparés", "Conducteurs, résistances, condensateurs, bobines, diodes, transistors"),
    ("03", "Associations et circuits mixtes", "Séries, parallèles, diviseurs, régimes transitoires, résonance"),
    ("04", "Mécanique", "Efforts, moments, travail, énergie, rotation, passerelle électromécanique"),
    ("05", "Thermique, hydraulique et rendement", "Chaleur, changement d'état, pression, débit, rendements en cascade"),
    ("06", "Géométrie et cinématique", "Distances, trigonométrie, mouvements, demi-tour, arrêt, fonctions"),
    ("07", "Signaux, logique et binaire", "Échantillonnage, algèbre booléenne, portes, niveaux électriques"),
    ("08", "Outils : organigramme, SysML, Python", "Formes, méthodes, pseudo-code, syntaxe et correspondances"),
    ("09", "Innovation et analyse fonctionnelle", "Définitions, distinctions et lecture d'un besoin"),
    ("10", "Conversions exhaustives", "Préfixes, longueurs, masses, temps, angles, énergie, puissance, pression"),
    ("10", "Mesures, incertitudes et organigramme", "Statistiques, incertitudes type A/B, compatibilité, organigramme"),
    ("12", "Carte heuristique", "Structurer et mémoriser les idées autour d'un thème central"),
    ("13", "Méthode Agile et tableau Kanban", "Itérations, sprints, flux tiré, limite WIP"),
    ("14", "Méthode 6-3-5 — brainwriting", "Créativité collective écrite en rotation"),
    ("15", "Scénario d'usage et storyboard", "Raconter l'interaction en vignettes lisibles"),
    ("16", "Conception universelle et maquette", "Sept principes de Ronald Mace, wireframe"),
    ("17", "Ergonomie IHM — Fitts et contraste", "Loi de Fitts, contraste WCAG/RGAA"),
    ("18", "Analyse système et SysML", "Bête à cornes, contexte, cycle de vie, diagrammes SysML"),
    ("", "Formulaire — Mesures et écarts", "Statistiques, incertitudes, erreurs, validation et compatibilité"),
    ("", "Démarche — Prévoir, Mesurer, Traiter, Valider, Analyser", "Flux unique avec formules et boucle d'amélioration"),
    ("19", "Le mouvement et la cinématique", "Repérage, MRU, MRUV, MRUA, grandeurs globales, demi-tour"),
    ("20", "Les fonctions binaires", "Codage, ET/OU/NON, De Morgan, niveaux électriques d'interface"),
    ("21", "Les fonctions linéaires", "Coefficient directeur, méthodes de calcul, graphique, exercices"),
    ("22", "Les lois de Newton", "NOUVEAU — Forces, accélération, équilibre, PFD, statique (pages 52-57)"),
]


def build_sommaire(path):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                            topMargin=46, bottomMargin=42,
                            title="Sommaire — Recueil technique")
    story = [Paragraph("Sommaire", S["title"]), Spacer(1, 12)]
    rows = []
    for i, (num, chap, desc) in enumerate(SOMMAIRE):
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
    ]))
    story.append(t)

    def decor(canvas, doc_):
        canvas.saveState()
        canvas.setFont("Inter", 7.2)
        canvas.setFillColor(GRAY)
        canvas.drawString(ML, PAGE_H - 22, "Recueil technique — formulaire d'ingénierie")
        canvas.setFont("Inter", 7.5)
        canvas.setFillColor(GRAY_LIGHT)
        canvas.drawCentredString(PAGE_W / 2, 28, "2")
        canvas.restoreState()

    doc.build(story, onFirstPage=decor, onLaterPages=decor)


def main():
    build_sommaire(TMP_SUMMAIRE)
    summ = pymupdf.open(TMP_SUMMAIRE)
    assert len(summ) == 1, f"Le sommaire doit tenir sur une page (obtenu : {len(summ)})"

    rec = pymupdf.open(RECUEIL_SRC)
    ch22 = pymupdf.open(CHAPTER22_SRC)

    out = pymupdf.open()
    out.insert_pdf(rec, from_page=0, to_page=0)        # page 1 : titre d'origine
    out.insert_pdf(summ)                                # page 2 : nouveau sommaire
    out.insert_pdf(rec, from_page=2, to_page=len(rec) - 1)  # pages 3-51 d'origine
    out.insert_pdf(ch22)                                # pages 52-57 : chapitre 22
    out.set_metadata({"title": "Recueil technique — Formulaire d'ingénierie",
                      "author": "Recueil technique"})
    out.save(OUT, deflate=True)
    print(f"written {OUT} ({len(out)} pages)")


if __name__ == "__main__":
    main()
