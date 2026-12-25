#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fiche « Chapitre 2 — Représentation, CAO 3D & chaîne numérique » (version 8 pt).

Meme charte que la fiche Sources fiables (build_sources_veille.py). Tous les
textes du corps, des tableaux et des figures sont a 8 pt ; les formules sont
a 8 pt aussi. Les schemas sont dessines a la taille d'affichage exacte du PDF
(largeur 6,65 po = 479 pt) pour une lisibilite optimale.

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
from matplotlib.patches import Circle, Ellipse, Rectangle, FancyBboxPatch, FancyArrowPatch
from reportlab.lib.utils import ImageReader

import build_sources_veille as _bv
from build_sources_veille import (FicheRenderer, wrap_text, ML, MR, CW, PAGE_W, PAGE_H, BOTTOM,
                                  TEAL_DARK, TEAL, GOLD, GOLD_BG, INK, GRAY, CARD_BG,
                                  CARD_BORDER, RED, RED_BG, GREEN, WHITE, HERE)

_bv.HEADER = "Chapitre 2 — Représentation, CAO 3D & chaîne numérique"

OUT = Path(os.environ.get("CAO_OUT", HERE / "Chapitre_2_CAO_3D.pdf"))
FIG_DIR = HERE / "assets" / "chapitre_cao"
FORM_DIR = FIG_DIR / "formules"

BODY = 8          # corps du texte, tableaux, notes et figures : 8 pt
LEAD = 10.5       # interligne du corps : 10,5 pt
FORMULA_PT = 8    # formules : 8 pt
FIG_W = 6.65      # largeur d'affichage des figures dans le PDF (479 pt)
DPI = 200
FORMULA_DPI = 220

TEAL_MID = "#2E6261"
BLUE = "#2E75B6"
ORANGE = "#C55A11"
LIGHT = "#EAF1F8"

# Couleurs matplotlib (hex) reservees aux figures
M_TEAL_DARK = "#12383D"
M_TEAL = "#1F6B67"
M_GOLD = "#D9A33A"
M_GRAY = "#6D6A61"
M_INK = "#24221D"
M_CARD = "#F4F8FC"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": BODY,
    "mathtext.fontset": "dejavusans",
    "savefig.facecolor": "white",
})


# ---------------------------------------------------------- helpers figures
def new_fig(xlim, ylim):
    h_in = FIG_W * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0])
    fig, ax = plt.subplots(figsize=(FIG_W, h_in))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_aspect("equal")
    return fig, ax


def save_fig(fig, name):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / name, dpi=DPI, facecolor="white")
    plt.close(fig)


def box(ax, x, y, w, h, label, fc=M_CARD, ec=M_TEAL, fs=BODY, tc=M_INK, lw=1.0, weight="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.05",
                                facecolor=fc, edgecolor=ec, lw=lw, zorder=3))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fs,
            color=tc, fontweight=weight, zorder=4)


def arrow(ax, p0, p1, color=M_GRAY, lw=1.2, ls="-", ms=10, rad=0.0):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 lw=lw, color=color, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, zorder=4))


def dim(ax, p0, p1, label, color=M_GRAY, lo=(0, 0.14), fs=BODY):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=0.9, zorder=5)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    norm = (dx ** 2 + dy ** 2) ** 0.5 or 1
    tx, ty = -dy / norm * 0.08, dx / norm * 0.08
    for pt in (p0, p1):
        ax.plot([pt[0] - tx, pt[0] + tx], [pt[1] - ty, pt[1] + ty], color=color, lw=0.9, zorder=5)
    ax.text((p0[0] + p1[0]) / 2 + lo[0], (p0[1] + p1[1]) / 2 + lo[1], label,
            fontsize=fs, color=color, ha="center", va="center", zorder=6)


def bullets(ax, x, y, lines, dy=0.5, fs=BODY, color=M_INK):
    for i, line in enumerate(lines):
        yy = y - i * dy
        ax.plot(x, yy + 0.05, "o", color=M_TEAL, ms=2.5)
        ax.text(x + 0.18, yy, line, fontsize=fs, color=color, va="center")


def iso_box(ax, x, y, w=1.5, h=1.0, d=0.5, hole=False):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="#D7E7E5", edgecolor=M_TEAL_DARK, lw=1.2, zorder=4))
    ax.add_patch(plt.Polygon([[x, y + h], [x + d, y + h + d], [x + w + d, y + h + d], [x + w, y + h]],
                             closed=True, facecolor=LIGHT, edgecolor=M_TEAL_DARK, lw=1.2, zorder=4))
    ax.add_patch(plt.Polygon([[x + w, y], [x + w + d, y + d], [x + w + d, y + h + d], [x + w, y + h]],
                             closed=True, facecolor="#B9D4D2", edgecolor=M_TEAL_DARK, lw=1.2, zorder=4))
    if hole:
        ax.add_patch(Ellipse((x + w / 2 + d / 2, y + h + d / 2), 0.55, 0.28,
                             facecolor="white", edgecolor=M_TEAL_DARK, lw=1.1, zorder=5))


def profil_l(ax, dx=0.0, dy=0.0, scale=1.0, cotes=False):
    pts = [(-1.6, -1.8), (1.6, -1.8), (1.6, -0.8), (-0.4, -0.8), (-0.4, 1.4), (-1.6, 1.4)]
    poly = [(dx + x * scale, dy + y * scale) for x, y in pts]
    ax.add_patch(plt.Polygon(poly, closed=True, facecolor=LIGHT, edgecolor=M_TEAL_DARK,
                             lw=1.6, zorder=4))
    ax.add_patch(Circle((dx - 1.0 * scale, dy + 0.6 * scale), 0.36 * scale,
                        facecolor="white", edgecolor=M_TEAL_DARK, lw=1.2, zorder=5))
    if cotes:
        dim(ax, (dx - 1.6 * scale, dy - 2.15 * scale), (dx + 1.6 * scale, dy - 2.15 * scale),
             "80 mm", lo=(0, -0.26))
        dim(ax, (dx + 1.95 * scale, dy - 1.8 * scale), (dx + 1.95 * scale, dy - 0.8 * scale),
             "25", lo=(0.32, 0))
        dim(ax, (dx - 2.0 * scale, dy - 1.8 * scale), (dx - 2.0 * scale, dy + 1.4 * scale),
             "80", lo=(-0.32, 0))
        ax.text(dx - 1.0 * scale, dy + 1.35 * scale, "Ø18 mm", fontsize=BODY,
                color=M_TEAL_DARK, ha="center")
    return poly


# ---------------------------------------------------------- figures
def fig_esquisse():
    fig, ax = new_fig((-5.4, 5.4), (-2.9, 2.9))
    profil_l(ax, dx=-2.4, dy=0.1, cotes=True)
    ax.text(-2.4, 2.35, "Esquisse contrainte 2D", fontsize=BODY, color=M_TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-2.4, -2.65, "profil vectoriel · totalement contrainte (noire)",
            fontsize=BODY, color=M_GRAY, ha="center", style="italic")
    bullets(ax, 1.4, 1.9, [
        "Vectoriel : équations mathématiques,",
        "exploitable en découpe laser.",
        "Contraintes : horizontal, vertical,",
        "parallèle, tangent, coïncident.",
        "Elles bloquent les degrés de liberté.",
        "Matriciel (pixels, photos) : non",
        "exploitable en découpe.",
    ], dy=0.62)
    save_fig(fig, "esquisse_2d_contrainte.png")


def fig_2d_vers_3d():
    fig, ax = new_fig((-5.6, 5.6), (-2.7, 2.7))
    profil_l(ax, dx=-3.9, dy=-0.2, scale=0.62)
    ax.text(-3.9, 1.75, "1 · Esquisse cotée", fontsize=BODY, color=M_TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-3.9, -2.15, "80 · 25 · Ø18", fontsize=BODY, color=M_GRAY, ha="center")
    arrow(ax, (-2.35, 0), (-1.75, 0), color=M_TEAL, lw=1.4, ms=11)
    iso_box(ax, -1.35, -0.75)
    dim(ax, (-1.35, 0.95), (-0.85, 1.45), "20 mm", lo=(0.35, 0.05))
    ax.text(-0.35, 1.75, "2 · Extrusion", fontsize=BODY, color=M_TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(-0.35, -2.15, "ajout de matière : épaisseur 20 mm", fontsize=BODY,
            color=M_GRAY, ha="center")
    arrow(ax, (0.95, 0), (1.55, 0), color=M_TEAL, lw=1.4, ms=11)
    iso_box(ax, 1.95, -0.75, hole=True)
    ax.text(3.35, 1.75, "3 · Perçage", fontsize=BODY, color=M_TEAL_DARK,
            ha="center", fontweight="bold")
    ax.text(3.35, -2.15, "trou Ø18 à travers tout", fontsize=BODY, color=M_GRAY, ha="center")
    ax.text(0, 2.3, "De l'esquisse 2D au volume 3D (pied de ventilateur)",
            fontsize=BODY, color=M_TEAL_DARK, ha="center", fontweight="bold")
    ax.text(0, -2.45, "la 3D est l'empilement logique de contraintes 2D",
            fontsize=BODY, color=M_GOLD, ha="center", style="italic")
    save_fig(fig, "de_2d_vers_3d.png")


def fig_chaine():
    fig, ax = new_fig((-5.6, 5.6), (-2.2, 2.2))
    etapes = ["Esquisse\n2D cotée", "Extrusion\n+ perçage", "Pièce 3D",
              "Export STL\n(maillage)", "Trancheuse\n(G-code)", "Impression\nFDM"]
    xs = [-5.35 + i * 1.82 for i in range(6)]
    for i, (label, x) in enumerate(zip(etapes, xs)):
        box(ax, x, 0.35, 1.55, 0.95, label, fs=BODY)
        if i < 5:
            arrow(ax, (x + 1.57, 0.82), (x + 1.78, 0.82), color=M_TEAL, lw=1.3, ms=10)
    x_left = xs[0] + 0.77
    x_right = xs[5] + 0.77
    ax.plot([x_right, x_right, x_left], [0.25, -0.75, -0.75], color=M_GOLD, lw=1.2, ls="--", zorder=4)
    arrow(ax, (x_left, -0.75), (x_left, 0.28), color=M_GOLD, lw=1.2, ls="--", ms=10)
    ax.text(0, -1.45, "boucle d'amélioration : mesures de la pièce réelle et corrections de la géométrie CAO",
            fontsize=BODY, color=M_GOLD, ha="center", style="italic")
    ax.text(0, 1.75, "Chaîne numérique : du modeleur 3D à la pièce physique",
            fontsize=BODY, color=M_TEAL_DARK, ha="center", fontweight="bold")
    ax.text(0, -1.85, "flux descendant : modeleur 3D → STL → G-code → imprimante → pièce",
            fontsize=BODY, color=M_GRAY, ha="center")
    save_fig(fig, "chaine_numerique.png")


def fig_impression():
    fig, ax = new_fig((-5.6, 5.6), (-2.7, 2.7))
    ax.add_patch(Rectangle((-4.9, -2.0), 5.4, 0.42, facecolor="#A8A59D", edgecolor=M_GRAY, lw=1.1))
    ax.text(-2.2, -2.35, "plateau chauffant", fontsize=BODY, color=M_GRAY, ha="center")
    for x, y, w in [(-4.3, -1.58, 4.2), (-4.1, -1.32, 3.8), (-3.9, -1.06, 3.4)]:
        ax.add_patch(FancyBboxPatch((x, y), w, 0.24, boxstyle="round,pad=0,rounding_size=0.05",
                                    facecolor=ORANGE, edgecolor="none", zorder=4))
    ax.add_patch(plt.Polygon([[-3.1, 1.1], [-1.5, 1.1], [-1.95, 0.12], [-2.65, 0.12]], closed=True,
                             facecolor=M_TEAL_DARK, edgecolor="none", zorder=5))
    ax.plot([-2.3, -2.3], [2.35, 1.1], color=M_GOLD, lw=2.6, zorder=4)
    ax.text(-2.05, 2.15, "fil fondu", fontsize=BODY, color=M_GOLD, ha="left")
    ax.text(-2.3, 0.55, "buse", fontsize=BODY, color="white", ha="center", zorder=6)
    dim(ax, (-4.6, -0.55), (-0.9, -0.55), "v : vitesse d'avance", color=M_TEAL, lo=(0, 0.24))
    dim(ax, (-0.35, -1.32), (-0.35, -1.06), "h", color=M_GRAY, lo=(0.26, 0))
    ax.text(0.05, -1.19, "hauteur de couche", fontsize=BODY, color=M_GRAY, ha="left", va="center")
    dim(ax, (-3.9, -0.85), (-0.5, -0.85), "largeur du cordon", color=M_GRAY, lo=(0, 0.24))
    bullets(ax, 1.3, 1.7, [
        "Coupe d'impression par dépôt de fil.",
        "Débit de matière : section du cordon",
        "fois la vitesse d'avance.",
        "Volume cumulé, durée et longueur",
        "de filament : à calculer.",
    ], dy=0.62)
    save_fig(fig, "impression_3d.png")


def fig_masse():
    fig, ax = new_fig((-5.6, 5.6), (-2.2, 2.2))
    box(ax, -5.3, 0.45, 2.6, 1.0, "Volume V\nestimé par la CAO", fs=BODY)
    box(ax, -1.3, 0.45, 2.6, 1.0, "Masse volumique\ndu matériau choisi", fs=BODY)
    box(ax, 2.7, 0.45, 2.6, 1.0, "Masse m", fc=M_TEAL_DARK, ec=M_TEAL_DARK, tc="white",
        weight="bold", fs=BODY)
    ax.text(-1.95, 0.95, "×", fontsize=14, color=M_GOLD, ha="center", va="center", fontweight="bold")
    ax.text(1.95, 0.95, "=", fontsize=14, color=M_GOLD, ha="center", va="center", fontweight="bold")
    ax.text(0, -0.25, "Unités : masse en kg · masse volumique en kg/m³ · volume en m³",
            fontsize=BODY, color=M_GRAY, ha="center")
    ax.text(0, -1.15, r"$V = 50\,911\,\mathrm{mm^3} = 5{,}0911\times10^{-5}\,\mathrm{m^3}$"
                      r" $\quad ; \quad \rho = 1240\,\mathrm{kg/m^3}$"
                      r" $\quad \Rightarrow m \approx 0{,}063\,\mathrm{kg} = 63\,\mathrm{g}$",
            fontsize=BODY, color=M_INK, ha="center")
    ax.text(0, -1.85, "Apports de la CAO : arbre paramétré · simulations · jumeau numérique",
            fontsize=BODY, color=TEAL_MID, ha="center", style="italic")
    save_fig(fig, "calcul_masse.png")


def ensure_figures():
    for name, fn in [("esquisse_2d_contrainte.png", fig_esquisse),
                     ("de_2d_vers_3d.png", fig_2d_vers_3d),
                     ("chaine_numerique.png", fig_chaine),
                     ("impression_3d.png", fig_impression),
                     ("calcul_masse.png", fig_masse)]:
        if not (FIG_DIR / name).exists():
            fn()


# ---------------------------------------------------------- formules 8 pt
def formula_image(tex, name, fontsize=FORMULA_PT):
    FORM_DIR.mkdir(parents=True, exist_ok=True)
    path = FORM_DIR / f"{name}.png"
    if not path.exists():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=fontsize, color="#24221D")
        fig.savefig(path, dpi=FORMULA_DPI, bbox_inches="tight", pad_inches=0.04)
        plt.close(fig)
    return ImageReader(str(path))


def formula_size(image, max_width):
    w, h = image.getSize()
    width = w * 72 / FORMULA_DPI
    height = h * 72 / FORMULA_DPI
    if width > max_width:
        ratio = max_width / width
        width *= ratio
        height *= ratio
    return width, height


def draw_formula(r, tex, name, max_width=None):
    max_width = max_width or (CW - 40)
    image = formula_image(tex, name)
    width, height = formula_size(image, max_width)
    if r.y - height < BOTTOM:
        r.start_page()
    r.c.drawImage(image, ML + (CW - width) / 2, r.y - height, width=width, height=height)
    r.y -= height + 5


# ---------------------------------------------------------- rendu PDF
class CaoRenderer(FicheRenderer):
    def paragraph(self, text, font="Inter", size=BODY, leading=LEAD, color=INK, space_after=5):
        super().paragraph(text, font, size, leading, color, space_after)

    def table(self, rows, headers, widths=None):
        if widths is None:
            widths = [CW * 0.27, CW * 0.29, CW * 0.44]
        x_positions = [ML]
        for width in widths[:-1]:
            x_positions.append(x_positions[-1] + width)

        def row_height(row):
            height = 0
            for i, (cell, width) in enumerate(zip(row, widths)):
                font = "Inter-SemiBold" if i == 0 else "Inter"
                height = max(height, len(wrap_text(cell, font, BODY, width - 10)) * LEAD)
            return height + 9

        hauteurs = [row_height(row) for row in rows]
        if self.y - (16 + hauteurs[0]) < BOTTOM:
            self.start_page()
        c = self.c

        def header():
            c.setFillColor(TEAL)
            c.rect(ML, self.y - 16, CW, 16, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont("Inter-Bold", BODY)
            for x, header in zip(x_positions, headers):
                c.drawString(x + 5, self.y - 11.5, header)
            self.y -= 16

        header()
        for index, (row, height) in enumerate(zip(rows, hauteurs)):
            if self.y - height < BOTTOM:
                self.start_page()
                header()
            c.setFillColor(CARD_BG if index % 2 == 0 else WHITE)
            c.rect(ML, self.y - height, CW, height, fill=1, stroke=0)
            c.setStrokeColor(CARD_BORDER)
            c.setLineWidth(0.4)
            c.line(ML, self.y - height, ML + CW, self.y - height)
            for i, (cell, x, width) in enumerate(zip(row, x_positions, widths)):
                font = "Inter-SemiBold" if i == 0 else "Inter"
                c.setFont(font, BODY)
                c.setFillColor(TEAL_DARK if i == 0 else INK)
                ty = self.y - 6.5
                for line in wrap_text(cell, font, BODY, width - 10):
                    c.drawString(x + 5, ty - BODY + 1.6, line)
                    ty -= LEAD
            self.y -= height
        self.y -= 10

    def note(self, label, text, kind):
        full = f"{label} : {text}"
        lines = wrap_text(full, "Inter-Italic", BODY, CW - 24)
        height = len(lines) * LEAD + 12
        if self.y - height < BOTTOM:
            self.start_page()
        bg = GOLD_BG if kind == "astuce" else RED_BG
        edge = GOLD if kind == "astuce" else RED
        c = self.c
        c.setFillColor(bg)
        c.setStrokeColor(edge)
        c.setLineWidth(0.7)
        c.roundRect(ML, self.y - height, CW, height, 4, fill=1, stroke=1)
        c.setFillColor(edge)
        c.rect(ML, self.y - height, 3.5, height, fill=1, stroke=0)
        c.setFont("Inter-Italic", BODY)
        c.setFillColor(INK)
        y = self.y - 8
        for line in lines:
            c.drawString(ML + 12, y - BODY + 2, line)
            y -= LEAD
        self.y -= height + 12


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
    titre_lines = wrap_text(titre, "Inter-Bold", BODY, width) if titre else []
    texte_lines = []
    for ligne in lignes:
        texte_lines += wrap_text(ligne, "Inter", BODY, width - 6)
    height = (len(titre_lines) * (LEAD + 2) + 4 if titre else 0) + len(texte_lines) * LEAD + 8
    if r.y - height < BOTTOM:
        r.start_page()
    c = r.c
    top = r.y
    x = ML + 26
    if num is not None:
        c.setFillColor(GOLD)
        c.circle(ML + 10, top - 10, 8, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Inter-Bold", 8 if len(str(num)) <= 1 else 6.5)
        c.drawCentredString(ML + 10, top - 12.5, str(num))
    y = top
    if titre:
        c.setFillColor(TEAL_DARK)
        c.setFont("Inter-Bold", BODY)
        for line in titre_lines:
            y -= LEAD + 2
            c.drawString(x, y, line)
        y -= 4
    c.setFillColor(INK)
    c.setFont("Inter", BODY)
    for line in texte_lines:
        y -= LEAD
        c.drawString(x, y, line)
    r.y = top - height
    r.y -= 4


def image_bloc(r, path, caption=None, width_pt=None):
    max_width = CW - 24
    img = ImageReader(str(path))
    w_px, h_px = img.getSize()
    width = width_pt or max_width
    height = width * h_px / w_px
    cap_lines = wrap_text(caption, "Inter-Italic", BODY, max_width) if caption else []
    total = height + 6 + len(cap_lines) * LEAD
    if r.y - total < BOTTOM:
        r.start_page()
    c = r.c
    c.drawImage(img, ML + (CW - width) / 2, r.y - height, width=width, height=height)
    r.y -= height + 6
    if caption:
        c.setFont("Inter-Italic", BODY)
        c.setFillColor(GRAY)
        for line in cap_lines:
            r.y -= LEAD
            c.drawCentredString(PAGE_W / 2, r.y, line)
    r.y -= 8


# ---------------------------------------------------------- contenu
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


def build():
    ensure_figures()
    r = CaoRenderer(OUT)
    cover(r)
    r.paragraph("Pour modéliser, il faut un modèleur paramétrique (qui garde l'historique des "
                "opérations). La CAO n'est pas du dessin : c'est de la modélisation mathématique "
                "vectorielle. Cette fiche suit la chaîne complète, de l'esquisse 2D jusqu'à la "
                "validation de la masse.", color=GRAY, space_after=10)

    r.band("1 · LES OUTILS : LOGICIELS DE CAO")
    r.paragraph("Logiciels gratuits (accessibles aux étudiants / open source)",
                font="Inter-Bold", color=TEAL_DARK, space_after=4)
    r.table(LOGICIELS_GRATUITS, ["Logiciel", "Lien", "Pourquoi l'utiliser"])
    r.paragraph("Logiciels payants (standards de l'industrie et des grandes écoles)",
                font="Inter-Bold", color=TEAL_DARK, space_after=4)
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
    image_bloc(r, FIG_DIR / "de_2d_vers_3d.png",
               caption="Extrusion de 20 mm puis perçage Ø18 : du profil 2D au corps 3D.")

    r.band("3 · MÉTHODE 2 — LA CHAÎNE NUMÉRIQUE (VERS LA FABRICATION)")
    etape(r, 3, "Étape 3 · Export et maillage", ETAPE_3)
    etape(r, 4, "Étape 4 · Tranchage (slicing) et impression", ETAPE_4)
    image_bloc(r, FIG_DIR / "canva_impression_3d.png",
               caption="Impression 3D FDM (dépôt de fil) — schéma de ta fiche Canva.", width_pt=220)

    r.band("4 · MÉTHODE 3 — CALCUL DE MASSE ET VALIDATION (SUR PAPIER)")
    etape(r, None, "Étape 5 · Extraction et calcul", [])
    for numero, (titre, texte) in enumerate(ETAPE_5, 1):
        etape(r, f"5.{numero}", titre, [texte])
    r.paragraph("Formule principale de la masse :", font="Inter-Bold", color=TEAL_DARK, space_after=3)
    draw_formula(r, r"$m = \rho \times V$", "cao_formule_m")
    r.paragraph("Formules dérivées (volume ou masse volumique) :", font="Inter-Bold",
                color=TEAL_DARK, space_after=3)
    draw_formula(r, r"$V = \frac{m}{\rho} \qquad \rho = \frac{m}{V}$", "cao_formules_derivees")
    r.table(UNITES, ["Grandeur", "Unité SI", "Rigueur des unités"])
    draw_formula(r, r"$V = 50\,911\ \mathrm{mm^3} = 5{,}0911\times10^{-5}\ \mathrm{m^3}$", "cao_exemple_v")
    draw_formula(r, r"$m = \rho \times V = 1240 \times 5{,}0911\times10^{-5} \approx 0{,}063\ \mathrm{kg} = 63\ \mathrm{g}$",
                 "cao_exemple_m")
    r.paragraph("Apports de la CAO : arbre paramétré, simulations et jumeau numérique.",
                font="Inter-Italic", color=GRAY)
    image_bloc(r, FIG_DIR / "calcul_masse.png", caption="Calcul de la masse à partir du volume CAO.")

    r.band("5 · ANALYSE DES SCHÉMAS DU COURS")
    etape(r, None, "Figure 3 · De l'esquisse 2D au volume 3D (pied de ventilateur)",
          ["À quoi ça sert : ce schéma montre la transition de la 2D vers la 3D. Il illustre les "
           "opérations des étapes 1 et 2 : une esquisse cotée (80, 25, 20, 18) qui subit une extrusion "
           "(épaisseur de 20 mm) et un perçage (trou de Ø18). Il prouve que la 3D n'est que l'empilement "
           "logique de contraintes 2D."])
    image_bloc(r, FIG_DIR / "canva_2d_vers_3d.png",
               caption="De l'esquisse 2D au volume 3D — schéma de ta fiche Canva.", width_pt=360)
    etape(r, None, "Figure 4 · La chaîne numérique",
          ["À quoi ça sert : ce schéma modélise le flux de données complet. Flux descendant : modeleur 3D "
           "→ export STL (maillage) → trancheur (G-code) → imprimante → pièce volumique. Flux ascendant "
           "(le plus important) : la flèche qui part de « pièce volumique (mesures) » et revient vers "
           "« modeleur 3D (corrections de la géométrie) ». C'est la boucle d'amélioration : si la pièce "
           "réelle ne convient pas, on modifie la CAO pour relancer le cycle."])
    image_bloc(r, FIG_DIR / "chaine_numerique.png")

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
