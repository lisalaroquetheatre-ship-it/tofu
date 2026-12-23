#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dessin des trente-neuf schémas du recueil de démarche d'ingénierie.

Chaque schéma décrit dans texte_ingenierie.txt est dessiné en PNG dans
assets/texte_ingenierie/ puis intégré dans les cartes de schéma par
build_texte_ingenierie.py. Les compositions reprennent les fiches de
révision du projet (cycles, chaînes, Gantt, Deming, matrice de décision).
Palette et helpers alignés sur les scripts figs du dépôt.

Usage :
    python3 pdfgen/figs_texte_ingenierie.py
"""
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "texte_ingenierie")
os.makedirs(OUT, exist_ok=True)

TEAL_DARK = "#12383D"
TEAL = "#1F6B67"
TEAL_MID = "#2E6261"
GOLD = "#D9A33A"
INK = "#24221D"
GRAY = "#6D6A61"
GRAY_LIGHT = "#A8A59D"
BLUE = "#2E75B6"
ORANGE = "#C55A11"
GREEN = "#4E7B3A"
RED = "#B23A3A"
CARD = "#F4F8FC"
BORDER = "#9DC3E6"
LIGHT = "#EAF1F8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "mathtext.fontset": "dejavusans",
    "savefig.facecolor": "white",
})


def save(fig, number):
    name = f"schema_{number:02d}.png"
    fig.savefig(os.path.join(OUT, name), dpi=200, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def diagram(w, h, xlim, ylim, equal=True):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    if equal:
        ax.set_aspect("equal")
    return fig, ax


def clean(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def box(ax, x, y, w, h, label, fc=CARD, ec=TEAL, fs=9, tc=INK, lw=1.1,
        weight="normal", rad=0.06, zorder=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad=0,rounding_size={rad}",
                                facecolor=fc, edgecolor=ec, lw=lw, zorder=zorder))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fs,
            color=tc, fontweight=weight, zorder=zorder + 1)


def arrow(ax, p0, p1, color=GRAY, lw=1.3, ls="-", ms=12, rad=0.0, zorder=4):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms,
                                 lw=lw, color=color, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}",
                                 shrinkA=0, shrinkB=0, zorder=zorder))


def vec(ax, p, d, color, label=None, lo=(0, 0.18), lw=1.8, ms=13, fs=10, zorder=6):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=ms),
                zorder=zorder)
    if label:
        ax.text(p[0] + d[0] / 2 + lo[0], p[1] + d[1] / 2 + lo[1], label,
                color=color, fontsize=fs, ha="center", va="center", zorder=7)


def cote(ax, p0, p1, label, color=GRAY, fs=8.5, lo=(0, 0.14), ms=9):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<->", mutation_scale=ms,
                                 lw=1.0, color=color, shrinkA=0, shrinkB=0, zorder=5))
    ax.text((p0[0] + p1[0]) / 2 + lo[0], (p0[1] + p1[1]) / 2 + lo[1], label,
            fontsize=fs, color=color, ha="center", va="center", zorder=6)


def ground(ax, x0, x1, y, color=GRAY):
    ax.plot([x0, x1], [y, y], color=color, lw=1.4, zorder=4)
    for x in np.arange(x0, x1, 0.28):
        ax.plot([x, x - 0.13], [y, y - 0.13], color=color, lw=0.7, zorder=4)


def bloc(ax, x, y, s=0.7, fc=TEAL, label=None, tc="white", fs=10):
    ax.add_patch(Rectangle((x, y), s, s, facecolor=fc, edgecolor="none", zorder=5))
    if label:
        ax.text(x + s / 2, y + s / 2, label, color=tc, ha="center", va="center",
                fontsize=fs, fontweight="bold", zorder=6)


def side_text(ax, x, y, lines, fs=9, color=INK, dx=0, dy=0.34, bullet=True):
    for i, line in enumerate(lines):
        yy = y - i * dy
        if bullet:
            ax.plot(x + dx, yy + 0.06, "o", color=TEAL, ms=3.5)
        ax.text(x + dx + 0.18, yy, line, fontsize=fs, color=color, va="center")


def elliptic_cycle(steps, center_lines, return_label, number, return_to=0,
                   rx=3.35, ry=1.95, box_w=2.15, box_h=0.92):
    fig, ax = diagram(9.6, 4.6, (-4.9, 4.9), (-2.75, 2.75))
    n = len(steps)
    pts = [(rx * np.cos(np.deg2rad(90 - i * 360 / n)),
            ry * np.sin(np.deg2rad(90 - i * 360 / n))) for i in range(n)]
    ax.add_patch(Circle((0, 0), 0.82, facecolor=TEAL_DARK, edgecolor="none", zorder=5))
    ax.text(0, 0, center_lines, ha="center", va="center", fontsize=9,
            color="white", fontweight="bold", zorder=6)
    for (x, y), label in zip(pts, steps):
        box(ax, x - box_w / 2, y - box_h / 2, box_w, box_h, label, fs=8.4)
    for i in range(n):
        p0 = np.array(pts[i])
        p1 = np.array(pts[(i + 1) % n])
        d = p1 - p0
        d = d / np.linalg.norm(d)
        arrow(ax, p0 + d * 1.12, p1 - d * 1.12, color=TEAL, lw=1.6, ms=13)
    p0 = np.array(pts[-1]) * 1.22
    p1 = np.array(pts[return_to]) * 1.22
    arrow(ax, p0, p1, color=GOLD, lw=1.5, ls="--", ms=13, rad=0.42, zorder=2)
    mid = (p0 + p1) / 2 * 1.42
    ax.text(mid[0], mid[1], return_label, fontsize=9, color=GOLD, ha="center",
            va="center", style="italic", zorder=6)
    save(fig, number)


# ------------------------------------------------------------ schéma 1 : approche design
def fig_schema_01():
    elliptic_cycle(
        ["1. COMPRENDRE\nobserver les usages", "2. DÉFINIR\nbesoin et exigences",
         "3. IMAGINER\nidées et croquis", "4. PROTOTYPER\nrapidement",
         "5. TESTER\navec les utilisateurs"],
        "Utilisateur\nau centre", "Itérer", 1, return_to=1)


# ------------------------------------------------------------ schéma 2 : veille technologique
def fig_schema_02():
    elliptic_cycle(
        ["CIBLER\nquestions précises", "COLLECTER\nsources fiables et datées",
         "ANALYSER\ntrier et comparer", "DIFFUSER\nsynthèse courte",
         "EXPLOITER\ndécider et concevoir"],
        "Veille\ncontinue", "nouveaux besoins", 2, return_to=0)


# ------------------------------------------------------------ schéma 3 : bête à cornes
def fig_schema_03():
    fig, ax = diagram(9.6, 4.4, (-5.4, 5.4), (-2.4, 2.4))
    ax.add_patch(Circle((0, 0), 1.05, facecolor=TEAL_DARK, edgecolor="none", zorder=5))
    ax.text(0, 0, "SYSTÈME\nventilateur\nconnecté", ha="center", va="center",
            fontsize=9.5, color="white", fontweight="bold", zorder=6)
    box(ax, -5.1, -0.65, 2.5, 1.3, "À QUI ?\nutilisateur\n(personne assise)", fs=8.6)
    box(ax, 2.6, -0.65, 2.5, 1.3, "SUR QUOI ?\nle milieu extérieur\n(l'air ambiant)", fs=8.6)
    box(ax, -1.35, 1.45, 2.7, 0.9, "DANS QUEL BUT ?\nrafraîchir l'utilisateur", fs=8.6)
    arrow(ax, (-2.55, 0), (-1.15, 0), color=BLUE, lw=1.6)
    ax.text(-1.85, 0.28, "action", fontsize=8, color=BLUE, ha="center")
    arrow(ax, (1.15, 0), (2.55, 0), color=ORANGE, lw=1.6)
    ax.text(1.85, 0.28, "effet", fontsize=8, color=ORANGE, ha="center")
    arrow(ax, (0, 1.4), (0, 1.1), color=GOLD, lw=1.6)
    ax.text(0, -1.85, "Trois questions pour cadrer le périmètre : à qui ? sur quoi ? dans quel but ?",
            fontsize=9.5, color=GRAY, ha="center", style="italic")
    save(fig, 3)


# ------------------------------------------------------------ schéma 4 : diagramme de contexte SysML
def fig_schema_04():
    fig, ax = diagram(9.8, 4.8, (-5.6, 5.6), (-2.7, 2.7))
    box(ax, -1.15, -0.6, 2.3, 1.2, "SYSTÈME\nventilateur", fc=TEAL_DARK, ec=TEAL_DARK,
        tc="white", weight="bold", fs=9.5)
    box(ax, -5.3, 1.15, 2.2, 0.95, "Utilisateur", fs=9)
    box(ax, -5.3, -1.9, 2.2, 0.95, "Alimentation\n(secteur / batterie)", fs=8.4)
    box(ax, 3.1, 1.15, 2.2, 0.95, "Environnement\n(air ambiant)", fs=8.4)
    box(ax, 3.1, -1.9, 2.2, 0.95, "Smartphone\n(application)", fs=8.4)
    arrow(ax, (-3.05, 1.62), (-1.2, 0.65), color=BLUE)
    ax.text(-2.6, 1.35, "ordres / états", fontsize=7.8, color=BLUE, ha="center")
    arrow(ax, (1.2, 0.65), (3.05, 1.62), color=ORANGE)
    ax.text(2.6, 1.35, "flux d'air", fontsize=7.8, color=ORANGE, ha="center")
    arrow(ax, (-3.05, -1.2), (-1.2, -0.55), color=GREEN)
    ax.text(-2.85, -0.95, "énergie", fontsize=7.8, color=GREEN, ha="center")
    arrow(ax, (3.05, -1.2), (1.2, -0.55), color=TEAL_MID, ls="--")
    ax.text(2.85, -0.95, "données Bluetooth", fontsize=7.8, color=TEAL_MID, ha="center")
    ax.text(-0.05, -0.95, "Cycle de vie du système :", fontsize=8.8, color=INK,
            va="center", ha="center", fontweight="bold")
    vie = ["Conception", "Fabrication", "Utilisation", "Fin de vie"]
    x = -2.75
    for i, label in enumerate(vie):
        box(ax, x, -1.85, 1.25, 0.62, label, fs=7.6, rad=0.04)
        if i < 3:
            arrow(ax, (x + 1.27, -1.54), (x + 1.48, -1.54), color=GRAY, lw=1.1, ms=9)
        x += 1.38
    save(fig, 4)


# ------------------------------------------------------------ schéma 5 : exigences SysML
def fig_schema_05():
    fig, ax = diagram(9.8, 4.4, (-5.6, 5.6), (-2.3, 2.3))
    box(ax, -1.85, 1.25, 3.7, 0.85, "EX-01 · Rafraîchir l'utilisateur\n(exigence parente)",
        fc=TEAL_DARK, ec=TEAL_DARK, tc="white", weight="bold", fs=9)
    enfants = [
        ("EX-101", "Démarrage si\nT > 28 °C"),
        ("EX-102", "Vitesse d'air ≥ 1,5 m/s\nà un mètre"),
        ("EX-103", "Niveau sonore maîtrisé\nà un mètre"),
        ("EX-104", "Autonomie ≥ 6 h\nsur batterie"),
    ]
    xs = [-5.35, -1.85, 1.65, 5.15]
    for (code, label), xc in zip(enfants, xs):
        box(ax, xc - 1.6, -1.35, 3.2, 1.15, f"{code}\n{label}", fs=8.2)
        arrow(ax, (0, 1.2), (xc, -0.15), color=GRAY, lw=1.0, ms=9)
        ax.add_patch(Circle((xc * 0.45, 0.52), 0.16, facecolor="white",
                            edgecolor=RED, lw=1.1, zorder=6))
        ax.plot([xc * 0.45 - 0.09, xc * 0.45 + 0.09], [0.43, 0.61], color=RED, lw=1.1, zorder=7)
        ax.plot([xc * 0.45 - 0.09, xc * 0.45 + 0.09], [0.61, 0.43], color=RED, lw=1.1, zorder=7)
    ax.text(0, -2.05, "⊗ = exigence contenue dans une exigence plus générale · critères mesurables et identifiants uniques",
            fontsize=9, color=GRAY, ha="center", style="italic")
    save(fig, 5)


# ------------------------------------------------------------ schéma 6 : storyboard
def fig_schema_06():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.5, 2.5))
    vignettes = [
        ("1 · CONTEXTE", "bureau et chaleur"), ("2 · DÉCLENCHEUR", "T > 28 °C"),
        ("3 · ACTION", "l'utilisateur interagit"), ("4 · ÉCRAN", "interface affichée"),
        ("5 · IMPRÉVU", "batterie faible"), ("6 · RÉSULTAT", "utilisateur rafraîchi"),
    ]
    pos = [(-5.3, 0.85), (-1.75, 0.85), (1.8, 0.85), (1.8, -1.75), (-1.75, -1.75), (-5.3, -1.75)]
    for (titre, texte), (x, y) in zip(vignettes, pos):
        box(ax, x, y, 3.2, 1.45, "", fs=8)
        ax.text(x + 0.18, y + 1.12, titre, fontsize=8.8, color=TEAL_DARK,
                fontweight="bold", va="center")
        ax.text(x + 0.18, y + 0.5, texte, fontsize=8.6, color=INK, va="center")
    arrow(ax, (-2.08, 1.57), (-1.77, 1.57), color=GRAY, ms=11)
    arrow(ax, (1.47, 1.57), (1.78, 1.57), color=GRAY, ms=11)
    arrow(ax, (3.4, 0.83), (3.4, -0.26), color=GRAY, ms=11)
    arrow(ax, (1.78, -1.02), (1.47, -1.02), color=GRAY, ms=11)
    arrow(ax, (-1.77, -1.02), (-2.08, -1.02), color=GRAY, ms=11)
    save(fig, 6)


# ------------------------------------------------------------ schéma 7 : carte heuristique
def fig_schema_07():
    fig, ax = diagram(9.8, 5.0, (-5.6, 5.6), (-2.9, 2.9))
    ax.add_patch(FancyBboxPatch((-1.25, -0.55), 2.5, 1.1,
                                boxstyle="round,pad=0,rounding_size=0.5",
                                facecolor=TEAL_DARK, edgecolor="none", zorder=5))
    ax.text(0, 0, "Système\nconnecté", ha="center", va="center", fontsize=10,
            color="white", fontweight="bold", zorder=6)
    branches = [
        ("Besoin", "exprimer · cadrer", -4.9, 1.55),
        ("Énergie", "batterie · moteur", -1.9, 2.05),
        ("Interface", "écran · commande", 2.6, 1.55),
        ("Matériaux", "PLA · PETG · ABS", 2.6, -2.35),
        ("Tests", "mesures · écarts", -4.9, -2.35),
    ]
    for label, detail, x, y in branches:
        ax.plot([0, x + 0.75], [0, y + 0.35], color=TEAL, lw=1.4, zorder=3)
        box(ax, x, y, 2.3, 0.78, "", fs=8)
        ax.text(x + 0.16, y + 0.5, label, fontsize=9, color=TEAL_DARK,
                fontweight="bold", va="center")
        ax.text(x + 0.16, y + 0.2, detail, fontsize=7.8, color=GRAY, va="center")
        ax.plot([x + 2.3, x + 2.75], [y + 0.39, y + 0.75], color=GRAY_LIGHT, lw=1.0)
        ax.plot([x + 2.3, x + 2.7], [y + 0.39, y + 0.05], color=GRAY_LIGHT, lw=1.0)
    save(fig, 7)


# ------------------------------------------------------------ schéma 8 : brainwriting
def fig_schema_08():
    fig, ax = diagram(9.8, 4.4, (-5.6, 5.6), (-2.3, 2.6))
    participants = ["P1", "P2", "P3", "P4", "P5", "P6"]
    idees = [
        ["minuteur", "2 vitesses", "voyant LED"],
        ["télécommande", "minuteur", "hélice large"],
        ["détect. présence", "commande voix", "minuteur"],
        ["timer OFF", "vitesse auto", "clignotement"],
        ["appli mobile", "minuteur", "reprise auto"],
        ["détect. chaleur", "commande voix", "programmation"],
    ]
    ax.text(0, 2.3, "6 participants × 3 idées × 6 tours = 108 idées en 30 minutes",
            fontsize=10.5, color=TEAL_DARK, ha="center", fontweight="bold")
    ax.text(0, 1.82, "Une colonne par participant · trois idées par feuille en cinq minutes",
            fontsize=9, color=GRAY, ha="center")
    x0, cw, ch = -5.35, 1.62, 0.62
    header_y = 0.95
    for j, p in enumerate(participants):
        x = x0 + j * cw
        ax.add_patch(Rectangle((x, header_y), cw, ch, facecolor=TEAL_DARK,
                               edgecolor="white", lw=1.2))
        ax.text(x + cw / 2, header_y + ch / 2, p, color="white", fontsize=9.5,
                ha="center", va="center", fontweight="bold")
        for i in range(3):
            y = header_y - (i + 1) * ch
            ax.add_patch(Rectangle((x, y), cw, ch, facecolor=CARD if (i + j) % 2 == 0 else "white",
                                   edgecolor=BORDER, lw=0.8))
            ax.text(x + cw / 2, y + ch / 2, idees[j][i], color=INK, fontsize=7.2,
                    ha="center", va="center")
    arrow(ax, (-4.6, -1.45), (4.4, -1.45), color=GOLD, lw=1.5, ls="--", ms=12, rad=0.25)
    ax.text(0, -2.0, "la feuille circule : chaque participant enrichit les idées des autres",
            fontsize=9, color=GOLD, ha="center", style="italic")
    save(fig, 8)


# ------------------------------------------------------------ schéma 9 : wireframe
def fig_schema_09():
    fig, ax = diagram(9.8, 5.0, (-5.6, 5.6), (-2.9, 2.9))
    ax.add_patch(FancyBboxPatch((-4.6, -2.45), 2.9, 4.9,
                                boxstyle="round,pad=0,rounding_size=0.18",
                                facecolor="white", edgecolor=TEAL_DARK, lw=1.6))
    ax.add_patch(Rectangle((-4.35, 1.55), 2.4, 0.6, facecolor=LIGHT, edgecolor=BORDER, lw=0.8))
    ax.text(-4.2, 1.85, "Titre", fontsize=8.5, color=TEAL_DARK, fontweight="bold", va="center")
    ax.add_patch(Circle((-2.2, 1.85), 0.16, facecolor=GOLD, edgecolor="none"))
    ax.add_patch(Rectangle((-4.35, -0.35), 2.4, 1.65, facecolor=CARD, edgecolor=BORDER, lw=0.8))
    for i in range(3):
        ax.plot([-4.15, -2.15], [0.85 - i * 0.42, 0.85 - i * 0.42], color=GRAY_LIGHT, lw=2.4)
    ax.add_patch(FancyBboxPatch((-4.0, -1.35), 1.7, 0.62,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                facecolor=GOLD, edgecolor="none"))
    ax.text(-3.15, -1.04, "Action", color="white", fontsize=9, ha="center", va="center",
            fontweight="bold")
    ax.add_patch(Rectangle((-4.35, -2.25), 2.4, 0.55, facecolor=LIGHT, edgecolor=BORDER, lw=0.8))
    for i in range(3):
        ax.add_patch(Circle((-3.75 + i * 0.6, -1.98), 0.1, facecolor=TEAL_MID, edgecolor="none"))
    notes = [
        ("En-tête : titre et logo", 1.85),
        ("Carte d'information au centre", 0.55),
        ("Action principale ≥ 44 × 44 px", -1.05),
        ("Navigation en bas", -1.98),
    ]
    for label, y in notes:
        arrow(ax, (-1.65, y), (-0.9, y), color=GRAY, lw=1.0, ms=9)
        ax.text(-0.75, y, label, fontsize=9.2, color=INK, va="center")
    ax.text(-0.75, -2.75, "Conception universelle : accessible à tous,\nquel que soit le handicap, l'âge ou la culture.",
            fontsize=8.8, color=GRAY, va="center", style="italic")
    save(fig, 9)


# ------------------------------------------------------------ schéma 10 : Fitts et WCAG
def fig_schema_10():
    fig = plt.figure(figsize=(9.8, 3.9))
    ax = fig.add_axes([0.02, 0.08, 0.46, 0.84])
    clean(ax)
    ax.set_xlim(-0.4, 6.4)
    ax.set_ylim(-1.6, 2.4)
    ax.set_aspect("equal")
    ax.set_title("Loi de Fitts", color=TEAL_DARK, fontsize=11, fontweight="bold", loc="left")
    ax.plot(0.3, 0, "o", color=TEAL_DARK, ms=8)
    ax.text(0.3, -0.55, "départ", fontsize=8.5, color=GRAY, ha="center")
    ax.add_patch(Rectangle((4.0, -0.55), 1.7, 1.1, facecolor=GOLD, edgecolor="none"))
    ax.text(4.85, 0, "bouton", color="white", fontsize=9, ha="center", va="center")
    cote(ax, (0.45, 0.95), (3.95, 0.95), "D : distance", lo=(0, 0.22))
    cote(ax, (4.0, -1.05), (5.7, -1.05), "W : largeur", lo=(0, -0.28))
    ax.text(3.1, 1.95, "$T = a + b\\times\\log_2(D/W + 1)$", fontsize=11, color=TEAL_DARK, ha="center")
    ax.text(3.1, 1.45, "plus D est court et W grande, plus T est court", fontsize=8.4,
            color=GRAY, ha="center", style="italic")
    ax2 = fig.add_axes([0.53, 0.08, 0.45, 0.84])
    clean(ax2)
    ax2.set_xlim(0, 6.4)
    ax2.set_ylim(-1.6, 2.4)
    ax2.set_aspect("equal")
    ax2.set_title("Contraste WCAG", color=TEAL_DARK, fontsize=11, fontweight="bold", loc="left")
    ax2.add_patch(Rectangle((0.3, -0.3), 2.6, 1.5, facecolor="#1B1B1B", edgecolor="none"))
    ax2.text(1.6, 0.45, "Texte lisible", color="white", fontsize=9.5, ha="center", va="center")
    ax2.text(1.6, -0.85, "AA ≥ 4,5 · AAA ≥ 7", fontsize=8.6, color=GREEN, ha="center")
    ax2.add_patch(Rectangle((3.5, -0.3), 2.6, 1.5, facecolor="#B9B9B9", edgecolor="none"))
    ax2.text(4.8, 0.45, "Texte peu lisible", color="#6E6E6E", fontsize=9.5, ha="center", va="center")
    ax2.text(4.8, -0.85, "contraste insuffisant", fontsize=8.6, color=RED, ha="center")
    ax2.text(3.2, 1.95, "$CR = (L_1 + 0{,}05)/(L_2 + 0{,}05)$", fontsize=11, color=TEAL_DARK, ha="center")
    ax2.text(3.2, 1.45, "luminances du texte et du fond", fontsize=8.4, color=GRAY, ha="center", style="italic")
    save(fig, 10)


# ------------------------------------------------------------ schéma 11 : chaîne CAO
def fig_schema_11():
    fig, ax = diagram(9.8, 4.4, (-5.8, 5.8), (-2.4, 2.4))
    etapes = [
        ("1 · Esquisse 2D", "contraintes et cotes"),
        ("2 · Opération", "extrusion, perçage"),
        ("3 · Pièce 3D", "pied de ventilateur"),
        ("4 · Export STL", "maillage"),
        ("5 · Trancheuse", "couches, code machine"),
        ("6 · Impression", "couche par couche"),
    ]
    xs = [-5.6 + i * 1.9 for i in range(6)]
    for i, ((titre, sous), x) in enumerate(zip(etapes, xs)):
        box(ax, x, -0.35, 1.7, 1.75, "", fs=8)
        ax.text(x + 0.85, 1.02, titre, fontsize=8.4, color=TEAL_DARK, fontweight="bold", ha="center")
        ax.text(x + 0.85, 0.28, sous, fontsize=7.4, color=GRAY, ha="center")
        if i < 5:
            arrow(ax, (x + 1.72, 0.52), (x + 1.88, 0.52), color=TEAL, lw=1.4, ms=10)
    # icône esquisse 2D cotée
    ax.plot([xs[0] + 0.35, xs[0] + 1.35, xs[0] + 1.35, xs[0] + 0.75, xs[0] + 0.75, xs[0] + 0.35],
            [-0.15, -0.15, 0.05, 0.05, -0.15, -0.15], color=TEAL_DARK, lw=1.3)
    # icône pièce 3D isométrique
    x = xs[2]
    ax.add_patch(Rectangle((x + 0.4, -0.2), 0.65, 0.45, facecolor=LIGHT, edgecolor=TEAL_DARK, lw=1.1))
    ax.add_patch(plt.Polygon([[x + 0.4, 0.25], [x + 0.6, 0.45], [x + 1.25, 0.45], [x + 1.05, 0.25]],
                             closed=True, facecolor="#D7E7E5", edgecolor=TEAL_DARK, lw=1.1))
    ax.add_patch(plt.Polygon([[x + 1.05, 0.25], [x + 1.25, 0.45], [x + 1.25, 0.0], [x + 1.05, -0.2]],
                             closed=True, facecolor="#B9D4D2", edgecolor=TEAL_DARK, lw=1.1))
    # icône impression : couches
    x = xs[5]
    for i in range(3):
        ax.add_patch(Rectangle((x + 0.35 + i * 0.05, -0.2 + i * 0.16), 1.0 - i * 0.1, 0.13,
                               facecolor=ORANGE, edgecolor="none"))
    ax.plot([x + 0.3, x + 1.4], [-0.28, -0.28], color=GRAY, lw=1.4)
    arrow(ax, (xs[5] + 0.85, -0.65), (xs[0] + 0.85, -0.65), color=GOLD, lw=1.4, ls="--", ms=12, rad=0.28)
    ax.text(0, -1.35, "boucle d'amélioration : modifier une cote met à jour la pièce 3D,\npuis mesures et corrections avant nouvelle impression",
            fontsize=9, color=GOLD, ha="center", style="italic")
    save(fig, 11)


# ------------------------------------------------------------ schéma 12 : calcul de la masse
def fig_schema_12():
    fig, ax = diagram(9.8, 4.0, (-5.6, 5.6), (-2.2, 2.2))
    box(ax, -5.3, 0.35, 2.6, 1.15, "Volume V\nestimé par la CAO", fs=9.2)
    box(ax, -1.3, 0.35, 2.6, 1.15, "Masse volumique ρ\ndu matériau choisi", fs=9.2)
    box(ax, 2.7, 0.35, 2.6, 1.15, "Masse m = ρ × V", fc=TEAL_DARK, ec=TEAL_DARK,
        tc="white", weight="bold", fs=10)
    ax.text(-1.95, 0.92, "×", fontsize=20, color=GOLD, ha="center", va="center", fontweight="bold")
    ax.text(1.95, 0.92, "=", fontsize=20, color=GOLD, ha="center", va="center", fontweight="bold")
    ax.text(0, -0.35, "Unités : m en kg · ρ en kg/m³ · V en m³", fontsize=9.5, color=GRAY, ha="center")
    box(ax, -4.4, -1.75, 8.8, 0.95,
        "Exemple PLA : V = 50 911 mm³ = 5,0911×10⁻⁵ m³ et ρ = 1240 kg/m³  ⇒  m ≈ 0,063 kg = 63 g",
        fc="#FDF6E7", ec=GOLD, fs=9.4)
    ax.text(0, 1.85, "Apports de la CAO : arbre paramétré · simulations · jumeau numérique",
            fontsize=9, color=TEAL_MID, ha="center", style="italic")
    save(fig, 12)


# ------------------------------------------------------------ schéma 13 : repère cartésien
def fig_schema_13():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    O = np.array([-3.4, -1.0])
    vec(ax, O, (3.6, 0), GRAY, lw=1.3, ms=11)
    vec(ax, O, (0, 3.1), GRAY, lw=1.3, ms=11)
    ax.text(O[0] + 3.75, O[1] - 0.12, r"$\vec{\imath}$", color=GRAY, fontsize=11)
    ax.text(O[0] - 0.38, O[1] + 3.05, r"$\vec{\jmath}$", color=GRAY, fontsize=11)
    ax.plot(*O, "o", color=TEAL_DARK, ms=5)
    ax.text(O[0] - 0.32, O[1] - 0.38, "O", color=TEAL_DARK, fontsize=11)
    M = O + np.array([2.3, 1.9])
    ax.plot([M[0], M[0]], [O[1], M[1]], ls=":", color=GRAY_LIGHT, lw=1.1)
    ax.plot([O[0], M[0]], [M[1], M[1]], ls=":", color=GRAY_LIGHT, lw=1.1)
    ax.text(M[0] + 0.14, (O[1] + M[1]) / 2, "y", color=GRAY, fontsize=9)
    ax.text((O[0] + M[0]) / 2, M[1] + 0.18, "x", color=GRAY, fontsize=9)
    vec(ax, O, (2.3, 1.9), TEAL, label="OM", lo=(0.05, 0.28))
    ax.plot(*M, "o", color=BLUE, ms=7, zorder=6)
    ax.text(M[0] + 0.12, M[1] + 0.22, "M(x, y)", color=BLUE, fontsize=10)
    vec(ax, M, (1.0, 0.5), ORANGE, label="v", lo=(0.02, 0.24))
    vec(ax, M, (0.45, -0.85), GREEN, label="a", lo=(0.28, 0))
    side_text(ax, 1.5, 1.6, [
        "Position : vecteur OM dans le repère (ı, ȷ).",
        "Vitesse et accélération : projections sur les axes.",
        "Décrit les mouvements rectilignes ou quelconques.",
    ], fs=9.2, dy=0.8)
    save(fig, 13)


# ------------------------------------------------------------ schéma 14 : repère polaire
def fig_schema_14():
    from matplotlib.patches import Arc
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    O = np.array([-3.6, -1.1])
    vec(ax, O, (3.9, 0), GRAY, lw=1.3, ms=11)
    ax.text(O[0] + 4.0, O[1] - 0.12, "x", color=GRAY, fontsize=11)
    ax.plot(*O, "o", color=TEAL_DARK, ms=5)
    ax.text(O[0] - 0.32, O[1] - 0.38, "O", color=TEAL_DARK, fontsize=11)
    theta = np.deg2rad(52)
    r = 3.0
    direction = np.array([np.cos(theta), np.sin(theta)])
    M = O + r * direction
    ortho = np.array([-np.sin(theta), np.cos(theta)])
    ax.add_patch(Arc(O, 1.5, 1.5, angle=0, theta1=0, theta2=52, color=GRAY, lw=1.1))
    ax.text(O[0] + 1.05, O[1] + 0.42, "θ", color=GRAY, fontsize=12)
    vec(ax, O, r * direction, TEAL, label="r", lo=(0.35, 0.25))
    ax.plot(*M, "o", color=BLUE, ms=7, zorder=6)
    ax.text(M[0] + 0.1, M[1] + 0.25, "M", color=BLUE, fontsize=11)
    vec(ax, M, 1.35 * direction, BLUE, label="u_r", lo=(0.3, 0.12))
    vec(ax, M, 1.35 * ortho, GREEN, label="u_θ", lo=(-0.35, 0.1))
    side_text(ax, 1.9, 1.6, [
        "M est défini par la distance r et l'angle θ.",
        "u_r : direction radiale, le long de OM.",
        "u_θ : direction orthoradiale, perpendiculaire.",
        "Adapté aux mouvements circulaires ou de rotation.",
    ], fs=9.2, dy=0.72)
    save(fig, 14)


# ------------------------------------------------------------ schéma 15 : repère de Frenet
def fig_schema_15():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    t = np.linspace(0, 1, 300)
    x = -5.0 + 6.4 * t
    y = -1.3 + 2.5 * np.sin(t * np.pi)
    ax.plot(x, y, color=TEAL_DARK, lw=2.0)
    dx = np.gradient(x, t)
    dy = np.gradient(y, t)
    d2x = np.gradient(dx, t)
    d2y = np.gradient(dy, t)
    i = 165
    T = np.array([dx[i], dy[i]])
    T = T / np.linalg.norm(T)
    a2 = np.array([d2x[i], d2y[i]])
    N = a2 - np.dot(a2, T) * T
    N = N / np.linalg.norm(N)
    M = np.array([x[i], y[i]])
    ax.plot(*M, "o", color=BLUE, ms=7, zorder=6)
    ax.text(M[0] - 0.1, M[1] + 0.3, "M", color=BLUE, fontsize=11, ha="center")
    vec(ax, M, 1.6 * T, GREEN, label="tangente T", lo=(0.1, 0.3))
    vec(ax, M, 1.6 * N, BLUE, label="normal N", lo=(0.55, 0))
    C = M + 2.3 * N
    ax.plot(*C, "o", color=GRAY, ms=4)
    ax.text(C[0], C[1] - 0.35, "centre de\ncourbure", color=GRAY, fontsize=8, ha="center")
    ax.plot([M[0], C[0]], [M[1], C[1]], ls=":", color=GRAY_LIGHT, lw=1.0)
    side_text(ax, 2.1, 1.7, [
        "T : direction du mouvement,",
        "variation de la vitesse.",
        "N : vers le centre de courbure,",
        "changement de direction.",
        "L'accélération se décompose",
        "en tangentielle et normale.",
    ], fs=9.2, dy=0.62)
    save(fig, 15)


def _three_graphs(number, title, series):
    fig, axes = plt.subplots(1, 3, figsize=(9.8, 3.0))
    for ax, (t, y, titre, note, c, ylab) in zip(axes, series):
        ax.plot(t, y, color=c, lw=2.2)
        ax.axhline(0, color=GRAY, lw=0.7, alpha=0.6)
        ax.set_title(titre, color=TEAL_DARK, fontsize=10, fontweight="bold")
        ax.set_xlabel("t (s)", fontsize=8.5, color=GRAY)
        ax.set_ylabel(ylab, fontsize=8.5, color=GRAY)
        ax.text(0.5, 0.90, note, transform=ax.transAxes, fontsize=8.2, color=GRAY,
                ha="center", style="italic")
        ax.tick_params(labelsize=7.5, colors=GRAY)
        ax.grid(True, ls=":", color="#E3E3E3")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.suptitle(title, fontsize=11, color=TEAL_DARK, fontweight="bold", y=1.04)
    save(fig, number)


# ------------------------------------------------------------ schéma 16 : MRU
def fig_schema_16():
    t = np.linspace(0, 4, 60)
    v0 = 1.1
    _three_graphs(16, "Mouvement rectiligne uniforme : vitesse constante, accélération nulle", [
        (t, v0 * t, "Position x(t)", "droite croissante", TEAL_DARK, "x (m)"),
        (t, np.full_like(t, v0), "Vitesse v(t)", "horizontale : v constante", BLUE, "v (m/s)"),
        (t, np.zeros_like(t), "Accélération a(t)", "sur l'axe zéro : a = 0", ORANGE, "a (m/s²)"),
    ])


# ------------------------------------------------------------ schéma 17 : MRUV
def fig_schema_17():
    t = np.linspace(0, 4, 60)
    a0, v0 = 0.55, 0.3
    _three_graphs(17, "Mouvement rectiligne uniformément varié : accélération constante", [
        (t, v0 * t + 0.5 * a0 * t ** 2, "Position x(t)", "parabole : x quadratique", TEAL_DARK, "x (m)"),
        (t, v0 + a0 * t, "Vitesse v(t)", "droite inclinée : v linéaire", BLUE, "v (m/s)"),
        (t, np.full_like(t, a0), "Accélération a(t)", "horizontale non nulle", ORANGE, "a (m/s²)"),
    ])


# ------------------------------------------------------------ schéma 18 : demi-tour
def fig_schema_18():
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.4))
    t = np.linspace(0, 4, 100)
    v = t - 2
    x = 0.5 * t ** 2 - 2 * t
    ax = axes[0]
    ax.plot(t, v, color=BLUE, lw=2.2)
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.axvline(2, color=GOLD, lw=1.2, ls="--")
    ax.fill_between(t, v, 0, where=v >= 0, color=GREEN, alpha=0.12)
    ax.fill_between(t, v, 0, where=v <= 0, color=RED, alpha=0.10)
    ax.annotate("1. arrêt instantané : v = 0 à t₀", xy=(2, 0), xytext=(0.4, 1.5),
                fontsize=8.6, color=TEAL_DARK,
                arrowprops=dict(arrowstyle="->", color=TEAL_DARK, lw=1.0))
    ax.annotate("2. changement de signe\nde la vitesse", xy=(2.6, 0.6), xytext=(2.3, -1.6),
                fontsize=8.6, color=TEAL_DARK,
                arrowprops=dict(arrowstyle="->", color=TEAL_DARK, lw=1.0))
    ax.set_title("Vitesse v(t)", color=TEAL_DARK, fontsize=10, fontweight="bold")
    ax.set_xlabel("t (s)", fontsize=8.5, color=GRAY)
    ax.set_ylabel("v (m/s)", fontsize=8.5, color=GRAY)
    ax = axes[1]
    ax.plot(t, x, color=TEAL_DARK, lw=2.2)
    ax.axvline(2, color=GOLD, lw=1.2, ls="--")
    ax.plot(2, -2, "o", color=RED, ms=7)
    ax.annotate("3. position de demi-tour x(t₀)", xy=(2, -2), xytext=(2.4, -0.4),
                fontsize=8.6, color=TEAL_DARK,
                arrowprops=dict(arrowstyle="->", color=TEAL_DARK, lw=1.0))
    ax.set_title("Position x(t)", color=TEAL_DARK, fontsize=10, fontweight="bold")
    ax.set_xlabel("t (s)", fontsize=8.5, color=GRAY)
    ax.set_ylabel("x (m)", fontsize=8.5, color=GRAY)
    for ax in axes:
        ax.tick_params(labelsize=7.5, colors=GRAY)
        ax.grid(True, ls=":", color="#E3E3E3")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    fig.suptitle("Méthode du demi-tour : arrêt, changement de signe, position de rebroussement",
                 fontsize=11, color=TEAL_DARK, fontweight="bold", y=1.04)
    save(fig, 18)


# ------------------------------------------------------------ schéma 19 : vecteurs et angles
def fig_schema_19():
    from matplotlib.patches import Arc
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    O = np.array([-4.6, -1.4])
    vec(ax, O, (2.6, 0), GRAY, lw=1.3, ms=11)
    vec(ax, O, (0, 2.5), GRAY, lw=1.3, ms=11)
    vec(ax, O, (-1.1, -1.1), GRAY, lw=1.3, ms=11)
    ax.text(O[0] + 2.7, O[1] - 0.1, r"$\vec{\imath}$", color=GRAY, fontsize=10)
    ax.text(O[0] - 0.35, O[1] + 2.45, r"$\vec{\jmath}$", color=GRAY, fontsize=10)
    ax.text(O[0] - 1.35, O[1] - 1.25, r"$\vec{k}$", color=GRAY, fontsize=10)
    ax.plot(*O, "o", color=TEAL_DARK, ms=5)
    A = O + np.array([0.5, 0.4])
    B = O + np.array([2.1, 2.0])
    ax.plot(*A, "o", color=BLUE, ms=5)
    ax.plot(*B, "o", color=BLUE, ms=5)
    ax.text(A[0] - 0.35, A[1] - 0.1, "A", color=BLUE, fontsize=10)
    ax.text(B[0] + 0.1, B[1] + 0.12, "B", color=BLUE, fontsize=10)
    vec(ax, A, B - A, TEAL, label="AB", lo=(0.35, 0.05))
    ax.text(A[0] + 0.9, A[1] + 1.35, "‖AB‖", color=TEAL, fontsize=9.5)
    P = np.array([0.4, -1.5])
    u = np.array([2.0, 0.7])
    v = np.array([0.9, 1.9])
    ax.plot(*P, "o", color=TEAL_DARK, ms=5)
    vec(ax, P, u, BLUE, label="u", lo=(0.1, 0.25))
    vec(ax, P, v, ORANGE, label="v", lo=(-0.25, 0.15))
    a1 = np.rad2deg(np.arctan2(u[1], u[0]))
    a2 = np.rad2deg(np.arctan2(v[1], v[0]))
    ax.add_patch(Arc(P, 1.3, 1.3, angle=0, theta1=a1, theta2=a2, color=GRAY, lw=1.1))
    mid = np.deg2rad((a1 + a2) / 2)
    ax.text(P[0] + 0.95 * np.cos(mid), P[1] + 0.95 * np.sin(mid), "θ",
            color=GRAY, fontsize=12)
    ax.text(0.4, -2.35, "produit scalaire : angle θ et test d'orthogonalité",
            fontsize=8.6, color=GRAY, ha="center", style="italic")
    side_text(ax, 3.4, 1.5, [
        "Repère orthonormé",
        "à trois axes.",
        "Vecteur AB et sa norme.",
        "Angle entre deux",
        "vecteurs.",
    ], fs=9.2, dy=0.62)
    save(fig, 19)


# ------------------------------------------------------------ schéma 20 : produit vectoriel, moments, poids
def fig_schema_20():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    O = np.array([-4.4, -1.3])
    ax.add_patch(plt.Polygon([O, O + (2.6, 0), O + (3.4, 1.5), O + (0.8, 1.5)], closed=True,
                             facecolor=LIGHT, edgecolor=BORDER, lw=1.0, zorder=2))
    vec(ax, O, (2.6, 0), BLUE, label="u", lo=(0, 0.28))
    vec(ax, O, (0.8, 1.5), ORANGE, label="v", lo=(-0.3, 0.1))
    ax.add_patch(Circle(O, 0.28, facecolor="white", edgecolor=TEAL_DARK, lw=1.4, zorder=6))
    ax.plot(*O, "o", color=TEAL_DARK, ms=4, zorder=7)
    ax.text(O[0], O[1] - 0.65, "u ∧ v : perpendiculaire\nau plan (vers l'opérateur)",
            fontsize=8.4, color=TEAL_DARK, ha="center")
    G = np.array([2.4, 0.2])
    ax.add_patch(Rectangle((G[0] - 0.9, G[1] - 0.55), 1.8, 1.1, facecolor=CARD,
                           edgecolor=TEAL_DARK, lw=1.4, zorder=4))
    ax.plot(*G, "o", color=TEAL_DARK, ms=5, zorder=6)
    ax.text(G[0] + 0.12, G[1] + 0.18, "G", color=TEAL_DARK, fontsize=10, fontweight="bold")
    vec(ax, G, (0, -1.5), TEAL_DARK, label="P (poids)", lo=(0.75, 0))
    F = G + np.array([0.9, 0.55])
    vec(ax, F, (0, 1.3), ORANGE, label="F", lo=(0.35, 0))
    A = np.array([0.9, -1.2])
    ax.plot(*A, "o", color=BLUE, ms=5, zorder=6)
    ax.text(A[0] - 0.3, A[1] - 0.3, "A", color=BLUE, fontsize=10)
    ax.plot([A[0], F[0]], [A[1], F[1]], ls=":", color=GRAY_LIGHT, lw=1.1)
    cote(ax, (A[0], A[1] - 0.35), (F[0], A[1] - 0.35), "bras de levier d", lo=(0, -0.28))
    arrow(ax, (A[0] + 0.3, A[1] + 0.35), (A[0] + 0.75, A[1] + 0.1), color=GREEN, lw=1.4, rad=0.5)
    ax.text(A[0] + 0.35, A[1] + 0.85, "moment M", color=GREEN, fontsize=9)
    ax.text(0, -2.4, "Le produit vectoriel est perpendiculaire au plan des deux vecteurs · moment = force × bras de levier",
            fontsize=8.8, color=GRAY, ha="center", style="italic")
    save(fig, 20)


# ------------------------------------------------------------ schéma 21 : torseurs et PFS
def fig_schema_21():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    ax.add_patch(Rectangle((-4.9, 0.55), 6.4, 0.28, facecolor=LIGHT, edgecolor=TEAL_DARK, lw=1.2))
    for x, nom in [(-4.4, "A"), (0.9, "B")]:
        ax.add_patch(plt.Polygon([[x - 0.28, 0.25], [x + 0.28, 0.25], [x, 0.55]], closed=True,
                                 facecolor=GRAY_LIGHT, edgecolor=GRAY, lw=1.0))
        ground(ax, x - 0.65, x + 0.65, 0.22)
        ax.text(x, -0.05, nom, color=TEAL_DARK, fontsize=11, ha="center", fontweight="bold")
        vec(ax, (x, 0.1), (0, 1.25), BLUE, label="R_n", lo=(0.42, 0))
    G = np.array([-1.7, 0.69])
    ax.plot(*G, "o", color=TEAL_DARK, ms=5, zorder=6)
    ax.text(G[0], G[1] + 0.28, "G", color=TEAL_DARK, fontsize=10, ha="center")
    vec(ax, G, (0, -1.7), TEAL_DARK, label="P (poids)", lo=(0.85, 0))
    F = np.array([-0.2, 0.83])
    vec(ax, F, (0, -1.5), ORANGE, label="F", lo=(0.35, 0))
    box(ax, 2.0, 0.6, 3.3, 1.25, "Torseur au point A\n(T_A) = { R ; M_A }_A",
        fc=TEAL_DARK, ec=TEAL_DARK, tc="white", weight="bold", fs=9.5)
    ax.text(3.65, -0.35, "Équilibre du solide immobile :", fontsize=9.2, color=INK, ha="center")
    ax.text(3.65, -0.95, "Σ F_ext = 0   et   Σ M_A = 0", fontsize=11, color=GREEN, ha="center")
    ax.text(0, -2.25, "La somme des forces est nulle et la somme des moments est nulle au point de réduction choisi.",
            fontsize=9, color=GRAY, ha="center", style="italic")
    save(fig, 21)


# ------------------------------------------------------------ schéma 22 : PFD et lois de Newton
def fig_schema_22():
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.8))
    for ax, titre, frot in zip(axes, ["Sans frottement", "Avec frottement"], [False, True]):
        clean(ax)
        ax.set_xlim(-3.2, 3.2)
        ax.set_ylim(-2.4, 2.4)
        ax.set_aspect("equal")
        ax.set_title(titre, color=TEAL_DARK, fontsize=11, fontweight="bold")
        ground(ax, -2.4, 2.4, -1.3)
        bloc(ax, -0.35, -0.6, 0.7, fc=TEAL)
        G = (0, -0.25)
        vec(ax, G, (0, 1.6), BLUE, label="R_n", lo=(0.5, 0))
        vec(ax, G, (0, -1.0), TEAL_DARK, label="P", lo=(0.4, 0))
        vec(ax, G, (1.9, 0), ORANGE, label="F", lo=(0, -0.35))
        if frot:
            vec(ax, G, (-1.5, 0), RED, label="f", lo=(0, 0.32))
        vec(ax, G, (1.2, 0.9), GREEN, label="a", lo=(0.3, 0.2))
    axes[0].text(0, -2.15, "les forces verticales se compensent,\nF produit l'accélération résultante",
                 fontsize=8.6, color=GRAY, ha="center")
    axes[1].text(0, -2.15, "le frottement s'oppose au mouvement,\nil réduit l'accélération résultante",
                 fontsize=8.6, color=GRAY, ha="center")
    fig.suptitle("Principe fondamental de la dynamique : relier les forces à l'accélération",
                 fontsize=11, color=TEAL_DARK, fontweight="bold", y=1.02)
    save(fig, 22)


# ------------------------------------------------------------ schéma 23 : plan incliné
def fig_schema_23():
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.2))
    alpha = np.deg2rad(24)
    for ax in axes:
        clean(ax)
        ax.set_xlim(-3.4, 3.4)
        ax.set_ylim(-2.6, 2.6)
        ax.set_aspect("equal")
    ax = axes[0]
    ax.set_title("Solide sur un plan incliné", color=TEAL_DARK, fontsize=11, fontweight="bold")
    x = np.array([-2.8, 2.8])
    y = np.tan(alpha) * (x + 2.8) - 1.7
    ax.plot(x, y, color=GRAY, lw=1.8)
    for xi in np.arange(-2.8, 2.8, 0.3):
        yi = np.tan(alpha) * (xi + 2.8) - 1.7
        ax.plot([xi, xi - 0.12], [yi, yi - 0.12], color=GRAY, lw=0.7)
    G = np.array([0.1, np.tan(alpha) * 2.9 - 1.7 + 0.3])
    bloc(ax, G[0] - 0.35, G[1] - 0.35, 0.7, fc=TEAL)
    vec(ax, G, (0, -1.9), TEAL_DARK, label="P", lo=(0.4, 0))
    vec(ax, G, (np.sin(alpha) * 1.7, np.cos(alpha) * 1.7), BLUE, label="R_n", lo=(0.5, 0))
    vec(ax, G, (-np.cos(alpha) * 1.3, -np.sin(alpha) * 1.3), RED, label="f", lo=(0, 0.35))
    vec(ax, G, (np.cos(alpha) * 1.2, np.sin(alpha) * 1.2), GREEN, label="a", lo=(0, -0.35))
    ax.text(-2.35, 0.9, "α", color=GRAY, fontsize=13)
    ax = axes[1]
    ax.set_title("Décomposition du poids", color=TEAL_DARK, fontsize=11, fontweight="bold")
    O = np.array([0.0, 0.6])
    vec(ax, O, (0, -2.2), TEAL_DARK, label="P", lo=(0.4, 0))
    dx = np.array([np.cos(alpha), -np.sin(alpha)])
    dy = np.array([np.sin(alpha), np.cos(alpha)])
    vec(ax, O, 1.8 * dx, GREEN, label="P_x", lo=(0.1, -0.35))
    vec(ax, O, -1.5 * dy, BLUE, label="P_y", lo=(0.45, 0.1))
    ax.text(0, 2.3, "P_x : le long du plan · P_y : perpendiculaire au plan",
            fontsize=8.4, color=GRAY, ha="center")
    P_end = O + np.array([0, -2.2])
    ax.plot([O[0] + 1.8 * dx[0], P_end[0]], [O[1] + 1.8 * dx[1], P_end[1]], ls=":", color=GRAY_LIGHT, lw=1.0)
    ax.plot([O[0] - 1.5 * dy[0], P_end[0]], [O[1] - 1.5 * dy[1], P_end[1]], ls=":", color=GRAY_LIGHT, lw=1.0)
    ax.text(0, -2.35, "avec ou sans frottement, le mouvement suit la ligne de plus grande pente",
            fontsize=8.4, color=GRAY, ha="center")
    save(fig, 23)


# ------------------------------------------------------------ schéma 24 : machine d'Atwood
def fig_schema_24():
    fig, ax = diagram(9.8, 4.8, (-5.6, 5.6), (-2.7, 2.7))
    cx, cy = -2.6, 1.75
    ground(ax, cx - 1.1, cx + 1.1, 2.35)
    ax.plot([cx, cx], [cy, 2.35], color=GRAY, lw=1.4)
    ax.add_patch(Circle((cx, cy), 0.38, facecolor="white", edgecolor=TEAL_DARK, lw=1.8, zorder=5))
    ax.plot(cx, cy, "o", color=TEAL_DARK, ms=4)
    ax.plot([cx - 0.38, cx - 0.38], [cy, -1.1], color=GRAY, lw=1.5)
    ax.plot([cx + 0.38, cx + 0.38], [cy, 0.1], color=GRAY, lw=1.5)
    bloc(ax, cx - 0.75, -1.85, 0.8, fc=TEAL, label="m₁", fs=11)
    bloc(ax, cx + 0.0, -0.65, 0.8, fc=BLUE, label="m₂", fs=11)
    vec(ax, (cx - 0.35, -1.85), (0, -0.95), TEAL_DARK, label="P₁", lo=(0.45, 0))
    vec(ax, (cx - 0.35, -1.05), (0, 0.95), GREEN, label="T", lo=(0.45, 0))
    vec(ax, (cx + 0.4, -0.65), (0, -0.95), TEAL_DARK, label="P₂", lo=(0.45, 0))
    vec(ax, (cx + 0.4, 0.15), (0, 0.95), GREEN, label="T", lo=(0.45, 0))
    vec(ax, (cx - 1.25, -1.45), (0, -0.8), ORANGE, label="a₁", lo=(0.4, 0))
    vec(ax, (cx + 1.25, -0.25), (0, 0.8), ORANGE, label="a₂", lo=(0.4, 0))
    side_text(ax, 0.6, 1.6, [
        "Deux masses suspendues par un fil",
        "passant sur une poulie.",
        "Poids P₁, P₂ de chaque masse.",
        "Tension T identique des deux côtés.",
        "Accélération a : m₁ descend, m₂ monte.",
        "Permet de mesurer g expérimentalement.",
    ], fs=9.2, dy=0.66)
    save(fig, 24)


# ------------------------------------------------------------ schéma 25 : statique
def fig_schema_25():
    fig, ax = diagram(9.8, 4.4, (-5.6, 5.6), (-2.4, 2.4))
    ground(ax, -4.9, 0.3, -1.5)
    bloc(ax, -2.75, -0.8, 0.7, fc=TEAL)
    G = (-2.4, -0.45)
    vec(ax, G, (0, -0.95), TEAL_DARK, label="P", lo=(0.4, 0))
    vec(ax, G, (0, 1.7), BLUE, label="R_n", lo=(0.5, 0))
    ax.text(-2.4, 1.55, "Σ F_ext = 0   ⇒   a = 0", fontsize=12, color=GREEN, ha="center")
    side_text(ax, 1.2, 1.2, [
        "Bloc au repos sur un plan horizontal.",
        "Poids vers le bas, réaction normale vers le haut.",
        "Les forces se compensent : accélération nulle.",
        "Immobile ou mouvement rectiligne uniforme.",
        "Condition nécessaire de stabilité.",
    ], fs=9.2, dy=0.68)
    save(fig, 25)


# ------------------------------------------------------------ schéma 26 : forces usuelles
def fig_schema_26():
    fig, axes = plt.subplots(1, 4, figsize=(9.8, 3.0))
    titres = ["Poids", "Réaction normale", "Frottement", "Tension d'un fil"]
    for ax, t in zip(axes, titres):
        clean(ax)
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-2.4, 2.4)
        ax.set_aspect("equal")
        ax.set_title(t, color=TEAL_DARK, fontsize=10, fontweight="bold")
    ax = axes[0]
    bloc(ax, -0.35, 0.3, 0.7, fc=TEAL)
    vec(ax, (0, 0.3), (0, -2.0), TEAL_DARK, label="P", lo=(0.4, 0))
    ax = axes[1]
    ground(ax, -2.2, 2.2, -1.3)
    bloc(ax, -0.35, -0.6, 0.7, fc=TEAL)
    vec(ax, (0, -0.25), (0, 1.9), BLUE, label="R_n", lo=(0.5, 0))
    ax = axes[2]
    ground(ax, -2.2, 2.2, -1.3)
    bloc(ax, -0.35, -0.6, 0.7, fc=TEAL)
    vec(ax, (0, -0.25), (1.8, 0), GRAY, label="v", lo=(0, 0.35))
    vec(ax, (0, -0.25), (-1.8, 0), RED, label="f", lo=(0, 0.35))
    ax = axes[3]
    ax.plot([0, 0], [0.4, 2.2], color=GRAY, lw=1.5)
    bloc(ax, -0.35, -0.4, 0.7, fc=TEAL)
    vec(ax, (0, 0.3), (0, 1.6), GREEN, label="T", lo=(0.45, 0))
    save(fig, 26)


# ------------------------------------------------------------ schéma 27 : portes logiques
def fig_schema_27():
    fig = plt.figure(figsize=(9.8, 4.6))
    grid = fig.add_gridspec(2, 3, height_ratios=[1.25, 1], hspace=0.55, wspace=0.25,
                            left=0.04, right=0.96, top=0.88, bottom=0.06)
    specs = [("Porte ET", "S = A · B", "ET"), ("Porte OU", "S = A + B", "OU"),
             ("Porte NON", "S = Ā", "NON")]
    for k, (titre, eq, kind) in enumerate(specs):
        ax = fig.add_subplot(grid[0, k])
        clean(ax)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.set_aspect("equal")
        ax.set_title(titre, color=TEAL_DARK, fontsize=10.5, fontweight="bold")
        if kind == "NON":
            ax.plot([0.6, 2.0], [4.4, 4.4], color=GRAY, lw=1.4)
            ax.plot([0.6, 2.0], [1.6, 1.6], color=GRAY, lw=1.4)
            ax.plot([2.0, 2.0], [4.4, 1.6], color=GRAY, lw=1.4)
            ax.text(0.3, 4.4, "A", fontsize=11, ha="center", va="center", color=TEAL_DARK)
            ax.add_patch(Circle((2.35, 3.0), 0.18, facecolor="none", edgecolor=GRAY, lw=1.4))
            ax.plot([2.53, 4.4], [3.0, 3.0], color=GRAY, lw=1.4)
        else:
            ax.plot([0.6, 2.0], [4.4, 4.4], color=GRAY, lw=1.4)
            ax.plot([0.6, 2.0], [1.6, 1.6], color=GRAY, lw=1.4)
            ax.text(0.3, 4.4, "A", fontsize=11, ha="center", va="center", color=TEAL_DARK)
            ax.text(0.3, 1.6, "B", fontsize=11, ha="center", va="center", color=TEAL_DARK)
            ax.plot([2.0, 2.0], [4.4, 1.6], color=GRAY, lw=1.4)
        ax.add_patch(Rectangle((4.4 if kind == "NON" else 2.0, 1.3), 3.2, 3.4,
                               facecolor=LIGHT, edgecolor=TEAL_DARK, lw=1.5))
        ax.text(6.0 if kind == "NON" else 3.6, 3.0, kind, fontsize=13, ha="center",
                va="center", color=TEAL_DARK, fontweight="bold")
        x_out = 7.6 if kind == "NON" else 5.2
        ax.plot([x_out, x_out + 1.6], [3.0, 3.0], color=GRAY, lw=1.4)
        ax.text(x_out + 1.85, 3.0, "S", fontsize=11, ha="center", va="center", color=TEAL_DARK)
        ax.text(5.0, 0.35, eq, fontsize=12, ha="center", color=BLUE)
    ax = fig.add_subplot(grid[1, :])
    clean(ax)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.text(0.2, 5.5, "Table de vérité (exemple : porte ET)", fontsize=10,
            color=TEAL_DARK, fontweight="bold")
    data = [("A", "B", "S"), ("0", "0", "0"), ("0", "1", "0"), ("1", "0", "0"), ("1", "1", "1")]
    for i, row in enumerate(data):
        y = 4.5 - i * 0.85
        if i == 0:
            ax.add_patch(Rectangle((0.2, y - 0.32), 3.4, 0.64, facecolor=TEAL_DARK, edgecolor="none"))
        for j, val in enumerate(row):
            ax.text(0.75 + j * 1.1, y, val, fontsize=10, ha="center", va="center",
                    color="white" if i == 0 else INK, fontweight="bold" if i == 0 else "normal")
    ax.text(4.4, 4.3, "Une table de vérité pour chaque nombre d'entrées.\nLes niveaux de tension et la zone\nindéterminée sont traités dans la version technique.",
            fontsize=9.2, color=GRAY, va="top")
    save(fig, 27)


# ------------------------------------------------------------ schéma 28 : fonctions linéaires
def fig_schema_28():
    fig, ax = diagram(9.8, 4.6, (-5.6, 5.6), (-2.6, 2.6))
    O = np.array([-4.4, -1.7])
    vec(ax, O, (4.4, 0), GRAY, lw=1.3, ms=11)
    vec(ax, O, (0, 3.4), GRAY, lw=1.3, ms=11)
    ax.text(O[0] + 4.5, O[1] - 0.12, "x", color=GRAY, fontsize=11)
    ax.text(O[0] - 0.35, O[1] + 3.35, "y", color=GRAY, fontsize=11)
    ax.plot(*O, "o", color=TEAL_DARK, ms=5)
    ax.text(O[0] - 0.3, O[1] - 0.38, "O", color=TEAL_DARK, fontsize=11)
    d = np.array([1.0, 0.85])
    ax.plot([O[0] - 0.5 * d[0], O[0] + 4.0 * d[0]], [O[1] - 0.5 * d[1], O[1] + 4.0 * d[1]],
            color=TEAL, lw=2.2)
    ax.text(O[0] + 3.1 * d[0] + 0.2, O[1] + 3.1 * d[1] + 0.25, "f(x) = a·x",
            color=TEAL, fontsize=11, fontweight="bold")
    P = O + 2.6 * d
    X = O + np.array([2.6, 0])
    Y = O + np.array([0, 2.6 * d[1]])
    ax.plot([X[0], P[0]], [X[1], P[1]], ls=":", color=GRAY_LIGHT, lw=1.1)
    ax.plot([Y[0], P[0]], [Y[1], P[1]], ls=":", color=GRAY_LIGHT, lw=1.1)
    ax.plot(*P, "o", color=BLUE, ms=7, zorder=6)
    ax.plot(*X, "o", color=BLUE, ms=5, zorder=6)
    ax.plot(*Y, "o", color=BLUE, ms=5, zorder=6)
    ax.text(P[0] + 0.15, P[1] + 0.2, "image y₀ = f(x₀)", color=BLUE, fontsize=9.5)
    ax.text(X[0] - 0.1, X[1] - 0.42, "antécédent x₀", color=BLUE, fontsize=9, ha="center")
    ax.text(Y[0] - 0.25, Y[1], "y₀", color=BLUE, fontsize=9.5, ha="right")
    ax.text(O[0] + 1.3 * d[0], O[1] + 1.3 * d[1] - 0.45, "pente a", color=TEAL, fontsize=9,
            rotation=40)
    side_text(ax, 1.6, 1.6, [
        "Droite passant par l'origine.",
        "Coefficient directeur a.",
        "Image : lire y₀ depuis x₀.",
        "Antécédent : lire x₀ depuis y₀.",
        "Capteurs, loi d'Ohm, conversions :",
        "relations proportionnelles.",
    ], fs=9.2, dy=0.66)
    save(fig, 28)


# ------------------------------------------------------------ schéma 29 : impression 3D
def fig_schema_29():
    fig, ax = diagram(9.8, 4.8, (-5.6, 5.6), (-2.7, 2.7))
    ax.add_patch(Rectangle((-4.9, -2.0), 5.4, 0.42, facecolor=GRAY_LIGHT, edgecolor=GRAY, lw=1.2))
    ax.text(-2.2, -2.35, "plateau chauffant", fontsize=9, color=GRAY, ha="center")
    couches = [(-4.3, -1.58, 4.2), (-4.1, -1.32, 3.8), (-3.9, -1.06, 3.4)]
    for x, y, w in couches:
        ax.add_patch(FancyBboxPatch((x, y), w, 0.24, boxstyle="round,pad=0,rounding_size=0.06",
                                    facecolor=ORANGE, edgecolor="none", zorder=4))
    ax.add_patch(plt.Polygon([[-3.1, 1.1], [-1.5, 1.1], [-1.95, 0.12], [-2.65, 0.12]], closed=True,
                             facecolor=TEAL_DARK, edgecolor="none", zorder=5))
    ax.plot([-2.3, -2.3], [2.35, 1.1], color=GOLD, lw=3.0, zorder=4)
    ax.text(-2.05, 2.15, "fil fondu", fontsize=9, color=GOLD, ha="left")
    ax.text(-2.3, 0.55, "buse", fontsize=9, color="white", ha="center", zorder=6)
    cote(ax, (-4.6, -0.55), (-0.9, -0.55), "v : vitesse d'avance", color=TEAL, lo=(0, 0.25))
    cote(ax, (-0.35, -1.32), (-0.35, -1.06), "h", color=GRAY, lo=(0.28, 0))
    ax.text(0.05, -1.19, "hauteur\nde couche", fontsize=8, color=GRAY, ha="left", va="center")
    cote(ax, (-3.9, -0.85), (-0.5, -0.85), "largeur du cordon", color=GRAY, lo=(0, 0.25))
    side_text(ax, 1.3, 1.7, [
        "Coupe d'impression par dépôt de fil.",
        "Débit de matière : section du cordon",
        "fois la vitesse d'avance.",
        "Volume déposé cumulé, durée d'impression,",
        "longueur de filament : à calculer.",
    ], fs=9.2, dy=0.68)
    save(fig, 29)


# ------------------------------------------------------------ schéma 30 : types de prototypes
def fig_schema_30():
    fig, ax = diagram(9.8, 4.2, (-5.6, 5.6), (-2.3, 2.3))
    cartes = [
        ("MAQUETTE D'ASPECT", "valide la forme\net l'esthétique", -5.3),
        ("PROTOTYPE FONCTIONNEL", "valide le fonctionnement,\nmême avec un aspect brut", -1.75),
        ("PREUVE DE CONCEPT", "valide le principe\nphysique", 1.8),
    ]
    for titre, texte, x in cartes:
        box(ax, x, -1.9, 3.5, 3.6, "", fs=8)
        ax.text(x + 1.75, 1.35, titre, fontsize=9.2, color=TEAL_DARK, fontweight="bold", ha="center")
        ax.text(x + 1.75, 0.15, texte, fontsize=8.8, color=INK, ha="center")
    x = -5.3 + 1.75
    ax.add_patch(Rectangle((x - 0.45, -1.35), 0.9, 0.65, facecolor=LIGHT, edgecolor=TEAL_DARK, lw=1.2))
    ax.add_patch(plt.Polygon([[x - 0.45, -0.7], [x - 0.2, -0.45], [x + 0.7, -0.45], [x + 0.45, -0.7]],
                             closed=True, facecolor="#D7E7E5", edgecolor=TEAL_DARK, lw=1.2))
    ax.add_patch(plt.Polygon([[x + 0.45, -0.7], [x + 0.7, -0.45], [x + 0.7, -1.1], [x + 0.45, -1.35]],
                             closed=True, facecolor="#B9D4D2", edgecolor=TEAL_DARK, lw=1.2))
    x = -1.75 + 1.75
    ax.add_patch(Circle((x, -1.0), 0.5, facecolor="none", edgecolor=TEAL_DARK, lw=1.6))
    ax.add_patch(Circle((x, -1.0), 0.16, facecolor=TEAL_DARK, edgecolor="none"))
    for k in range(8):
        a = k * np.pi / 4
        ax.plot([x + 0.5 * np.cos(a), x + 0.72 * np.cos(a)],
                [-1.0 + 0.5 * np.sin(a), -1.0 + 0.72 * np.sin(a)], color=TEAL_DARK, lw=2.4)
    x = 1.8 + 1.75
    ax.add_patch(Circle((x, -0.85), 0.42, facecolor="#FDF6E7", edgecolor=GOLD, lw=1.6))
    ax.add_patch(Rectangle((x - 0.18, -1.45), 0.36, 0.22, facecolor=GOLD, edgecolor="none"))
    for k in range(6):
        a = np.deg2rad(30 + k * 60)
        ax.plot([x + 0.55 * np.cos(a), x + 0.78 * np.cos(a)],
                [-0.85 + 0.55 * np.sin(a), -0.85 + 0.78 * np.sin(a)], color=GOLD, lw=1.6)
    ax.text(0, -2.15 + 0.15, "Choisir le type de prototype adapté à la phase du projet.",
            fontsize=9, color=GRAY, ha="center", style="italic")
    save(fig, 30)


# ------------------------------------------------------------ schéma 31 : chaînes info et puissance
def fig_schema_31():
    fig, ax = diagram(9.8, 4.6, (-6.0, 6.0), (-2.7, 2.7))
    ax.text(-5.7, 2.05, "Chaîne d'information — flux pointillés", fontsize=9.5,
            color=TEAL_DARK, fontweight="bold")
    info = [(-5.7, "ACQUÉRIR\ncapteur T°, batterie"), (-2.4, "TRAITER\nmicrocontrôleur,\nrapport cyclique"),
            (1.4, "COMMUNIQUER\nBluetooth, voyant,\nsmartphone")]
    for x, label in info:
        box(ax, x, 0.75, 2.9, 1.0, label, fs=8.4)
    for x0, x1 in [(-2.75, -2.45), (0.55, 1.35)]:
        arrow(ax, (x0, 1.25), (x1, 1.25), color=TEAL, lw=1.5, ls="--", ms=12)
    ax.text(-5.7, -0.55, "Chaîne de puissance — flux pleins épais", fontsize=9.5,
            color=ORANGE, fontweight="bold")
    puissance = [(-5.7, "ALIMENTER\nbatterie"), (-2.9, "DISTRIBUER\ntransistor, MLI"),
                 (-0.1, "CONVERTIR\nmoteur continu"), (2.7, "TRANSMETTRE\nhélice, flux d'air")]
    for x, label in puissance:
        box(ax, x, -1.85, 2.6, 1.0, label, fs=8.4, ec=ORANGE)
    for x0, x1 in [(-3.05, -2.95), (-0.25, -0.15), (2.55, 2.65)]:
        arrow(ax, (x0, -1.35), (x1, -1.35), color=ORANGE, lw=2.4, ms=14)
    arrow(ax, (-0.95, 0.7), (-1.6, -0.8), color=TEAL_DARK, lw=1.4, ms=12)
    ax.text(-0.55, -0.15, "ordres", fontsize=8.6, color=TEAL_DARK, style="italic")
    ax.text(0, -2.45, "Les ordres de la chaîne d'information pilotent la chaîne de puissance.",
            fontsize=9, color=GRAY, ha="center", style="italic")
    save(fig, 31)


# ------------------------------------------------------------ schéma 32 : commande et hystérésis
def fig_schema_32():
    fig = plt.figure(figsize=(9.8, 3.9))
    ax = fig.add_axes([0.05, 0.14, 0.42, 0.72])
    t = np.linspace(0, 4, 400)
    signal = np.zeros_like(t)
    for debut, largeur in [(0.0, 0.5), (1.0, 1.0), (2.0, 1.5), (3.0, 0.8)]:
        signal[(t >= debut) & (t < debut + largeur)] = 1.0
    ax.step(t, signal, where="post", color=TEAL_DARK, lw=1.8)
    ax.plot([0, 4], [0.45, 0.45], color=ORANGE, lw=1.6, ls="--")
    ax.text(2.0, 0.62, "tension moyenne proportionnelle\nà la largeur d'impulsion", fontsize=8.6,
            color=ORANGE, ha="center")
    ax.set_ylim(-0.25, 1.35)
    ax.set_xlabel("t", fontsize=9, color=GRAY)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", "1"], fontsize=8, color=GRAY)
    ax.set_title("Modulation de largeur d'impulsion\nsignal numérique tout-ou-rien",
                 color=TEAL_DARK, fontsize=10, fontweight="bold")
    ax.grid(True, ls=":", color="#E3E3E3")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax2 = fig.add_axes([0.56, 0.14, 0.42, 0.72])
    t2 = np.linspace(0, 4 * np.pi, 400)
    temp = 25 + 5 * np.sin(t2)
    ax2.axhspan(22, 28, color=GOLD, alpha=0.10)
    ax2.plot(t2, temp, color=TEAL_DARK, lw=2.0)
    ax2.axhline(28, color=RED, lw=1.3, ls="--")
    ax2.axhline(22, color=BLUE, lw=1.3, ls="--")
    ax2.text(0.1, 28.25, "seuil de démarrage : 28 °C", fontsize=8.6, color=RED)
    ax2.text(0.1, 21.1, "seuil d'arrêt : 22 °C", fontsize=8.6, color=BLUE)
    ax2.text(4 * np.pi - 0.1, 25.4, "zone d'hystérésis :\névite les cycles rapides\net l'instabilité",
             fontsize=8.6, color=GRAY, ha="right")
    ax2.set_xlabel("temps", fontsize=9, color=GRAY)
    ax2.set_ylabel("Température (°C)", fontsize=9, color=GRAY)
    ax2.set_title("Commande avec hystérésis", color=TEAL_DARK, fontsize=10, fontweight="bold")
    ax2.grid(True, ls=":", color="#E3E3E3")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    save(fig, 32)


# ------------------------------------------------------------ schéma 33 : Kanban
def fig_schema_33():
    fig, ax = diagram(9.8, 4.2, (-5.9, 5.9), (-2.5, 2.6))
    colonnes = ["Backlog\nproduit", "Backlog", "À faire", "En révision", "En test", "Terminé"]
    cards = [["vue appli", "capteur T°"], ["hélice V2", "boîtier"], ["CAO boîtier", "programme"],
             ["impression"], ["mesures air"], ["cahier des charges"]]
    cw, gap = 1.78, 0.14
    x0 = -5.75
    ax.add_patch(Rectangle((x0, 1.95), 6 * cw + 5 * gap, 0.42, facecolor="#FDF6E7",
                           edgecolor=GOLD, lw=1.0))
    ax.text(x0 + (6 * cw + 5 * gap) / 2, 2.16, "Sprint — itérations de durée fixe",
            fontsize=9, color=GOLD, ha="center", va="center", fontweight="bold")
    for j, (col, cartes) in enumerate(zip(colonnes, cards)):
        x = x0 + j * (cw + gap)
        ax.add_patch(Rectangle((x, 1.15), cw, 0.68, facecolor=TEAL_DARK, edgecolor="none"))
        ax.text(x + cw / 2, 1.49, col, fontsize=8.2, color="white", ha="center", va="center",
                fontweight="bold")
        ax.add_patch(Rectangle((x, -1.85), cw, 2.85, facecolor=CARD, edgecolor=BORDER, lw=0.8))
        for i, carte in enumerate(cartes):
            y = 0.45 - i * 0.72
            ax.add_patch(FancyBboxPatch((x + 0.12, y), cw - 0.24, 0.55,
                                        boxstyle="round,pad=0,rounding_size=0.05",
                                        facecolor="white", edgecolor=TEAL_MID, lw=1.0))
            ax.text(x + cw / 2, y + 0.275, carte, fontsize=7.2, color=INK, ha="center", va="center")
    arrow(ax, (x0, -2.25), (x0 + 6 * cw + 5 * gap, -2.25), color=GOLD, lw=1.5, ms=13)
    ax.text(x0 + (6 * cw + 5 * gap) / 2, -2.45 + 0.1, "les cartes avancent de gauche à droite",
            fontsize=8.8, color=GOLD, ha="center", style="italic")
    save(fig, 33)


# ------------------------------------------------------------ schéma 34 : Gantt 48 h
def fig_schema_34():
    taches = ["T1 · Besoin et exigences", "T2 · Veille et solutions", "T3 · CAO boîtier et hélice",
              "T4 · Programme de commande", "T5 · Impression et montage", "T6 · Intégration",
              "T7 · Tests et améliorations", "T8 · Dossier, note et oral"]
    barres = [(0, 6, True), (4, 8, False), (6, 14, True), (12, 12, False),
              (20, 10, True), (28, 8, True), (34, 8, False), (36, 12, True)]
    fig, ax = plt.subplots(figsize=(9.8, 4.4))
    for i, ((debut, duree, critique), tache) in enumerate(zip(barres, taches)):
        ax.barh(i, duree, left=debut, height=0.55,
                color=GOLD if critique else BLUE, edgecolor="none", zorder=3)
        ax.text(debut + duree / 2, i, f"{debut} → {debut + duree} h", fontsize=7.6,
                color="white", ha="center", va="center", zorder=4)
    ax.set_yticks(range(len(taches)))
    ax.set_yticklabels(taches, fontsize=8.6, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 48)
    ax.set_xticks(range(0, 49, 8))
    ax.set_xlabel("heures", fontsize=9, color=GRAY)
    ax.grid(True, axis="x", ls=":", color="#E3E3E3")
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", labelsize=8, colors=GRAY)
    ax.plot(24, -0.85, marker="D", color=TEAL_DARK, ms=7)
    ax.text(24, -1.25, "revue", fontsize=8, color=TEAL_DARK, ha="center")
    ax.plot(48, -0.85, marker="D", color=GOLD, ms=8)
    ax.text(46.5, -1.25, "oral final", fontsize=8, color=GOLD, ha="center")
    ax.set_ylim(len(taches) - 0.4, -1.6)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(facecolor=GOLD, label="chemin critique : marges nulles"),
                       Patch(facecolor=BLUE, label="programme mené en parallèle")],
              loc="lower right", fontsize=8.4, frameon=False)
    ax.set_title("Diagramme de Gantt sur 48 heures", color=TEAL_DARK, fontsize=11,
                 fontweight="bold", loc="left")
    save(fig, 34)


# ------------------------------------------------------------ schéma 35 : durée minimale et marge
def fig_schema_35():
    fig = plt.figure(figsize=(9.8, 3.8))
    ax = fig.add_axes([0.06, 0.16, 0.44, 0.68])
    taches = ["Tâche A (critique)", "Tâche B", "Tâche C (critique)"]
    barres = [(0, 10, 0, True), (2, 6, 4, False), (12, 6, 0, True)]
    for i, (debut, duree, marge, critique) in enumerate(barres):
        ax.barh(i, duree, left=debut, height=0.5, color=GOLD if critique else BLUE, zorder=3)
        if marge:
            ax.barh(i, marge, left=debut + duree, height=0.5, facecolor="none",
                    edgecolor=GRAY, hatch="//", lw=0.8, zorder=3)
            ax.text(debut + duree + marge / 2, i, f"marge {marge} h", fontsize=7.8,
                    color=GRAY, ha="center", va="center")
        else:
            ax.text(debut + duree / 2, i, "marge 0", fontsize=7.8, color="white",
                    ha="center", va="center")
    ax.set_yticks(range(3))
    ax.set_yticklabels(taches, fontsize=8.4, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 22)
    ax.set_xticks(range(0, 23, 4))
    ax.set_xlabel("heures", fontsize=8.5, color=GRAY)
    ax.grid(True, axis="x", ls=":", color="#E3E3E3")
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", labelsize=7.5, colors=GRAY)
    ax.set_title("Marge d'une tâche (zone hachurée)", color=TEAL_DARK, fontsize=10,
                 fontweight="bold", loc="left")
    ax2 = fig.add_axes([0.54, 0.10, 0.44, 0.80])
    clean(ax2)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    lignes = [
        ("Durée minimale du projet = somme des durées\ndu chemin critique (tâches sans marge).", TEAL_DARK, True),
        ("Marge = écart entre les dates de début et de fin.\nUne marge nulle signale une tâche critique\net dangereuse pour le planning.", INK, False),
        ("Oral : problématique → démarche → preuve chiffrée\navec les valeurs attendues, simulées et mesurées.", INK, False),
    ]
    y = 9.2
    for texte, couleur, bold in lignes:
        ax2.text(0.2, y, texte, fontsize=9.2, color=couleur, va="top",
                 fontweight="bold" if bold else "normal")
        y -= 3.1
    save(fig, 35)


# ------------------------------------------------------------ schéma 36 : mesures et incertitudes
def fig_schema_36():
    fig = plt.figure(figsize=(9.8, 4.4))
    ax_flow = fig.add_axes([0.03, 0.70, 0.94, 0.26])
    clean(ax_flow)
    ax_flow.set_xlim(0, 100)
    ax_flow.set_ylim(0, 10)
    etapes = ["Mesures\nrépétées", "Moyenne\nx̄", "Dispersion\nécart-type", "Incertitude\nélargie (k)"]
    for i, label in enumerate(etapes):
        x = 2 + i * 25
        box(ax_flow, x, 2.0, 20, 6, label, fs=9)
        if i < 3:
            arrow(ax_flow, (x + 20.4, 5), (x + 24.6, 5), color=TEAL, lw=1.4, ms=11)
    ax = fig.add_axes([0.07, 0.10, 0.45, 0.50])
    mesures = [1.92, 2.08, 1.98, 2.04, 1.96, 2.02]
    x = np.arange(1, len(mesures) + 1)
    ax.plot(x, mesures, "o", color=BLUE, ms=7, zorder=4, label="mesures")
    moyenne = float(np.mean(mesures))
    ax.axhline(moyenne, color=TEAL_DARK, lw=1.6, label="moyenne")
    U = 0.12
    ax.errorbar([7.2], [moyenne], yerr=[U], fmt="none", ecolor=ORANGE, elinewidth=2.2,
                capsize=6, zorder=5)
    ax.text(7.2, moyenne + U + 0.05, "résultat = moyenne ± incertitude",
            fontsize=8.6, color=ORANGE, ha="center")
    ax.axhline(2.0, color=GREEN, lw=1.2, ls="--")
    ax.text(1.0, 2.06, "référence", fontsize=8, color=GREEN)
    ax.set_xlabel("numéro de mesure", fontsize=8.5, color=GRAY)
    ax.set_ylabel("grandeur mesurée", fontsize=8.5, color=GRAY)
    ax.set_xticks(list(x) + [7.2])
    ax.set_xticklabels(list(x) + [""], fontsize=8, color=GRAY)
    ax.tick_params(axis="y", labelsize=8, colors=GRAY)
    ax.grid(True, ls=":", color="#E3E3E3")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="lower right")
    ax2 = fig.add_axes([0.56, 0.10, 0.42, 0.50])
    clean(ax2)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    side_text(ax2, 0.4, 8.8, [
        "Calculer la moyenne des mesures.",
        "Estimer l'écart-type : dispersion.",
        "Incertitude type sur la moyenne,",
        "puis incertitude élargie (facteur k).",
        "Comparer à une référence.",
        "Présenter le résultat avec son\nincertitude.",
    ], fs=9.2, dy=1.25)
    save(fig, 36)


# ------------------------------------------------------------ schéma 37 : roue de Deming
def fig_schema_37():
    fig, ax = diagram(9.8, 4.8, (-5.6, 5.6), (-2.7, 2.7))
    x = np.array([-5.0, 1.0])
    y = 0.43 * (x + 5.0) - 2.0
    ax.plot(x, y, color=GRAY, lw=2.0)
    for xi in np.arange(-5.0, 1.0, 0.35):
        yi = 0.43 * (xi + 5.0) - 2.0
        ax.plot([xi, xi - 0.16], [yi, yi - 0.16], color=GRAY, lw=0.8)
    ax.text(-2.0, -2.35, "pente de qualité croissante", fontsize=9, color=GRAY, ha="center",
            style="italic")
    cx, cy, r = -2.0, 0.55, 1.15
    ax.add_patch(Circle((cx, cy), r, facecolor="white", edgecolor=TEAL_DARK, lw=2.0, zorder=5))
    ax.plot([cx - r, cx + r], [cy, cy], color=TEAL_DARK, lw=1.4, zorder=6)
    ax.plot([cx, cx], [cy - r, cy + r], color=TEAL_DARK, lw=1.4, zorder=6)
    ax.text(cx - 0.55, cy + 0.55, "Plan", fontsize=10, color=TEAL_DARK, ha="center",
            fontweight="bold", zorder=7)
    ax.text(cx + 0.55, cy + 0.55, "Do", fontsize=10, color=TEAL_DARK, ha="center",
            fontweight="bold", zorder=7)
    ax.text(cx + 0.55, cy - 0.55, "Check", fontsize=10, color=TEAL_DARK, ha="center",
            fontweight="bold", zorder=7)
    ax.text(cx - 0.55, cy - 0.55, "Act", fontsize=10, color=TEAL_DARK, ha="center",
            fontweight="bold", zorder=7)
    for a0, a1 in [(100, 170), (10, 80), (190, 260), (280, 350)]:
        p0 = (cx + r * 0.62 * np.cos(np.deg2rad(a0)), cy + r * 0.62 * np.sin(np.deg2rad(a0)))
        p1 = (cx + r * 0.62 * np.cos(np.deg2rad(a1)), cy + r * 0.62 * np.sin(np.deg2rad(a1)))
        arrow(ax, p0, p1, color=GOLD, lw=1.4, ms=10, rad=0.3, zorder=7)
    ax.add_patch(plt.Polygon([[cx - 0.35, -1.32], [cx + 0.35, -1.32], [cx, -0.68]], closed=True,
                             facecolor=GOLD, edgecolor="none", zorder=6))
    ax.text(cx, -1.65, "cale « standardiser » : les acquis figés", fontsize=8.8, color=GOLD,
            ha="center")
    side_text(ax, 1.4, 1.8, [
        "Cycle Plan → Do → Check → Act.",
        "La roue gravit la pente en spirale.",
        "La cale empêche de redescendre :",
        "l'amélioration continue capitalise",
        "sur ce qui est standardisé.",
    ], fs=9.2, dy=0.68)
    save(fig, 37)


# ------------------------------------------------------------ schéma 38 : matrice de décision
def fig_schema_38():
    fig, ax = diagram(9.8, 3.8, (-5.9, 5.9), (-1.9, 2.5))
    largeurs = [2.3, 1.7, 1.7, 1.9, 1.9, 1.7]
    titres = ["Solution", "Coût ×3", "Masse ×2", "Résistance ×3", "Impression ×2", "Total /50"]
    lignes = [("PLA", [4, 2, 2, 5], 32, True), ("PETG", [4, 2, 4, 1], 30, False),
              ("ABS", [4, 2, 2, 1], 24, False)]
    ax.text(0, 2.2, "Matrice de décision multicritères — notes sur 5",
            fontsize=10.5, color=TEAL_DARK, ha="center", fontweight="bold")
    xs = [-5.7]
    for w in largeurs[:-1]:
        xs.append(xs[-1] + w)
    y_head = 1.25
    hh = 0.62
    for x, w, titre in zip(xs, largeurs, titres):
        ax.add_patch(Rectangle((x, y_head), w, hh, facecolor=TEAL_DARK, edgecolor="white", lw=1.0))
        ax.text(x + w / 2, y_head + hh / 2, titre, fontsize=8.6, color="white", ha="center",
                va="center", fontweight="bold")
    for i, (nom, notes, total, choisi) in enumerate(lignes):
        y = y_head - (i + 1) * hh
        fond = "#FDF6E7" if choisi else (CARD if i % 2 == 0 else "white")
        valeurs = [nom] + [str(n) for n in notes] + [str(total)]
        for j, (x, w, val) in enumerate(zip(xs, largeurs, valeurs)):
            ax.add_patch(Rectangle((x, y), w, hh, facecolor=fond, edgecolor=BORDER, lw=0.8))
            ax.text(x + w / 2, y + hh / 2, val, fontsize=9.5, ha="center", va="center",
                    color=TEAL_DARK if j in (0, 5) else INK,
                    fontweight="bold" if j in (0, 5) else "normal")
        if choisi:
            ax.text(xs[-1] + largeurs[-1] + 0.15, y + hh / 2, "← choisi", fontsize=9,
                    color=GOLD, va="center", fontweight="bold")
    ax.text(0, -1.35, "Note pondérée = somme des notes × coefficients · PLA obtient 32 points, PETG 30, ABS 24.",
            fontsize=9, color=GRAY, ha="center", style="italic")
    save(fig, 38)


# ------------------------------------------------------------ schéma 39 : vitesse de l'air
def fig_schema_39():
    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    alpha = np.linspace(0.05, 1.0, 100)
    v1 = 3.0 * alpha ** 0.7
    v2 = 2.4 * alpha ** 0.8
    ax.plot(alpha, v1, color=TEAL_DARK, lw=2.2, label="hélice V1")
    ax.plot(alpha, v2, color=GREEN, lw=2.2, label="hélice V2")
    a_mes = [0.2, 0.4, 0.6, 0.8, 1.0]
    ax.plot(a_mes, [0.9, 1.4, 1.9, 2.4, 2.8], "o", color=TEAL_DARK, ms=6)
    ax.plot(a_mes, [0.7, 1.1, 1.5, 1.9, 2.2], "s", color=GREEN, ms=6)
    ax.axhline(1.5, color=RED, lw=1.5, ls="--")
    ax.text(0.06, 1.62, "niveau exigé : 1,5 m/s à un mètre", fontsize=9, color=RED)
    ax.text(0.82, 2.95, "zone conforme", fontsize=9, color=GREEN, style="italic")
    ax.set_xlabel("rapport cyclique α", fontsize=10, color=GRAY)
    ax.set_ylabel("vitesse de l'air à 1 m (m/s)", fontsize=10, color=GRAY)
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 3.2)
    ax.tick_params(labelsize=8.5, colors=GRAY)
    ax.grid(True, ls=":", color="#E3E3E3")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=9, frameon=False, loc="upper left")
    ax.set_title("Courbe de performance : choix de l'hélice et réglage du rapport cyclique",
                 color=TEAL_DARK, fontsize=11, fontweight="bold", loc="left")
    save(fig, 39)


SCHEMAS = [fig_schema_01, fig_schema_02, fig_schema_03, fig_schema_04, fig_schema_05,
           fig_schema_06, fig_schema_07, fig_schema_08, fig_schema_09, fig_schema_10,
           fig_schema_11, fig_schema_12, fig_schema_13, fig_schema_14, fig_schema_15,
           fig_schema_16, fig_schema_17, fig_schema_18, fig_schema_19, fig_schema_20,
           fig_schema_21, fig_schema_22, fig_schema_23, fig_schema_24, fig_schema_25,
           fig_schema_26, fig_schema_27, fig_schema_28, fig_schema_29, fig_schema_30,
           fig_schema_31, fig_schema_32, fig_schema_33, fig_schema_34, fig_schema_35,
           fig_schema_36, fig_schema_37, fig_schema_38, fig_schema_39]


def generate_all():
    for fn in SCHEMAS:
        fn()


if __name__ == "__main__":
    generate_all()
    print(f"39 schémas écrits dans {OUT}")
