import os
import re
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image as RLImage, KeepTogether, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
FONT_DIR = os.path.join(HERE, "fonts")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get("RECUEIL_OUT", os.path.join(HERE, "Recueil_technique.pdf"))

# ------------------------------------------------------------------ fonts (Inter, charte d'origine)
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf"),
                   ("Inter-SemiBoldItalic", "Inter-SemiBoldItalic.ttf"),
                   ("Inter-BoldItalic", "Inter-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic",
                   boldItalic="Inter-BoldItalic")

# ------------------------------------------------------------------ couleurs (charte d'origine)
TEAL_DARK = colors.HexColor("#12383D")
TEAL_MID = colors.HexColor("#2E6261")
TEAL = colors.HexColor("#1F6B67")
BLUE = colors.HexColor("#336B8C")
GOLD = colors.HexColor("#D9A33A")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")
MINT = colors.HexColor("#A5C4C2")
MINT_LIGHT = colors.HexColor("#CFE1DB")
MINT_PALE = colors.HexColor("#E4EDED")
CARD_BORDER = colors.HexColor("#E5E0D5")
NOTE_BG = colors.HexColor("#EAF1F1")
CREAM = colors.HexColor("#FBF9F3")
WHITE = colors.white
FORMULA_HEX = "#24221D"

plt.rcParams["mathtext.fontset"] = "dejavusans"

# ------------------------------------------------------------------ géométrie (marges 46 pt comme l'original)
PAGE_W, PAGE_H = A4
ML = MR = 46
MT = 46
MB = 42
CW = PAGE_W - ML - MR

# ------------------------------------------------------------------ styles
def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.1, leading=12.5, textColor=GRAY,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    # page de titre
    "kicker": st("kicker", fontName="Inter-Bold", fontSize=8, textColor=GOLD, spaceAfter=0),
    "title": st("title", fontName="Inter-Bold", fontSize=42, leading=46, textColor=WHITE, spaceAfter=0),
    "subtitle": st("subtitle", fontName="Inter-Bold", fontSize=24, leading=28, textColor=GOLD, spaceAfter=0),
    "titleBody": st("titleBody", fontSize=10, leading=14, textColor=MINT_LIGHT, spaceAfter=0),
    "titleList": st("titleList", fontSize=8.8, leading=13, textColor=MINT_LIGHT, spaceAfter=0),
    # bandeau de chapitre
    "bandNum": st("bandNum", fontName="Inter-Bold", fontSize=31, leading=34, textColor=MINT, spaceAfter=0),
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=18.6, leading=22, textColor=WHITE, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=8.5, leading=11, textColor=MINT_PALE, spaceAfter=0),
    # sommaire
    "sommaireTitle": st("sommaireTitle", fontName="Inter-Bold", fontSize=24, leading=28, textColor=INK, spaceAfter=0),
    "sumNum": st("sumNum", fontName="Inter-Bold", fontSize=11, leading=13, spaceAfter=0),
    "sumTitle": st("sumTitle", fontName="Inter-SemiBold", fontSize=10.2, leading=12.5, textColor=INK, spaceAfter=0),
    "sumDesc": st("sumDesc", fontSize=8.2, leading=10.5, textColor=GRAY, spaceAfter=0),
    # sections
    "secLabel": st("secLabel", fontName="Inter-Bold", fontSize=8, leading=10, textColor=TEAL,
                   spaceBefore=10, spaceAfter=1),
    "secTitle": st("secTitle", fontName="Inter-Bold", fontSize=12, leading=15, textColor=INK,
                   spaceBefore=0, spaceAfter=7),
    "subhead": st("subhead", fontName="Inter-SemiBold", fontSize=9.2, leading=12, textColor=INK,
                  spaceBefore=8, spaceAfter=5),
    # cartes de formules
    "cardTitle": st("cardTitle", fontName="Inter-SemiBold", fontSize=9.2, leading=12, textColor=INK, spaceAfter=3),
    "units": st("units", fontSize=7.7, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.2, leading=11, textColor=INK, spaceAfter=0),
    # notes
    "noteTitle": st("noteTitle", fontName="Inter-Bold", fontSize=7.4, leading=9.5, textColor=TEAL, spaceAfter=3),
    "noteText": st("noteText", fontSize=9, leading=12.5, textColor=INK, spaceAfter=0),
    # divers
    "body": st("body"),
    "bullet": st("bullet", leftIndent=14, bulletIndent=2, spaceAfter=2),
    "caption": st("caption", fontName="Inter-Italic", fontSize=8.3, leading=11, textColor=GRAY,
                  alignment=TA_CENTER, spaceBefore=3, spaceAfter=10),
    "cellHead": st("cellHead", fontName="Inter-SemiBold", fontSize=9, leading=11.5, textColor=WHITE, spaceAfter=0),
    "cell": st("cell", fontSize=8.6, leading=11, textColor=INK, spaceAfter=0),
    "end": st("end", fontName="Inter-Italic", fontSize=9, textColor=GRAY, alignment=TA_CENTER, spaceBefore=16),
}

# ------------------------------------------------------------------ formules (LaTeX -> PNG)
DPI = 300

def formula_image(tex, fs=11, color=FORMULA_HEX):
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    return RLImage(path, width=w * 72.0 / DPI, height=h * 72.0 / DPI)

# ------------------------------------------------------------------ helpers
UNITS_SET = {"V", "A", "Ω", "W", "J", "N", "s", "Hz", "m", "m²", "m³", "Pa", "F", "H", "S",
             "logique", "sans unité", "rad", "dB", "VA", "var", "K", "kg", "m/s", "m·s⁻¹", "m·s⁻²"}

def parse_desc(desc):
    """Découpe '<b>Titre</b> — unités. description' en (titre, unités, description)."""
    m = re.match(r"^<b>(.*?)</b>\s*(?:—\s*)?(.*)$", desc, re.S)
    if m:
        title, rest = m.group(1), m.group(2)
    else:
        title, rest = None, desc
    units, d = None, rest
    if ". " in rest:
        cand, after = rest.split(". ", 1)
        if len(cand) <= 45 and (";" in cand or ":" in cand or cand in UNITS_SET):
            units, d = cand, after
    return title, units, d


def chapter_band(num, title, subtitle=None):
    left = Paragraph(num, S["bandNum"])
    right = [Paragraph(title, S["bandTitle"])]
    if subtitle:
        right.append(Paragraph(subtitle, S["bandSub"]))
    t = Table([[left, right]], colWidths=[50, CW - 50])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (0, 0), 16),
        ("LEFTPADDING", (1, 0), (1, 0), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))
    return KeepTogether([t, Spacer(1, 12)])


def entry_card(tex, title, units, desc):
    content = []
    if title:
        content.append(Paragraph(title, S["cardTitle"]))
    content.append(formula_image(tex))
    if units:
        content.append(Spacer(1, 3))
        content.append(Paragraph(units, S["units"]))
    if d := desc:
        content.append(Spacer(1, 3))
        content.append(Paragraph(d, S["desc"]))
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), WHITE),
        ("BOX", (0, 0), (-1, -1), 0.55, CARD_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([t, Spacer(1, 5)])


def note_card(title, text):
    inner = [Paragraph(title, S["noteTitle"]), Paragraph(text, S["noteText"])]
    t = Table([[inner]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NOTE_BG),
        ("BOX", (0, 0), (-1, -1), 0.55, colors.HexColor("#D5E4E0")),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


def data_table(head, rows, widths=None):
    if widths is None:
        widths = [1.0 / len(head)] * len(head)
    widths = [w * CW for w in widths]
    head_cells = [Paragraph(h, S["cellHead"]) for h in head]
    body = [[Paragraph(str(c), S["cell"]) for c in row] for row in rows]
    t = Table([head_cells] + body, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL_DARK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, CREAM]),
        ("GRID", (0, 0), (-1, -1), 0.4, CARD_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t, Spacer(1, 10)])


def figure(name, caption, max_w=CW, max_h=None):
    path = os.path.join(ASSETS, name)
    if not os.path.exists(path):
        return KeepTogether([])
    with PILImage.open(path) as im:
        w, h = im.size
    width = max_w
    height = h * max_w / w
    if max_h and height > max_h:
        height = max_h
        width = w * max_h / h
    img = RLImage(path, width=width, height=height)
    img.hAlign = "CENTER"
    return KeepTogether([img, Paragraph(caption, S["caption"])])

# ------------------------------------------------------------------ en-têtes / pieds de page
def on_title_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(TEAL_DARK)
    canvas.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    canvas.setFillColor(GOLD)
    canvas.rect(0, 0, 12, PAGE_H, stroke=0, fill=1)
    canvas.setFillColor(TEAL_MID)
    canvas.rect(519, 0, PAGE_W - 519, PAGE_H, stroke=0, fill=1)
    canvas.restoreState()


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Inter", 7.2)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 22, "Recueil technique — formulaire d'ingénierie")
    canvas.setFont("Inter", 7.5)
    canvas.setFillColor(GRAY_LIGHT)
    canvas.drawCentredString(PAGE_W / 2, 28, str(canvas.getPageNumber()))
    canvas.restoreState()

# ------------------------------------------------------------------ renderer des chapitres (données)
def render_block(story, b, sec_title):
    t = b["t"]
    if t == "fbox":
        if b.get("title") and b["title"] != sec_title:
            story.append(Paragraph(b["title"], S["subhead"]))
        for tex, desc in b["rows"]:
            title, units, d = parse_desc(desc)
            story.append(entry_card(tex, title, units, d))
    elif t == "note":
        story.append(note_card(b["title"], b["text"]))
    elif t == "p":
        story.append(Paragraph(b["text"], S["body"]))
    elif t == "ul":
        story.extend(Paragraph(x, S["bullet"], bulletText="•") for x in b["items"])
    elif t == "ol":
        for i, item in enumerate(b["items"], 1):
            story.append(Paragraph(f"{i}. {item}", S["body"]))
    elif t == "table":
        story.append(data_table(b["head"], b["rows"], b.get("widths")))
    elif t == "fig":
        story.append(figure(b["name"], b["caption"]))
    elif t == "h3":
        story.append(Paragraph(b["text"], S["subhead"]))
    elif t == "pb":
        story.append(PageBreak())


def render_chapter(story, ch):
    story.append(chapter_band(ch["num"], ch["title"], ch.get("subtitle")))
    for p in ch.get("intro", []):
        story.append(Paragraph(p, S["body"]))
    for sec in ch["sections"]:
        if sec.get("id"):
            story.append(Paragraph(sec["id"], S["secLabel"]))
        story.append(Paragraph(sec["title"], S["secTitle"]))
        for b in sec["blocks"]:
            render_block(story, b, sec["title"])
    story.append(PageBreak())

# ------------------------------------------------------------------ contenu
story = []

# ===== Page 1 : titre (fond sombre) =====
story.append(Paragraph("DOCUMENT TECHNIQUE", S["kicker"]))
story.append(Spacer(1, 305))
story.append(Paragraph("Recueil technique", S["title"]))
story.append(Spacer(1, 8))
story.append(Paragraph("Formulaire d'ingénierie", S["subtitle"]))
story.append(Spacer(1, 16))
story.append(Paragraph("Codes, formules, définitions, tableaux et schémas — ordre global croissant", S["titleBody"]))
story.append(Spacer(1, 120))
story.append(Paragraph(
    "01 Circuits · 02 Composants · 03 Associations · 04 Mécanique · 05 Thermique · 06 Géométrie · 07 Signaux · "
    "08 Outils · 09 Innovation · 10 Conversions · 11 Mesures · 12 Carte heuristique · 13 Agile · 14 6-3-5 · "
    "15 Storyboard · 16 Conception · 17 Ergonomie · 18 SysML · 19 Cinématique · 20 Binaire · 21 Fonctions · 22 Newton",
    S["titleList"]))
story.append(PageBreak())

# ===== Sommaire =====
story.append(Paragraph("Sommaire", S["sommaireTitle"]))
story.append(Spacer(1, 12))
sommaire = [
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
    ("11", "Mesures, incertitudes et organigramme", "Statistiques, incertitudes type A/B, compatibilité, démarche"),
    ("12", "Carte heuristique", "Structurer et mémoriser les idées autour d'un thème central"),
    ("13", "Méthode Agile et tableau Kanban", "Itérations, sprints, flux tiré, limite WIP"),
    ("14", "Méthode 6-3-5 — brainwriting", "Créativité collective écrite en rotation"),
    ("15", "Scénario d'usage et storyboard", "Raconter l'interaction en vignettes"),
    ("16", "Conception universelle et maquette", "Sept principes de Ronald Mace, wireframe"),
    ("17", "Ergonomie IHM — Fitts et contraste", "Loi de Fitts, contraste WCAG/RGAA"),
    ("18", "Analyse système et SysML", "Bête à cornes, contexte, cycle de vie, SysML"),
    ("19", "Le mouvement et la cinématique", "Repérage, MRU, MRUV, MRUA, arrêt, demi-tour"),
    ("20", "Les fonctions binaires", "ET, OU, NON, De Morgan, niveaux électriques"),
    ("21", "Les fonctions linéaires", "Coefficient directeur, méthodes de calcul, graphique"),
    ("22", "Les lois de Newton", "Forces, accélération, équilibre, PFD, statique"),
]
ACCENTS = ["#1F6B67", "#336B8C", "#5A5C99", "#8A5B38", "#A0613A", "#6B6A34",
           "#7B4B7A", "#3E6E50", "#8B5E3C", "#2E6261", "#9A5B34"]
rows = []
for i, (n, titre, desc) in enumerate(sommaire):
    num_style = ParagraphStyle(f"sumNum{i}", parent=S["sumNum"], textColor=colors.HexColor(ACCENTS[i % len(ACCENTS)]))
    rows.append([Paragraph(n, num_style), Paragraph(titre, S["sumTitle"]), Paragraph(desc, S["sumDesc"])])
t = Table(rows, colWidths=[30, 190, CW - 220])
t.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
story.append(t)
story.append(Spacer(1, 10))
story.append(Paragraph(
    "Les blocs suivent une progression générique → nommé → cas particulier. Les formules sont regroupées "
    "lorsqu'elles sont des écritures équivalentes, afin d'éviter les doublons.", S["body"]))
story.append(PageBreak())

# ===== Chapitres 01 à 22 (données) =====
import recueil_data_a
import recueil_data_b
import recueil_data_c
import recueil_data_d
import recueil_data_e

for module in (recueil_data_a, recueil_data_b, recueil_data_c, recueil_data_d, recueil_data_e):
    for ch in module.CHAPTERS:
        render_chapter(story, ch)

story.append(Paragraph("Fin du recueil technique — chapitres 01 à 22", S["end"]))

# ------------------------------------------------------------------ build
doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Recueil technique — Formulaire d'ingénierie",
                        author="Recueil technique")
doc.build(story, onFirstPage=on_title_page, onLaterPages=on_page)
print("written", OUT_PDF)
