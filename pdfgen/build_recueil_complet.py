#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère pdfgen/recueil_technique_complet.pdf : reconstruction du contenu de
recueil_technique_complet.html en PDF, avec le style de ce document (bandeaux
bleus #1E3A5F, cartouches #EEF3F8 avec liseré gauche, formules serif centrées,
vecteurs et torseurs en vraies matrices entre parenthèses verticales,
tableaux à en-tête bleu)."""
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
pdfmetrics.registerFont(TTFont("DVS", os.path.join(FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Bold", os.path.join(FONTS, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVSerif", os.path.join(FONTS, "DejaVuSerif.ttf")))
pdfmetrics.registerFont(TTFont("DVSerif-Bold", os.path.join(FONTS, "DejaVuSerif-Bold.ttf")))
registerFontFamily("DVS", normal="DVS", bold="DVS-Bold", italic="DVS", boldItalic="DVS-Bold")
registerFontFamily("DVSerif", normal="DVSerif", bold="DVSerif-Bold", italic="DVSerif", boldItalic="DVSerif-Bold")

BLEU = colors.HexColor("#1E3A5F")
BLEU_MID = colors.HexColor("#3B6998")
TEXTE = colors.HexColor("#1E293B")
SOUS_TITRE = colors.HexColor("#334155")
FORMULE = colors.HexColor("#0F172A")
META = colors.HexColor("#475569")
BOX_BG = colors.HexColor("#EEF3F8")
BOX_BORDER = colors.HexColor("#94A3B8")
TABLE_BORDER = colors.HexColor("#CBD5E1")
ROW_ALT = colors.HexColor("#F8FAFC")
COVER_BG = colors.HexColor("#EEF2F7")
WHITE = colors.white

PAGE_W, PAGE_H = A4
ML = MR = 14 * mm
MT = MB = 16 * mm
CW = PAGE_W - ML - MR


def st(name, **kw):
    base = dict(fontName="DVS", fontSize=10.5, leading=15.75, textColor=TEXTE,
                alignment=TA_LEFT, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": st("body"),
    "coverTitle": st("coverTitle", fontName="DVS-Bold", fontSize=24, leading=28, textColor=BLEU),
    "coverSub": st("coverSub", fontSize=12, leading=16, textColor=SOUS_TITRE),
    "tocTitle": st("tocTitle", fontName="DVS-Bold", fontSize=16, leading=20, textColor=BLEU),
    "tocItem": st("tocItem", fontSize=10.5, leading=15, textColor=TEXTE),
    "band": st("band", fontName="DVS-Bold", fontSize=14, leading=18, textColor=WHITE),
    "h3": st("h3", fontName="DVS-Bold", fontSize=11.5, leading=15, textColor=BLEU),
    "boxTitle": st("boxTitle", fontName="DVS-Bold", fontSize=10.5, leading=14, textColor=BLEU),
    "formula": st("formula", fontName="DVSerif", fontSize=12, leading=16, textColor=FORMULE,
                  alignment=TA_CENTER),
    "meta": st("meta", fontSize=9.2, leading=12.5, textColor=META),
    "cell": st("cell", fontSize=9.5, leading=12, textColor=TEXTE, alignment=TA_CENTER),
    "cellHead": st("cellHead", fontName="DVS-Bold", fontSize=9.5, leading=12, textColor=WHITE,
                   alignment=TA_CENTER),
    "matrix": st("matrix", fontName="DVSerif", fontSize=10.5, leading=13, textColor=FORMULE,
                 alignment=TA_CENTER),
    "convBody": st("convBody", fontSize=9.5, leading=12.5, spaceAfter=0),
    "convMeta": st("convMeta", fontSize=8.5, leading=11, textColor=META),
}


# ------------------------------------------------------------------ blocs de base
def chapter_band(text):
    p = Paragraph(text, S["band"])
    t = Table([[p]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BLEU),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    return KeepTogether([t, Spacer(1, 14)])


def h3(text):
    p = Paragraph(text, S["h3"])
    t = Table([[p]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("LINEBEFORE", (0, 0), (0, -1), 4, BLEU_MID),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


def info_box(title, flowables, meta=None):
    content = [Paragraph(title, S["boxTitle"]), Spacer(1, 6)]
    content += flowables
    if meta:
        content += [Spacer(1, 6), Paragraph(meta, S["meta"])]
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 5, BLEU),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    return KeepTogether([t, Spacer(1, 14)])


def formula(text):
    return Paragraph(text, S["formula"])


def data_table(head, rows, widths=None, header=True, fontsize=9.5, pad=6):
    head_style = ParagraphStyle("cellHeadX", parent=S["cellHead"], fontSize=fontsize, leading=fontsize + 2.5)
    cell_style = ParagraphStyle("cellX", parent=S["cell"], fontSize=fontsize, leading=fontsize + 2.5)
    data = []
    if header:
        data.append([Paragraph(h, head_style) for h in head])
    for row in rows:
        data.append([c if isinstance(c, Flowable) else Paragraph(str(c), cell_style) for c in row])
    if widths is None:
        widths = [CW / len(data[0])] * len(data[0])
    else:
        widths = [w * CW for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("GRID", (0, 0), (-1, -1), 0.5, TABLE_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1 if header else 0), (-1, -1), [WHITE, ROW_ALT]),
    ]
    if header:
        style.append(("BACKGROUND", (0, 0), (-1, 0), BLEU))
    t.setStyle(TableStyle(style))
    return KeepTogether([t, Spacer(1, 14)])


# ------------------------------------------------------------------ matrices (vecteurs et torseurs)
class Matrix(Flowable):
    """Matrice verticale entre de vraies parenthèses dessinées (style .vec/.tors du HTML)."""

    def __init__(self, rows, bracket_w=7, pad=4):
        super().__init__()
        self.cells = [[Paragraph(c, S["matrix"]) for c in row] for row in rows]
        self.n_rows = len(self.cells)
        self.n_cols = max(len(r) for r in self.cells)
        self.bracket_w = bracket_w
        self.pad = pad
        self.col_w = []
        for j in range(self.n_cols):
            w = 0
            for row in self.cells:
                if j < len(row):
                    w = max(w, _text_width(row[j].text, font="DVSerif", size=10.5))
            self.col_w.append(w + 8)
        self.row_h = []
        for row in self.cells:
            h = max((c.wrap(1000, 1000)[1] for c in row), default=13)
            self.row_h.append(h + 2)
        self.width = sum(self.col_w) + 2 * (self.bracket_w + self.pad)
        self.height = sum(self.row_h) + 6

    def wrap(self, aw, ah):
        return self.width, self.height

    def _bracket(self, c, x, y, h, left=True):
        w = self.bracket_w
        c.setStrokeColor(FORMULE)
        c.setLineWidth(1.1)
        if left:
            c.bezier(x + w, y + h, x, y + h, x, y + 0.62 * h, x + 0.45 * w, y + 0.5 * h)
            c.bezier(x + 0.45 * w, y + 0.5 * h, x, y + 0.38 * h, x, y, x + w, y)
        else:
            c.bezier(x, y + h, x + w, y + h, x + w, y + 0.62 * h, x + w - 0.45 * w, y + 0.5 * h)
            c.bezier(x + w - 0.45 * w, y + 0.5 * h, x + w, y + 0.38 * h, x + w, y, x, y)

    def draw(self):
        c = self.canv
        x0 = self.bracket_w + self.pad
        y = self.height - 3
        for i, row in enumerate(self.cells):
            rh = self.row_h[i]
            y -= rh
            x = x0
            for j, cell in enumerate(row):
                cw = self.col_w[j]
                w, h = cell.wrap(cw, rh)
                cell.drawOn(c, x + (cw - w) / 2, y + (rh - h) / 2)
                x += cw
        top = self.height - 3
        self._bracket(c, 0, 3, top - 3, left=True)
        self._bracket(c, self.width - self.bracket_w, 3, top - 3, left=False)


import re as _re


def _text_width(text, font="DVSerif", size=12):
    plain = _re.sub(r"<[^>]+>", "", text).replace("&nbsp;", " ").replace("&amp;", "&")
    return pdfmetrics.stringWidth(plain, font, size)


def formula_line(parts, max_w=None):
    """Ligne de formule avec des matrices inline : parts = liste de str ou Matrix."""
    cells = []
    widths = []
    for p in parts:
        if isinstance(p, Flowable):
            cells.append(p)
            widths.append(p.width if isinstance(p, Matrix) else p.width)
        else:
            cells.append(Paragraph(p, S["formula"]))
            widths.append(_text_width(p) + 4)
    total = sum(widths)
    if max_w and total > max_w:
        raise ValueError(f"formule trop large : {total:.0f} > {max_w}")
    t = Table([cells], colWidths=widths)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    return t


class OverlineLine(Flowable):
    """Ligne de texte avec des segments surlignés d'une barre au-dessus (De Morgan)."""

    def __init__(self, segments, size=12):
        super().__init__()
        self.segments = segments  # [(texte, overline_bool), ...]
        self.size = size
        self.width = sum(pdfmetrics.stringWidth(t, "DVSerif", size) for t, _ in segments)
        self.height = size * 1.6

    def wrap(self, aw, ah):
        return self.width, self.height

    def draw(self):
        c = self.canv
        x = 0
        base = self.size * 0.35
        for txt, over in self.segments:
            c.setFont("DVSerif", self.size)
            c.setFillColor(FORMULE)
            c.drawString(x, base, txt)
            w = pdfmetrics.stringWidth(txt, "DVSerif", self.size)
            if over:
                c.setStrokeColor(FORMULE)
                c.setLineWidth(0.8)
                c.line(x, base + self.size * 0.95, x + w, base + self.size * 0.95)
            x += w


# ------------------------------------------------------------------ document
story = []

# ===== Couverture =====
cover_inner = [
    Paragraph("Recueil Technique Complet", S["coverTitle"]),
    Spacer(1, 10),
    Paragraph("<b>Mécanique, Torseurs, PFS, Fonctions Binaires, Réseaux &amp; Acquisition</b>", S["coverSub"]),
    Spacer(1, 6),
    Paragraph("Formulaire de référence prêt à imprimer — Conventions de cours &amp; tableaux de référence", S["coverSub"]),
]
cover = Table([[cover_inner]], colWidths=[CW])
cover.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), COVER_BG),
    ("BOX", (0, 0), (-1, -1), 2, BLEU),
    ("LEFTPADDING", (0, 0), (-1, -1), 32),
    ("RIGHTPADDING", (0, 0), (-1, -1), 32),
    ("TOPPADDING", (0, 0), (-1, -1), 40),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 40),
]))
story.append(cover)
story.append(Spacer(1, 28))
story.append(PageBreak())

# ===== Sommaire =====
story.append(Paragraph("Sommaire", S["tocTitle"]))
story.append(Spacer(1, 6))
toc_items = [
    "Chapitre 1 — Repères, vecteurs, angles, produit vectoriel, mixte &amp; double produit",
    "Chapitre 2 — Base des torseurs, moments, poids (−P), 4 cadrans de F &amp; centre de gravité",
    "Chapitre 3 — Torseurs, Principe Fondamental de la Statique (PFS) &amp; exemple résolu",
    "Chapitre 8 — Réseaux de données (TCP/IP, Ethernet, CSMA/CD, MAC, NAT, topologies)",
    "Chapitre 20 — Fonctions binaires (conversions, portes logiques, Boole, Gray, Karnaugh, Hamming)",
    "Chapitre 21 — Chaîne d'information, boucles ouverte / fermée &amp; CAN (résolution, quantum, Shannon)",
]
for item in toc_items:
    t = Table([[Paragraph(item, S["tocItem"])]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, -1), 0.6, TABLE_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(t)
story.append(Spacer(1, 24))
story.append(PageBreak())

# ===== Chapitre 1 =====
story.append(chapter_band("Chapitre 1 — Repères, vecteurs, angles &amp; produits"))
story.append(info_box(
    "Coordonnées d'un vecteur AB et norme",
    [formula_line([
        "AB =",
        Matrix([["x<sub>B</sub> − x<sub>A</sub>"], ["y<sub>B</sub> − y<sub>A</sub>"], ["z<sub>B</sub> − z<sub>A</sub>"]]),
        "; &nbsp;&nbsp; ‖AB‖ = √(x² + y² + z²)",
    ])],
    meta="Unités SI : m &nbsp;|&nbsp; Utilité : définir direction, sens et longueur entre deux points."))
story.append(info_box(
    "Produit vectoriel (1 vecteur en m, 1 vecteur en N)",
    [formula("M = AB ∧ AC = (y·z' − z·y')·i + (z·x' − x·z')·j + (x·y' − y·x')·k")],
    meta="Unités SI : N·m &nbsp;|&nbsp; Utilité : calcul du moment vectoriel et test de parallélisme (0° ou 180°)."))
story.append(info_box(
    "Angle θ, norme vectorielle, produit mixte &amp; double produit",
    [formula("cos(θ) = (u · v) / (‖u‖ · ‖v‖) &nbsp;&nbsp;;&nbsp;&nbsp; ‖AB ∧ AC‖ = ‖AB‖ · ‖AC‖ · sin(θ)<br/>"
             "Produit mixte : u · (v ∧ w) &nbsp;&nbsp;;&nbsp;&nbsp; Double produit : u ∧ (v ∧ w) = (u · w)·v − (u · v)·w")],
    meta="Unités SI : rad / ° &nbsp;|&nbsp; Utilité : angles, orthogonalité (u·v = 0) et coplanarité."))

# ===== Chapitre 2 =====
story.append(chapter_band("Chapitre 2 — Base des torseurs, moments, −P &amp; 4 cadrans de F"))
story.append(info_box(
    "Moment en 2D (convention du cours) &amp; bras de levier",
    [formula("M = y · x' − x · y' &nbsp;&nbsp;&nbsp;&nbsp; ‖M<sub>A</sub>(F)‖ = F · d")],
    meta="Unités SI : N·m (F en N, d en m) &nbsp;|&nbsp; Utilité : calculer le moment d'une force en un point."))
story.append(info_box(
    "Poids P et centre de gravité G",
    [formula_line([
        "P = m · g &nbsp;&nbsp;;&nbsp;&nbsp; P =",
        Matrix([["0"], ["−P"], ["0"]]),
        "; &nbsp;&nbsp; x<sub>G</sub> = (m<sub>1</sub>·x<sub>A</sub> + m<sub>2</sub>·x<sub>B</sub>) / (m<sub>1</sub> + m<sub>2</sub>)",
    ])],
    meta="Unités SI : N, kg, m/s² &nbsp;|&nbsp; Utilité : le poids est toujours vertical descendant (−P en y)."))
story.append(data_table(
    ["Cadran", "Angle", "Signe F<sub>x</sub> (cos)", "Signe F<sub>y</sub> (sin)", "Vecteur F"],
    [
        ["1 (droite / haut)", "n°", "+", "+", "(+F·cos θ ; +F·sin θ ; 0)"],
        ["2 (gauche / haut)", "(180 − n)°", "−", "+", "(−F·cos θ ; +F·sin θ ; 0)"],
        ["3 (gauche / bas)", "(180 + n)°", "−", "−", "(−F·cos θ ; −F·sin θ ; 0)"],
        ["4 (droite / bas)", "(360 − n)°", "+", "−", "(+F·cos θ ; −F·sin θ ; 0)"],
    ],
    widths=[0.20, 0.14, 0.15, 0.15, 0.36]))

# ===== Chapitre 3 =====
story.append(chapter_band("Chapitre 3 — Torseurs, PFS &amp; exemple résolu"))
tors1 = Matrix([["F<sub>x</sub>", "0"], ["F<sub>y</sub>", "0"], ["0", "M<sub>A</sub>(F)"]])
tors2 = Matrix([["0", "0"], ["−P", "0"], ["0", "M<sub>A</sub>(P)"]])
tors3 = Matrix([["T<sub>x</sub>", "0"], ["T<sub>y</sub>", "0"], ["0", "M<sub>A</sub>(T)"]])
tors4 = Matrix([["X<sub>A</sub>", "0"], ["Y<sub>A</sub>", "0"], ["0", "0"]])
story.append(info_box(
    "Somme des torseurs au point A &amp; équations d'équilibre",
    [formula_line([tors1, "<sub>A</sub> +", tors2, "<sub>A</sub> +", tors3, "<sub>A</sub> +", tors4, "<sub>A</sub> = 0"])],
    meta="Résolution : 1) ΣF<sub>x</sub> = 0 &nbsp;|&nbsp; 2) ΣF<sub>y</sub> = 0 &nbsp;|&nbsp; 3) ΣM<sub>A</sub> = 0 "
         "&nbsp;|&nbsp; ‖R<sub>A</sub>‖ = √(X<sub>A</sub>² + Y<sub>A</sub>²) &nbsp;|&nbsp; θ = arctan(Y<sub>A</sub> / X<sub>A</sub>)."))

# ===== Chapitre 8 =====
story.append(chapter_band("Chapitre 8 — Réseaux de données"))
story.append(info_box(
    "Règles clés TCP, IP, MAC, NAT &amp; encapsulation",
    [formula("ACK = seq<sub>reçu</sub> + longueur<sub>données</sub> &nbsp;&nbsp;|&nbsp;&nbsp; "
             "Encapsulation : Données → TCP → IP → Ethernet → Physique")],
    meta="Ports réservés : 0–1023 &nbsp;|&nbsp; Ports dynamiques : 49152–65535 &nbsp;|&nbsp; "
         "MAC : 6 octets (3 OUI + 3 série) &nbsp;|&nbsp; IPv4 : 4 octets."))

# ===== Chapitre 20 =====
story.append(chapter_band("Chapitre 20 — Fonctions binaires"))
# ===== PAGE DÉDIÉE : conversions entre bases =====
story.append(PageBreak())
story.append(h3("Conversions entre bases : décimal, binaire, hexadécimal, octal"))
S["body"] = S["convBody"]  # page conversions compacte
conversions = [
    ("Décimal → Binaire", "On divise le nombre par 2 autant de fois que possible et on lit les restes de bas en haut.",
     "77 = 1001101<sub>2</sub>"),
    ("Binaire → Décimal", "On additionne les puissances de 2 correspondant aux bits à 1.",
     "1001101<sub>2</sub> = 64 + 8 + 4 + 1 = 77"),
    ("Décimal → Hexadécimal", "On divise le nombre par 16 autant de fois que possible.",
     "77 = 4D<sub>16</sub> &nbsp;&nbsp;(4 × 16 + 13)"),
    ("Hexadécimal → Décimal", "On additionne les puissances de 16 correspondant aux chiffres.",
     "3DF7<sub>16</sub> = 3·4096 + 13·256 + 15·16 + 7 = 15863"),
    ("Binaire ↔ Hexadécimal", "Un chiffre hexadécimal vaut 4 bits : on regroupe les bits par 4.",
     "0100 1101<sub>2</sub> = 4D<sub>16</sub>"),
    ("Décimal ↔ Octal", "On divise par 8, ou on regroupe les bits par 3.",
     "77 = 115<sub>8</sub>"),
]
for titre, methode, exemple in conversions:
    story.append(Paragraph("<b>" + titre + "</b> — " + methode + "<br/><font name='DVSerif'>"
                           + exemple + "</font>", S["convBody"]))
    story.append(Spacer(1, 3))

dec_header = ["Décimal"] + [str(i) for i in range(16)]
hex_row = ["<b>Hexa</b>"] + ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F"]
bin_row = ["<b>Binaire</b>"] + ["0000", "0001", "0010", "0011", "0100", "0101", "0110", "0111",
                                "1000", "1001", "1010", "1011", "1100", "1101", "1110", "1111"]
oct_row = ["<b>Octal</b>"] + ["0", "1", "2", "3", "4", "5", "6", "7",
                                "10", "11", "12", "13", "14", "15", "16", "17"]
story.append(data_table(dec_header, [hex_row, bin_row, oct_row], header=True,
                        widths=[0.11] + [0.89 / 16] * 16, fontsize=8, pad=3))

# ===== Lien avec les tables de vérité : 2^n et nombre de colonnes =====
story.append(h3("Tables de vérité : 2<sup>n</sup> lignes et nombre de colonnes"))
story.append(Paragraph(
    "Pour <b>n entrées</b>, il existe <b>2<sup>n</sup> combinaisons</b> possibles : le tableau de vérité "
    "comporte donc <b>2<sup>n</sup> lignes</b>. n = 1 → 2 lignes ; n = 2 → 4 lignes ; n = 3 → 8 lignes ; "
    "n = 4 → 16 lignes. Le tableau comporte <b>n colonnes d'entrées</b> plus les colonnes de sorties : "
    "<b>n + m colonnes</b> au total pour m sorties.", S["body"]))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Exemple : la table de vérité du chapitre (n = 2 entrées e₁, e₂ et 8 sorties OUI, NON, ET, OU, XOR, NAND, "
    "NOR, XNOR) a 2² = <b>4 lignes</b> et 2 + 8 = <b>10 colonnes</b>. Pour n = 3 entrées : 2³ = <b>8 lignes</b>.",
    S["convBody"]))
story.append(Spacer(1, 5))
story.append(data_table(
    ["a", "b", "c", "ET (a·b·c)", "OU (a+b+c)", "XOR (a⊕b⊕c)"],
    [
        ["0", "0", "0", "0", "0", "0"],
        ["0", "0", "1", "0", "1", "1"],
        ["0", "1", "0", "0", "1", "1"],
        ["0", "1", "1", "0", "1", "0"],
        ["1", "0", "0", "0", "1", "1"],
        ["1", "0", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "1", "0"],
        ["1", "1", "1", "1", "1", "1"],
    ], header=True, fontsize=8, pad=3))
story.append(Paragraph("Table de vérité pour n = 3 entrées (a, b, c) : 2³ = 8 lignes, 3 + 3 = 6 colonnes.",
                       S["convMeta"]))
story.append(PageBreak())
S["body"] = st("body")  # retour au style normal pour le reste du document

# ===== Codes & unités mémoire (reste du chapitre 20) =====
story.append(info_box(
    "Codes &amp; unités mémoire",
    [formula("7065<sub>10</sub> = 7·10³ + 0·10² + 6·10¹ + 5·10⁰ &nbsp;&nbsp;;&nbsp;&nbsp; "
             "77<sub>10</sub> = 1001101<sub>2</sub> = 4D<sub>16</sub> &nbsp;&nbsp;;&nbsp;&nbsp; "
             "3DF7<sub>16</sub> = 15863<sub>10</sub>")],
    meta="DCB : 4 bits par chiffre (8|4|2|1) &nbsp;|&nbsp; Gray : 1er bit gardé, XOR adjacents &nbsp;|&nbsp; "
         "1 Kio = 1024 o &nbsp;|&nbsp; 1 Mio = 1024² o."))
story.append(info_box(
    "Algèbre de Boole &amp; lois de De Morgan",
    [OverlineLine([("a + b", True), (" = ", False), ("a", True), (" · ", False), ("b", True)]),
     Spacer(1, 6),
     OverlineLine([("a · b", True), (" = ", False), ("a", True), (" + ", False), ("b", True)]),
     Spacer(1, 6),
     OverlineLine([("a", True), (" = a", False)])],
    meta="Nombre de lignes d'une table de vérité : 2<sup>n</sup> (n = nombre d'entrées)."))
vrai_head = ["e<sub>1</sub>", "e<sub>2</sub>", "OUI (e<sub>1</sub>)", "NON (e<sub>1</sub>)",
               "ET (e<sub>1</sub>·e<sub>2</sub>)", "OU (e<sub>1</sub>+e<sub>2</sub>)",
               "XOR (e<sub>1</sub>⊕e<sub>2</sub>)", "NAND", "NOR", "XNOR"]
vrai_rows = [
    ["0", "0", "0", "1", "0", "0", "0", "1", "1", "1"],
    ["0", "1", "0", "1", "0", "1", "1", "1", "0", "0"],
    ["1", "0", "1", "0", "0", "1", "1", "1", "0", "0"],
    ["1", "1", "1", "0", "1", "1", "0", "0", "0", "1"],
]
story.append(data_table(vrai_head, vrai_rows))
story.append(h3("Disposition Karnaugh / Gray (00, 01, 11, 10)"))
story.append(data_table(
    ["a \\ b", "00", "01", "11", "10"],
    [
        ["<b>0</b>", "S<sub>0,00</sub>", "S<sub>0,01</sub>", "S<sub>0,11</sub>", "S<sub>0,10</sub>"],
        ["<b>1</b>", "S<sub>1,00</sub>", "S<sub>1,01</sub>", "S<sub>1,11</sub>", "S<sub>1,10</sub>"],
    ]))
story.append(h3("Code de Hamming (7,4) — Tableaux de référence"))
story.append(data_table(
    ["Position", "1", "2", "3", "4", "5", "6", "7"],
    [
        ["<b>Rôle</b>", "<b>c</b>", "<b>b</b>", "<b>i<sub>0</sub></b>", "<b>a</b>", "<b>i<sub>1</sub></b>", "<b>i<sub>2</sub></b>", "<b>i<sub>3</sub></b>"],
        ["<b>Émission (d = 1011)</b>", "1", "0", "1", "0", "1", "0", "1"],
        ["<b>Réception (reçu 1010111)</b>", "1", "0", "1", "0", "1", "1", "1"],
    ],
    widths=[0.28] + [0.72 / 7] * 7))
story.append(Paragraph(
    "Contrôles : c → (1,3,5,7) ; b → (2,3,6,7) ; a → (4,5,6,7). Parité paire : si le nombre de 1 est impair, "
    "on ajoute 1. Sur 1010111, syndrome a'b'c' = 110₂ = 6 → erreur en position 6.", S["body"]))
story.append(Spacer(1, 14))

# ===== Chapitre 21 =====
story.append(chapter_band("Chapitre 21 — Chaîne d'information, boucles &amp; CAN"))
story.append(info_box(
    "Résolution, quantum, période d'échantillonnage &amp; Shannon",
    [formula("N = 2<sup>n</sup> &nbsp;&nbsp;;&nbsp;&nbsp; q = PE / 2<sup>n</sup> &nbsp;&nbsp;;&nbsp;&nbsp; "
             "T = n<sub>div</sub> · S<sub>h</sub> &nbsp;&nbsp;;&nbsp;&nbsp; f<sub>e</sub> &gt; 2 · f<sub>max</sub>")],
    meta="Unités SI : V (q en mV si ×10³), s, Hz &nbsp;|&nbsp; États logiques : bas = 0 V, haut = 5 V &nbsp;|&nbsp; "
         "Boucle fermée : erreur = consigne − mesure."))


# ------------------------------------------------------------------ build
class RecueilDoc(BaseDocTemplate):
    def __init__(self, path, **kw):
        super().__init__(path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                         topMargin=MT, bottomMargin=MB, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        self.addPageTemplates([PageTemplate(id="page", frames=[frame])])


OUT = os.environ.get("RECUEIL_COMPLET_OUT", os.path.join(HERE, "recueil_technique_complet.pdf"))
doc = RecueilDoc(OUT, title="Recueil Technique Complet",
                 author="Recueil Technique")
doc.build(story)
print("written", OUT)
