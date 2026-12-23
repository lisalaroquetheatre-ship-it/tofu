#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère un recueil texte de la démarche d'ingénierie, sans formules.

Le document reprend les parties, les vingt-trois méthodes et les schémas du
fichier texte_ingenierie.txt. La charte utilise les polices Inter et la palette
teal du recueil vectoriel du dépôt. Chaque méthode commence sur une nouvelle
page ; les cartes de schéma sont maintenues ensemble lorsqu'elles tiennent sur
une page. Les trente-neuf schémas sont dessinés par figs_texte_ingenierie.py
(dossier assets/texte_ingenierie) puis insérés en tête de leur carte. Le
sommaire est calculé en deux passes pour contenir les bons numéros.

Usage :
    python3 pdfgen/build_texte_ingenierie.py

Sortie personnalisable avec :
    TEXTES_OUT=/chemin/Recueil_texte_ingenierie.pdf
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "texte_ingenierie.txt"
FIG_DIR = HERE / "assets" / "texte_ingenierie"
OUT = Path(os.environ.get("TEXTES_OUT", HERE / "Recueil_texte_ingenierie.pdf"))

FONT_DIR = HERE / "fonts"
for name, filename in [
    ("Inter", "Inter-Regular.ttf"),
    ("Inter-SemiBold", "Inter-SemiBold.ttf"),
    ("Inter-Bold", "Inter-Bold.ttf"),
    ("Inter-Italic", "Inter-Italic.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

TEAL_DARK = colors.HexColor("#12383D")
TEAL = colors.HexColor("#1F6B67")
TEAL_MID = colors.HexColor("#2E6261")
GOLD = colors.HexColor("#D9A33A")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")
CARD_BG = colors.HexColor("#F4F8FC")
CARD_BORDER = colors.HexColor("#9DC3E6")
WHITE = colors.white

PAGE_W, PAGE_H = A4
ML = MR = 46
CW = PAGE_W - ML - MR
BOTTOM = 42
HEADER = "Recueil de démarche d'ingénierie — schémas illustrés"

BODY_FONT = "Inter"
BODY_SIZE = 9.1
BODY_LEADING = 12.7
SMALL_SIZE = 8.1
SMALL_LEADING = 11.0


@dataclass
class Schema:
    number: int
    title: str
    lines: list[str] = field(default_factory=list)


@dataclass
class Method:
    number: int
    title: str
    lines: list[str] = field(default_factory=list)
    schemas: list[Schema] = field(default_factory=list)


@dataclass
class Part:
    number: int
    title: str
    methods: list[Method] = field(default_factory=list)


@dataclass
class Document:
    intro: list[str] = field(default_factory=list)
    parts: list[Part] = field(default_factory=list)
    conclusion: list[str] = field(default_factory=list)


def parse_document() -> Document:
    doc = Document()
    part = None
    method = None
    schema = None
    section = "intro"
    for raw in SOURCE.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("PARTIE "):
            match = re.match(r"PARTIE\s+(\d+)\s+—\s+(.*)", line)
            if not match:
                raise ValueError(f"Titre de partie illisible : {line}")
            part = Part(int(match.group(1)), match.group(2))
            doc.parts.append(part)
            method = None
            schema = None
            section = "part"
            continue
        if line.startswith("Méthode "):
            match = re.match(r"Méthode\s+(\d+)\s+—\s+(.*)", line)
            if not match or part is None:
                raise ValueError(f"Titre de méthode illisible : {line}")
            method = Method(int(match.group(1)), match.group(2))
            part.methods.append(method)
            schema = None
            section = "method"
            continue
        if line.startswith("Schéma "):
            match = re.match(r"Schéma\s+(\d+)\s+—\s+(.*)", line)
            if not match or method is None:
                raise ValueError(f"Titre de schéma illisible : {line}")
            schema = Schema(int(match.group(1)), match.group(2))
            method.schemas.append(schema)
            section = "schema"
            continue
        if line.startswith("INTRODUCTION"):
            section = "intro"
            doc.intro.append(line)
            continue
        if line.startswith("CONCLUSION"):
            section = "conclusion"
            doc.conclusion.append(line)
            continue
        if section == "intro" and part is None:
            doc.intro.append(line)
        elif section == "conclusion":
            doc.conclusion.append(line)
        elif schema is not None:
            schema.lines.append(line)
        elif method is not None:
            method.lines.append(line)
        elif part is not None:
            # Texte eventual entre une partie et sa première méthode.
            method = Method(0, "")
            part.methods.append(method)
            method.lines.append(line)
    return doc


def wrap_text(text: str, font: str, size: float, width: float) -> list[str]:
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_height(text: str, font: str, size: float, leading: float, width: float) -> float:
    return len(wrap_text(text, font, size, width)) * leading


class RecueilRenderer:
    def __init__(self, output: Path, page_map: dict | None = None):
        self.output = output
        self.page_map = page_map or {}
        self.c = canvas.Canvas(str(output), pagesize=A4)
        self.c.setTitle("Recueil de démarche d'ingénierie — schémas illustrés")
        self.c.setAuthor("Recueil technique")
        self.page_no = 0
        self.y = PAGE_H - 58
        self.header_right = ""
        self.starts: dict[str, int] = {}

    def start_page(self, header: bool = True) -> None:
        if self.page_no:
            self.c.showPage()
        self.page_no += 1
        if header:
            self.draw_header()
            self.y = PAGE_H - 60
        else:
            self.y = PAGE_H - 50

    def draw_header(self) -> None:
        self.c.setFont("Inter", 7.2)
        self.c.setFillColor(GRAY)
        self.c.drawString(ML, PAGE_H - 28, HEADER)
        if self.header_right:
            right = self.header_right
            while pdfmetrics.stringWidth(right, "Inter", 7.2) > CW * 0.48 and len(right) > 12:
                right = right[:-2]
            if right != self.header_right:
                right = right.rstrip(" ,;:") + "…"
            self.c.drawRightString(PAGE_W - MR, PAGE_H - 28, right)
        self.c.setStrokeColor(CARD_BORDER)
        self.c.setLineWidth(0.55)
        self.c.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(0.8)
        self.c.line(ML, 31, PAGE_W - MR, 31)
        self.c.setFont("Inter", 7.5)
        self.c.setFillColor(GRAY_LIGHT)
        self.c.drawCentredString(PAGE_W / 2, 19, str(self.page_no))

    def cover(self) -> None:
        self.start_page(header=False)
        self.c.setFillColor(TEAL_DARK)
        self.c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
        self.c.setFillColor(GOLD)
        self.c.rect(ML, PAGE_H - 105, 74, 4, fill=1, stroke=0)
        self.c.setFillColor(WHITE)
        self.c.setFont("Inter-Bold", 25)
        self.c.drawString(ML, PAGE_H - 155, "RECUEIL DE")
        self.c.drawString(ML, PAGE_H - 187, "DÉMARCHE D'INGÉNIERIE")
        self.c.setFont("Inter-SemiBold", 13)
        self.c.setFillColor(colors.HexColor("#D7E7E5"))
        self.c.drawString(ML, PAGE_H - 225, "Toutes les parties, méthodes et consignes texte")
        self.c.setFont("Inter", 10)
        self.c.drawString(ML, PAGE_H - 248, "Les trente-neuf schémas des six parties sont dessinés")
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(1)
        self.c.line(ML, PAGE_H - 275, PAGE_W - MR, PAGE_H - 275)
        self.c.setFont("Inter-SemiBold", 11)
        self.c.setFillColor(WHITE)
        self.c.drawString(ML, PAGE_H - 310, "Sommaire des parties")
        y = PAGE_H - 340
        for part in parse_document().parts:
            self.c.setFillColor(GOLD)
            self.c.setFont("Inter-Bold", 10)
            self.c.drawString(ML, y, f"Partie {part.number}")
            self.c.setFillColor(colors.HexColor("#E4EDED"))
            self.c.setFont("Inter", 9.5)
            title_lines = wrap_text(part.title, "Inter", 9.5, CW - 80)
            for line in title_lines:
                self.c.drawString(ML + 72, y, line)
                y -= 13
            y -= 7
        self.c.setFillColor(colors.HexColor("#A5C4C2"))
        self.c.setFont("Inter-Italic", 8.5)
        self.c.drawString(ML, 48, "Schémas dessinés d'après les fiches de révision ; les développements mathématiques restent dans le formulaire.")

    def summary_entry(self, x: float, y: float, width: float, label: str, page: str,
                      kind: str = "method") -> float:
        if kind == "part":
            lines = wrap_text(label, "Inter-Bold", 8.4, width - 25)
            self.c.setFont("Inter-Bold", 8.4)
            self.c.setFillColor(TEAL)
            for line in lines:
                self.c.drawString(x, y, line)
                y -= 11.5
            self.c.setFont("Inter-Bold", 7.5)
            self.c.drawRightString(x + width, y + 11.5, page)
            self.c.setStrokeColor(CARD_BORDER)
            self.c.setLineWidth(0.4)
            self.c.line(x, y - 3, x + width, y - 3)
            return y - 14
        font = "Inter-SemiBold" if kind == "intro" else "Inter"
        size = 7.4 if kind == "method" else 8.0
        lines = wrap_text(label, font, size, width - 25)
        self.c.setFont(font, size)
        self.c.setFillColor(INK if kind != "method" else GRAY)
        for line in lines:
            self.c.drawString(x + 8, y, line)
            y -= size + 2.0
        self.c.setFont("Inter", size)
        self.c.setFillColor(GRAY)
        self.c.drawRightString(x + width, y + size + 2.0, page)
        return y - 3

    def summary(self) -> None:
        self.start_page()
        self.header_right = "Sommaire"
        self.c.setFont("Inter-Bold", 19)
        self.c.setFillColor(TEAL_DARK)
        self.c.drawString(ML, self.y - 5, "Sommaire")
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(1.2)
        self.c.line(ML, self.y - 17, ML + 92, self.y - 17)
        self.y -= 42
        col_w = (CW - 24) / 2
        left_x = ML
        right_x = ML + col_w + 24
        left_entries = [("Introduction", str(self.page_map.get("intro", "—")), "intro")]
        right_entries = []
        for part in parse_document().parts:
            target = left_entries if part.number <= 3 else right_entries
            target.append((f"Partie {part.number} — {part.title}",
                           str(self.page_map.get(f"part-{part.number}", "—")), "part"))
            for method in part.methods:
                if not method.number:
                    continue
                target.append((f"{method.number}. {method.title}",
                               str(self.page_map.get(f"method-{method.number}", "—")), "method"))
        right_entries.append(("Conclusion — La synthèse de la démarche",
                              str(self.page_map.get("conclusion", "—")), "intro"))

        def draw_column(entries, x):
            y = self.y
            for label, page, kind in entries:
                y = self.summary_entry(x, y, col_w, label, page, kind)
            return y

        bottom_left = draw_column(left_entries, left_x)
        bottom_right = draw_column(right_entries, right_x)
        self.y = min(bottom_left, bottom_right) - 12
        self.c.setFont("Inter-Italic", 7.8)
        self.c.setFillColor(GRAY)
        note = ("Chaque méthode commence sur une nouvelle page ; chaque schéma est illustré "
                "par un dessin tiré des fiches de révision.")
        for line in wrap_text(note, "Inter-Italic", 7.8, CW):
            self.y -= 11
            self.c.drawString(ML, self.y, line)

    def draw_paragraph(self, text: str, font: str = BODY_FONT, size: float = BODY_SIZE,
                       leading: float = BODY_LEADING, color=INK, bullet: bool = False,
                       x: float | None = None, width: float | None = None,
                       space_after: float = 4) -> None:
        x = ML if x is None else x
        width = CW if width is None else width
        bullet_width = 12 if bullet else 0
        lines = wrap_text(text, font, size, width - bullet_width)
        needed = len(lines) * leading + space_after
        if self.y - needed < BOTTOM:
            self.start_page()
        if bullet:
            self.c.setFillColor(TEAL)
            self.c.circle(x + 2.5, self.y - size + 1.5, 1.25, fill=1, stroke=0)
        self.c.setFont(font, size)
        self.c.setFillColor(color)
        for line in lines:
            self.y -= leading
            self.c.drawString(x + bullet_width, self.y, line)
        self.y -= space_after

    def draw_part_band(self, part: Part) -> None:
        title = f"PARTIE {part.number} — {part.title}"
        lines = wrap_text(title, "Inter-Bold", 13.5, CW - 24)
        height = len(lines) * 17 + 18
        self.c.setFillColor(TEAL_DARK)
        self.c.roundRect(ML, self.y - height, CW, height, 4, fill=1, stroke=0)
        self.c.setFillColor(GOLD)
        self.c.rect(ML, self.y - height, 5, height, fill=1, stroke=0)
        self.c.setFillColor(WHITE)
        self.c.setFont("Inter-Bold", 13.5)
        y = self.y - 17
        for line in lines:
            self.c.drawString(ML + 14, y, line)
            y -= 17
        self.y -= height + 13

    def draw_method_title(self, method: Method) -> None:
        title = f"Méthode {method.number} — {method.title}"
        lines = wrap_text(title, "Inter-Bold", 15.5, CW)
        needed = len(lines) * 19 + 18
        if self.y - needed < BOTTOM:
            self.start_page()
        self.c.setFillColor(TEAL_DARK)
        self.c.setFont("Inter-Bold", 15.5)
        for line in lines:
            self.y -= 19
            self.c.drawString(ML, self.y, line)
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(1.1)
        self.c.line(ML, self.y - 5, ML + 74, self.y - 5)
        self.y -= 15

    def schema_line_style(self, line: str):
        if line.startswith("Nom du schéma"):
            return "Inter-Italic", SMALL_SIZE, SMALL_LEADING, GRAY, False
        if line.startswith("Comment le faire"):
            return "Inter-Bold", 9.2, 12.2, TEAL, False
        if line.startswith("À quoi sert"):
            return BODY_FONT, BODY_SIZE, BODY_LEADING, INK, False
        return BODY_FONT, 8.7, 12.0, INK, True

    def schema_image_size(self, schema: Schema, width: float):
        path = FIG_DIR / f"schema_{schema.number:02d}.png"
        if not path.exists():
            return None
        image = ImageReader(str(path))
        w, h = image.getSize()
        draw_w = width - 24
        return image, draw_w, draw_w * h / w

    def schema_height(self, schema: Schema, width: float) -> float:
        title_lines = wrap_text(f"Schéma {schema.number} — {schema.title}", "Inter-Bold", 11.2, width - 20)
        height = len(title_lines) * 14 + 10
        image_size = self.schema_image_size(schema, width)
        if image_size is not None:
            height += image_size[2] + 10
        for line in schema.lines:
            font, size, leading, _, bullet = self.schema_line_style(line)
            height += text_height(line, font, size, leading, width - 20 - (12 if bullet else 0)) + 3
        return height + 12

    def draw_schema(self, schema: Schema, method: Method) -> None:
        width = CW - 16
        height = self.schema_height(schema, width)
        full_height = PAGE_H - 60 - BOTTOM - 12
        if height <= full_height and self.y - height < BOTTOM:
            self.header_right = f"Méthode {method.number} — {method.title} (suite)"
            self.start_page()
        if height > full_height:
            # Bloc exceptionnellement long : on coupe entre deux lignes, avec un titre de continuation.
            self.draw_paragraph(f"Schéma {schema.number} — {schema.title}", "Inter-Bold", 11.2, 14,
                                TEAL_DARK, space_after=7)
            image_size = self.schema_image_size(schema, width)
            if image_size is not None:
                image, draw_w, draw_h = image_size
                if self.y - draw_h < BOTTOM:
                    self.start_page()
                x = ML + 8 + (width - 16 - draw_w) / 2
                self.c.drawImage(image, x, self.y - draw_h, width=draw_w, height=draw_h)
                self.y -= draw_h + 8
            for line in schema.lines:
                font, size, leading, color, bullet = self.schema_line_style(line)
                self.draw_paragraph(line, font, size, leading, color, bullet, x=ML + 8, width=width)
            self.y -= 8
            return
        top = self.y
        bottom = top - height
        self.c.setFillColor(CARD_BG)
        self.c.setStrokeColor(CARD_BORDER)
        self.c.setLineWidth(0.65)
        self.c.roundRect(ML - 8, bottom, CW + 16, height, 4, fill=1, stroke=1)
        self.c.setFillColor(TEAL)
        self.c.rect(ML - 8, bottom, 3.5, height, fill=1, stroke=0)
        self.y = top - 8
        title_lines = wrap_text(f"Schéma {schema.number} — {schema.title}", "Inter-Bold", 11.2, width - 20)
        self.c.setFillColor(TEAL_DARK)
        self.c.setFont("Inter-Bold", 11.2)
        for line in title_lines:
            self.y -= 14
            self.c.drawString(ML + 4, self.y, line)
        self.y -= 5
        image_size = self.schema_image_size(schema, width)
        if image_size is not None:
            image, draw_w, draw_h = image_size
            self.y -= 4
            x = ML + 4 + (width - 20 - draw_w) / 2
            self.c.drawImage(image, x, self.y - draw_h, width=draw_w, height=draw_h)
            self.y -= draw_h + 6
        for line in schema.lines:
            font, size, leading, color, bullet = self.schema_line_style(line)
            lines = wrap_text(line, font, size, width - 20 - (12 if bullet else 0))
            needed = len(lines) * leading + 3
            if self.y - needed < bottom + 5:
                # Ne devrait pas arriver pour un bloc dont la hauteur a été calculée.
                break
            if bullet:
                self.c.setFillColor(TEAL)
                self.c.circle(ML + 7, self.y - size + 1.5, 1.15, fill=1, stroke=0)
            self.c.setFont(font, size)
            self.c.setFillColor(color)
            for text_line in lines:
                self.y -= leading
                self.c.drawString(ML + 16 + (12 if bullet else 0), self.y, text_line)
            self.y -= 3
        self.y = bottom - 10

    def render_method(self, part: Part, method: Method, first: bool) -> None:
        self.header_right = f"Partie {part.number} — Méthode {method.number}"
        self.start_page()
        self.starts[f"method-{method.number}"] = self.page_no
        if first:
            self.starts[f"part-{part.number}"] = self.page_no
            self.draw_part_band(part)
        self.draw_method_title(method)
        for line in method.lines:
            if line.startswith(("Quand l'utiliser", "Pour quelle demande", "Démarche utilisée")):
                self.draw_paragraph(line, "Inter", 8.8, 12.2, GRAY, space_after=3)
            else:
                self.draw_paragraph(line, BODY_FONT, BODY_SIZE, BODY_LEADING, INK)
        for schema in method.schemas:
            self.draw_schema(schema, method)
        self.y -= 4

    def render_special(self, title: str, lines: list[str], key: str) -> None:
        self.header_right = title
        self.start_page()
        self.starts[key] = self.page_no
        self.c.setFont("Inter-Bold", 16)
        self.c.setFillColor(TEAL_DARK)
        title_lines = wrap_text(title, "Inter-Bold", 16, CW)
        for line in title_lines:
            self.y -= 20
            self.c.drawString(ML, self.y, line)
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(1.1)
        self.c.line(ML, self.y - 5, ML + 82, self.y - 5)
        self.y -= 18
        for index, line in enumerate(lines[1:], 1):
            bullet = key == "intro" and index >= 2 and len(line) < 180
            self.draw_paragraph(line, BODY_FONT, BODY_SIZE, BODY_LEADING, INK, bullet=bullet)

    def build(self) -> dict:
        self.cover()
        self.summary()
        intro_title = self.parse_intro_title()
        self.render_special(intro_title, parse_document().intro, "intro")
        document = parse_document()
        for part in document.parts:
            for index, method in enumerate(part.methods):
                if not method.number:
                    continue
                self.render_method(part, method, index == 0)
        conclusion_title = document.conclusion[0] if document.conclusion else "CONCLUSION"
        self.render_special(conclusion_title, document.conclusion, "conclusion")
        self.c.save()
        return self.starts

    @staticmethod
    def parse_intro_title() -> str:
        return parse_document().intro[0] if parse_document().intro else "INTRODUCTION"


def ensure_figures() -> None:
    expected = [FIG_DIR / f"schema_{number:02d}.png" for number in range(1, 40)]
    if all(path.exists() for path in expected):
        return
    try:
        import figs_texte_ingenierie
    except ImportError:
        return
    figs_texte_ingenierie.generate_all()


def build(output: Path, page_map: dict | None = None) -> dict:
    ensure_figures()
    renderer = RecueilRenderer(output, page_map)
    return renderer.build()


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    temporary = OUT.with_suffix(".pass1.pdf")
    starts = build(temporary)
    build(OUT, starts)
    temporary.unlink(missing_ok=True)
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {starts.get('conclusion', '?')} (dernière page du sommaire de contrôle)")


if __name__ == "__main__":
    main()
