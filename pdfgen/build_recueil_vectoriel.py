#!/usr/bin/env python3
"""Régénère pdfgen/Recueil_vectoriel_et_mecanique.pdf dans la charte exacte de
l'original : même format, même style, même design.

Seuls le sommaire (mis à jour) et le chapitre F « Mémo méthode » (placé au
début, pages 2-7) sont nouveaux. La page de garde (page 1), l'introduction
(page 9) et les pages 4 à 27 du PDF source (pages 10-33) sont reprises telles
quelles ; seul le numéro de page imprimé en pied de page est recouvert puis
renuméroté (+6 pour les pages 4-27, +6 pour l'introduction qui passe de 3 à 9).

Le PDF source n'est pas versionné : fournir son chemin via RECUEIL_VECT_SRC.

Usage :
    RECUEIL_VECT_SRC=/chemin/source.pdf python3 pdfgen/build_recueil_vectoriel.py

Sortie personnalisable avec RECUEIL_VECT_OUT=/chemin/sortie.pdf
(defaut : pdfgen/Recueil_vectoriel_et_mecanique.pdf).
"""
import hashlib
import io
import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# Computer Modern : la police TeX des formules de l'original
plt.rcParams["mathtext.fontset"] = "cm"
from PIL import Image as PILImage

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage, KeepTogether,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="recueil_vectoriel_")
FORM_DIR = os.path.join(HERE, "assets", "formulas_cm")
os.makedirs(FORM_DIR, exist_ok=True)
ORIGINAL = os.environ.get("RECUEIL_VECT_SRC", "Recueil_vectoriel_et_mecanique.pdf")
OUT = os.environ.get("RECUEIL_VECT_OUT", os.path.join(HERE, "Recueil_vectoriel_et_mecanique.pdf"))

# ------------------------------------------------------------------ polices Inter (charte d'origine)
FONT_DIR = os.path.join(HERE, "fonts")
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf"),
                   ("Inter-SemiBoldItalic", "Inter-SemiBoldItalic.ttf"),
                   ("Inter-BoldItalic", "Inter-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic",
                   boldItalic="Inter-BoldItalic")

# ------------------------------------------------------------------ couleurs (charte d'origine)
TEAL_DARK = colors.HexColor("#12383D")
TEAL_MID = colors.HexColor("#2E6261")
TEAL = colors.HexColor("#1F6B67")
GOLD = colors.HexColor("#D9A33A")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")
MINT = colors.HexColor("#A5C4C2")
CARD_BORDER = colors.HexColor("#E5E0D5")
NOTE_BG = colors.HexColor("#EAF1F1")
CREAM = colors.HexColor("#FBF9F3")
WHITE = colors.white
FORMULA_HEX = "#24221D"

# Accents du sommaire de l'original (roue de couleurs par famille de chapitres)
ACCENT = {
    "F": "#7B4B7A", "→": "#6D6A61",
    "1": "#1F6B67", "2": "#595B99", "3": "#895B38", "4": "#336B8C", "5": "#3D6E4F",
    "A": "#1F6B67", "B": "#895B38", "C": "#595B99", "D": "#336B8C", "E": "#3D6E4F",
}

# ------------------------------------------------------------------ géométrie (marges 46 pt comme l'original)
PAGE_W, PAGE_H = A4
ML = MR = 46
MT = 46
MB = 42
CW = PAGE_W - ML - MR
HEADER = ("Recueil technique — formulaire d'ingénierie — Calcul vectoriel, torseurs "
          "et mécanique du solide")

# ------------------------------------------------------------------ styles (charte d'origine)
def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.1, leading=12.5, textColor=GRAY,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "bandNum": st("bandNum", fontName="Inter-Bold", fontSize=31, leading=34, textColor=MINT, spaceAfter=0),
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=18.6, leading=22, textColor=WHITE, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=8.5, leading=11, textColor=colors.HexColor("#E4EDED"), spaceAfter=0),
    "secLabel": st("secLabel", fontName="Inter-Bold", fontSize=8, leading=10, textColor=TEAL,
                   spaceBefore=10, spaceAfter=1),
    "secTitle": st("secTitle", fontName="Inter-Bold", fontSize=12, leading=15, textColor=INK,
                   spaceBefore=0, spaceAfter=7),
    "subhead": st("subhead", fontName="Inter-SemiBold", fontSize=9.2, leading=12, textColor=INK,
                  spaceBefore=8, spaceAfter=5),
    "cardTitle": st("cardTitle", fontName="Inter-SemiBold", fontSize=9.2, leading=12, textColor=INK, spaceAfter=3),
    "units": st("units", fontSize=7.7, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.2, leading=11, textColor=INK, spaceAfter=0),
    "noteTitle": st("noteTitle", fontName="Inter-Bold", fontSize=7.4, leading=9.5, textColor=TEAL, spaceAfter=3),
    "noteText": st("noteText", fontSize=9, leading=12.5, textColor=INK, spaceAfter=0),
    "body": st("body"),
    "bullet": st("bullet", leftIndent=14, bulletIndent=2, spaceAfter=2),
    "cellHead": st("cellHead", fontName="Inter-SemiBold", fontSize=9, leading=11.5, textColor=WHITE, spaceAfter=0),
    "cell": st("cell", fontSize=8.6, leading=11, textColor=INK, spaceAfter=0),
}

# ------------------------------------------------------------------ formules (LaTeX -> PNG, Computer Modern)
DPI = 300


def formula_image(tex, fs=11, color=FORMULA_HEX, max_width=CW - 18):
    if not tex.strip().startswith("$"):
        tex = f"${tex}$"
    key = hashlib.md5(f"cm|{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    width = w * 72.0 / DPI
    height = h * 72.0 / DPI
    echelle = min(1.0, max_width / width)  # aucune formule ne déborde de sa carte
    if echelle < 1.0:
        print(f"  formule réduite à {echelle:.0%} pour tenir dans la carte : {tex[:60]}")
    return RLImage(path, width=width * echelle, height=height * echelle)


# ------------------------------------------------------------------ cartes (charte d'origine)
def _card(content, background=WHITE, border=CARD_BORDER, gap=5):
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), background),
        ("BOX", (0, 0), (-1, -1), 0.55, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([t, Spacer(1, gap)])


def entry_card(title, texs, units=None, desc=None):
    """Carte de formule de l'original : titre, une ou plusieurs formules, unités, description."""
    content = []
    if title:
        content.append(Paragraph(title, S["cardTitle"]))
    for tex in texs:
        content.append(Spacer(1, 2))
        content.append(formula_image(tex))
    if units:
        content.append(Spacer(1, 3))
        content.append(Paragraph(units, S["units"]))
    if desc:
        content.append(Spacer(1, 3))
        content.append(Paragraph(desc, S["desc"]))
    return _card(content)


def note_card(title, text):
    inner = [Paragraph(title, S["noteTitle"]), Paragraph(text, S["noteText"])]
    return _card(inner, background=NOTE_BG, border=colors.HexColor("#D5E4E0"), gap=8)


def data_table(head, rows, widths=None):
    if widths is None:
        widths = [1.0 / len(head)] * len(head)
    widths = [w * CW for w in widths]
    head_cells = [Paragraph(h, S["cellHead"]) for h in head]
    body = [[Paragraph(str(c), S["cell"]) for c in row] for row in rows]
    t = Table([head_cells] + body, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL_DARK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, CREAM]),
        ("GRID", (0, 0), (-1, -1), 0.4, CARD_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t, Spacer(1, 10)])


def chapter_band(num, title, subtitle=None, num_color=MINT):
    left = Paragraph(num, ParagraphStyle("bandNumX", parent=S["bandNum"], textColor=num_color))
    right = [Paragraph(title, S["bandTitle"])]
    if subtitle:
        right.append(Paragraph(subtitle, S["bandSub"]))
    t = Table([[left, right]], colWidths=[50, CW - 50])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (0, 0), 16),
        ("LEFTPADDING", (1, 0), (1, 0), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))
    return KeepTogether([t, Spacer(1, 12)])


def bullets(items):
    return [Paragraph(x, S["bullet"], bulletText="•") for x in items]


# ------------------------------------------------------------------ en-têtes / pieds de page (mesures de l'original)
class RecueilDoc(BaseDocTemplate):
    def __init__(self, path, offset=0, **kw):
        super().__init__(path, pagesize=A4, leftMargin=ML, rightMargin=MR,
                         topMargin=MT, bottomMargin=MB, **kw)
        self.offset = offset
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        self.addPageTemplates([PageTemplate(id="page", frames=[frame], onPage=self._deco)])

    def _deco(self, canvas, doc):
        canvas.saveState()
        canvas.setFont("Inter", 7.2)
        canvas.setFillColor(GRAY)
        canvas.drawString(ML, PAGE_H - 29, HEADER)
        canvas.setStrokeColor(CARD_BORDER)
        canvas.setLineWidth(0.55)
        canvas.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)
        canvas.setFont("Inter", 7.5)
        canvas.setFillColor(GRAY_LIGHT)
        canvas.drawCentredString(PAGE_W / 2, 21, str(doc.page + self.offset))
        canvas.restoreState()


def construire(path, story, offset=0):
    doc = RecueilDoc(path, offset=offset)
    doc.build(story)


# ================================================================== 1. chapitre F (pages 2-7)
F = []
F.append(chapter_band("F", "Mémo méthode — vecteurs, forces, moments et PFS",
                      "Repères · produit vectoriel · angles · quatre cadrans · poids · moments 2D/3D · torseurs · PFS · exemple résolu"))
F.append(Paragraph("Ce chapitre est autonome et bien séparé des autres : il regroupe la méthode de cours pas à pas, "
                   "avec les signes, les unités et un exemple entièrement résolu. Chaque carte donne la formule, "
                   "son unité et son utilisation.", S["body"]))

# ---- F1 : repères, vecteur AB, angles et opérations
F.append(Paragraph("F1", S["secLabel"]))
F.append(Paragraph("Repères, vecteur AB, angles et opérations", S["secTitle"]))
F.append(entry_card("Caractéristiques du vecteur AB : direction, sens, norme", [],
                    desc="Un vecteur AB→ est défini par sa direction (la droite (AB)), son sens (de A vers B) et sa norme ‖AB→‖."))
F.append(entry_card("Vecteur AB dans un repère orthonormé (O, i, j, k)",
                    [r"\vec{AB} = (x_B - x_A)\,\vec{i} + (y_B - y_A)\,\vec{j} + (z_B - z_A)\,\vec{k}"],
                    units="m si les coordonnées sont en mètres",
                    desc="Sous forme de vecteur colonne : composantes (x_B − x_A ; y_B − y_A ; z_B − z_A)."))
F.append(entry_card("Norme (longueur) du vecteur AB",
                    [r"\|\vec{AB}\| = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}"],
                    units="m", desc="La norme se calcule à partir des trois composantes du vecteur."))
F.append(entry_card("Relation de Chasles (somme de vecteurs)",
                    [r"\vec{u} + \vec{v} = (x + x')\,\vec{i} + (y + y')\,\vec{j} + (z + z')\,\vec{k}"]
                    ,
                    units="m", desc="On additionne composante par composante : AB→ + BC→ = AC→."))
F.append(entry_card("Test d'orthogonalité (produit scalaire nul)",
                    [r"\vec{u} \cdot \vec{v} = x\,x' + y\,y' + z\,z' = 0 \;\Longrightarrow\; \vec{u} \perp \vec{v}"],
                    units="sans unité", desc="Deux vecteurs dont le produit scalaire est nul sont perpendiculaires."))
F.append(PageBreak())

# ---- F2 : produit vectoriel, angles et parallélisme
F.append(Paragraph("F2", S["secLabel"]))
F.append(Paragraph("Produit vectoriel, angles et parallélisme", S["secTitle"]))
F.append(entry_card("Formule du produit vectoriel",
                    [r"\vec{AB} \wedge \vec{AC} = (y z' - z y')\,\vec{i} + (z x' - x z')\,\vec{j} + (x y' - y x')\,\vec{k}"],
                    units="au carré des unités des facteurs",
                    desc="Avec AB = (x ; y ; z) et AC = (x' ; y' ; z') : le résultat est un vecteur orthogonal au plan (AB, AC)."))
F.append(entry_card("Produit vectoriel position × force : le moment",
                    [r"\vec{r} \wedge \vec{F} = (y z' - z y')\,\vec{i} + (z x' - x z')\,\vec{j} + (x y' - y x')\,\vec{k}"],
                    units="N·m si r est en m et F en N",
                    desc="Le résultat est un vecteur moment M exprimé sur la base (i, j, k)."))
F.append(entry_card("Angle θ avec le cosinus (produit scalaire)",
                    [r"\cos(\theta) = \frac{\vec{u} \cdot \vec{v}}{\|\vec{u}\| \, \|\vec{v}\|}",
                     r"\;\Longrightarrow\; \theta = \arccos(\dots)"],
                    units="sans unité ; θ en degrés ou en radians",
                    desc="Le cosinus de l'angle entre deux vecteurs s'obtient par le produit scalaire divisé par le produit de leurs normes."))
F.append(entry_card("Norme du produit vectoriel (avec le sinus)",
                    [r"\|\vec{AB} \wedge \vec{AC}\| = \|\vec{AB}\| \times \|\vec{AC}\| \times \sin(\theta)"],
                    units="au carré des unités des facteurs",
                    desc="La norme du produit vectoriel mesure aussi l'aire du parallélogramme construit sur AB et AC."))
F.append(entry_card("Test de parallélisme",
                    [r"\vec{AB} \wedge \vec{AC} = \vec{0} \quad \text{et} \quad \sin(\theta) = 0 \;\Longrightarrow\; \vec{AB} \parallel \vec{AC}"],
                    units="sans unité",
                    desc="Angle de 0° ou de 180° ; le produit vectoriel est aussi nul si l'un des vecteurs est nul."))
F.append(entry_card("Rappels complémentaires",
                    [r"\text{Produit mixte : } \vec{u} \cdot (\vec{v} \wedge \vec{w})",
                     r"\text{Double produit vectoriel : } \vec{u} \wedge (\vec{v} \wedge \vec{w}) = (\vec{u} \cdot \vec{w})\,\vec{v} - (\vec{u} \cdot \vec{v})\,\vec{w}"],
                    desc="Le produit mixte donne un nombre (test de coplanarité) ; le double produit vectoriel se développe en deux termes."))
F.append(PageBreak())

# ---- F3 : repérage d'une force F (quatre cadrans) et du poids P
F.append(Paragraph("F3", S["secLabel"]))
F.append(Paragraph("Repérage d'une force F (les quatre cadrans) et du poids P", S["secTitle"]))
F.append(entry_card("Formule générale de projection de F",
                    [r"\vec{F} = \|\vec{F}\| \times \cos(\theta) \times \vec{i} + \|\vec{F}\| \times \sin(\theta) \times \vec{j}"],
                    units="F en N",
                    desc="Le résultat donne les composantes (F_x ; F_y) en newtons ; les signes dépendent du cadran dans lequel se trouve la force."))
cadran = [
    ["Cadran", "Position", "Angle", "F_x", "F_y", "Vecteur F (en N)"],
    ["1", "droite / haut", "n°", "+F cos θ", "+F sin θ", "(+F cos θ ; +F sin θ ; 0)"],
    ["2", "gauche / haut", "(180 − n)°", "−F cos θ", "+F sin θ", "(−F cos θ ; +F sin θ ; 0)"],
    ["3", "gauche / bas", "(180 + n)°", "−F cos θ", "−F sin θ", "(−F cos θ ; −F sin θ ; 0)"],
    ["4", "droite / bas", "(360 − n)°", "+F cos θ", "−F sin θ", "(+F cos θ ; −F sin θ ; 0)"],
]
F.append(data_table(cadran[0], cadran[1:], widths=[0.09, 0.20, 0.15, 0.15, 0.15, 0.26]))
F.append(Paragraph("Règle des signes : au cadran 1, cos et sin sont positifs ; au cadran 2, cos est négatif et sin positif ; "
                   "au cadran 3, les deux sont négatifs ; au cadran 4, cos est positif et sin négatif.", S["body"]))
F.append(entry_card("Centre de gravité G",
                    [r"x_G = \frac{m_1 \times x_A + m_2 \times x_B}{m_1 + m_2}"],
                    units="masses en kg, positions en m",
                    desc="Le centre de gravité est le barycentre des masses ; la même formule vaut pour y_G."))
F.append(entry_card("Poids total P",
                    [r"P = m_{\mathrm{total}} \times g, \qquad g = 9{,}81\ \mathrm{m/s}^2 \ \mathrm{ou}\ 10\ \mathrm{N/kg}"],
                    units="P en N, masses en kg",
                    desc="Si les masses sont données en grammes, diviser par 1 000 avant de calculer."))
F.append(entry_card("Écriture vectorielle du poids",
                    [r"\vec{P} = (0\,;\,-P\,;\,0)"],
                    units="N",
                    desc="Le poids est toujours vertical vers le bas : il s'écrit en y avec un signe moins devant P. "
                         "Si la force P est appliquée horizontalement sur un schéma tourné : P = (−P ; 0 ; 0)."))
F.append(entry_card("Comparaison : la masse monte ou descend", [],
                    desc="• Si F &lt; P : la masse descend.<br/>• Si F &gt; P : la masse monte.<br/>• Si F = P : la masse ne bouge pas."))
F.append(PageBreak())

# ---- F4 : moments d'une force en 2D et en 3D
F.append(Paragraph("F4", S["secLabel"]))
F.append(Paragraph("Moments d'une force (en 2D et en 3D)", S["secTitle"]))
F.append(entry_card("Moment en 2D (bras de levier)",
                    [r"\|\vec{M}_A(\vec{F})\| = F \times d"],
                    units="F en N, d en m (si d est en cm, diviser par 100), M en N·m",
                    desc="Capacité d'une force à faire tourner un objet autour d'un point A ; au point d'application de la force, le moment vaut 0."))
F.append(entry_card("Bras de levier non donné directement",
                    [r"HI = HB \times \sin(\theta) \;\Longrightarrow\; \|\vec{M}_I(\vec{F})\| = \|\vec{F}\| \times \|HI\|"],
                    units="longueurs en m, moment en N·m",
                    desc="Le bras de levier est la distance du point de calcul à la ligne d'action de la force."))
F.append(entry_card("Moment vectoriel en 3D (aussi valable en 2D)",
                    [r"\vec{M}_I(\vec{F}) = \overrightarrow{BI} \wedge \vec{F}",
                     r"\mathrm{si}\ \overrightarrow{BI} = (x\,;\,y\,;\,z)\ \mathrm{et}\ \vec{F} = (x'\,;\,y'\,;\,z')\ :",
                     r"\vec{M}_I(\vec{F}) = (y z' - z y'\,;\; z x' - x z'\,;\; x y' - y x')"],
                    units="N·m",
                    desc="Pour un point I et une force F appliquée en B, le moment se calcule avec le vecteur BI et la force F."))
F.append(entry_card("Moment en 2D : composante sur k",
                    [r"M_z = x \times F_y - y \times F_x"],
                    units="N·m, avec AB en m et F en N",
                    desc="C'est la composante z de AB∧F, avec AB = (x ; y) et F = (x' ; y') = (F_x ; F_y). "
                         "Si l'on écrit F∧AB à la place, on obtient l'opposé : y F_x − x F_y."))
F.append(note_card("POINT DE VIGILANCE",
                   "Ne pas mélanger les conventions de signe dans un même calcul. Dans tout le recueil, "
                   "M_z = x F_y − y F_x pour le produit vectoriel AB∧F, avec le vecteur k sortant du plan ; "
                   "en inversant l'ordre du produit vectoriel, le signe du moment change."))
F.append(PageBreak())

# ---- F5 : torseurs et PFS
F.append(Paragraph("F5", S["secLabel"]))
F.append(Paragraph("Torseurs et PFS : résolution complète des équations", S["secTitle"]))
F.append(entry_card("Préparer les données avant d'écrire les torseurs", [],
                    desc="• Barre AB horizontale (suspendue en B) : AB = (AB ; 0 ; 0).<br/>"
                         "• Barre AB inclinée d'un angle θ : x_B = AB × cos(θ) et y_B = AB × sin(θ).<br/>"
                         "• Tension du câble : T = ‖T‖ × (AB / ‖AB‖), ou T = T (cos θ ; sin θ ; 0)."))
F.append(entry_card("Calculer chaque moment au même point A",
                    [r"\vec{M}_A(\vec{P}) = \overrightarrow{AB} \wedge \vec{P} \quad (\mathrm{ou}\ \overrightarrow{AG} \wedge \vec{P})",
                     r"\vec{M}_A(\vec{F}) = \overrightarrow{AB} \wedge \vec{F} \qquad \vec{M}_A(\vec{T}) = \overrightarrow{AB} \wedge \vec{T}"],
                    units="N·m",
                    desc="Tous les moments doivent être calculés au même point A avant d'être additionnés."))
F.append(entry_card("Somme des torseurs au point A",
                    [r"\{F_{\mathrm{ext}}\}_A = \{0\} \;\Longleftrightarrow\; \vec{R} = \vec{0} \ \mathrm{et}\ \vec{M}_A = \vec{0}"],
                    desc="On additionne les torseurs de la force F, du poids P, de la tension T et de la liaison en A "
                         "(composantes X_A et Y_A, moment nul en A pour une rotule)."))
F.append(entry_card("Les trois équations du PFS (chaque ligne égale à 0)",
                    [r"1^{re}\ \mathrm{ligne\ (sur\ } x) : \quad F_x + T_x + X_A = 0",
                     r"2^{e}\ \mathrm{ligne\ (sur\ } y) : \quad F_y - P + T_y + Y_A = 0",
                     r"3^{e}\ \mathrm{ligne\ (moments\ sur\ } z) : \quad M_A(\vec{F}) + M_A(\vec{P}) + M_A(\vec{T}) = 0"],
                    units="forces en N, moments en N·m"))
F.append(entry_card("Résolution dans l'ordre", [],
                    desc="1. La troisième équation (moments) donne la tension T en newtons.<br/>"
                         "2. On remplace ensuite T dans les équations 1 et 2 pour trouver X_A et Y_A en newtons."))
F.append(entry_card("Norme et angle de la réaction en A",
                    [r"\|\vec{R}_A\| = \sqrt{X_A^2 + Y_A^2} \qquad \theta = \arctan\!\left(\frac{Y_A}{X_A}\right)"],
                    units="N et radians ou degrés"))
F.append(PageBreak())

# ---- F6 : exemple résolu
F.append(Paragraph("F6", S["secLabel"]))
F.append(Paragraph("Exemple résolu : barre AB, câble à 30° et masse de 1 000 kg", S["secTitle"]))
F.append(entry_card("Données",
                    [r"L = AB = 4\ \mathrm{m} \;\Rightarrow\; \overrightarrow{AB} = (4\,;\,0\,;\,0), \qquad \alpha = 30^\circ, \qquad m = 1\,000\ \mathrm{kg}, \qquad g = 10\ \mathrm{N/kg}"]))
F.append(entry_card("Poids",
                    [r"P = m \times g = 1\,000 \times 10 = 10\,000\ \mathrm{N} \;\Rightarrow\; \vec{P} = (0\,;\,-10\,000\,;\,0)"],
                    units="N"))
F.append(entry_card("Tension du câble (vers la gauche et le haut : cadran 2)",
                    [r"\cos 30^\circ = 0{,}8660 \qquad \sin 30^\circ = 0{,}5 \qquad \vec{T} = T\,(-0{,}8660\,;\,0{,}5\,;\,0)"],
                    units="T en N"))
F.append(entry_card("Moments en A",
                    [r"\vec{M}_A(\vec{T}) = \overrightarrow{AB} \wedge \vec{T} = (0\,;\,0\,;\,4 \times 0{,}5\,T) = (0\,;\,0\,;\,2\,T)",
                     r"\vec{M}_A(\vec{P}) = \overrightarrow{AB} \wedge \vec{P} = (0\,;\,0\,;\,4 \times (-10\,000)) = (0\,;\,0\,;\,-40\,000)"],
                    units="N·m"))
F.append(entry_card("Équation des moments : trouver T",
                    [r"2\,T + (-40\,000) + 0 = 0 \;\Longrightarrow\; T = \frac{40\,000}{2} = 20\,000\ \mathrm{N}"],
                    units="N"))
F.append(entry_card("Équations sur x et y : trouver X_A et Y_A",
                    [r"-0{,}8660\,T + X_A = 0 \;\Longrightarrow\; X_A = 0{,}8660 \times 20\,000 = 17\,320\ \mathrm{N}",
                     r"0{,}5\,T - 10\,000 + Y_A = 0 \;\Longrightarrow\; Y_A = 10\,000 - 10\,000 = 0\ \mathrm{N}"],
                    units="N"))
F.append(entry_card("Réaction en A : norme et angle",
                    [r"\|\vec{R}_A\| = \sqrt{17\,320^2 + 0^2} = 17\,320\ \mathrm{N} \qquad \theta = \arctan\!\left(\frac{0}{17\,320}\right) = 0^\circ"],
                    desc="La réaction en A est horizontale, dirigée vers la droite : le câble équilibre à lui seul la verticale du poids."))
F.append(note_card("VÉRIFICATION",
                   "0,5 × 20 000 − 10 000 = 0, donc la réaction verticale Y_A vaut bien 0 N. L'appui en A ne reprend "
                   "que l'effort horizontal, et tous les moments ont été calculés au même point A avant d'être additionnés."))

construire(os.path.join(TMP, "themeF.pdf"), F, offset=1)  # pages 2-7

# ================================================================== 2. sommaire (page 8), design de l'original
SUMMARY_ROWS = [
    ("F", "Mémo méthode : vecteurs, forces, moments et PFS",
     "Chapitre autonome placé au début : repère et vecteur AB, produit vectoriel, angles, quatre cadrans, poids, moments 2D et 3D, torseurs, PFS et exemple résolu", "2"),
    ("→", "Introduction", "Objectifs, organisation en deux parties et conventions de lecture", "9"),
    ("1", "Repères, bases et projections", "Repère orthonormé et base mobile, Chasles, norme, cosinus directeurs, projections, colinéarité et orthogonalité", "10"),
    ("2", "Calcul vectoriel complet", "Addition et scalaire, produits scalaire, vectoriel, mixte et double produit vectoriel, dérivation et formule de Bour", "13"),
    ("3", "Moments et liens vectoriels", "Moment en un point et sur un axe, composantes, bras de levier, Varignon, cas parallèle et orthogonal", "17"),
    ("4", "Torseurs : définitions et propriétés", "Définition, transport, champ des moments, invariants, axe central, somme et égalité", "19"),
    ("5", "Torseurs usuels et torseurs des liaisons", "Glisseur, couple, torseurs dynamique, cinématique et statique, tableau complet des liaisons", "21"),
    ("A", "Bases, repères et calcul de F", "Repère orthonormé, projections, force horizontale, verticale et inclinée, vocabulaire de la force", "23"),
    ("B", "Moments des actions", "Moment en un point et sur un axe, bras de levier, poids, tirures, Varignon, cas parallèle et orthogonal", "26"),
    ("C", "Algèbre vectorielle et torseurs", "Produits scalaire, vectoriel, mixte, définition, transport, torseurs usuels, liaisons et invariants", "28"),
    ("D", "PFD — du dynamique au statique", "Résultante dynamique, torseur dynamique, théorèmes du moment, passage à l'équilibre", "31"),
    ("E", "PFS appliqué", "Condition nécessaire et suffisante d'équilibre, équations scalaires, méthode en six étapes", "33"),
]
SUMMARY_NOTES = [
    "Le thème F, chapitre autonome et bien séparé, est placé au début du document (pages 2 à 7). La première partie (titres 1 à 5)",
    "et la deuxième partie (thèmes A à E) se suivent dans une pagination continue. Chaque encadré est titré : la ou les formules",
    "sur leur ligne, les unités du Système international, puis l'utilité concrète.",
]


def wrap_text(text, font, size, max_width):
    """Retourne la liste des lignes pour tenir dans max_width."""
    words = text.split()
    lines, current = [], ""
    for w in words:
        trial = (current + " " + w).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines


def build_sommaire():
    path = os.path.join(TMP, "sommaire.pdf")
    c = pdfcanvas.Canvas(path, pagesize=A4)
    # en-tête et pied (mesures de l'original)
    c.setFont("Inter", 7.2)
    c.setFillColor(GRAY)
    c.drawString(ML, PAGE_H - 29, HEADER)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.55)
    c.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)
    c.setFont("Inter", 7.5)
    c.setFillColor(GRAY_LIGHT)
    c.drawCentredString(PAGE_W / 2, 21, "8")
    # titre
    c.setFont("Inter-Bold", 24)
    c.setFillColor(INK)
    c.drawString(ML, PAGE_H - 70, "Sommaire")
    # entrées : positions mesurées sur l'original (première entrée à 102,2 pt du haut, pas de 37 pt)
    y0 = 102.2
    for i, (num, title, desc, page) in enumerate(SUMMARY_ROWS):
        y = y0 + 37 * i                      # baseline du titre, depuis le haut
        accent = colors.HexColor(ACCENT[num])
        c.setFont("Inter-Bold", 11)
        c.setFillColor(accent)
        c.drawString(ML, PAGE_H - y - 1, num)
        c.setFont("Inter-SemiBold", 10.2)
        c.setFillColor(INK)
        for j, line in enumerate(wrap_text(title, "Inter-SemiBold", 10.2, 266 - 76)):
            c.drawString(76, PAGE_H - y - 12 * j, line)
        c.setFont("Inter", 8.2)
        c.setFillColor(GRAY)
        for j, line in enumerate(wrap_text(desc, "Inter", 8.2, PAGE_W - MR - 266)):
            c.drawString(266, PAGE_H - y + 2 - 11 * j, line)
        c.setFont("Inter-SemiBold", 9.5)
        c.setFillColor(accent)
        c.drawRightString(PAGE_W - MR, PAGE_H - y, page)
    # notes de bas de sommaire
    c.setFont("Inter", 9.1)
    c.setFillColor(GRAY)
    ynote = y0 + 37 * len(SUMMARY_ROWS) + 24
    for line in SUMMARY_NOTES:
        c.drawString(ML, PAGE_H - ynote, line)
        ynote += 13
    c.showPage()
    c.save()
    return path


sommaire_path = build_sommaire()

# ================================================================== 3. assemblage
DECALAGE = 6  # le chapitre F (6 pages) est inséré après la garde : les pages source glissent de +6


def renumerotee(writer, page_index, nouveau_numero):
    """Recouvre le numéro de page imprimé en pied (Inter 7,5, gris #A8A59D, baseline a 21 pt du bas,
    centré) et écrit le nouveau numéro à la même place, pour un design identique."""
    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf, pagesize=A4)
    c.setFillColor(WHITE)
    c.rect(0, 14, PAGE_W, 16, stroke=0, fill=1)
    c.setFont("Inter", 7.5)
    c.setFillColor(GRAY_LIGHT)
    c.drawCentredString(PAGE_W / 2, 21, str(nouveau_numero))
    c.showPage()
    c.save()
    buf.seek(0)
    writer.pages[page_index].merge_page(PdfReader(buf).pages[0])


orig = PdfReader(ORIGINAL)
garde = orig.pages[0]          # page 1 : page de garde d'origine, inchangée
intro = orig.pages[2]          # page 3 du source : introduction, reprise telle quelle (renumérotée 9)

writer = PdfWriter()
writer.add_page(garde)                                   # page 1 : garde d'origine
themeF_pdf = PdfReader(os.path.join(TMP, "themeF.pdf"))
for p in themeF_pdf.pages:                               # pages 2-7 : chapitre F
    writer.add_page(p)
writer.add_page(PdfReader(sommaire_path).pages[0])       # page 8 : sommaire à jour
writer.add_page(intro)                                   # page 9 : introduction d'origine
renumerotee(writer, len(writer.pages) - 1, 3 + DECALAGE)
for i in range(3, len(orig.pages)):                      # pages 10-33 : source pages 4-27
    writer.add_page(orig.pages[i])
    renumerotee(writer, len(writer.pages) - 1, i + 1 + DECALAGE)

writer.add_metadata({
    "/Title": "Recueil technique — formulaire d'ingénierie (mémo méthode F au début)",
    "/Subject": "Calcul vectoriel, repères, torseurs et mécanique du solide",
})
with open(OUT, "wb") as fh:
    writer.write(fh)

print("Chapitre F pages 2-7, sommaire page 8, introduction page 9, pages source renumérotées +", DECALAGE)
print("Total pages :", len(writer.pages))
print("Sortie :", OUT)
