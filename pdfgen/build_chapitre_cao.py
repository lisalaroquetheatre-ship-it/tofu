#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fiche « Chapitre 2 — Représentation, CAO 3D & chaîne numérique ».

Meme charte que la fiche Sources fiables (build_sources_veille.py) : polices
Inter, palette teal/or, bandes de sections, tableaux et encadres. Les schemas
sont dessines en matplotlib ; les schemas du recueil (chaîne CAO, impression
3D, calcul de masse) sont reutilises depuis assets/texte_ingenierie.

Usage :
    python3 pdfgen/build_chapitre_cao.py

Sortie personnalisable avec :
    CAO_OUT=/chemin/Chapitre_2_CAO_3D.pdf
"""
import os
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Rectangle
from reportlab.lib.utils import ImageReader

import figs_texte_ingenierie as FT
import build_sources_veille as _bv
from build_sources_veille import (FicheRenderer, wrap_text, ML, MR, CW, PAGE_W, PAGE_H, BOTTOM,
                                  TEAL_DARK, TEAL, GOLD, GOLD_BG, INK, GRAY, CARD_BG,
                                  CARD_BORDER, RED, RED_BG, GREEN, WHITE, HERE,
                                  formula_image, draw_formula)

_bv.HEADER = "Chapitre 2 — Représentation, CAO 3D & chaîne numérique"

OUT = Path(os.environ.get("CAO_OUT", HERE / "Chapitre_2_CAO_3D.pdf"))
FIG_DIR = HERE / "assets" / "chapitre_cao"

TEAL_MID = "#2E6261"
BLUE = "#2E75B6"
ORANGE = "#C55A11"
LIGHT = "#EAF1F8"

LOGICIELS_GRATUITS = [
    ("Autodesk Fusion 360", "autodesk.com/products/fusion-360",
     "Le plus complet (CAO + simulation + fabrication) · licence éducative gratuite"),
    ("Onshape", "onshape.com",
     "100 % en ligne dans le navigateur, créé par les fondateurs de SolidWorks · "
     "idéal pour le travail collaboratif · gratuit pour les projets publics"),
    ("FreeCAD", "freecad.org",
     "Le seul logiciel 100 % open source et totalement gratuit, sans licence"),
]

LOGICIELS_PAYANTS = [
    ("SolidWorks (Dassault Systèmes)", "solidworks.com", "Le standard absolu en France"),
    ("CATIA (Dassault Systèmes)", "3ds.com", "Le haut de gamme pour l'aéronautique et l'automobile"),
    ("Inventor (Autodesk)", "autodesk.com/products/inventor", "Le concurrent direct de SolidWorks"),
]

ETAPE_1 = [
    "Créer une esquisse : cliquer sur « Créer une esquisse » et sélectionner un plan de base (ex : Plan XY).",
    "Tracer le profil : utiliser les outils « Ligne », « Rectangle » ou « Cercle » pour dessiner la forme brute.",
    "Appliquer les contraintes géométriques : Horizontal, Vertical, Parallèle, Tangent, Coïncident — "
    "cela bloque les degrés de liberté.",
    "Coter l'esquisse : utiliser l'outil « Cote » pour donner les valeurs exactes (ex : 80 mm, 25 mm, Ø18 mm).",
    "Valider : l'esquisse doit devenir noire (totalement contrainte). Si elle est bleue, il manque des cotes.",
]

ETAPE_2 = [
    ("Extrusion (ajout de matière)",
     "Cliquer sur « Extruder », sélectionner le profil 2D fermé, entrer la distance d'extrusion "
     "(ex : 20 mm) et valider pour créer le corps 3D brut."),
    ("Perçage (enlèvement de matière)",
     "Cliquer sur « Trou » (ou refaire une extrusion en mode « Couper »), sélectionner la face "
     "supérieure, positionner le centre du trou avec le diamètre (ex : Ø18 mm) et régler la profondeur "
     "sur « À travers tout »."),
]

ETAPE_3 = [
    "Aller dans « Fichier » > « Exporter » ou « Fabrication » > « Impression 3D » et choisir le format STL.",
    "Action du logiciel : il convertit les courbes vectorielles parfaites en un maillage de triangles "
    "(facettes), le format compris par les machines.",
]

ETAPE_4 = [
    "Importer le fichier STL dans le logiciel trancheur (type Cura ou PrusaSlicer).",
    "Régler les paramètres : hauteur de couche, largeur de cordon et vitesse.",
    "Cliquer sur « Trancher » (Slice) : le logiciel génère le G-Code (les coordonnées machine).",
    "Envoyer le G-Code sur l'imprimante FDM via carte SD ou USB.",
    "Sur la machine : l'imprimante dépose le fil fondu couche par couche sur le plateau chauffant "
    "pour créer la pièce volumique.",
]

ETAPE_5 = [
    ("Sur l'ordinateur (pour obtenir V)",
     "Faire un clic droit sur le corps 3D > « Propriétés physiques » ou « Inspecter », assigner le "
     "matériau (ex : PLA) : le logiciel affiche le volume exact de la pièce."),
    ("Sur papier (pour calculer la masse)",
     "Utiliser les formules du cours pour valider la masse et vérifier la faisabilité du projet "
     "(ex : autonomie de la batterie)."),
]

UNITES = [
    ("Masse", "kg", "kilogrammes"),
    ("Masse volumique", "kg/m³", "ex : PLA = 1240 kg/m³"),
    ("Volume", "m³", "attention : le logiciel donne souvent le volume en mm³ — diviser par un milliard pour passer en m³"),
]


# ---------------------------------------------------------- figures matplotlib
def iso_box(ax, x, y, w=1.5, h=1.0, d=0.5, hole=False):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="#D7E7E5", edgecolor=FT.TEAL_DARK, lw=1.3, zorder=4))
    ax.add_patch(plt.Polygon([[x, y + h], [x + d, y + h + d], [x + w + d, y + h + d], [x + w, y + h]],
                             closed=True, facecolor=LIGHT, edgecolor=FT.TEAL_DARK, lw=1.3, zorder=4))
    ax.add_patch(plt.Polygon([[x + w, y], [x + w + d, y + d], [x + w + d, y + h + d], [x + w, y + h]],
                             closed=True, facecolor="#B9D4D2", edgecolor=FT.TEAL_DARK, lw=1.3, zorder=4))
    if hole:
        ax.add_patch(Ellipse((x + w / 2 + d / 2, y + h + d / 2), 0.55, 0.28,
                             facecolor="white", edgecolor=FT.TEAL_DARK, lw=1.2, zorder=5))


def profil_l(ax, dx=0.0, dy=0.0, scale=1.0, cotes=False):
    pts = [(-1.6, -1.8), (1.6, -1.8), (1.6, -0.8), (-0.4, -0.8), (-0.4, 1.4), (-1.6, 1.4)]
    poly = [(dx + x * scale, dy + y * scale) for x, y in pts]
    ax.add_patch(plt.Polygon(poly, closed=True, facecolor=LIGHT, edgecolor=FT.TEAL_DARK,
                             lw=1.8, zorder=4))
    ax.add_patch(Circle((dx - 1.0 * scale, dy + 0.6 * scale), 0.36 * scale,
                        facecolor="white", edgecolor=FT.TEAL_DARK, lw=1.3, zorder=5))
    if cotes:
        FT.cote(ax, (dx - 1.6 * scale, dy - 2.15 * scale), (dx + 1.6 * scale, dy - 2.15 * scale),
                "80 mm", lo=(0, -0.28))
        FT.cote(ax, (dx + 1.95 * scale, dy - 1.8 * scale), (dx + 1.95 * scale, dy - 0.8 * scale),
                "25", lo=(0.35, 0))
        FT.cote(ax, (dx - 2.0 * scale, dy - 1.8 * scale), (dx - 2.0 * scale, dy + 1.4 * scale),
                "80", lo=(-0.35, 0))
        ax.text(dx - 1.0 * scale, dy + 0.6 * scale + 0.62 * scale, "Ø18 mm",
                fontsize=9, color=FT.TEAL_DARK, ha="center")
    return poly


def fig_esquisse():
    fig, ax = FT.diagram(9.6, 4.8, (-5.4, 5.4), (-2.9, 2.9))
    profil_l(ax, dx=-2.4, dy=0.1, cotes=True)
    ax.text(-2.4, 2.35, "Esquisse contrainte 2D", fontsize=11, color=FT.TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-2.4, -2.65, "profil vectoriel · totalement contrainte (noire)",
            fontsize=8.6, color=FT.GRAY, ha="center", style="italic")
    FT.side_text(ax, 1.4, 1.9, [
        "Vectoriel : équations mathématiques,",
        "exploitable en découpe laser.",
        "Contraintes : horizontal, vertical,",
        "parallèle, tangent, coïncident.",
        "Elles bloquent les degrés de liberté.",
        "Matriciel (pixels, photos) : non",
        "exploitable en découpe.",
    ], fs=9.2, dy=0.62)
    fig.savefig(FIG_DIR / "esquisse_2d_contrainte.png", dpi=200, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def fig_2d_vers_3d():
    fig, ax = FT.diagram(9.8, 4.4, (-5.6, 5.6), (-2.5, 2.5))
    profil_l(ax, dx=-3.9, dy=-0.2, scale=0.62)
    ax.text(-3.9, 1.75, "1 · Esquisse cotée", fontsize=10, color=FT.TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-3.9, -2.15, "80 · 25 · Ø18", fontsize=8.6, color=FT.GRAY, ha="center")
    FT.arrow(ax, (-2.35, 0), (-1.75, 0), color=FT.TEAL, lw=1.6, ms=13)
    iso_box(ax, -1.35, -0.75)
    FT.cote(ax, (-1.35, 0.95), (-0.85, 1.45), "20 mm", lo=(0.35, 0.05))
    ax.text(-0.35, 1.75, "2 · Extrusion", fontsize=10, color=FT.TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-0.35, -2.15, "ajout de matière : épaisseur 20 mm", fontsize=8.6,
            color=FT.GRAY, ha="center")
    FT.arrow(ax, (0.95, 0), (1.55, 0), color=FT.TEAL, lw=1.6, ms=13)
    iso_box(ax, 1.95, -0.75, hole=True)
    ax.text(3.35, 1.75, "3 · Perçage", fontsize=10, color=FT.TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(3.35, -2.15, "trou Ø18 à travers tout", fontsize=8.6, color=FT.GRAY, ha="center")
    ax.text(0, 2.3, "De l'esquisse 2D au volume 3D (pied de ventilateur)",
            fontsize=11.5, color=FT.TEAL_DARK, ha="center", fontweight="bold")
    ax.text(0, -2.45, "la 3D est l'empilement logique de contraintes 2D",
            fontsize=9, color=FT.GOLD, ha="center", style="italic")
    fig.savefig(FIG_DIR / "de_2d_vers_3d.png", dpi=200, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def ensure_assets():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    if not (FIG_DIR / "esquisse_2d_contrainte.png").exists():
        fig_esquisse()
    if not (FIG_DIR / "de_2d_vers_3d.png").exists():
        fig_2d_vers_3d()
    for number in (11, 12, 29):
        if not (Path(FT.OUT) / f"schema_{number:02d}.png").exists():
            FT.generate_all()
            break


# ---------------------------------------------------------- rendu PDF
class CaoRenderer(FicheRenderer):
    def table(self, rows, headers, widths=None):
        if widths is None:
            widths = [CW * 0.27, CW * 0.29, CW * 0.44]
        x_positions = [ML]
        for width in widths[:-1]:
            x_positions.append(x_positions[-1] + width)
        hauteurs = [self.row_height(list(row), widths) for row in rows]
        if self.y - (16 + hauteurs[0]) < BOTTOM:
            self.start_page()
        c = self.c
        c.setFillColor(TEAL)
        c.rect(ML, self.y - 16, CW, 16, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Inter-Bold", 8.4)
        for x, header in zip(x_positions, headers):
            c.drawString(x + 5, self.y - 11.5, header)
        self.y -= 16
        for index, (row, height) in enumerate(zip(rows, hauteurs)):
            if self.y - height < BOTTOM:
                self.start_page()
                c.setFillColor(TEAL)
                c.rect(ML, self.y - 16, CW, 16, fill=1, stroke=0)
                c.setFillColor(WHITE)
                c.setFont("Inter-Bold", 8.4)
                for x, header in zip(x_positions, headers):
                    c.drawString(x + 5, self.y - 11.5, header)
                self.y -= 16
            c.setFillColor(CARD_BG if index % 2 == 0 else WHITE)
            c.rect(ML, self.y - height, CW, height, fill=1, stroke=0)
            c.setStrokeColor(CARD_BORDER)
            c.setLineWidth(0.4)
            c.line(ML, self.y - height, ML + CW, self.y - height)
            for i, (cell, x, width) in enumerate(zip(row, x_positions, widths)):
                font = "Inter-SemiBold" if i == 0 else "Inter"
                c.setFont(font, 8.4)
                c.setFillColor(TEAL_DARK if i == 0 else INK)
                ty = self.y - 6.5
                for line in wrap_text(cell, font, 8.4, width - 10):
                    c.drawString(x + 5, ty - 6.4, line)
                    ty -= 10.8
            self.y -= height
        self.y -= 10


def cover(r):
    c = r.c
    r.page_no = 1
    c.setFillColor(TEAL_DARK)
    c.rect(0, PAGE_H - 150, PAGE_W, 150, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(ML, PAGE_H - 52, 74, 4, fill=1, stroke=0)
    c.setFont("Inter-SemiBold", 12)
    c.setFillColor(GOLD)
    c.drawString(ML, PAGE_H - 74, "CHAPITRE 2 · FICHE DE RÉVISION")
    c.setFont("Inter-Bold", 21)
    c.setFillColor(WHITE)
    c.drawString(ML, PAGE_H - 104, "REPRÉSENTATION, CAO 3D")
    c.drawString(ML, PAGE_H - 130, "& CHAÎNE NUMÉRIQUE")
    r.y = PAGE_H - 172


def etape(r, num, titre, lignes):
    width = CW - 40
    titre_lines = wrap_text(titre, "Inter-Bold", 10, width) if titre else []
    texte_lines = []
    for ligne in lignes:
        texte_lines += wrap_text(ligne, "Inter", 9.0, width - 6)
    height = (len(titre_lines) * 13 + 4 if titre else 0) + len(texte_lines) * 12 + 8
    if r.y - height < BOTTOM:
        r.start_page()
    c = r.c
    top = r.y
    x = ML + 26
    if num is not None:
        c.setFillColor(GOLD)
        c.circle(ML + 10, top - 10, 8, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Inter-Bold", 9 if len(str(num)) <= 1 else 7)
        c.drawCentredString(ML + 10, top - 13, str(num))
    y = top
    if titre:
        c.setFillColor(TEAL_DARK)
        c.setFont("Inter-Bold", 10)
        for line in titre_lines:
            y -= 13
            c.drawString(x, y, line)
        y -= 4
    c.setFillColor(INK)
    c.setFont("Inter", 9)
    for line in texte_lines:
        y -= 12
        c.drawString(x, y, line)
    r.y = top - height
    r.y -= 4


def image_bloc(r, path, caption=None):
    max_width = CW - 24
    img = ImageReader(str(path))
    w_px, h_px = img.getSize()
    width = max_width
    height = width * h_px / w_px
    cap_lines = wrap_text(caption, "Inter-Italic", 8.4, max_width) if caption else []
    total = height + 6 + len(cap_lines) * 10.5
    if r.y - total < BOTTOM:
        r.start_page()
    c = r.c
    c.drawImage(img, ML + 12, r.y - height, width=width, height=height)
    r.y -= height + 6
    if caption:
        c.setFont("Inter-Italic", 8.4)
        c.setFillColor(GRAY)
        for line in cap_lines:
            r.y -= 10.5
            c.drawCentredString(PAGE_W / 2, r.y, line)
    r.y -= 8


def build():
    ensure_assets()
    r = CaoRenderer(OUT)
    cover(r)
    r.paragraph("Pour modéliser, il faut un modèleur paramétrique (qui garde l'historique des "
                "opérations). La CAO n'est pas du dessin : c'est de la modélisation mathématique "
                "vectorielle. Cette fiche suit la chaîne complète, de l'esquisse 2D jusqu'à la "
                "validation de la masse.", "Inter", 9.4, 13.2, GRAY, space_after=12)

    r.band("1 · LES OUTILS : LOGICIELS DE CAO")
    r.paragraph("Logiciels gratuits (accessibles aux étudiants / open source)",
                "Inter-Bold", 10, 13, TEAL_DARK, space_after=5)
    r.table(LOGICIELS_GRATUITS, ["Logiciel", "Lien", "Pourquoi l'utiliser"])
    r.paragraph("Logiciels payants (standards de l'industrie et des grandes écoles)",
                "Inter-Bold", 10, 13, TEAL_DARK, space_after=5)
    r.table(LOGICIELS_PAYANTS, ["Logiciel", "Lien", "Pourquoi l'utiliser"])

    r.band("2 · MÉTHODE 1 — CONCEPTION DE LA PIÈCE (DE LA 2D À LA 3D)")
    etape(r, None, "Étape 1 · L'esquisse 2D contrainte (le vectoriel)",
          ["Philosophie : on n'utilise pas de pixels (matriciel, inexploitable en découpe), mais du "
           "vectoriel (équations mathématiques)."])
    image_bloc(r, FIG_DIR / "esquisse_2d_contrainte.png",
               caption="Sur l'ordinateur : tracer le profil, appliquer les contraintes puis coter l'esquisse.")
    for index, ligne in enumerate(ETAPE_1, 1):
        etape(r, index, None, [ligne])
    etape(r, None, "Étape 2 · Les opérations 3D (construction volumique)", [])
    for numero, (titre, texte) in enumerate(ETAPE_2, 1):
        etape(r, f"2.{numero}", titre, [texte])

    r.band("3 · MÉTHODE 2 — LA CHAÎNE NUMÉRIQUE (VERS LA FABRICATION)")
    etape(r, 3, "Étape 3 · Export et maillage", ETAPE_3)
    etape(r, 4, "Étape 4 · Tranchage (slicing) et impression", ETAPE_4)
    image_bloc(r, Path(FT.OUT) / "schema_29.png",
               caption="Impression 3D FDM : coupe montrant la buse, le fil fondu, le plateau chauffant et les couches.")

    r.band("4 · MÉTHODE 3 — CALCUL DE MASSE ET VALIDATION (SUR PAPIER)")
    etape(r, None, "Étape 5 · Extraction et calcul", [])
    for numero, (titre, texte) in enumerate(ETAPE_5, 1):
        etape(r, f"5.{numero}", titre, [texte])
    r.paragraph("Formule principale de la masse :", "Inter-Bold", 9.4, 12.4, TEAL_DARK, space_after=3)
    draw_formula(r, r"$m = \rho \times V$", "cao_formule_m", CW - 40)
    r.paragraph("Formules dérivées (volume ou masse volumique) :", "Inter-Bold", 9.4, 12.4,
                TEAL_DARK, space_after=3)
    draw_formula(r, r"$V = \frac{m}{\rho} \qquad \rho = \frac{m}{V}$", "cao_formules_derivees", CW - 40)
    r.table(UNITES, ["Grandeur", "Unité SI", "Rigueur des unités"])
    draw_formula(r, r"$V = 50\,911\ \mathrm{mm^3} = 5{,}0911\times10^{-5}\ \mathrm{m^3} \quad ; \quad "
                    r"m = 1240 \times 5{,}0911\times10^{-5} \approx 0{,}063\ \mathrm{kg} = 63\ \mathrm{g}$",
                 "cao_exemple_masse", CW - 40)
    r.paragraph("Apports de la CAO : arbre paramétré, simulations et jumeau numérique.",
                "Inter-Italic", 8.8, 12, GRAY)
    image_bloc(r, Path(FT.OUT) / "schema_12.png", caption="Calcul de la masse à partir du volume CAO.")

    r.band("5 · ANALYSE DES SCHÉMAS DU COURS")
    etape(r, None, "Figure 3 · De l'esquisse 2D au volume 3D (pied de ventilateur)",
          ["À quoi ça sert : ce schéma montre la transition de la 2D vers la 3D. Il illustre les "
           "opérations des étapes 1 et 2 : une esquisse cotée (80, 25, 20, 18) qui subit une extrusion "
           "(épaisseur de 20 mm) et un perçage (trou de Ø18). Il prouve que la 3D n'est que l'empilement "
           "logique de contraintes 2D."])
    image_bloc(r, FIG_DIR / "de_2d_vers_3d.png")
    etape(r, None, "Figure 4 · La chaîne numérique",
          ["À quoi ça sert : ce schéma modélise le flux de données complet. Flux descendant : modeleur 3D "
           "→ export STL (maillage) → trancheur (G-code) → imprimante → pièce volumique. Flux ascendant "
           "(le plus important) : la flèche qui part de « pièce volumique (mesures) » et revient vers "
           "« modeleur 3D (corrections de la géométrie) ». C'est la boucle d'amélioration : si la pièce "
           "réelle ne convient pas, on modifie la CAO pour relancer le cycle."])
    image_bloc(r, Path(FT.OUT) / "schema_11.png")

    r.note("Conclusion du chapitre 2",
           "La CAO n'est pas du dessin, c'est de la modélisation mathématique vectorielle. En suivant la "
           "chaîne numérique (esquisse contrainte → opérations 3D → export STL → G-code), l'ingénieur "
           "crée un jumeau numérique. L'application rigoureuse de la formule de la masse sur ce jumeau "
           "permet de valider la faisabilité physique du projet avant même de lancer l'impression 3D, "
           "garantissant le respect des exigences du cahier des charges.", "astuce")
    r.finish()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {r.page_no}")


if __name__ == "__main__":
    build()
