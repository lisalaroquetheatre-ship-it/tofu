#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble le recueil complet : liens essentiels, méthodes et schémas illustrés.

Crée une page de garde, puis concatène sans modifier les pages sources :
  1. Sources_veille_technologique.pdf — liens, top 5 des favoris, questions de
     référence et philosophie de la veille technologique ;
  2. Recueil_texte_ingenierie.pdf — les 23 méthodes et les 39 schémas illustrés.

Usage :
    python3 pdfgen/assemble_recueil_ingenierie.py

Personnalisation avec :
    LIENS_SRC=... METHODES_SRC=... RECUEIL_COMPLET_OUT=...
"""
import os
from pathlib import Path

import pymupdf
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
LIENS_SRC = Path(os.environ.get("LIENS_SRC", HERE / "Sources_veille_technologique.pdf"))
METHODES_SRC = Path(os.environ.get("METHODES_SRC", HERE / "Recueil_texte_ingenierie.pdf"))
OUT = Path(os.environ.get("RECUEIL_COMPLET_OUT", HERE / "Recueil_complet_ingenierie.pdf"))
COVER = HERE / "_couverture_tmp.pdf"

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
TEAL_CARD = colors.HexColor("#1B4A4F")
GOLD = colors.HexColor("#D9A33A")
GOLD_BG = colors.HexColor("#FDF6E7")
WHITE = colors.white
LIGHT = colors.HexColor("#D7E7E5")

PAGE_W, PAGE_H = A4
ML = MR = 46
CW = PAGE_W - ML - MR


def build_couverture(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setTitle("Recueil complet d'ingénierie — couverture")
    c.setFillColor(TEAL_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(ML, PAGE_H - 105, 74, 4, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Inter-Bold", 27)
    c.drawString(ML, PAGE_H - 155, "RECUEIL COMPLET")
    c.drawString(ML, PAGE_H - 188, "D'INGÉNIERIE")
    c.setFont("Inter-SemiBold", 13)
    c.setFillColor(LIGHT)
    c.drawString(ML, PAGE_H - 222, "Liens essentiels · méthodes · schémas illustrés")
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    c.line(ML, PAGE_H - 248, PAGE_W - MR, PAGE_H - 248)

    cartes = [
        ("PARTIE A — LIENS & SOURCES FIABLES",
         "Les 9 catégories de sources (composants, brevets, normes, revues, académique, marché, "
         "moteurs, capteurs, makers), les questions de référence avec formules et la philosophie "
         "de la veille technologique."),
        ("PARTIE B — MÉTHODES & SCHÉMAS ILLUSTRÉS",
         "Les 23 méthodes de la démarche d'ingénierie et les 39 schémas dessinés : cadrage du "
         "besoin, ergonomie, CAO, cinématique, dynamique, prototypage, gestion de projet et tests."),
    ]
    y = PAGE_H - 290
    for titre, description in cartes:
        c.setFillColor(TEAL_CARD)
        c.roundRect(ML, y - 108, CW, 108, 6, fill=1, stroke=0)
        c.setFillColor(GOLD)
        c.rect(ML, y - 108, 5, 108, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Inter-Bold", 12.5)
        c.drawString(ML + 18, y - 28, titre)
        c.setFont("Inter", 9.6)
        c.setFillColor(LIGHT)
        words = description.split()
        lines, current = [], ""
        for word in words:
            trial = (current + " " + word).strip()
            if pdfmetrics.stringWidth(trial, "Inter", 9.6) <= CW - 40:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
        ty = y - 50
        for line in lines:
            c.drawString(ML + 18, ty, line)
            ty -= 13
        y -= 128

    c.setFillColor(GOLD_BG)
    c.roundRect(ML, 118, CW, 92, 6, fill=1, stroke=0)
    c.setFillColor(TEAL_DARK)
    c.setFont("Inter-Bold", 11)
    c.drawString(ML + 16, 182, "LIENS ESSENTIELS À RETENIR")
    c.setFont("Inter-SemiBold", 10.5)
    c.drawString(ML + 16, 158, "Farnell · Espacenet · Google Scholar · Adafruit · Hackaday")
    c.setFont("Inter-Italic", 9)
    c.setFillColor(colors.HexColor("#6D6A61"))
    c.drawString(ML + 16, 138, "À imprimer ou à garder en favoris.")
    c.setFillColor(LIGHT)
    c.setFont("Inter", 8.5)
    c.drawString(ML, 62, "Document assemblé à partir des fiches du dépôt pdfgen, pages sources inchangées.")
    c.showPage()
    c.save()


def main() -> None:
    build_couverture(COVER)
    out = pymupdf.open()
    total = 0
    for src in (COVER, LIENS_SRC, METHODES_SRC):
        doc = pymupdf.open(str(src))
        out.insert_pdf(doc)
        total += len(doc)
    out.set_metadata({"title": "Recueil complet d ingénierie — liens, méthodes et schémas",
                      "author": "Recueil technique"})
    out.save(OUT, deflate=True)
    COVER.unlink(missing_ok=True)
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {total}")


if __name__ == "__main__":
    main()
