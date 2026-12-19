#!/usr/bin/env python3
"""Régénère pdfgen/Recueil_vectoriel_et_mecanique.pdf dans la charte exacte de
l'original : même format, même style, même design.

Le chapitre F « Mémo méthode » est condensé sur UNE SEULE page (page 2), au
début du document, avec toutes les formules du cours : vecteurs, produit
vectoriel, angles, quatre cadrans avec les parenthèses des F et du P selon
leur place, poids, centre de gravité, moments 2D/3D, torseurs entre
parenthèses, PFS et exemple résolu complet.

Seuls le sommaire (page 3, mis à jour) et ce chapitre (page 2) sont nouveaux.
La page de garde (page 1), l'introduction (page 4) et les pages 4 à 27 du PDF
source (pages 5-28) sont reprises telles quelles ; seul le numéro de page
imprimé en pied de page est recouvert puis renuméroté (+1).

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
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas as pdfcanvas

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
CW = PAGE_W - ML - MR
HEADER = ("Recueil technique — formulaire d'ingénierie — Calcul vectoriel, torseurs "
          "et mécanique du solide")

DPI = 300
FS_FORMULE = 9.5   # taille des formules sur la page unique du mémo
FS_NOTE = 8      # taille des indications


# ------------------------------------------------------------------ formules (LaTeX -> PNG, Computer Modern)
def formula_image(tex, fs=FS_FORMULE, color=FORMULA_HEX):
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
    return path, w * 72.0 / DPI, h * 72.0 / DPI


def wrap_text(text, font, size, max_width):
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


# ------------------------------------------------------------------ helpers de dessin (page unique)
def draw_formula(c, tex, x, y, max_w):
    """Formule CM dont le haut est à y ; retourne le y du bas (avec espace)."""
    path, w_pt, h_pt = formula_image(tex)
    echelle = min(1.0, max_w / w_pt)
    w, h = w_pt * echelle, h_pt * echelle
    if echelle < 0.75:
        print(f"  ! formule fortement réduite ({echelle:.0%}) : {tex[:60]}")
    c.drawImage(path, x, y - h, width=w, height=h, mask="auto")
    return y - h - 3


def draw_note(c, text, x, y, max_w, size=FS_NOTE, color=GRAY, font="Inter"):
    """Indications wrapées dont le haut est à y ; retourne le y du bas."""
    c.setFont(font, size)
    c.setFillColor(color)
    for line in wrap_text(text, font, size, max_w):
        y -= size + 2.2
        c.drawString(x, y, line)
    return y - 3


def draw_section(c, title, x, y, max_w):
    """Titre de section teal avec filet, comme les titres de l'original."""
    y -= 13
    c.setFont("Inter-Bold", 9.2)
    c.setFillColor(TEAL)
    c.drawString(x, y, title)
    y -= 4
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.55)
    c.line(x, y, x + max_w, y)
    return y - 7


def draw_entete_pied(c, numero):
    c.setFont("Inter", 7.2)
    c.setFillColor(GRAY)
    c.drawString(ML, PAGE_H - 29, HEADER)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.55)
    c.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)
    c.setFont("Inter", 7.5)
    c.setFillColor(GRAY_LIGHT)
    c.drawCentredString(PAGE_W / 2, 21, str(numero))


# ================================================================== 1. chapitre F : UNE page (page 2)
COL_G = 46
COL_W = 240
COL_D = PAGE_W - MR - COL_W  # colonne droite alignée sur la marge droite (549 pt)
Y_TOP = PAGE_H - 148
Y_BAS = 34


def build_chapitre_F():
    path = os.path.join(TMP, "themeF.pdf")
    c = pdfcanvas.Canvas(path, pagesize=A4)
    draw_entete_pied(c, 2)

    # bandeau de chapitre (charte de l'original)
    c.setFillColor(TEAL)
    c.rect(ML, PAGE_H - 124, CW, 78, stroke=0, fill=1)
    c.setFillColor(MINT)
    c.setFont("Inter-Bold", 31)
    c.drawString(ML + 16, PAGE_H - 104, "F")
    c.setFillColor(WHITE)
    c.setFont("Inter-Bold", 18.6)
    c.drawString(ML + 66, PAGE_H - 86, "Mémo méthode — toutes les formules du cours")
    c.setFont("Inter", 8.5)
    c.setFillColor(colors.HexColor("#E4EDED"))
    c.drawString(ML + 66, PAGE_H - 104,
                 "Vecteurs · produit vectoriel · cadrans · poids · moments · torseurs · PFS · exemple résolu")
    for txt, fs in [("Vecteurs · produit vectoriel · cadrans · poids · moments · torseurs · PFS · exemple résolu", 8.5),
                    ("Formulaire express sur une page : parenthèses des torseurs et des P et F, toutes les indications.", 8.5),
                    ("Mémo méthode — toutes les formules du cours", 18.6)]:
        if pdfmetrics.stringWidth(txt, "Inter-Bold" if fs > 10 else "Inter", fs) > PAGE_W - MR - (ML + 66):
            print(f"  ! sous-titre du bandeau trop large : {txt[:50]}")
    c.setFont("Inter", 8.5)
    c.drawString(ML + 66, PAGE_H - 116,
                 "Formulaire express sur une page : parenthèses des torseurs et des P et F, toutes les indications.")

    # ---------- COLONNE GAUCHE ----------
    x, w = COL_G, COL_W
    y = Y_TOP
    y = draw_section(c, "1. Vecteurs et repères", x, y, w)
    y = draw_formula(c, r"\vec{AB} = (x_B - x_A \,;\, y_B - y_A \,;\, z_B - z_A)", x, y, w)
    y = draw_formula(c, r"\|\vec{AB}\| = \sqrt{x^2 + y^2 + z^2}", x, y, w)
    y = draw_formula(c, r"\vec{AB} + \vec{BC} = \vec{AC} \quad \text{(Chasles)}", x, y, w)
    y = draw_formula(c, r"\vec{u}\cdot\vec{v} = x x' + y y' + z z' = 0 \Rightarrow \vec{u} \perp \vec{v}", x, y, w)
    y = draw_note(c, "Vecteur AB→ : direction (droite (AB)), sens (de A vers B), norme. Repère orthonormé (O, i, j, k) ; "
                     "deux vecteurs de produit scalaire nul sont perpendiculaires.", x, y, w)

    y = draw_section(c, "2. Produit vectoriel, angles, parallélisme", x, y, w)
    y = draw_formula(c, r"\vec{AB}\wedge\vec{AC} = (yz'-zy')\vec{i} + (zx'-xz')\vec{j} + (xy'-yx')\vec{k}", x, y, w)
    y = draw_formula(c, r"\vec{r}\wedge\vec{F} = \vec{M} \quad (r\ \mathrm{en}\ m,\ F\ \mathrm{en}\ N \Rightarrow M\ \mathrm{en}\ N\cdot m)", x, y, w)
    y = draw_formula(c, r"\cos\theta = \frac{\vec{u}\cdot\vec{v}}{\|\vec{u}\|\,\|\vec{v}\|} \Rightarrow \theta = \arccos(\dots)", x, y, w)
    y = draw_formula(c, r"\|\vec{u}\wedge\vec{v}\| = \|\vec{u}\|\,\|\vec{v}\|\sin\theta", x, y, w)
    y = draw_formula(c, r"\vec{u}\wedge\vec{v} = \vec{0} \Leftrightarrow \vec{u} \parallel \vec{v}", x, y, w)
    y = draw_note(c, "Parallèles si produit vectoriel nul et sin θ = 0 (angle de 0° ou 180°). Produit mixte : u·(v∧w) "
                     "(coplanarité si = 0). Double produit vectoriel : u∧(v∧w) = (u·w)v − (u·v)w.", x, y, w)

    y = draw_section(c, "3. Force F (les 4 cadrans) et poids P", x, y, w)
    y = draw_formula(c, r"\vec{F} = \|\vec{F}\|\cos\theta\,\vec{i} + \|\vec{F}\|\sin\theta\,\vec{j}", x, y, w)
    y = draw_note(c, "Composantes (F_x ; F_y) en N ; les signes entre parenthèses selon le cadran :", x, y, w)
    y = draw_formula(c, r"\text{Cadran 1 : }(+F\cos\theta\,;\,+F\sin\theta\,;\,0)\quad \text{Cadran 2 : }(-F\cos\theta\,;\,+F\sin\theta\,;\,0)", x, y, w)
    y = draw_formula(c, r"\text{Cadran 3 : }(-F\cos\theta\,;\,-F\sin\theta\,;\,0)\quad \text{Cadran 4 : }(+F\cos\theta\,;\,-F\sin\theta\,;\,0)", x, y, w)
    y = draw_formula(c, r"x_G = \frac{m_1 x_A + m_2 x_B}{m_1 + m_2}", x, y, w)
    y = draw_formula(c, r"P = m_{\mathrm{total}}\times g \quad (g = 9{,}81\ \mathrm{ou}\ 10\ \mathrm{N/kg})", x, y, w)
    y = draw_formula(c, r"\vec{P} = (0\,;\,-P\,;\,0)", x, y, w)
    y = draw_note(c, "Poids vertical vers le bas : signe − en y ; si P est horizontal sur un schéma tourné : (−P ; 0 ; 0). "
                     "Masses en kg (si en g : ÷ 1000). Si F < P : la masse descend ; F > P : elle monte ; F = P : immobile.", x, y, w)

    # ---------- COLONNE DROITE ----------
    x, w = COL_D, COL_W
    y = Y_TOP
    y = draw_section(c, "4. Moments d'une force (2D et 3D)", x, y, w)
    y = draw_formula(c, r"\|\vec{M}_A(\vec{F})\| = F \times d", x, y, w)
    y = draw_note(c, "F en N, d en m (cm ÷ 100), M en N·m ; moment nul au point d'application de la force. "
                     "Si le bras de levier n'est pas donné : HI = HB × sin θ.", x, y, w)
    y = draw_formula(c, r"\vec{M}_I(\vec{F}) = \overrightarrow{BI}\wedge\vec{F}", x, y, w)
    y = draw_formula(c, r"\vec{M}_I = (y_I z_F - z_I y_F \,;\, z_I x_F - x_I z_F \,;\, x_I y_F - y_I x_F)", x, y, w)
    y = draw_formula(c, r"M_{2D} = y \times x' - x \times y'", x, y, w)
    y = draw_note(c, "AB en m, F en N ; en 2D le signe dépend de l'ordre du produit vectoriel (k sortant du plan).", x, y, w)

    y = draw_section(c, "5. Torseurs et PFS (résolution au point A)", x, y, w)
    y = draw_note(c, "Barre horizontale : AB→ = (AB ; 0 ; 0). Barre inclinée θ : xB = AB·cos θ, yB = AB·sin θ. "
                     "Tension : T→ = ‖T‖ × AB→/‖AB→‖, ou T→ = T(cos θ ; sin θ ; 0).", x, y, w)
    y = draw_formula(c, r"\vec{M}_A(\vec{P}) = \overrightarrow{AB}\wedge\vec{P}\quad \vec{M}_A(\vec{F}) = \overrightarrow{AB}\wedge\vec{F}\quad \vec{M}_A(\vec{T}) = \overrightarrow{AB}\wedge\vec{T}", x, y, w)
    y = draw_note(c, "Tous les moments sont calculés au même point A. Somme des torseurs au point A, entre parenthèses :", x, y, w)
    y = draw_formula(c, r"(F_x\,;\,F_y\,;\,0\,;\,M_A(\vec{F}))_A + (0\,;\,-P\,;\,0\,;\,M_A(\vec{P}))_A", x, y, w)
    y = draw_formula(c, r"+ (T_x\,;\,T_y\,;\,0\,;\,M_A(\vec{T}))_A + (X_A\,;\,Y_A\,;\,0\,;\,0)_A = (0\,;\,0\,;\,0\,;\,0)", x, y, w)
    y = draw_formula(c, r"F_x + T_x + X_A = 0 \qquad F_y - P + T_y + Y_A = 0", x, y, w)
    y = draw_formula(c, r"M_A(\vec{F}) + M_A(\vec{P}) + M_A(\vec{T}) = 0", x, y, w)
    y = draw_note(c, "La 3e équation (moments) donne T ; on remplace ensuite T dans les équations 1 et 2 pour trouver X_A et Y_A.", x, y, w)
    y = draw_formula(c, r"\|\vec{R}_A\| = \sqrt{X_A^2 + Y_A^2} \qquad \theta = \arctan\!\left(\frac{Y_A}{X_A}\right)", x, y, w)

    y = draw_section(c, "6. Exemple résolu", x, y, w)
    y = draw_note(c, "Données : barre AB horizontale de 4 m, câble incliné à α = 30°, masse m = 1 000 kg suspendue en B, g = 10 N/kg.", x, y, w)
    y = draw_formula(c, r"P = 1\,000 \times 10 = 10\,000\ \mathrm{N} \qquad \vec{P} = (0\,;\,-10\,000\,;\,0)", x, y, w)
    y = draw_formula(c, r"\vec{T} = T(-0{,}8660\,;\,+0{,}5\,;\,0)", x, y, w)
    y = draw_formula(c, r"\vec{M}_A(\vec{T}) = (0\,;\,0\,;\,2T) \qquad \vec{M}_A(\vec{P}) = (0\,;\,0\,;\,-40\,000)", x, y, w)
    y = draw_formula(c, r"2T - 40\,000 = 0 \Rightarrow T = 20\,000\ \mathrm{N}", x, y, w)
    y = draw_formula(c, r"X_A = 0{,}8660 \times 20\,000 = 17\,320\ \mathrm{N} \qquad Y_A = 0\ \mathrm{N}", x, y, w)
    y = draw_note(c, "Vérification : 0,5 × 20 000 − 10 000 = 0, donc la réaction verticale Y_A vaut bien 0 N. "
                     "La réaction en A est horizontale : ‖R_A‖ = 17 320 N, θ = 0°.", x, y, w)

    if y < Y_BAS:
        print(f"  ! ATTENTION : la colonne droite déborde (y final = {y:.0f}, limite {Y_BAS})")
    c.showPage()
    c.save()
    return path


chapitre_F_path = build_chapitre_F()

# ================================================================== 2. sommaire (page 3), design de l'original
SUMMARY_ROWS = [
    ("F", "Mémo méthode : toutes les formules du cours",
     "Chapitre autonome sur une page, placé au début : vecteurs, produit vectoriel, angles, quatre cadrans avec les parenthèses des F et du P, poids, moments 2D et 3D, torseurs entre parenthèses, PFS et exemple résolu", "2"),
    ("→", "Introduction", "Objectifs, organisation en deux parties et conventions de lecture", "4"),
    ("1", "Repères, bases et projections", "Repère orthonormé et base mobile, Chasles, norme, cosinus directeurs, projections, colinéarité et orthogonalité", "5"),
    ("2", "Calcul vectoriel complet", "Addition et scalaire, produits scalaire, vectoriel, mixte et double produit vectoriel, dérivation et formule de Bour", "8"),
    ("3", "Moments et liens vectoriels", "Moment en un point et sur un axe, composantes, bras de levier, Varignon, cas parallèle et orthogonal", "12"),
    ("4", "Torseurs : définitions et propriétés", "Définition, transport, champ des moments, invariants, axe central, somme et égalité", "14"),
    ("5", "Torseurs usuels et torseurs des liaisons", "Glisseur, couple, torseurs dynamique, cinématique et statique, tableau complet des liaisons", "16"),
    ("A", "Bases, repères et calcul de F", "Repère orthonormé, projections, force horizontale, verticale et inclinée, vocabulaire de la force", "18"),
    ("B", "Moments des actions", "Moment en un point et sur un axe, bras de levier, poids, tirures, Varignon, cas parallèle et orthogonal", "21"),
    ("C", "Algèbre vectorielle et torseurs", "Produits scalaire, vectoriel, mixte, définition, transport, torseurs usuels, liaisons et invariants", "23"),
    ("D", "PFD — du dynamique au statique", "Résultante dynamique, torseur dynamique, théorèmes du moment, passage à l'équilibre", "26"),
    ("E", "PFS appliqué", "Condition nécessaire et suffisante d'équilibre, équations scalaires, méthode en six étapes", "28"),
]
SUMMARY_NOTES = [
    "Le thème F, chapitre autonome et bien séparé, est placé au début du document (page 2) et condense toutes les formules du cours sur une page.",
    "La première partie (titres 1 à 5) et la deuxième partie (thèmes A à E) se suivent dans une pagination continue. Chaque encadré est titré :",
    "la ou les formules sur leur ligne, les unités du Système international, puis l'utilité concrète.",
]


def build_sommaire():
    path = os.path.join(TMP, "sommaire.pdf")
    c = pdfcanvas.Canvas(path, pagesize=A4)
    draw_entete_pied(c, 3)
    c.setFont("Inter-Bold", 24)
    c.setFillColor(INK)
    c.drawString(ML, PAGE_H - 70, "Sommaire")
    y0 = 102.2
    for i, (num, title, desc, page) in enumerate(SUMMARY_ROWS):
        y = y0 + 37 * i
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
DECALAGE = 1  # le chapitre F (1 page) est inséré après la garde : les pages source glissent de +1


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
writer = PdfWriter()
writer.add_page(orig.pages[0])                           # page 1 : garde d'origine, inchangée
writer.add_page(PdfReader(chapitre_F_path).pages[0])     # page 2 : chapitre F sur une page
writer.add_page(PdfReader(sommaire_path).pages[0])       # page 3 : sommaire à jour
writer.add_page(orig.pages[2])                           # page 4 : introduction d'origine
renumerotee(writer, len(writer.pages) - 1, 3 + DECALAGE)
for i in range(3, len(orig.pages)):                      # pages 5-28 : source pages 4-27
    writer.add_page(orig.pages[i])
    renumerotee(writer, len(writer.pages) - 1, i + 1 + DECALAGE)

writer.add_metadata({
    "/Title": "Recueil technique — formulaire d'ingénierie (mémo méthode F sur une page, au début)",
    "/Subject": "Calcul vectoriel, repères, torseurs et mécanique du solide",
})
with open(OUT, "wb") as fh:
    writer.write(fh)

print("Chapitre F page 2 (une page), sommaire page 3, introduction page 4, pages source renumérotées +", DECALAGE)
print("Total pages :", len(writer.pages))
print("Sortie :", OUT)
