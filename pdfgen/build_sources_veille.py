#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère la fiche « Sources fiables — veille technologique ».

Document A4 dans la charte des autres recueils du dépôt (polices Inter,
palette teal/or) : une bande de titre par catégorie de besoin, un tableau
Source / À quoi ça sert / Quand l'utiliser, des encadrés d'astuces, la
méthode en trois étapes et les favoris à garder.

Usage :
    python3 pdfgen/build_sources_veille.py

Sortie personnalisable avec :
    SOURCES_OUT=/chemin/Sources_veille_technologique.pdf
"""
from __future__ import annotations

import os
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("SOURCES_OUT", HERE / "Sources_veille_technologique.pdf"))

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
GOLD = colors.HexColor("#D9A33A")
GOLD_BG = colors.HexColor("#FDF6E7")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
CARD_BG = colors.HexColor("#F4F8FC")
CARD_BORDER = colors.HexColor("#9DC3E6")
RED = colors.HexColor("#B23A3A")
RED_BG = colors.HexColor("#FBECEC")
GREEN = colors.HexColor("#4E7B3A")
WHITE = colors.white

PAGE_W, PAGE_H = A4
ML = MR = 46
CW = PAGE_W - ML - MR
BOTTOM = 46
HEADER = "Sources fiables — veille technologique"

SECTIONS = [
    {
        "titre": "1 · COMPOSANTS ÉLECTRONIQUES (datasheets, prix, disponibilité)",
        "lignes": [
            ("Farnell (farnell.com)", "Datasheets, prix, stock en temps réel",
             "Choisir un composant (moteur, capteur, transistor)"),
            ("RS Components (rs-online.com)", "Fiches techniques + alternatives",
             "Comparer 2-3 composants similaires"),
            ("Mouser (mouser.fr)", "Catalogue immense, filtres précis",
             "Trouver un composant très spécifique"),
            ("Digi-Key (digikey.fr)", "Moteur de recherche par paramètres",
             "Filtrer par tension, courant, bruit, prix"),
            ("Conrad (conrad.fr)", "Grand public, livraison rapide",
             "Prototypage rapide en classe"),
        ],
        "note": ("Astuce prépa", "À l'oral, cite « J'ai comparé les datasheets sur Farnell et Mouser » : "
                              "cela montre une démarche rigoureuse.", "astuce"),
    },
    {
        "titre": "2 · BASES DE BREVETS (état de l'art, innovation)",
        "lignes": [
            ("INPI (bases-brevets.inpi.fr)", "Brevets français",
             "Vérifier si une solution existe déjà en France"),
            ("Espacenet (worldwide.espacenet.com)", "Brevets mondiaux (gratuit)",
             "Recherche internationale, état de l'art"),
            ("Google Patents (patents.google.com)", "Recherche rapide en langage naturel",
             "Première exploration d'un concept"),
            ("WIPO PATENTSCOPE (patentscope.wipo.int)", "Brevets internationaux PCT",
             "Projets à dimension internationale"),
        ],
        "note": ("À retenir", "Un brevet récent (moins de 5 ans) = technologie d'actualité. "
                             "Un brevet ancien = solution éprouvée.", "astuce"),
    },
    {
        "titre": "3 · NORMES ET RÉFÉRENCES TECHNIQUES",
        "lignes": [
            ("AFNOR (afnor.org)", "Normes françaises (NF)",
             "Vérifier les exigences légales (bruit, sécurité)"),
            ("ISO (iso.org)", "Normes internationales",
             "Projets avec dimension internationale"),
            ("Techniques de l'Ingénieur (techniques-ingenieur.fr)", "Articles d'ingénierie de référence",
             "Comprendre un principe physique en profondeur"),
            ("IEEE Xplore (ieeexplore.ieee.org)", "Publications scientifiques",
             "Recherches avancées, capteurs, traitement du signal"),
        ],
        "note": ("Attention", "Techniques de l'Ingénieur et IEEE sont souvent payants : passe par le CDI "
                             "de ton lycée ou la BNF pour y accéder gratuitement.", "attention"),
    },
    {
        "titre": "4 · REVUES TECHNIQUES ET SCIENTIFIQUES",
        "lignes": [
            ("Sciences et Avenir", "Vulgarisation de qualité", "Première approche d'un sujet"),
            ("Pour la Science", "Articles scientifiques accessibles", "Comprendre les enjeux"),
            ("L'Usine Nouvelle", "Industrie, tendances", "Veille sectorielle"),
            ("Futura Sciences", "Tech, énergie, environnement", "Idées de projets"),
            ("Make: Magazine (makezine.com)", "Maker, DIY, prototypes", "Inspiration pour le prototypage"),
        ],
    },
    {
        "titre": "5 · SITES ACADÉMIQUES ET RECHERCHE",
        "lignes": [
            ("arXiv (arxiv.org)", "Preprints scientifiques (gratuit)",
             "État de l'art en IA, électronique, physique"),
            ("HAL (hal.science)", "Publications de chercheurs français", "Recherches francophones"),
            ("Google Scholar (scholar.google.com)", "Moteur de recherche académique",
             "Trouver des articles sur un sujet précis"),
            ("ResearchGate (researchgate.net)", "Réseau de chercheurs",
             "Contacter des auteurs, demander des articles"),
        ],
    },
    {
        "titre": "6 · TENDANCES MARCHÉ ET VEILLE CONCURRENTIELLE",
        "lignes": [
            ("CES (Consumer Electronics Show)", "Salon tech mondial (janvier, Las Vegas)", "Tendances 2-3 ans"),
            ("Maker Faire", "Salon des makers", "Projets open source, communauté"),
            ("Sites constructeurs (Dyson, Xiaomi, Philips)", "Produits concurrents",
             "Benchmark, analyse concurrentielle"),
            ("Statista (statista.com)", "Chiffres et études de marché", "Justifier un choix par des données"),
            ("Gartner / IDC", "Rapports sectoriels", "Tendances long terme"),
        ],
    },
    {
        "titre": "7 · SPÉCIAL MOTEURS",
        "lignes": [
            ("Maxon (maxongroup.fr)", "Moteurs haute précision (datasheets excellents)"),
            ("Faulhaber (faulhaber.com)", "Micromoteurs, datasheets détaillés"),
            ("Pololu (pololu.com)", "Moteurs pour robots/makers, comparatifs"),
            ("Adafruit (adafruit.com)", "Moteurs + tutoriels Arduino/ESP32"),
        ],
    },
    {
        "titre": "8 · SPÉCIAL CAPTEURS",
        "lignes": [
            ("Adafruit Learning System", "Tutoriels capteurs + code Arduino"),
            ("SparkFun (sparkfun.com)", "Capteurs + documentation"),
            ("Arduino Reference (arduino.cc/reference)", "Bibliothèques officielles"),
            ("Espressif Docs (docs.espressif.com)", "Documentation ESP32/ESP8266"),
        ],
    },
    {
        "titre": "9 · COMMUNAUTÉS MAKERS ET OPEN SOURCE",
        "lignes": [
            ("Instructables (instructables.com)", "Tutoriels pas-à-pas"),
            ("Hackaday (hackaday.com)", "Projets innovants, veille maker"),
            ("GitHub (github.com)", "Code open source, bibliothèques"),
            ("Reddit r/arduino, r/esp32", "Retours d'expérience, dépannage"),
            ("Thingiverse (thingiverse.com)", "Fichiers STL gratuits (hélices, boîtiers)"),
        ],
    },
]

ETAPES = [
    ("1", "Je définis ma question précise", "Exemple : « Quel capteur de température I2C pour ESP32 ? »"),
    ("2", "Je consulte 2 sources de catégories différentes",
     "Exemple : datasheet sur Mouser + tutoriel sur Adafruit"),
    ("3", "Je recoupe l'information",
     "Si les deux sources disent la même chose, c'est fiable."),
]

FAVORIS = [
    ("Farnell", "composants : datasheets, prix, stock"),
    ("Espacenet", "brevets : état de l'art mondial"),
    ("Google Scholar", "articles scientifiques"),
    ("Adafruit", "capteurs + tutoriels"),
    ("Hackaday", "inspiration et veille maker"),
]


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


class FicheRenderer:
    def __init__(self, output: Path):
        self.c = canvas.Canvas(str(output), pagesize=A4)
        self.c.setTitle("Sources fiables — veille technologique")
        self.c.setAuthor("Recueil technique")
        self.page_no = 0
        self.y = PAGE_H

    # ---------------------------------------------------------- pages
    def footer(self) -> None:
        self.c.setStrokeColor(GOLD)
        self.c.setLineWidth(0.8)
        self.c.line(ML, 31, PAGE_W - MR, 31)
        self.c.setFont("Inter", 7.5)
        self.c.setFillColor(GRAY)
        self.c.drawCentredString(PAGE_W / 2, 19, str(self.page_no))

    def start_page(self, first: bool = False) -> None:
        if self.page_no:
            self.footer()
            self.c.showPage()
        self.page_no += 1
        if first:
            self.c.setFillColor(TEAL_DARK)
            self.c.rect(0, PAGE_H - 128, PAGE_W, 128, fill=1, stroke=0)
            self.c.setFillColor(GOLD)
            self.c.rect(ML, PAGE_H - 52, 74, 4, fill=1, stroke=0)
            self.c.setFillColor(WHITE)
            self.c.setFont("Inter-Bold", 23)
            self.c.drawString(ML, PAGE_H - 88, "SOURCES FIABLES")
            self.c.setFont("Inter-SemiBold", 13)
            self.c.setFillColor(colors.HexColor("#D7E7E5"))
            self.c.drawString(ML, PAGE_H - 110, "Veille technologique — à garder toujours sous la main")
            self.y = PAGE_H - 152
        else:
            self.c.setFont("Inter", 7.2)
            self.c.setFillColor(GRAY)
            self.c.drawString(ML, PAGE_H - 28, HEADER)
            self.c.setStrokeColor(CARD_BORDER)
            self.c.setLineWidth(0.55)
            self.c.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)
            self.y = PAGE_H - 56

    def finish(self) -> None:
        self.footer()
        self.c.save()

    # ---------------------------------------------------------- blocs
    def paragraph(self, text: str, font: str = "Inter", size: float = 9.1,
                  leading: float = 12.7, color=INK, space_after: float = 6) -> None:
        lines = wrap_text(text, font, size, CW)
        if self.y - len(lines) * leading < BOTTOM:
            self.start_page()
        self.c.setFont(font, size)
        self.c.setFillColor(color)
        for line in lines:
            self.y -= leading
            self.c.drawString(ML, self.y, line)
        self.y -= space_after

    def band(self, title: str) -> None:
        lines = wrap_text(title, "Inter-Bold", 11.5, CW - 28)
        height = len(lines) * 15 + 14
        needed = height + 16 + 34
        if self.y - needed < BOTTOM:
            self.start_page()
        self.c.setFillColor(TEAL_DARK)
        self.c.roundRect(ML, self.y - height, CW, height, 4, fill=1, stroke=0)
        self.c.setFillColor(GOLD)
        self.c.rect(ML, self.y - height, 5, height, fill=1, stroke=0)
        self.c.setFillColor(WHITE)
        self.c.setFont("Inter-Bold", 11.5)
        y = self.y - 17
        for line in lines:
            self.c.drawString(ML + 14, y, line)
            y -= 15
        self.y -= height + 8

    def row_height(self, cells: list[str], widths: list[float]) -> float:
        height = 0
        for i, (cell, width) in enumerate(zip(cells, widths)):
            font = "Inter-SemiBold" if i == 0 else "Inter"
            height = max(height, len(wrap_text(cell, font, 8.4, width - 10)) * 10.8)
        return height + 9

    def table(self, rows: list[tuple], three_cols: bool) -> None:
        if three_cols:
            widths = [CW * 0.36, CW * 0.32, CW * 0.32]
            headers = ["Source", "À quoi ça sert", "Quand l'utiliser"]
        else:
            widths = [CW * 0.36, CW * 0.64]
            headers = ["Source", "À quoi ça sert"]
        if self.y - (16 + self.row_height(list(rows[0]), widths)) < BOTTOM:
            self.start_page()
        x_positions = [ML]
        for width in widths[:-1]:
            x_positions.append(x_positions[-1] + width)
        self.c.setFillColor(TEAL)
        self.c.rect(ML, self.y - 16, CW, 16, fill=1, stroke=0)
        self.c.setFillColor(WHITE)
        self.c.setFont("Inter-Bold", 8.4)
        for x, width, header in zip(x_positions, widths, headers):
            self.c.drawString(x + 5, self.y - 11.5, header)
        self.y -= 16
        for index, row in enumerate(rows):
            cells = list(row)
            if not three_cols and len(cells) == 2:
                pass
            height = self.row_height(cells, widths)
            self.c.setFillColor(CARD_BG if index % 2 == 0 else WHITE)
            self.c.rect(ML, self.y - height, CW, height, fill=1, stroke=0)
            self.c.setStrokeColor(CARD_BORDER)
            self.c.setLineWidth(0.4)
            self.c.line(ML, self.y - height, ML + CW, self.y - height)
            for cell, x, width in zip(cells, x_positions, widths):
                font = "Inter-SemiBold" if x == ML else "Inter"
                self.c.setFont(font, 8.4)
                self.c.setFillColor(TEAL_DARK if x == ML else INK)
                lines = wrap_text(cell, font, 8.4, width - 10)
                ty = self.y - 6.5
                for line in lines:
                    self.c.drawString(x + 5, ty - 8.4 + 2, line)
                    ty -= 10.8
            self.y -= height
        self.y -= 10

    def note(self, label: str, text: str, kind: str) -> None:
        font = "Inter-Italic"
        full = f"{label} : {text}"
        lines = wrap_text(full, font, 8.6, CW - 24)
        height = len(lines) * 11.4 + 12
        if self.y - height < BOTTOM:
            self.start_page()
        bg = GOLD_BG if kind == "astuce" else RED_BG
        edge = GOLD if kind == "astuce" else RED
        self.c.setFillColor(bg)
        self.c.setStrokeColor(edge)
        self.c.setLineWidth(0.7)
        self.c.roundRect(ML, self.y - height, CW, height, 4, fill=1, stroke=1)
        self.c.setFillColor(edge)
        self.c.rect(ML, self.y - height, 3.5, height, fill=1, stroke=0)
        self.c.setFont(font, 8.6)
        self.c.setFillColor(INK)
        y = self.y - 8
        for line in lines:
            self.c.drawString(ML + 12, y - 8.6 + 2, line)
            y -= 11.4
        self.y -= height + 12

    def etapes(self) -> None:
        self.band("MÉTHODE EN 3 ÉTAPES QUAND J'AI UN BESOIN")
        for number, titre, detail in ETAPES:
            lines = wrap_text(f"{titre} — {detail}", "Inter", 9.0, CW - 56)
            height = len(lines) * 12.2 + 12
            if self.y - height < BOTTOM:
                self.start_page()
            self.c.setFillColor(CARD_BG)
            self.c.setStrokeColor(CARD_BORDER)
            self.c.setLineWidth(0.6)
            self.c.roundRect(ML, self.y - height, CW, height, 4, fill=1, stroke=1)
            self.c.setFillColor(GOLD)
            self.c.circle(ML + 18, self.y - height / 2, 9, fill=1, stroke=0)
            self.c.setFillColor(WHITE)
            self.c.setFont("Inter-Bold", 10)
            self.c.drawCentredString(ML + 18, self.y - height / 2 - 3.5, number)
            self.c.setFillColor(INK)
            self.c.setFont("Inter", 9.0)
            y = self.y - 7
            for line in lines:
                self.c.drawString(ML + 36, y - 9 + 2, line)
                y -= 12.2
            self.y -= height + 7
        self.y -= 6

    def favoris(self) -> None:
        self.band("TOP 5 — SOURCES À METTRE EN FAVORIS ABSOLUMENT")
        for index, (nom, usage) in enumerate(FAVORIS, 1):
            height = 22
            if self.y - height < BOTTOM:
                self.start_page()
            self.c.setFillColor(GOLD_BG if index % 2 else CARD_BG)
            self.c.rect(ML, self.y - height, CW, height, fill=1, stroke=0)
            self.c.setFillColor(GOLD)
            self.c.setFont("Inter-Bold", 10.5)
            self.c.drawString(ML + 8, self.y - 15, f"{index}.")
            self.c.setFillColor(TEAL_DARK)
            self.c.setFont("Inter-Bold", 9.4)
            self.c.drawString(ML + 26, self.y - 15, nom)
            self.c.setFillColor(GRAY)
            self.c.setFont("Inter", 9.0)
            self.c.drawString(ML + 26 + pdfmetrics.stringWidth(nom, "Inter-Bold", 9.4) + 8,
                              self.y - 15, f"→ {usage}")
            self.y -= height
        self.y -= 8
        self.paragraph("Si tu ne dois en garder que cinq, ce sont elles. Imprime cette fiche ou "
                       "mets-la en favoris.", "Inter-Italic", 8.6, 11.4, GRAY)

    def build(self) -> None:
        self.start_page(first=True)
        self.paragraph("Liste organisée par type de besoin, avec les meilleures sources à consulter "
                       "en priorité. Chaque tableau indique la source, à quoi elle sert et quand "
                       "l'utiliser.", "Inter", 9.4, 13.2, GRAY, space_after=12)
        for section in SECTIONS:
            self.band(section["titre"])
            trois_colonnes = all(len(ligne) == 3 for ligne in section["lignes"])
            self.table(section["lignes"], trois_colonnes)
            if "note" in section:
                label, texte, kind = section["note"]
                self.note(label, texte, kind)
        self.etapes()
        self.favoris()
        self.finish()


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    renderer = FicheRenderer(OUT)
    renderer.build()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {renderer.page_no}")


if __name__ == "__main__":
    main()
