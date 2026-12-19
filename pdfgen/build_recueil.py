"""Génère le recueil technique — formulaire d'ingénierie (19 chapitres, A4).

Réutilise le moteur du dossier pdfgen : reportlab pour la mise en page,
matplotlib (mathtext) pour les formules, svglib pour les schémas vectoriels.

Usage :
    python3 pdfgen/build_recueil.py
    RECUEIL_OUT=/chemin/sortie.pdf python3 pdfgen/build_recueil.py

Le contenu est décrit dans pdfgen/recueil_content.json et les schémas
vectoriels dans pdfgen/assets/recueil/.
"""
import os
import json
import hashlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image as RLImage, KeepTogether, HRFlowable, PageBreak,
                                Flowable)
from svglib.svglib import svg2rlg

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
RECUEIL_ASSETS = os.path.join(ASSETS, "recueil")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get(
    "RECUEIL_OUT",
    os.path.normpath(os.path.join(HERE, os.pardir, "Recueil_technique_Formulaire_ingenierie.pdf")))
CONTENT_JSON = os.path.join(HERE, "recueil_content.json")

# ------------------------------------------------------------------ fonts
MPL_FONTS = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
pdfmetrics.registerFont(TTFont("DVS", os.path.join(MPL_FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Bold", os.path.join(MPL_FONTS, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Obl", os.path.join(MPL_FONTS, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVS-BoldObl", os.path.join(MPL_FONTS, "DejaVuSans-BoldOblique.ttf")))
registerFontFamily("DVS", normal="DVS", bold="DVS-Bold", italic="DVS-Obl", boldItalic="DVS-BoldObl")

# ------------------------------------------------------------------ colors
NAVY = colors.HexColor("#16324F")
BLUE = colors.HexColor("#2E75B6")
ORANGE = colors.HexColor("#C55A11")
GREEN = colors.HexColor("#4E7B3A")
GRAY = colors.HexColor("#595959")
TEXT = colors.HexColor("#262626")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_HEAD = colors.HexColor("#DCE9F5")
BOX_BORDER = colors.HexColor("#9DC3E6")
BOX_LINE = colors.HexColor("#D6E4F0")
NAVY_HEX = "#16324F"
plt.rcParams["mathtext.fontset"] = "dejavusans"

# ------------------------------------------------------------------ page geometry
PAGE_W, PAGE_H = A4
ML = MR = 16 * mm
MT = 20 * mm
MB = 16 * mm
CW = PAGE_W - ML - MR

# ------------------------------------------------------------------ styles
def st(name, **kw):
    base = dict(fontName="DVS", fontSize=9.8, leading=14.2, textColor=TEXT,
                alignment=TA_LEFT, spaceAfter=6)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "kicker": st("kicker", fontName="DVS-Bold", fontSize=9, textColor=BLUE, spaceAfter=6),
    "title": st("title", fontName="DVS-Bold", fontSize=22, leading=26, textColor=NAVY, spaceAfter=6),
    "subtitle": st("subtitle", fontSize=11.5, leading=16, textColor=GRAY, spaceAfter=8),
    "h1": st("h1", fontName="DVS-Bold", fontSize=15, leading=19, textColor=NAVY,
             spaceBefore=4, spaceAfter=4),
    "h2": st("h2", fontName="DVS-Bold", fontSize=11.5, leading=15, textColor=BLUE,
             spaceBefore=10, spaceAfter=5),
    "body": st("body"),
    "small": st("small", fontSize=8.8, leading=12.6),
    "bullet": st("bullet", leftIndent=14, bulletIndent=2, spaceAfter=2),
    "caption": st("caption", fontName="DVS-Obl", fontSize=8.3, leading=11, textColor=GRAY,
                  alignment=TA_CENTER, spaceBefore=3, spaceAfter=10),
    "boxTitle": st("boxTitle", fontName="DVS-Bold", fontSize=9.8, leading=13,
                   textColor=NAVY, spaceAfter=0),
    "boxDesc": st("boxDesc", fontSize=8.8, leading=12, spaceAfter=0),
    "boxDescB": st("boxDescB", fontName="DVS-Bold", fontSize=8.8, leading=12,
                   textColor=NAVY, spaceAfter=0),
    "boxUnit": st("boxUnit", fontSize=8.2, leading=11, textColor=GRAY, spaceAfter=0),
    "note": st("note", fontSize=9.3, leading=13.4, spaceAfter=0),
    "tiny": st("tiny", fontSize=8, leading=10.5, spaceAfter=0),
    "cellHead": st("cellHead", fontName="DVS-Bold", fontSize=9.3, leading=12,
                   textColor=colors.white, spaceAfter=0),
    "chapNum": st("chapNum", fontName="DVS-Bold", fontSize=24, leading=26,
                  textColor=colors.white, spaceAfter=0),
    "chapTitle": st("chapTitle", fontName="DVS-Bold", fontSize=14, leading=18,
                    textColor=colors.white, spaceAfter=0),
    "chapSub": st("chapSub", fontSize=8.6, leading=11.5, textColor=colors.HexColor("#DCE9F5"),
                  spaceAfter=0),
    "somNum": st("somNum", fontName="DVS-Bold", fontSize=9, textColor=BLUE, spaceAfter=0),
    "somTitle": st("somTitle", fontName="DVS-Bold", fontSize=9, leading=12, spaceAfter=0),
    "somPage": st("somPage", fontName="DVS-Bold", fontSize=9, textColor=NAVY,
                  alignment=TA_RIGHT, spaceAfter=0),
    "part": st("part", fontName="DVS-Bold", fontSize=11, leading=14, textColor=NAVY,
               spaceBefore=10, spaceAfter=4),
    "end": st("end", fontName="DVS-Obl", fontSize=9, textColor=GRAY, alignment=TA_CENTER,
              spaceBefore=16),
}

# ------------------------------------------------------------------ formules (LaTeX -> PNG)
DPI = 300


def formula_image(tex, fs=11, color=NAVY_HEX, max_w=None):
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, "$" + tex + "$", fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    img = RLImage(path, width=w * 72.0 / DPI, height=h * 72.0 / DPI)
    if max_w and img.drawWidth > max_w:
        ratio = max_w / img.drawWidth
        img.drawWidth *= ratio
        img.drawHeight *= ratio
    return img


# ------------------------------------------------------------------ helpers de mise en page
def h1(text):
    return [Paragraph(text, S["h1"]),
            HRFlowable(width="100%", thickness=1.2, color=BLUE, spaceBefore=2, spaceAfter=10)]


def h2(text):
    return Paragraph(text, S["h2"])


def para(text, style="body"):
    return Paragraph(text, S[style])


def note_box(title, text, kind="info"):
    palette = {
        "info": (BLUE, colors.HexColor("#EAF1F8")),
        "example": (GREEN, colors.HexColor("#EDF3E8")),
        "key": (ORANGE, colors.HexColor("#FBEFE4")),
    }
    accent, bg = palette[kind]
    inner = Paragraph(f"<b><font color='{accent.hexval()}'>{title}</font></b>&nbsp;&nbsp;{text}", S["note"])
    t = Table([[inner]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.7, accent),
        ("LINEBEFORE", (0, 0), (0, -1), 3, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def formule_box(title, items, units, usage):
    """Encadré non sécable : titre, formules/textes, unités SI, utilité."""
    max_w = CW - 24
    rows = [[Paragraph(title, S["boxTitle"])]]
    kinds = ["head"]
    for item in items:
        if "math" in item:
            rows.append([formula_image(item["math"], fs=11, max_w=max_w)])
            kinds.append("math")
        else:
            rows.append([Paragraph(item["text"], S["boxDesc"])])
            kinds.append("text")
    if units:
        rows.append([Paragraph("<b>Unités SI :</b> " + units, S["boxUnit"])])
        kinds.append("unit")
    if usage:
        rows.append([Paragraph(usage, S["boxDesc"])])
        kinds.append("usage")
    t = Table(rows, colWidths=[CW])
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), BOX_HEAD),
        ("BACKGROUND", (0, 1), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 1), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    for r in range(1, len(rows) - 1):
        if kinds[r] in ("unit", "usage"):
            style.append(("ALIGN", (0, r), (-1, r), "LEFT"))
    for r in range(len(rows) - 1):
        style.append(("LINEBELOW", (0, r), (-1, r), 0.4, BOX_LINE))
    t.setStyle(TableStyle(style))
    return KeepTogether([t, Spacer(1, 10)])


class SvgFlowable(Flowable):
    """Schéma vectoriel SVG mis à l'échelle, sans rasterisation."""

    def __init__(self, path, max_w=CW, max_h=118 * mm):
        super().__init__()
        self.drawing = svg2rlg(path)
        dw, dh = self.drawing.width, self.drawing.height
        self.scale = min(max_w / dw, max_h / dh)
        self.width = dw * self.scale
        self.height = dh * self.scale
        self.hAlign = "CENTER"

    def draw(self):
        self.canv.saveState()
        self.canv.scale(self.scale, self.scale)
        self.drawing.drawOn(self.canv, 0, 0)
        self.canv.restoreState()


def figure_block(filename, caption):
    path = os.path.join(RECUEIL_ASSETS, filename)
    flows = [SvgFlowable(path)]
    if caption:
        flows.append(Paragraph(caption, S["caption"]))
    return KeepTogether(flows)


def table_block(headers, rows, ncols):
    data = [[Paragraph(h, S["cellHead"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(c, S["boxDesc"]) if c else "" for c in row])
    width = CW / ncols
    t = Table(data, colWidths=[width] * ncols, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
        ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return [t, Spacer(1, 8)]


# ------------------------------------------------------------------ en-tête / pied de page
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("DVS", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 11 * mm, "Recueil technique — Formulaire d’ingénierie")
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm, "Physique · 19 chapitres")
    canvas.setStrokeColor(BOX_LINE)
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawString(ML, 8 * mm, "Formulaire d’ingénierie — codes, formules, définitions, tableaux et schémas")
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


# ------------------------------------------------------------------ sommaire
def sommaire_table(entries, pages):
    head = [Paragraph("N°", S["cellHead"]), Paragraph("Chapitre", S["cellHead"]),
            Paragraph("Contenu détaillé", S["cellHead"]), Paragraph("Page", S["cellHead"])]
    data = [head]
    for e in entries:
        page = pages.get(e["num"], "–")
        data.append([
            Paragraph(e["num"], S["somNum"]),
            Paragraph(e["title"], S["somTitle"]),
            Paragraph(e["content"], S["tiny"]),
            Paragraph(str(page), S["somPage"]),
        ])
    widths = [12 * mm, 50 * mm, CW - 12 * mm - 50 * mm - 17 * mm, 17 * mm]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
        ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t



class ChapterMarker(Flowable):
    """Marqueur de page de chapitre (hauteur nulle) pour le sommaire."""

    def __init__(self, num):
        super().__init__()
        self._chap_num = num
        self.width = 0
        self.height = 0

    def draw(self):
        pass


# ------------------------------------------------------------------ construction du story
def chapter_banner(chapter):
    num_p = Paragraph(chapter["num"], S["chapNum"])
    title_p = Paragraph(chapter["title"], S["chapTitle"])
    sub_p = Paragraph(chapter["subtitle"], S["chapSub"])
    t = Table([[num_p, [title_p, sub_p]]], colWidths=[20 * mm, CW - 20 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    return [t, Spacer(1, 10)]


def render_block(block):
    t = block["t"]
    if t == "section":
        return [h2(f"{block['code']} · {block['title']}")]
    if t == "para":
        return [para(block["text"])]
    if t == "formula":
        return [formule_box(block["title"], block["items"], block["units"], block["usage"])]
    if t == "note":
        return [note_box(block["title"], block["text"], block["kind"])]
    if t == "figure":
        return [figure_block(block["file"], block["caption"])]
    if t == "table":
        return table_block(block["headers"], block["rows"], block["ncols"])
    if t == "spacer":
        return [Spacer(1, block["pts"])]
    if t == "pagebreak":
        return [PageBreak()]
    return []


def make_story(data, pages):
    story = []
    # ---------- couverture
    story.append(Paragraph("DOCUMENT TECHNIQUE", S["kicker"]))
    story.append(Paragraph("Recueil technique", S["title"]))
    story.append(Paragraph("Formulaire d’ingénierie", S["subtitle"]))
    story.append(para(
        "Codes, formules, définitions, tableaux et schémas — A4 vertical, typographie "
        "mathématique vectorielle, encadrés non sécables et sommaire synchronisé avec la pagination.",
        "small"))
    story.append(Spacer(1, 8))
    sommaire_by_num = {s["num"]: s for s in data["sommaire"]}
    part_titles = {p["num"]: p["title"] for p in data["parts"]}
    order = [s["num"] for s in data["sommaire"]]
    part_bounds = [(1, 7, "I"), (8, 10, "II"), (11, 13, "III"), (14, 19, "IV")]
    for first, last, pnum in part_bounds:
        story.append(Paragraph(f"PARTIE {pnum} — {part_titles.get(pnum, '')}", S["part"]))
        items = []
        for num in order:
            n = int(num)
            if first <= n <= last:
                items.append(f"<b>{num}</b> {sommaire_by_num[num]['title']}")
        story.append(para(" · ".join(items), "small"))
    story.append(Spacer(1, 10))
    story.append(para(
        "Édition refondue — 19 chapitres : formules de base, formes inversées, écritures "
        "instantanées, énergies et puissances, comportement continu, transitoire et fréquentiel.",
        "small"))
    story.append(PageBreak())
    # ---------- sommaire
    story += h1("Sommaire général")
    story.append(para(
        "Numéro de chapitre · titre exact · contenu détaillé · page exacte. Les pages sont "
        "calculées automatiquement à partir des vrais emplacements des chapitres.", "small"))
    story.append(Spacer(1, 4))
    story.append(sommaire_table(data["sommaire"], pages))
    story.append(Spacer(1, 8))
    story.append(note_box("NOTE DE LECTURE",
                          "Les encadrés de formules sont non sécables : aucun encadré n’est coupé "
                          "entre deux pages. La numérotation est continue, de la page 1 (couverture) "
                          "à la dernière page.", "info"))
    story.append(PageBreak())
    # ---------- chapitres
    for index, chapter in enumerate(data["chapters"]):
        story.append(ChapterMarker(chapter["num"]))
        story += chapter_banner(chapter)
        for block in chapter["blocks"]:
            story += render_block(block)
        if index < len(data["chapters"]) - 1:
            story.append(PageBreak())
    story.append(Paragraph("Fin du recueil technique — Formulaire d’ingénierie.", S["end"]))
    return story


# ------------------------------------------------------------------ document en deux passes
class RecueilDoc(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        num = getattr(flowable, "_chap_num", None)
        if num is not None:
            self.chapter_pages[num] = self.canv.getPageNumber()


def build_once(data, pages, out_path):
    story = make_story(data, pages)
    doc = RecueilDoc(out_path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                     topMargin=MT, bottomMargin=MB,
                     title="Recueil technique — Formulaire d’ingénierie",
                     author="Document technique — Physique")
    doc.chapter_pages = {}
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    return doc.chapter_pages


def main():
    with open(CONTENT_JSON, encoding="utf-8") as fh:
        data = json.load(fh)
    pages = build_once(data, {}, "/tmp/recueil_pass1.pdf")
    pages2 = build_once(data, pages, OUT_PDF)
    if pages2 != pages:
        build_once(data, pages2, OUT_PDF)
    print("PDF written:", OUT_PDF)
    print("Pages des chapitres :", pages2)


if __name__ == "__main__":
    main()
