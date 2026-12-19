#!/usr/bin/env python3
"""Genere le recueil vectoriel et mecanique avec le theme F (memo methode).

Le chapitre F (memo methode : vecteurs, forces, moments et PFS, pages 2-7) est
place AU DEBUT du document, juste apres la page de garde. La page de garde, le
sommaire et l'introduction sont regeneres pour le mentionner et donner la
pagination a jour. Les pages 4 a 27 du PDF source d'origine sont inseres a la
suite (positions 10 a 33) avec leur style et leur mise en page inchanges ; leur
numero de page impres en pied de page est recouvre puis renumerote (+6).

Le PDF source n'est pas versionne : fournir son chemin via RECUEIL_VECT_SRC.

Usage :
    RECUEIL_VECT_SRC=/chemin/source.pdf python3 pdfgen/build_recueil_vectoriel.py

Sortie personnalizable avec RECUEIL_VECT_OUT=/chemin/sortie.pdf
(defaut : pdfgen/Recueil_vectoriel_et_mecanique.pdf).
"""
import io
import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="recueil_vectoriel_")
ORIGINAL = os.environ.get("RECUEIL_VECT_SRC", "Recueil_vectoriel_et_mecanique.pdf")
OUT = os.environ.get("RECUEIL_VECT_OUT", os.path.join(HERE, "Recueil_vectoriel_et_mecanique.pdf"))

# ---------- polices ----------
FONT_DIR = os.path.join(HERE, "fonts")
for nom, fichier in [("Inter", "Inter-Regular.ttf"), ("Inter-Bold", "Inter-Bold.ttf"),
                     ("Inter-Italic", "Inter-Italic.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf")]:
    pdfmetrics.registerFont(TTFont(nom, os.path.join(FONT_DIR, fichier)))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic",
                              boldItalic="Inter-Bold")

BLEU = colors.HexColor("#1F3A5F")
GRIS = colors.HexColor("#5A6472")
FOND = colors.HexColor("#F2F5F9")
BORD = colors.HexColor("#C9D4E2")
ALERTE = colors.HexColor("#FDF3E7")
BORD_ALERTE = colors.HexColor("#E0B070")

PAGE_W, PAGE_H = A4
MARGE = 1.7 * cm
LARGEUR_UTILE = PAGE_W - 2 * MARGE
HEADER = "Recueil technique — formulaire d'ingénierie — Calcul vectoriel, torseurs et mécanique du solide"

# ---------- styles ----------
def style(name, **kw):
    base = dict(fontName="Inter", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1A1A1A"),
                alignment=TA_LEFT, spaceAfter=4)
    base.update(kw)
    return ParagraphStyle(name, **base)

S_TITRE = style("titre", fontName="Inter-Bold", fontSize=20, leading=24, textColor=BLEU, spaceAfter=6)
S_SOUSTITRE = style("soustitre", fontSize=11, leading=15, textColor=GRIS, spaceAfter=10)
S_H1 = style("h1", fontName="Inter-Bold", fontSize=15, leading=19, textColor=BLEU, spaceBefore=6, spaceAfter=4, keepWithNext=1)
S_H2 = style("h2", fontName="Inter-Bold", fontSize=12, leading=16, textColor=BLEU, spaceBefore=8, spaceAfter=4, keepWithNext=1)
S_H3 = style("h3", fontName="Inter-Bold", fontSize=10, leading=14, textColor=colors.HexColor("#1A1A1A"),
             spaceBefore=4, spaceAfter=3, keepWithNext=1)
S_TEXTE = style("texte")
S_PETIT = style("petit", fontSize=8.5, leading=12, textColor=GRIS)
S_CarteTitre = style("carteTitre", fontName="Inter-Bold", fontSize=9.5, leading=13, textColor=BLEU, spaceAfter=2)
S_Unite = style("unite", fontName="Inter-Italic", fontSize=8.5, leading=11, textColor=GRIS, spaceAfter=2)
S_CarteTexte = style("carteTexte", fontSize=9, leading=12.5)
S_Centre = style("centre", alignment=TA_CENTER)
S_GardeTitre = style("gardeTitre", fontName="Inter-Bold", fontSize=30, leading=36, textColor=BLEU, alignment=TA_CENTER)
S_GardeSous = style("gardeSous", fontSize=16, leading=22, textColor=BLEU, alignment=TA_CENTER)

# ---------- formules (matplotlib mathtext -> PNG) ----------
_cache = {}

def formule(tex, max_largeur=LARGEUR_UTILE - 1.0 * cm, taille=11.5):
    cle = (tex, taille)
    if cle in _cache:
        return _cache[cle]
    fig = plt.figure(figsize=(0.01, 0.01))
    fig.text(0, 0, "$" + tex + "$", fontsize=taille, color="#12233B")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=220, bbox_inches="tight", pad_inches=0.04,
                facecolor="white")
    plt.close(fig)
    buf.seek(0)
    from PIL import Image as PILImage
    im = PILImage.open(buf)
    w_px, h_px = im.size
    larg_cm = w_px / 220 * 2.54
    haut_cm = h_px / 220 * 2.54
    echelle = min(1.0, max_largeur / (larg_cm * cm))
    img = Image(buf, width=larg_cm * cm * echelle, height=haut_cm * cm * echelle)
    _cache[cle] = img
    return img

# ---------- blocs ----------
def carte(titre, formules=None, unite=None, texte=None, liste=None):
    contenu = [Paragraph(titre, S_CarteTitre)]
    for f in (formules or []):
        contenu.append(Spacer(1, 2))
        contenu.append(formule(f))
    if unite:
        contenu.append(Spacer(1, 2))
        contenu.append(Paragraph(unite, S_Unite))
    if texte:
        contenu.append(Spacer(1, 2))
        contenu.append(Paragraph(texte, S_CarteTexte))
    if liste:
        for item in liste:
            contenu.append(Paragraph(item, S_CarteTexte))
    t = Table([[contenu]], colWidths=[LARGEUR_UTILE])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), FOND),
        ("BOX", (0, 0), (-1, -1), 0.6, BORD),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def vigilance(texte, titre="POINT DE VIGILANCE"):
    contenu = [Paragraph("<b>" + titre + "</b>", S_CarteTitre), Spacer(1, 2),
               Paragraph(texte, S_CarteTexte)]
    t = Table([[contenu]], colWidths=[LARGEUR_UTILE])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ALERTE),
        ("BOX", (0, 0), (-1, -1), 0.6, BORD_ALERTE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def tableau(donnees, largeurs, algebra=True):
    lignes = []
    for i, row in enumerate(donnees):
        ligne = []
        for cell in row:
            if isinstance(cell, str):
                st = S_CarteTitre if i == 0 else S_CarteTexte
                ligne.append(Paragraph(cell, st))
            else:
                ligne.append(cell)
        lignes.append(ligne)
    t = Table(lignes, colWidths=largeurs, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLEU),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, BORD),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, FOND]),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


# ---------- document ----------
class RecueilDoc(BaseDocTemplate):
    def __init__(self, path, offset=0, garde=False, **kw):
        super().__init__(path, pagesize=A4, leftMargin=MARGE, rightMargin=MARGE,
                         topMargin=2.1 * cm, bottomMargin=1.8 * cm, **kw)
        self.offset = offset
        self.garde = garde
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        self.addPageTemplates([PageTemplate(id="page", frames=[frame], onPage=self._deco)])

    def _deco(self, canvas, doc):
        canvas.saveState()
        if self.garde:
            canvas.setFillColor(BLEU)
            canvas.rect(0, PAGE_H - 0.35 * cm, PAGE_W, 0.35 * cm, stroke=0, fill=1)
            canvas.rect(0, 0, PAGE_W, 0.35 * cm, stroke=0, fill=1)
        else:
            canvas.setFont("Inter", 7, )
            canvas.setFillColor(GRIS)
            canvas.drawString(MARGE, PAGE_H - 1.2 * cm, HEADER)
            canvas.setStrokeColor(BORD)
            canvas.line(MARGE, PAGE_H - 1.4 * cm, PAGE_W - MARGE, PAGE_H - 1.4 * cm)
            canvas.setFont("Inter", 9)
            canvas.drawCentredString(PAGE_W / 2, 1.0 * cm, str(doc.page + self.offset))
        canvas.restoreState()


def construire(path, story, offset=0, garde=False):
    doc = RecueilDoc(path, offset=offset, garde=garde)
    doc.build(story)


# ---------- 1. page de garde ----------
garde = [
    Spacer(1, 4.2 * cm),
    Paragraph("DOCUMENT TECHNIQUE", S_GardeSous),
    Spacer(1, 0.5 * cm),
    Paragraph("Recueil technique", S_GardeTitre),
    Paragraph("Formulaire d'ingénierie", S_GardeSous),
    Spacer(1, 0.8 * cm),
    Paragraph("Calcul vectoriel, repères, torseurs et mécanique du solide", S_Centre),
    Spacer(1, 0.4 * cm),
    Paragraph("Codes, formules, définitions, tableaux et schémas — ordre global croissant", S_PETIT),
    Spacer(1, 1.2 * cm),
    Paragraph("F Mémo méthode (chapitre placé au début) · 1 Repères · 2 Calcul vectoriel", S_Centre),
    Paragraph("3 Moments · 4 Torseurs · 5 Liaisons · A Forces · B Moments · C Torseurs · D PFD · E PFS", S_Centre),
]
construire(os.path.join(TMP, "garde.pdf"), garde, garde=True)

# ---------- 2. sommaire + introduction ----------
rows = [
    ("F", "Mémo méthode : vecteurs, forces, moments et PFS",
     "Chapitre autonome placé au début : repère et vecteur AB, produit vectoriel, angles, quatre cadrans, poids, moments 2D et 3D, torseurs, PFS et exemple résolu", "2"),
    ("", "Introduction", "Objectifs, organisation en deux parties et conventions de lecture", "9"),
    ("1", "Repères, bases et projections", "Repère orthonormé et base mobile, Chasles, norme, cosinus directeurs, projections, colinéarité et orthogonalité", "10"),
    ("2", "Calcul vectoriel complet", "Addition et scalaire, produits scalaire, vectoriel, mixte et double produit vectoriel, dérivation et formule de Bour", "13"),
    ("3", "Moments et liens vectoriels", "Moment en un point et sur un axe, composantes, bras de levier, Varignon, cas parallèle et orthogonal", "17"),
    ("4", "Torseurs : définitions et propriétés", "Definition, transport, champ des moments, invariants, axe central, somme et égalité", "19"),
    ("5", "Torseurs usuels et torseurs des liaisons", "Glisseur, couple, torseurs dynamique, cinématique et statique, tableau complet des liaisons", "21"),
    ("A", "Bases, repères et calcul de F", "Repère orthonormé, projections, force horizontale, verticale et inclinée, vocabulaire de la force", "23"),
    ("B", "Moments des actions", "Moment en un point et sur un axe, bras de levier, poids, tirures, Varignon, cas parallèle et orthogonal", "26"),
    ("C", "Algèbre vectorielle et torseurs", "Produits scalaire, vectoriel, mixte, définition, transport, torseurs usuels, liaisons et invariants", "28"),
    ("D", "PFD — du dynamique au statique", "Résultante dynamique, torseur dynamique, théorèmes du moment, passage à l'équilibre", "31"),
    ("E", "PFS appliqué", "Condition nécessaire et suffisante d'équilibre, équations scalaires, méthode en six étapes", "33"),
]
donnees = [["", "Chapitre", "Contenu", "Page"]]
for num, titre, desc, page in rows:
    donnees.append([Paragraph("<b>" + num + "</b>", S_CarteTexte),
                    Paragraph("<b>" + titre + "</b>", S_CarteTexte),
                    Paragraph(desc, S_PETIT),
                    Paragraph("<b>" + page + "</b>", S_CarteTexte)])
t = Table(donnees, colWidths=[0.9 * cm, 4.6 * cm, LARGEUR_UTILE - 0.9 * cm - 4.6 * cm - 1.2 * cm, 1.2 * cm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLEU),
    ("GRID", (0, 0), (-1, -1), 0.4, BORD),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, FOND]),
    ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#E4EDF7")),
]))

sommaire = [
    Paragraph("Sommaire", S_TITRE),
    t,
    Spacer(1, 8),
    Paragraph("Le thème F, chapitre autonome et bien séparé, est placé au début du document (pages 2 à 7). La première partie (titres 1 à 5) et la deuxième partie (thèmes A à E) se suivent dans une pagination continue.", S_TEXTE),
    Paragraph("Chaque encadré est titré : la ou les formules sur leur ligne, les unités du Système international, puis l'utilité concrète.", S_TEXTE),
    Paragraph("Le thème F reprend la méthode de cours pas à pas, avec les signes, les unités et un exemple entièrement résolu.", S_TEXTE),
    PageBreak(),
    Paragraph("Introduction", S_TITRE),
    Paragraph("Objectif du recueil", S_H2),
    Paragraph("Ce recueil regroupe les formules essentielles de physique appliquée en deux parties qui se suivent. La première partie traite du calcul vectoriel, des repères et des torseurs ; la deuxième partie traite de la mécanique du solide, des moments, du principe fondamental de la dynamique et du principe fondamental de la statique.", S_TEXTE),
    Paragraph("Organisation en deux parties", S_H2),
    Paragraph("Première partie, titres 1 à 5 : le titre 1 pose les repères, les bases et les projections ; le titre 2 développe le calcul vectoriel complet, de l'addition aux produits scalaire, vectoriel, mixte et double produit vectoriel, puis à la dérivation et à la formule de Bour ; le titre 3 traite des moments et de leurs liens vectoriels ; le titre 4 définit les torseurs, leur transport et leurs invariants ; le titre 5 présente les torseurs usuels et le tableau des liaisons.", S_TEXTE),
    Paragraph("Deuxième partie, thèmes A à E : le thème A reprend les repères et le calcul d'une force selon sa position, le thème B détaille les moments, le bras de levier et le théorème de Varignon, le thème C applique l'algèbre vectorielle aux torseurs, le thème D montre le passage du PFD au statique et le thème E applique le PFS avec une méthode en six étapes.", S_TEXTE),
    Paragraph("Place du thème F : chapitre autonome et bien séparé, il est placé au début du recueil (pages 2 à 7), juste après la page de garde, pour servir de mémo méthode sous la main. Il condense la méthode de cours : vecteur AB et repère, produit vectoriel, angles et parallélisme, repérage d'une force dans les quatre cadrans, poids et centre de gravité, moments en 2D et en 3D, torseurs et PFS, puis un exemple résolu complet.", S_TEXTE),
    Paragraph("Comment lire les cartes de formules", S_H2),
    Paragraph("Chaque encadré est titré et présente la ou les formules sur leur propre ligne, les unités du Système international, puis l'utilité concrète de la relation. Les angles s'expriment en radians sauf indication contraire et toutes les grandeurs sont exprimées en unités SI. Les schémas de repères et de moments accompagnent les relations pour éviter tout chevauchement de lecture.", S_TEXTE),
]
construire(os.path.join(TMP, "sommaire.pdf"), sommaire, offset=7)

# ---------- 3. nouveau theme F ----------
F = []
F.append(Paragraph("F", S_H1))
F.append(Paragraph("Mémo méthode — vecteurs, forces, moments et PFS", S_TITRE))
F.append(Paragraph("Repères · produit vectoriel · angles · quatre cadrans · poids · moments 2D/3D · torseurs · PFS · exemple résolu", S_SOUSTITRE))
F.append(Paragraph("Ce chapitre est autonome et bien séparé des autres : il regroupe la méthode de cours pas à pas, avec les signes, les unités et un exemple entièrement résolu. Chaque carte donne la formule, son unité et son utilisation.", S_TEXTE))
F.append(Spacer(1, 6))

F.append(Paragraph("F1 — Repères, vecteur AB, angles et opérations", S_H1))
F.append(carte(" characteristics du vecteur AB".replace(" characteristics", "Caractéristiques") +
               " : direction, sens, norme",
               texte="Un vecteur AB est défini par sa direction (la droite (AB)), son sens (de A vers B) et sa norme ||AB||."))
F.append(carte("Vecteur AB dans un repère orthonormé (O, i, j, k)",
               formules=[r"\vec{AB} = (x_B - x_A)\,\vec{i} + (y_B - y_A)\,\vec{j} + (z_B - z_A)\,\vec{k}"],
               unite="m si les coordonnées sont en mètres",
               texte="Sous forme de vecteur colonne : composantes (x_B − x_A ; y_B − y_A ; z_B − z_A)."))
F.append(carte("Norme (longueur) du vecteur AB",
               formules=[r"\|\vec{AB}\| = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}"],
               unite="m",
               texte="La norme se calcule à partir des trois composantes du vecteur."))
F.append(carte("Relation de Chasles (somme de vecteurs)",
               formules=[r"\vec{u} = (x\,;\,y\,;\,z),\quad \vec{v} = (x'\,;\,y'\,;\,z')",
                         r"\vec{u} + \vec{v} = (x + x')\,\vec{i} + (y + y')\,\vec{j} + (z + z')\,\vec{k} = \vec{AC}\ \text{si}\ \vec{u}=\vec{AB},\ \vec{v}=\vec{BC}"],
               unite="m",
               texte="On additionne composante par composante : AB + BC = AC."))
F.append(carte("Test d'orthogonalité (produit scalaire nul)",
               formules=[r"\vec{u} \cdot \vec{v} = x\,x' + y\,y' + z\,z' = 0 \;\Longrightarrow\; \vec{u} \perp \vec{v}"],
               unite="sans unité",
               texte="Deux vecteurs dont le produit scalaire est nul sont perpendiculaires."))

F.append(PageBreak())
F.append(Paragraph("F2 — Produit vectoriel, angles et parallélisme", S_H1))
F.append(carte("Formule du produit vectoriel",
               formules=[r"\vec{AB} \wedge \vec{AC} = (y z' - z y')\,\vec{i} + (z x' - x z')\,\vec{j} + (x y' - y x')\,\vec{k}"],
               unite="au carré des unités des facteurs",
               texte="Avec AB = (x ; y ; z) et AC = (x' ; y' ; z') : le résultat est un vecteur orthogonal au plan (AB, AC)."))
F.append(carte("Produit vectoriel position × force : le moment",
               formules=[r"\vec{r} \wedge \vec{F} = (y z' - z y')\,\vec{i} + (z x' - x z')\,\vec{j} + (x y' - y x')\,\vec{k}"],
               unite="N·m si r est en m et F en N",
               texte="Le résultat est un vecteur moment M exprimé sur la base (i, j, k)."))
F.append(carte("Angle θ avec le cosinus (produit scalaire)",
               formules=[r"\cos(\theta) = \frac{\vec{u} \cdot \vec{v}}{\|\vec{u}\| \, \|\vec{v}\|} = \frac{\vec{AB} \cdot \vec{AC}}{\|\vec{AB}\| \, \|\vec{AC}\|} \;\Longrightarrow\; \theta = \arccos(\dots)"],
               unite="sans unité ; θ en degrés ou en radians",
               texte="Le cosinus de l'angle entre deux vecteurs s'obtient par le produit scalaire divisé par le produit de leurs normes."))
F.append(carte("Norme du produit vectoriel (avec le sinus)",
               formules=[r"\|\vec{AB} \wedge \vec{AC}\| = \|\vec{AB}\| \times \|\vec{AC}\| \times \sin(\theta)"],
               unite="au carré des unités des facteurs",
               texte="La norme du produit vectoriel mesure aussi l'aire du parallélogramme construit sur AB et AC."))
F.append(carte("Test de parallélisme",
               formules=[r"\vec{AB} \wedge \vec{AC} = \vec{0} \quad \text{et} \quad \sin(\theta) = 0 \;\Longrightarrow\; \vec{AB} \parallel \vec{AC}"],
               unite="sans unité",
               texte="Angle de 0° ou de 180° ; le produit vectoriel est aussi nul si l'un des vecteurs est nul."))
F.append(carte("Rappels complémentaires",
               formules=[r"\text{Produit mixte : } \vec{u} \cdot (\vec{v} \wedge \vec{w})",
                         r"\text{Double produit vectoriel : } \vec{u} \wedge (\vec{v} \wedge \vec{w}) = (\vec{u} \cdot \vec{w})\,\vec{v} - (\vec{u} \cdot \vec{v})\,\vec{w}"],
               texte="Le produit mixte donne un nombre (test de coplanarité) ; le double produit vectoriel se développe en deux termes."))

F.append(PageBreak())
F.append(Paragraph("F3 — Repérage d'une force F (les quatre cadrans) et du poids P", S_H1))
F.append(carte("Formule générale de projection de F",
               formules=[r"\vec{F} = \|\vec{F}\| \times \cos(\theta) \times \vec{i} + \|\vec{F}\| \times \sin(\theta) \times \vec{j}"],
               unite="F en N",
               texte="Le résultat donne les composantes (F_x ; F_y) en newtons ; les signes dépendent du cadran dans lequel se trouve la force."))
cadran = [
    ["Cadran", "Position", "Angle", "F_x", "F_y", "Vecteur F (en N)"],
    ["1", "droite / haut", "n°", "+F cos θ", "+F sin θ", "(+F cos θ ; +F sin θ ; 0)"],
    ["2", "gauche / haut", "(180 − n)°", "−F cos θ", "+F sin θ", "(−F cos θ ; +F sin θ ; 0)"],
    ["3", "gauche / bas", "(180 + n)°", "−F cos θ", "−F sin θ", "(−F cos θ ; −F sin θ ; 0)"],
    ["4", "droite / bas", "(360 − n)°", "+F cos θ", "−F sin θ", "(+F cos θ ; −F sin θ ; 0)"],
]
F.append(tableau(cadran, [1.6 * cm, 2.8 * cm, 2.1 * cm, 2.1 * cm, 2.1 * cm, LARGEUR_UTILE - 10.7 * cm]))
F.append(Paragraph("Règle des signes : au cadran 1, cos et sin sont positifs ; au cadran 2, cos est négatif et sin positif ; au cadran 3, les deux sont négatifs ; au cadran 4, cos est positif et sin négatif.", S_TEXTE))
F.append(carte("Centre de gravité G",
               formules=[r"x_G = \frac{m_1 \times x_A + m_2 \times x_B}{m_1 + m_2}"],
               unite="masses en kg, positions en m",
               texte="Le centre de gravité est le barycentre des masses ; la même formule vaut pour y_G."))
F.append(carte("Poids total P",
               formules=[r"P = m_{\text{total}} \times g, \qquad g = 9{,}81\ \text{m/s}^2 \ \text{ou}\ 10\ \text{N/kg}"],
               unite="P en N, masses en kg",
               texte="Si les masses sont données en grammes, diviser par 1 000 avant de calculer."))
F.append(carte("Écriture vectorielle du poids",
               formules=[r"\vec{P} = (0\,;\,-P\,;\,0)"],
               unite="N",
               texte="Le poids est toujours vertical vers le bas : il s'écrit en y avec un signe moins devant P. Si la force P est appliquée horizontalement sur un schéma tourné : P = (−P ; 0 ; 0)."))
F.append(carte("Comparison : la masse monte ou descend".replace("Comparison", "Comparaison"),
               liste=["• Si F &lt; P : la masse descend.",
                      "• Si F &gt; P : la masse monte.",
                      "• Si F = P : la masse ne bouge pas."]))

F.append(PageBreak())
F.append(Paragraph("F4 — Moments d'une force (en 2D et en 3D)", S_H1))
F.append(carte("Moment en 2D (bras de levier)",
               formules=[r"\|\vec{M}_A(\vec{F})\| = F \times d"],
               unite="F en N, d en m (si d est en cm, diviser par 100), M en N·m",
               texte="Capacité d'une force à faire tourner un objet autour d'un point A ; au point d'application de la force, le moment vaut 0."))
F.append(carte("Bras de levier non donné directement",
               formules=[r"HI = HB \times \sin(\theta) \;\Longrightarrow\; \|\vec{M}_I(\vec{F})\| = \|\vec{F}\| \times \|HI\|"],
               unite="longueurs en m, moment en N·m",
               texte="Le bras de levier est la distance du point de calcul à la ligne d'action de la force."))
F.append(carte("Moment vectoriel en 3D (aussi valable en 2D)",
               formules=[r"\vec{M}_I(\vec{F}) = \overrightarrow{BI} \wedge \vec{F}",
                         r"\text{si } \overrightarrow{BI} = (x\,;\,y\,;\,z) \text{ et } \vec{F} = (x'\,;\,y'\,;\,z') :\quad \vec{M}_I(\vec{F}) = (y z' - z y'\,;\; z x' - x z'\,;\; x y' - y x')"],
               unite="N·m",
               texte="Pour un point I et une force F appliquée en B, le moment se calcule avec le vecteur BI et la force F."))
F.append(carte("Moment en 2D : composante sur k",
               formules=[r"M_z = x \times F_y - y \times F_x"],
               unite="N·m, avec AB en m et F en N",
               texte="C'est la composante z de AB ∧ F, avec AB = (x ; y) et F = (x' ; y') = (F_x ; F_y). Si l'on écrit F ∧ AB à la place, on obtient l'opposé : y F_x − x F_y."))
F.append(vigilance("Ne pas mélanger les conventions de signe dans un même calcul. Dans tout le recueil, M_z = x F_y − y F_x pour le produit vectoriel AB ∧ F, avec le vecteur k sortant du plan ; en inversant l'ordre du produit vectoriel, le signe du moment change."))

F.append(PageBreak())
F.append(Paragraph("F5 — Torseurs et PFS : résolution complète des équations", S_H1))
F.append(carte("Préparer les données avant d'écrire les torseurs",
               liste=["• Barre AB horizontale (suspendue en B) : AB = (AB ; 0 ; 0).",
                      "• Barre AB inclinée d'un angle θ : x_B = AB × cos(θ) et y_B = AB × sin(θ).",
                      "• Tension du câble : T = ‖T‖ × (AB / ‖AB‖), ou T = T (cos θ ; sin θ ; 0)."]))
F.append(carte("Calculer chaque moment au même point A",
               formules=[r"\vec{M}_A(\vec{P}) = \overrightarrow{AB} \wedge \vec{P} \quad (\text{ou } \overrightarrow{AG} \wedge \vec{P})",
                         r"\vec{M}_A(\vec{F}) = \overrightarrow{AB} \wedge \vec{F} \qquad \vec{M}_A(\vec{T}) = \overrightarrow{AB} \wedge \vec{T}"],
               unite="N·m",
               texte="Tous les moments doivent être calculés au même point A avant d'être additionnés."))
F.append(carte("Somme des torseurs au point A",
               formules=[r"\{F_{\text{ext}}\}_A = \{0\} \;\Longleftrightarrow\; \vec{R} = \vec{0} \ \text{et} \ \vec{M}_A = \vec{0}"],
               texte="On additionne les torseurs de la force F, du poids P, de la tension T et de la liaison en A (composantes X_A et Y_A, moment nul en A pour une rotule)."))
F.append(carte("Les trois équations du PFS (chaque ligne égale à 0)",
               formules=[r"1^{re}\ \text{ligne (sur } x) : \quad F_x + T_x + X_A = 0",
                         r"2^{e}\ \text{ligne (sur } y) : \quad F_y - P + T_y + Y_A = 0",
                         r"3^{e}\ \text{ligne (moments sur } z) : \quad M_A(\vec{F}) + M_A(\vec{P}) + M_A(\vec{T}) = 0"],
               unite="forces en N, moments en N·m"))
F.append(carte("Résolution dans l'ordre",
               liste=["1. La troisième équation (moments) donne la tension T en newtons.",
                      "2. On remplace ensuite T dans les équations 1 et 2 pour trouver X_A et Y_A en newtons."]))
F.append(carte("Norme et angle de la réaction en A",
               formules=[r"\|\vec{R}_A\| = \sqrt{X_A^2 + Y_A^2} \qquad \theta = \arctan\!\left(\frac{Y_A}{X_A}\right)"],
               unite="N et radians ou degrés"))

F.append(PageBreak())
F.append(Paragraph("F6 — Exemple résolu : barre AB, câble à 30° et masse de 1 000 kg", S_H1))
F.append(carte("Données",
               formules=[r"L = AB = 4\ \text{m} \;\Rightarrow\; \overrightarrow{AB} = (4\,;\,0\,;\,0), \qquad \alpha = 30^\circ, \qquad m = 1\,000\ \text{kg}, \qquad g = 10\ \text{N/kg}"]
               ))
F.append(carte("Poids",
               formules=[r"P = m \times g = 1\,000 \times 10 = 10\,000\ \text{N} \;\Rightarrow\; \vec{P} = (0\,;\,-10\,000\,;\,0)"],
               unite="N"))
F.append(carte("Tension du câble (vers la gauche et le haut : cadran 2)",
               formules=[r"\cos 30^\circ = 0{,}8660 \qquad \sin 30^\circ = 0{,}5 \qquad \vec{T} = T\,(-0{,}8660\,;\,0{,}5\,;\,0)"],
               unite="T en N"))
F.append(carte("Moments en A",
               formules=[r"\vec{M}_A(\vec{T}) = \overrightarrow{AB} \wedge \vec{T} = (0\,;\,0\,;\,4 \times 0{,}5\,T) = (0\,;\,0\,;\,2\,T)",
                         r"\vec{M}_A(\vec{P}) = \overrightarrow{AB} \wedge \vec{P} = (0\,;\,0\,;\,4 \times (-10\,000)) = (0\,;\,0\,;\,-40\,000)"],
               unite="N·m"))
F.append(carte("Équation des moments : trouver T",
               formules=[r"2\,T + (-40\,000) + 0 = 0 \;\Longrightarrow\; T = \frac{40\,000}{2} = 20\,000\ \text{N}"],
               unite="N"))
F.append(carte("Équations sur x et y : trouver X_A et Y_A",
               formules=[r"-0{,}8660\,T + X_A = 0 \;\Longrightarrow\; X_A = 0{,}8660 \times 20\,000 = 17\,320\ \text{N}",
                         r"0{,}5\,T - 10\,000 + Y_A = 0 \;\Longrightarrow\; Y_A = 10\,000 - 10\,000 = 0\ \text{N}"],
               unite="N"))
F.append(carte("Réaction en A : norme et angle",
               formules=[r"\|\vec{R}_A\| = \sqrt{17\,320^2 + 0^2} = 17\,320\ \text{N} \qquad \theta = \arctan\!\left(\frac{0}{17\,320}\right) = 0^\circ"],
               texte="La réaction en A est horizontale, dirigée vers la droite : le câble équilibre à lui seul la verticale du poids."))
F.append(vigilance("Vérification : 0,5 × 20 000 − 10 000 = 0, donc la réaction verticale Y_A vaut bien 0 N. L'appui en A ne reprend que l'effort horizontal, et tous les moments ont été calculés au même point A avant d'être additionnés."))

construire(os.path.join(TMP, "themeF.pdf"), F, offset=1)

# ---------- 4. assemblage ----------
DECALAGE = 6  # le theme F (6 pages) est place en debut : les pages source glissent de +6


def renumerotee(page, nouveau_numero):
    """Recouvre le numero de page imprime en pied (Inter 7,5, gris #A8A59D,
    baseline a 21 pt du bas, centre) et ecrit le nouveau numero a la meme place."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    c.setFillColor(colors.white)
    c.rect(0, 15, PAGE_W, 18, stroke=0, fill=1)
    c.setFont("Inter", 7.5)
    c.setFillColor(colors.HexColor("#A8A59D"))
    c.drawCentredString(PAGE_W / 2, 20.99, str(nouveau_numero))
    c.showPage()
    c.save()
    buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    return page


orig = PdfReader(ORIGINAL)
garde_pdf = PdfReader(os.path.join(TMP, "garde.pdf"))
sommaire_pdf = PdfReader(os.path.join(TMP, "sommaire.pdf"))
themeF_pdf = PdfReader(os.path.join(TMP, "themeF.pdf"))

writer = PdfWriter()
writer.add_page(garde_pdf.pages[0])          # page 1 : garde
for p in themeF_pdf.pages:                    # pages 2-7 : theme F au debut
    writer.add_page(p)
for p in sommaire_pdf.pages:                  # pages 8-9 : sommaire + introduction
    writer.add_page(p)
for i in range(3, len(orig.pages)):           # pages 10-33 : source pages 4-27 renumerotees
    writer.add_page(orig.pages[i])
    renumerotee(writer.pages[len(writer.pages) - 1], i + 1 + DECALAGE)

writer.add_metadata({
    "/Title": "Recueil technique — formulaire d'ingénierie (mémo méthode F au début)",
    "/Subject": "Calcul vectoriel, repères, torseurs et mécanique du solide",
})
with open(OUT, "wb") as fh:
    writer.write(fh)

print("Sommaire : theme F pages 2-7, introduction page 9, pages source renumerotees +", DECALAGE)
print("Total pages :", len(writer.pages))
print("Sortie :", OUT)
