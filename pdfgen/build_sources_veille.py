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
        render_partie1(self)
        render_partie2(self)
        self.finish()


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    renderer = FicheRenderer(OUT)
    renderer.build()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {renderer.page_no}")




# ---------------------------------------------------------- formules mathématiques
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.utils import ImageReader

FIG_DIR = HERE / "assets" / "sources_veille"
FORMULA_DPI = 220


def formula_image(tex: str, name: str):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    path = FIG_DIR / f"{name}.png"
    if not path.exists():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=14, color="#24221D")
        fig.savefig(path, dpi=FORMULA_DPI, bbox_inches="tight", pad_inches=0.04)
        plt.close(fig)
    return ImageReader(str(path))


def formula_size(image, max_width: float):
    w, h = image.getSize()
    width = w * 72 / FORMULA_DPI
    height = h * 72 / FORMULA_DPI
    if width > max_width:
        ratio = max_width / width
        width *= ratio
        height *= ratio
    return width, height


def formula_height(tex: str, name: str, max_width: float) -> float:
    _, height = formula_size(formula_image(tex, name), max_width)
    return height + 5


def draw_formula(renderer, tex: str, name: str, max_width: float, x: float | None = None) -> None:
    image = formula_image(tex, name)
    if x is None:
        x = ML
        max_width = CW
    width, height = formula_size(image, max_width)
    if renderer.y - height < BOTTOM:
        renderer.start_page()
    renderer.c.drawImage(image, x + (max_width - width) / 2, renderer.y - height,
                         width=width, height=height)
    renderer.y -= height + 5


QUESTIONS = [
    {
        "titre": "1 · Optimisation de la Matrice de Décision (aide au choix)",
        "blocs": [
            ("texte", "Contexte : Tu as identifié 3 solutions techniques (moteurs A, B, C) lors de ta "
                      "veille. Tu dois justifier ton choix."),
            ("label", "Notations"),
            ("formule", r"$S_j\ \mathrm{solution}\quad (j \in \{A,B,C\}) \qquad n\ \mathrm{nombre\ de\ critères}$", "q1_n1"),
            ("formule", r"$p_i\ \mathrm{poids\ du\ critère}\ i \qquad \sum_i p_i = 1$", "q1_n2"),
            ("formule", r"$n_{j,i}\ \mathrm{note\ de\ la\ solution}\ j\ \mathrm{pour\ le\ critère}\ i$", "q1_n3"),
            ("label", "Question"),
            ("texte", "Calculez le score global de chaque solution. Si le poids du critère « Bruit » "
                      "augmente de 20 % au détriment de celui du critère « Prix », la solution "
                      "optimale change-t-elle ?"),
            ("label", "Formule à utiliser"),
            ("formule", r"$N_j = \sum_{i=1}^{n} \left(p_i \times n_{j,i}\right)$", "q1_f"),
        ],
    },
    {
        "titre": "2 · Analyse de Sensibilité d'un Écart (validation d'exigence)",
        "blocs": [
            ("texte", "Contexte : Ta veille t'a donné une valeur théorique pour un capteur, mais tes "
                      "mesures sur le prototype diffèrent."),
            ("label", "Notations"),
            ("formule", r"$\Delta = x_{mes} - x_{th} \qquad e = \frac{|\Delta|}{x_{th}} \times 100$", "q2_n"),
            ("label", "Question"),
            ("texte", "L'exigence 1.2 impose une vitesse d'air de 1,5 m/s. Si la mesure donne 1,35 m/s, "
                      "l'écart relatif est-il acceptable si le cahier des charges tolère une marge "
                      "d'erreur de 10 % ?"),
            ("label", "Formule à utiliser"),
            ("formule", r"$e = \frac{|1{,}35 - 1{,}5|}{1{,}5} \times 100 = 10\ \%$", "q2_f"),
            ("texte", "C'est la limite exacte : acceptable mais à surveiller."),
        ],
    },
    {
        "titre": "3 · Fiabilité de l'Information (probabilités croisées)",
        "blocs": [
            ("texte", "Contexte : Tu trouves une information technique sur un forum (fiabilité estimée "
                      "à 0,4) et la même information dans une datasheet constructeur (fiabilité 0,95)."),
            ("label", "Notations"),
            ("formule", r"$P_1 = 0{,}4\ \mathrm{(forum)} \qquad P_2 = 0{,}95\ \mathrm{(datasheet\ constructeur)}$", "q3_n"),
            ("label", "Question"),
            ("texte", "Quelle est la probabilité que l'information soit correcte si l'on considère "
                      "qu'elle est validée dès qu'au moins une des deux sources est fiable ?"),
            ("label", "Formule à utiliser (probabilité de l'union)"),
            ("formule", r"$P_{vrai} = 1 - (1 - P_1)(1 - P_2)$", "q3_f1"),
            ("formule", r"$= 1 - (0{,}6 \times 0{,}05) = 1 - 0{,}03 = 0{,}97$", "q3_f2"),
            ("texte", "soit 97 % de confiance."),
        ],
    },
    {
        "titre": "4 · Optimisation du Temps de Veille (recherche opérationnelle)",
        "blocs": [
            ("texte", "Contexte : Tu as un temps limité de 4 h pour ta veille. Consulter une source "
                      "prend 20 min et l analyser 40 min."),
            ("label", "Notations"),
            ("formule", r"$T_{max} = 4\ \mathrm{h} \qquad t_c = 20\ \mathrm{min} \qquad t_a = 40\ \mathrm{min} \qquad Q = k \cdot x_a$", "q4_n"),
            ("label", "Question"),
            ("texte", "Si la qualité de ta veille est proportionnelle au nombre de sources analysées, "
                      "quel est le nombre maximal de sources à collecter et à analyser pour maximiser "
                      "la qualité sous la contrainte de temps ?"),
            ("label", "Formule à utiliser (contrainte linéaire)"),
            ("formule", r"$t_c \cdot x_c + t_a \cdot x_a \leq T_{max} \;\Rightarrow\; 20\,x_c + 40\,x_a \leq 240$", "q4_f1"),
            ("formule", r"$x_c = x_a \;\Rightarrow\; 60\,x_a \leq 240 \;\Rightarrow\; x_a = 4$", "q4_f2"),
            ("texte", "Soit 4 sources analysées (et 4 collectées) pour maximiser la qualité de la veille."),
        ],
    },
]


def question_height(question: dict, width: float) -> float:
    total = 22
    total += len(wrap_text(question["titre"], "Inter-Bold", 10.8, width)) * 13.5 + 6
    for bloc in question["blocs"]:
        kind, content = bloc[0], bloc[1]
        name = bloc[2] if len(bloc) > 2 else ""
        if kind == "label":
            total += 16
        elif kind == "texte":
            total += len(wrap_text(content, "Inter", 8.8, width)) * 11.8 + 4
        elif kind == "formule":
            total += formula_height(content, name, width)
    return total


def render_question(renderer, question: dict) -> None:
    width = CW - 34
    height = question_height(question, width)
    full = PAGE_H - 56 - BOTTOM
    if height <= full and renderer.y - height < BOTTOM:
        renderer.start_page()
    c = renderer.c
    card = height <= full
    if card:
        top = renderer.y
        bottom = top - height
        c.setFillColor(CARD_BG)
        c.setStrokeColor(CARD_BORDER)
        c.setLineWidth(0.65)
        c.roundRect(ML, bottom, CW, height, 4, fill=1, stroke=1)
        c.setFillColor(TEAL)
        c.rect(ML, bottom, 3.5, height, fill=1, stroke=0)
        renderer.y = top - 10
    x = ML + 16
    c.setFillColor(TEAL_DARK)
    c.setFont("Inter-Bold", 10.8)
    for line in wrap_text(question["titre"], "Inter-Bold", 10.8, width):
        renderer.y -= 13.5
        c.drawString(x, renderer.y, line)
    renderer.y -= 6
    for bloc in question["blocs"]:
        kind, content = bloc[0], bloc[1]
        name = bloc[2] if len(bloc) > 2 else ""
        if kind == "label":
            renderer.y -= 3
            c.setFont("Inter-Bold", 8.8)
            c.setFillColor(TEAL)
            c.drawString(x, renderer.y - 8.8, content + " :")
            renderer.y -= 16
        elif kind == "texte":
            c.setFont("Inter", 8.8)
            c.setFillColor(INK)
            for line in wrap_text(content, "Inter", 8.8, width):
                renderer.y -= 11.8
                c.drawString(x, renderer.y, line)
            renderer.y -= 4
        elif kind == "formule":
            draw_formula(renderer, content, name, width, x)
    if card:
        renderer.y = bottom - 12
    else:
        renderer.y -= 8


def render_partie1(renderer) -> None:
    renderer.start_page()
    renderer.band("PARTIE 1 · QUESTIONS DE RÉFÉRENCE (notations mathématiques)")
    renderer.paragraph("La veille technologique produit des données brutes, mais c'est l'évaluation "
                       "mathématique de ces données qui permet de prendre une décision d'ingénieur. "
                       "Voici 4 questions types pour structurer ton analyse.",
                       "Inter", 9.2, 12.6, GRAY, space_after=10)
    for question in QUESTIONS:
        render_question(renderer, question)


PILIERS = [
    ("1", "L'Anticipation plutôt que la Réaction (le Radar)",
     "La première vertu de la veille est de projeter l'ingénieur dans le futur. Il ne s'agit pas "
     "seulement de résoudre le problème d'aujourd'hui, mais de comprendre les tendances de demain. "
     "L'ingénieur ne subit pas l'obsolescence : il la prédit. En analysant les brevets (via l'INPI "
     "ou Espacenet) et les publications scientifiques, il identifie les technologies émergentes "
     "avant qu'elles ne deviennent des standards. C'est ce qui permet de passer d'une innovation "
     "incrémentale (améliorer une batterie) à une innovation de rupture (changer de principe physique)."),
    ("2", "La Réduction de l'Incertitude et du Risque (le Bouclier)",
     "Innover, c'est prendre des risques, et la veille est l'outil qui permet de les réduire. Sa "
     "philosophie est celle de l'humilité intellectuelle : « ne pas réinventer la roue ». En "
     "s'appuyant sur l'existant (l'état de l'art), l'ingénieur évite les erreurs déjà commises par "
     "d'autres. Elle transforme l'inconnu en connu : chaque datasheet consultée, chaque norme "
     "(ISO/AFNOR) vérifiée est une brique qui solidifie le projet et rend les choix techniques "
     "(comme un moteur 5 V) rationnels, documentés et défendables."),
    ("3", "L'Amélioration Continue et Itérative (le Moteur)",
     "La philosophie de la veille est cyclique et itérative (Cibler → Collecter → Analyser → Diffuser "
     "→ Exploiter). Elle ne s'arrête jamais : chaque décision d'ingénierie (Exploiter) fait naître de "
     "nouvelles contraintes, qui exigent à leur tour de nouvelles informations (Cibler). C'est le "
     "pendant informationnel de la roue de Deming (PDCA). Tant que le produit n'est pas en fin de vie, "
     "la veille continue pour l'améliorer, le fiabiliser ou l'adapter."),
]


def render_pilier(renderer, number: str, titre: str, texte: str) -> None:
    width = CW - 56
    titre_lines = wrap_text(titre, "Inter-Bold", 10.6, width)
    texte_lines = wrap_text(texte, "Inter", 9.0, width)
    height = len(titre_lines) * 13.5 + 4 + len(texte_lines) * 12.2 + 16
    if renderer.y - height < BOTTOM:
        renderer.start_page()
    c = renderer.c
    top = renderer.y
    c.setFillColor(GOLD)
    c.circle(ML + 12, top - 12, 9, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Inter-Bold", 10)
    c.drawCentredString(ML + 12, top - 15.5, number)
    c.setFillColor(TEAL_DARK)
    c.setFont("Inter-Bold", 10.6)
    y = top
    for line in titre_lines:
        y -= 13.5
        c.drawString(ML + 32, y, line)
    y -= 4
    c.setFillColor(INK)
    c.setFont("Inter", 9.0)
    for line in texte_lines:
        y -= 12.2
        c.drawString(ML + 32, y, line)
    renderer.y = top - height - 8


def render_partie2(renderer) -> None:
    renderer.start_page()
    renderer.band("PARTIE 2 · LA PHILOSOPHIE GLOBALE DE LA VEILLE TECHNOLOGIQUE")
    renderer.paragraph("L'Intelligence Stratégique au service de l'Innovation",
                       "Inter-Bold", 13, 16, TEAL_DARK, space_after=8)
    renderer.paragraph("La veille technologique n'est pas une simple « recherche sur Internet ». C'est "
                       "une démarche d'intelligence stratégique continue qui constitue le fondement de "
                       "la culture de l'ingénieur. Sa philosophie repose sur trois piliers fondamentaux :",
                       "Inter", 9.2, 12.6, INK, space_after=10)
    for number, titre, texte in PILIERS:
        render_pilier(renderer, number, titre, texte)
    resume = ("La veille technologique est le passage obligé de la donnée brute à la décision éclairée. "
              "Elle différencie le bricoleur (qui agit par intuition et tâtonnement) de l'ingénieur "
              "(qui agit par preuve, analyse et anticipation). Pour un futur étudiant en MPSI, "
              "maîtriser la veille, c'est accepter que la connaissance n'est jamais figée : "
              "l'excellence technique naît de la curiosité méthodique.")
    lines = wrap_text(resume, "Inter-Italic", 9.2, CW - 28)
    height = len(lines) * 12.4 + 32
    if renderer.y - height < BOTTOM:
        renderer.start_page()
    c = renderer.c
    c.setFillColor(GOLD_BG)
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.roundRect(ML, renderer.y - height, CW, height, 4, fill=1, stroke=1)
    c.setFillColor(TEAL_DARK)
    c.setFont("Inter-Bold", 10)
    c.drawString(ML + 14, renderer.y - 18, "En résumé")
    c.setFont("Inter-Italic", 9.2)
    c.setFillColor(INK)
    y = renderer.y - 30
    for line in lines:
        c.drawString(ML + 14, y - 9.2, line)
        y -= 12.4
    renderer.y -= height + 10


if __name__ == "__main__":
    main()
