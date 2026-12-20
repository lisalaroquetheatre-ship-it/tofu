#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Formulaire composants — liste verifiee, regles strictes.

- Une SEULE formule par carte (aucune fusion, aucun ";").
- Rien enleve, aucune variante sautee.
- Vraie notation mathematique rendues (fractions empilees, indices, exposants).
- Carte : formule centree en haut, puis titre court, unites SI,
  explication courte, note de validite / piege d'unites.
- Formes isolees : juste sous la formule principale, les formes isolees
  des grandeurs sont rendues en petite police (fs=9 au lieu de 13),
  donnees dans formulaire_isolations.py (cle "<chapitre>::<titre de carte>").
"""
import os
import sys
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image as RLImage, KeepTogether, PageBreak)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formulaire_data import CHAPTERS
from formulaire_isolations import ISOLATIONS

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get(
    "COMPOSANTS_OUT", os.path.join(HERE, "COMPOSANT_CLAIR.pdf")
)

# ------------------------------------------------------------------ fontes
FONT_DIR = os.path.join(HERE, "fonts")
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

# ------------------------------------------------------------------ couleurs
TEAL_DARK = colors.HexColor("#12383D")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_BORDER = colors.HexColor("#9DC3E6")
FORMULA_HEX = "#16324F"

plt.rcParams["mathtext.fontset"] = "dejavusans"

PAGE_W, PAGE_H = A4
ML = MR = 16 * mm
MT = 20 * mm
MB = 16 * mm
CW = PAGE_W - ML - MR


def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.5, leading=13.5, textColor=INK,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    base["spaceAfter"] = kw.get("spaceAfter", 5)
    return ParagraphStyle(name, **base)


S = {
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=16, leading=22,
                    textColor=colors.white, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=9, leading=12, textColor=colors.HexColor("#E4EDED"),
                  leftIndent=12.7, spaceAfter=0),
    "cardTitle": st("cardTitle", fontName="Inter-Bold", fontSize=9.5, leading=12,
                    textColor=TEAL_DARK, spaceAfter=2),
    "units": st("units", fontSize=7.8, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.4, leading=11.5, textColor=INK, spaceAfter=0),
    "note": st("note", fontName="Inter-Italic", fontSize=7.8, leading=10.5,
               textColor=colors.HexColor("#8A5A00"), spaceBefore=2, spaceAfter=0),
    "isoLabel": st("isoLabel", fontName="Inter-Italic", fontSize=7, leading=9,
                   textColor=GRAY, spaceBefore=1, spaceAfter=1),
}

DPI = 400


def formula_image(tex, fs=13, color=FORMULA_HEX, max_width=None):
    tex = f"${tex}$"
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    img = RLImage(path, width=w * 72.0 / DPI, height=h * 72.0 / DPI)
    if max_width and img.drawWidth > max_width:
        ratio = max_width / img.drawWidth
        img.drawWidth *= ratio
        img.drawHeight *= ratio
    return img


def chapter_band(num, title, subtitle=None):
    heading = Paragraph(
        f'<font name="Inter-Bold" size="16" color="#A5C4C2">{num}</font>'
        f'<font name="Inter-Bold" size="16" color="#FFFFFF">&nbsp;{title}</font>',
        S["bandTitle"],
    )
    content = [heading]
    if subtitle:
        content.append(Paragraph(subtitle, S["bandSub"]))
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL_DARK),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    return KeepTogether([t, Spacer(1, 12)])


import re


def pretty(text):
    """Convertit la notation clavier en notation typographique pour le texte.

    Les indices _x deviennent de vrais indices <sub>x</sub> ; les etoiles
    deviennent des points de multiplication. Aucun caractere de code ne
    doit subsister a l'affichage.
    """
    if not text:
        return text
    t = re.sub(r"\b([A-Za-zεμρφταβωπΩΦ]+)_([A-Za-z0-9]+)\b",
               lambda m: m.group(1) + "<sub>" + m.group(2) + "</sub>", text)
    t = t.replace("*", "·")
    t = t.replace("->", "→")
    t = t.replace(" ; ", ", ")
    return t


def isolations_block(lines):
    """Formes isolees en petite police (fs=9), une ligne LaTeX par rangee."""
    rows = [[formula_image(line, fs=9, max_width=CW - 34)] for line in lines]
    t = Table(rows, colWidths=[CW - 24])
    t.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    return [Spacer(1, 3), Paragraph("Formes isolées :", S["isoLabel"]), t]


def formula_card(title, tex, desc, units, note, fs=13, isolations=None):
    """Carte : formule centree en haut, formes isolees en petite police,
    puis titre, unites, explication, note."""
    title = pretty(title)
    units = pretty(units)
    desc = pretty(desc)
    note = pretty(note)
    img = formula_image(tex, fs=fs)
    formula_row = Table([[img]], colWidths=[CW - 24])
    formula_row.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    content = [formula_row]
    if isolations:
        content.extend(isolations_block(isolations))
    content += [Spacer(1, 6),
                Paragraph(title, S["cardTitle"]),
                Paragraph(units, S["units"])]
    if desc:
        content.append(Paragraph(desc, S["desc"]))
    if note:
        content.append(Paragraph("Note : " + note, S["note"]))
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, BOX_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Inter", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 11 * mm, "Recueil technique — formulaire d'ingénierie")
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm,
                           "Composants : résistance, condensateur, bobine, diode, transistor")
    canvas.setStrokeColor(colors.HexColor("#D6E4F0"))
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


# ------------------------------------------------------------------ dedup ecriture strictement identique
def normalize(tex):
    return "".join(tex.split())


def dedup(chapters):
    seen = {}
    removed = []
    out = []
    for ch in chapters:
        cards = []
        for card in ch["cards"]:
            title, tex = card[0], card[1]
            key = normalize(tex)
            if key in seen:
                removed.append((ch["title"], title, seen[key]))
                continue
            seen[key] = f"{ch['title']} / {title}"
            cards.append(card)
        newch = dict(ch)
        newch["cards"] = cards
        out.append(newch)
    return out, removed


chapters, removed = dedup(CHAPTERS)
total_in = sum(len(c["cards"]) for c in CHAPTERS)
total_out = sum(len(c["cards"]) for c in chapters)
print(f"cartes input={total_in} output={total_out} supprimees={len(removed)}")
for ch, title, other in removed:
    print(f"  SUPPRIMEE [{ch}] '{title}' (doublon de {other})")


# ------------------------------------------------------------------ construction story
def flatten(flowable):
    if isinstance(flowable, KeepTogether):
        return list(getattr(flowable, "_content", [flowable]))
    return [flowable]


story = []
for index, ch in enumerate(chapters):
    band = chapter_band(ch["num"], ch["title"], ch["subtitle"])
    cards = []
    for card in ch["cards"]:
        title, tex, desc, units, note = card[:5]
        isolations = ISOLATIONS.get(f"{ch['num']}::{title}", [])
        cards.append(formula_card(title, tex, desc, units, note,
                                  isolations=isolations))
    if cards:
        story.append(KeepTogether(flatten(band) + flatten(cards[0])))
        story.extend(cards[1:])
    else:
        story.append(band)
    story.append(Spacer(1, 16))
    if index < len(chapters) - 1:
        story.append(PageBreak())

doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Formulaire — Résistance, Condensateur, Bobine, Diode, Transistor",
                        author="Recueil technique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("written", OUT_PDF)
