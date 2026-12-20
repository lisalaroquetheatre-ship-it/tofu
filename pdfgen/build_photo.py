#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère photo.pdf sur une page A4 et photo.png."""
import hashlib
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Image as RLImage
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from formulaire_complete import build_chapters, normalize
from photo_additions import CHAPTER_ADDITIONS, EXTRA_CHAPTERS

ASSETS = os.path.join(HERE, "assets", "photo_formulas")
os.makedirs(ASSETS, exist_ok=True)
FONT_DIR = os.path.join(HERE, "fonts")
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

TEAL_DARK = colors.HexColor("#12383D")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_BORDER = colors.HexColor("#9DC3E6")
FORMULA_HEX = "#16324F"
WHITE = colors.white

plt.rcParams["mathtext.fontset"] = "dejavusans"
DPI = 400
CARD_WIDTH = 340.0
COLUMN_GAP = 14.0
MARGIN = 36.0
HEADER_HEIGHT = 92.0
ITEM_GAP = 10.0


def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.5, leading=13.5, textColor=INK,
                alignment=TA_LEFT, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=18, leading=23,
                    textColor=WHITE),
    "bandSub": st("bandSub", fontSize=10, leading=13,
                  textColor=colors.HexColor("#E4EDED")),
    "cardTitle": st("cardTitle", fontName="Inter-Bold", fontSize=10, leading=12,
                    textColor=TEAL_DARK),
    "units": st("units", fontSize=8, leading=10, textColor=GRAY),
    "desc": st("desc", fontSize=9, leading=12, textColor=INK),
    "note": st("note", fontName="Inter-Italic", fontSize=8, leading=10.5,
               textColor=colors.HexColor("#8A5A00")),
}


def pretty(text):
    if not text:
        return text
    text = re.sub(r"\b([A-Za-zεμρφταβωπΩΦ]+)_([A-Za-z0-9]+)\b",
                  lambda match: match.group(1) + "<sub>" + match.group(2) + "</sub>", text)
    return text.replace("*", "·").replace("->", "→").replace(" ; ", ", ")


def formula_image(tex, fs=13, max_width=None):
    tex = f"${tex}$"
    key = hashlib.md5(f"{tex}|{fs}|{FORMULA_HEX}".encode()).hexdigest()[:16]
    path = os.path.join(ASSETS, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=FORMULA_HEX)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as image:
        width, height = image.size
    img = RLImage(path, width=width * 72.0 / DPI, height=height * 72.0 / DPI)
    if max_width and img.drawWidth > max_width:
        ratio = max_width / img.drawWidth
        img.drawWidth *= ratio
        img.drawHeight *= ratio
    return img


def chapter_band(chapter, width):
    heading = Paragraph(
        f'<font name="Inter-Bold" size="18" color="#A5C4C2">{chapter["num"]}</font>'
        f'<font name="Inter-Bold" size="18" color="#FFFFFF">&nbsp;{chapter["title"]}</font>',
        S["bandTitle"],
    )
    content = [heading]
    if chapter.get("subtitle"):
        content.append(Spacer(1, 3))
        content.append(Paragraph(chapter["subtitle"], S["bandSub"]))
    table = Table([[content]], colWidths=[width])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL_DARK),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    return table


def formula_card(card, width, mode, fs):
    title, tex, desc, units, note = card
    img = formula_image(tex, fs=fs, max_width=width - 24)
    formula_row = Table([[img]], colWidths=[width - 24])
    formula_row.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    content = [formula_row]
    if mode != "formula":
        content += [Spacer(1, 5), Paragraph(pretty(title), S["cardTitle"]),
                    Paragraph(pretty(units), S["units"])]
    if mode == "full":
        if desc:
            content += [Spacer(1, 3), Paragraph(pretty(desc), S["desc"])]
        if note:
            content += [Spacer(1, 2), Paragraph("Note : " + pretty(note), S["note"])]
    table = Table([[content]], colWidths=[width])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, BOX_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def photo_chapters():
    chapters, _ = build_chapters()
    by_num = {chapter["num"]: chapter for chapter in chapters}
    for num, cards in CHAPTER_ADDITIONS.items():
        by_num[num]["cards"].extend(cards)
    for chapter in EXTRA_CHAPTERS:
        by_num[chapter["num"]] = chapter
    ordered = [by_num[num] for num in sorted(by_num, key=int)]
    seen = set()
    duplicates = 0
    output = []
    for chapter in ordered:
        cards = []
        for card in chapter["cards"]:
            key = normalize(card[1])
            if key in seen:
                duplicates += 1
                continue
            seen.add(key)
            cards.append(card)
        new_chapter = dict(chapter)
        new_chapter["cards"] = cards
        output.append(new_chapter)
    return output, duplicates


def build_items(chapters, mode, fs):
    items = []
    for chapter in chapters:
        band = chapter_band(chapter, CARD_WIDTH)
        height = band.wrap(CARD_WIDTH, 10000)[1] + ITEM_GAP
        items.append({"flowable": band, "height": height})
        for card in chapter["cards"]:
            flowable = formula_card(card, CARD_WIDTH, mode, fs)
            height = flowable.wrap(CARD_WIDTH, 10000)[1] + ITEM_GAP
            items.append({"flowable": flowable, "height": height})
    return items


def chunks_for(items, count):
    total = len(items)
    base, extra = divmod(total, count)
    chunks = []
    start = 0
    for index in range(count):
        size = base + (1 if index < extra else 0)
        chunks.append(items[start:start + size])
        start += size
    return chunks


def best_layout(items):
    best = None
    for count in range(1, 25):
        chunks = chunks_for(items, count)
        heights = [sum(item["height"] for item in chunk) for chunk in chunks]
        page_width = 2 * MARGIN + count * CARD_WIDTH + (count - 1) * COLUMN_GAP
        page_height = 2 * MARGIN + HEADER_HEIGHT + max(heights)
        scale = min(A4[0] / page_width, A4[1] / page_height)
        if best is None or scale > best["scale"]:
            best = {"count": count, "chunks": chunks, "page_width": page_width,
                    "page_height": page_height, "scale": scale}
    return best


def render_large(layout, output):
    page_width = layout["page_width"]
    page_height = layout["page_height"]
    c = canvas.Canvas(output, pagesize=(page_width, page_height))
    c.setTitle("Formulaire photo — électricité et électronique")
    c.setFillColor(TEAL_DARK)
    c.rect(0, page_height - HEADER_HEIGHT, page_width, HEADER_HEIGHT, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Inter-Bold", 34)
    c.drawCentredString(page_width / 2, page_height - 48,
                        "FORMULAIRE PHOTO — ÉLECTRICITÉ & ÉLECTRONIQUE")
    c.setFont("Inter", 17)
    c.drawCentredString(page_width / 2, page_height - 76,
                        "Constantes • composants • régimes • alternatif • énergie")
    for column, chunk in enumerate(layout["chunks"]):
        x = MARGIN + column * (CARD_WIDTH + COLUMN_GAP)
        y = page_height - MARGIN - HEADER_HEIGHT
        for item in chunk:
            flowable = item["flowable"]
            height = flowable.wrap(CARD_WIDTH, 10000)[1]
            y -= height
            flowable.drawOn(c, x, y)
            y -= ITEM_GAP
    c.showPage()
    c.save()


def main():
    mode = os.environ.get("PHOTO_MODE", "compact")
    fs = float(os.environ.get("PHOTO_FS", "13"))
    chapters, duplicates = photo_chapters()
    total = sum(len(chapter["cards"]) for chapter in chapters)
    items = build_items(chapters, mode, fs)
    layout = best_layout(items)
    print(f"mode={mode} fs={fs} formules={total} doublons={duplicates}")
    print(f"colonnes={layout['count']} page_large={layout['page_width']:.1f}x{layout['page_height']:.1f} "
          f"echelle={layout['scale']:.5f} formule_effective={fs * layout['scale']:.3f}pt")
    if os.environ.get("PHOTO_ANALYZE"):
        return
    large_pdf = os.environ.get("PHOTO_LARGE", "/tmp/photo_large.pdf")
    output_pdf = os.environ.get("PHOTO_OUT", os.path.join(HERE, "photo.pdf"))
    output_png = os.environ.get("PHOTO_PNG", os.path.join(HERE, "photo.png"))
    render_large(layout, large_pdf)
    source = pymupdf.open(large_pdf)
    result = pymupdf.open()
    page = result.new_page(width=A4[0], height=A4[1])
    page.show_pdf_page(page.rect, source, 0, keep_proportion=True)
    result.set_metadata({"title": "Formulaire photo — électricité et électronique",
                         "author": "Recueil technique"})
    result.save(output_pdf, garbage=4, deflate=True)
    page.get_pixmap(dpi=250).save(output_png)
    check = pymupdf.open(output_pdf)
    assert len(check) == 1
    text = check[0].get_text()
    for token in ["_", "^", "*", "/", ";", "->", "<=", ">=", "!="]:
        assert token not in text, token
    images = len(check[0].get_images(full=True))
    assert images == total, (images, total)
    print(f"written {output_pdf} et {output_png} — 1 page A4, {images} formules")


if __name__ == "__main__":
    main()
