import os
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image as RLImage, KeepTogether, HRFlowable, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get("CINEMATIQUE_OUT", os.path.join(HERE, "Cinematique_du_point.pdf"))

# ------------------------------------------------------------------ fonts
MPL_FONTS = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
pdfmetrics.registerFont(TTFont("DVS", os.path.join(MPL_FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Bold", os.path.join(MPL_FONTS, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Obl", os.path.join(MPL_FONTS, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVS-BoldObl", os.path.join(MPL_FONTS, "DejaVuSans-BoldOblique.ttf")))
registerFontFamily("DVS", normal="DVS", bold="DVS-Bold", italic="DVS-Obl", boldItalic="DVS-BoldObl")

# ------------------------------------------------------------------ colors
NAVY = colors.HexColor("#16324F")
BLUE = colors.HexColor("#2E75B6")
ORANGE = colors.HexColor("#C55A11")
GREEN = colors.HexColor("#4E7B3A")
GRAY = colors.HexColor("#595959")
TEXT = colors.HexColor("#262626")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_HEAD = colors.HexColor("#DCE9F5")
BOX_BORDER = colors.HexColor("#9DC3E6")
BOX_LINE = colors.HexColor("#D6E4F0")

NAVY_HEX = "#16324F"
plt.rcParams["mathtext.fontset"] = "dejavusans"

# ------------------------------------------------------------------ page geometry
PAGE_W, PAGE_H = A4
ML = MR = 16 * mm
MT = 20 * mm
MB = 16 * mm
CW = PAGE_W - ML - MR

# ------------------------------------------------------------------ styles
def st(name, **kw):
    base = dict(fontName="DVS", fontSize=9.8, leading=14.2, textColor=TEXT,
                alignment=TA_LEFT, spaceAfter=6)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "kicker": st("kicker", fontName="DVS-Bold", fontSize=9, textColor=BLUE, spaceAfter=6),
    "title": st("title", fontName="DVS-Bold", fontSize=20, leading=24, textColor=NAVY, spaceAfter=6),
    "subtitle": st("subtitle", fontSize=10.5, leading=15, textColor=GRAY, spaceAfter=8),
    "h1": st("h1", fontName="DVS-Bold", fontSize=15, leading=19, textColor=NAVY,
             spaceBefore=4, spaceAfter=4),
    "h2": st("h2", fontName="DVS-Bold", fontSize=12, leading=15, textColor=BLUE,
             spaceBefore=10, spaceAfter=5),
    "body": st("body"),
    "bullet": st("bullet", leftIndent=14, bulletIndent=2, spaceAfter=2),
    "caption": st("caption", fontName="DVS-Obl", fontSize=8.3, leading=11, textColor=GRAY,
                  alignment=TA_CENTER, spaceBefore=3, spaceAfter=10),
    "boxTitle": st("boxTitle", fontName="DVS-Bold", fontSize=9.8, leading=13,
                   textColor=NAVY, spaceAfter=0),
    "boxDesc": st("boxDesc", fontSize=8.8, leading=12, spaceAfter=0),
    "boxDescB": st("boxDescB", fontName="DVS-Bold", fontSize=8.8, leading=12,
                   textColor=NAVY, spaceAfter=0),
    "note": st("note", fontSize=9.3, leading=13.4, spaceAfter=0),
    "tiny": st("tiny", fontSize=8, leading=10.5, spaceAfter=0),
    "cellHead": st("cellHead", fontName="DVS-Bold", fontSize=9.3, leading=12,
                   textColor=colors.white, spaceAfter=0),
    "end": st("end", fontName="DVS-Obl", fontSize=9, textColor=GRAY, alignment=TA_CENTER,
              spaceBefore=16),
}

# ------------------------------------------------------------------ formula images (LaTeX -> PNG)
DPI = 300

def formula_image(tex, fs=11, color=NAVY_HEX):
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    img = RLImage(path, width=w * 72.0 / DPI, height=h * 72.0 / DPI)
    return img

# ------------------------------------------------------------------ flowable helpers
def h1(text):
    return [Paragraph(text, S["h1"]),
            HRFlowable(width="100%", thickness=1.2, color=BLUE, spaceBefore=2, spaceAfter=10)]


def h2(text):
    return Paragraph(text, S["h2"])


def para(text):
    return Paragraph(text, S["body"])


def bullets(items):
    return [Paragraph(t, S["bullet"], bulletText="•") for t in items]


def note_box(title, text, kind="info"):
    palette = {
        "info": (BLUE, colors.HexColor("#EAF1F8")),
        "example": (GREEN, colors.HexColor("#EDF3E8")),
        "key": (ORANGE, colors.HexColor("#FBEFE4")),
    }
    accent, bg = palette[kind]
    inner = Paragraph(f"<b><font color='{accent.hexval()}'>{title}</font></b>&nbsp;&nbsp;{text}", S["note"])
    t = Table([[inner]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.7, accent),
        ("LINEBEFORE", (0, 0), (0, -1), 3, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def formula_box(title, rows, fs=11):
    imgs = [formula_image(tex, fs=fs) for tex, _ in rows]
    data = [[Paragraph(title, S["boxTitle"]), ""]]
    for (tex, desc), img in zip(rows, imgs):
        data.append([img, Paragraph(desc, S["boxDesc"]) if desc else ""])
    w1 = max(i.drawWidth for i in imgs) + 16
    w2 = CW - w1
    t = Table(data, colWidths=[w1, w2])
    style = [
        ("SPAN", (0, 0), (1, 0)),
        ("BACKGROUND", (0, 0), (1, 0), BOX_HEAD),
        ("BACKGROUND", (0, 1), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    for r in range(len(data) - 1):
        style.append(("LINEBELOW", (0, r), (-1, r), 0.4, BOX_LINE))
    t.setStyle(TableStyle(style))
    return KeepTogether([t, Spacer(1, 10)])


def figure(name, caption, max_w=CW, max_h=None):
    path = os.path.join(ASSETS, name)
    with PILImage.open(path) as im:
        w, h = im.size
    width = max_w
    height = h * max_w / w
    if max_h and height > max_h:
        height = max_h
        width = w * max_h / h
    img = RLImage(path, width=width, height=height)
    img.hAlign = "CENTER"
    return KeepTogether([img, Paragraph(caption, S["caption"])])

# ------------------------------------------------------------------ header / footer
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("DVS", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 11 * mm, "Cinématique du point & mouvements rectilignes")
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm, "Physique · Mécanique du point matériel")
    canvas.setStrokeColor(BOX_LINE)
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawString(ML, 8 * mm, "Support de cours — Cinématique et mouvements rectilignes")
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()

# ------------------------------------------------------------------ content
story = []

# ===== Page 1 : introduction =====
story.append(Paragraph("PHYSIQUE · MÉCANIQUE DU POINT MATÉRIEL", S["kicker"]))
story.append(Paragraph("Cinématique du point et mouvements rectilignes", S["title"]))
story.append(Paragraph(
    "MRU, MRUV, MRUA et concepts fondamentaux de la cinématique du point.", S["subtitle"]))
story.append(HRFlowable(width="100%", thickness=1.6, color=NAVY, spaceBefore=2, spaceAfter=10))

story += h1("Introduction générale")
story.append(para(
    "La <b>cinématique</b> est la partie de la mécanique qui <b>décrit le mouvement sans se soucier de ses causes</b> : "
    "les forces qui provoquent le mouvement ne sont pas prises en compte. Elle cherche à répondre à trois questions "
    "essentielles : <i>où</i> se trouve un point ? <i>comment</i> se déplace-t-il ? <i>comment</i> sa vitesse change-t-elle ?"))
story.append(para(
    "Pour décrire un mouvement, on se place dans un <b>référentiel</b>, c'est-à-dire un corps (ou un ensemble de corps) "
    "par rapport auquel on observe le mouvement. <b>Tout mouvement est relatif au référentiel choisi</b> : un même trajet "
    "peut être rectiligne dans un référentiel et curviligne dans un autre."))
story.append(para(
    "On modélise l'objet étudié par un <b>point matériel</b> : un objet dont on néglige les dimensions et la rotation, "
    "et dont on ne retient que la position. À chaque instant, ce point est localisé par son <b>vecteur position</b>."))
story.append(para(
    "L'ensemble formé d'un <b>repère de l'espace</b> (un point O et des axes, par exemple cartésiens O, x, y) et d'une "
    "<b>origine des temps</b> constitue un <b>repère d'espace-temps</b>. Le couple (position, date) permet alors de "
    "localiser totalement le point matériel au cours du temps."))
story.append(note_box("À retenir",
    "En cinématique, on étudie le mouvement <b>sans forces</b>. Trois grandeurs vectorielles suffisent pour le décrire : "
    "le vecteur position OM, le vecteur vitesse v et le vecteur accélération a.", "key"))

story.append(h2("Grandeurs fondamentales et unités SI"))
units_data = [
    [Paragraph("Grandeur", S["cellHead"]), Paragraph("Symbole", S["cellHead"]),
     Paragraph("Unité SI", S["cellHead"]), Paragraph("Définition", S["cellHead"])],
    [Paragraph("Position", S["boxDescB"]), formula_image(r"$\overrightarrow{OM}$", fs=9.5),
     Paragraph("m (mètre)", S["boxDesc"]), Paragraph("Localisation du point M dans le repère", S["boxDesc"])],
    [Paragraph("Temps (date)", S["boxDescB"]), formula_image(r"$t$", fs=9.5),
     Paragraph("s (seconde)", S["boxDesc"]), Paragraph("Instant où l'on observe le point", S["boxDesc"])],
    [Paragraph("Vitesse", S["boxDescB"]), formula_image(r"$\vec{v}$", fs=9.5),
     Paragraph("m·s⁻¹", S["boxDesc"]), Paragraph("Variation de position par unité de temps", S["boxDesc"])],
    [Paragraph("Accélération", S["boxDescB"]), formula_image(r"$\vec{a}$", fs=9.5),
     Paragraph("m·s⁻²", S["boxDesc"]), Paragraph("Variation de la vitesse par unité de temps", S["boxDesc"])],
]
units = Table(units_data, colWidths=[86, 62, 78, CW - 226])
units.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("BACKGROUND", (0, 1), (-1, -1), BOX_BG),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
    ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 7),
    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(units)
story.append(Spacer(1, 8))

story.append(h2("Sommaire"))
story += bullets([
    "<b>Chapitre 19</b> — Les mouvements rectilignes : MRU, MRUV, MRUA (formules, schémas et graphiques).",
    "<b>Chapitre 20</b> — La cinématique du point : vecteurs position, vitesse, accélération, repère de Frenet, "
    "dérivation et primitives, mouvement circulaire.",
    "<b>Tableau récapitulatif</b> — comparaison des trois mouvements rectilignes.",
])
story.append(PageBreak())

# ===== Chapitre 19 =====
story += h1("Chapitre 19 — Les mouvements rectilignes")
story.append(para(
    "Un mouvement est <b>rectiligne</b> lorsque sa trajectoire est une droite. On choisit alors un <b>axe orienté</b> (Ox) "
    "sur cette droite : la position du mobile est entièrement définie par son <b>abscisse</b> x(t), qui est algébrique "
    "(positive ou négative). On note x₀ l'abscisse à l'origine des temps (t = 0) et v₀ la vitesse à l'origine des temps."))
story.append(note_box("Vocabulaire",
    "<b>MRU</b> : mouvement rectiligne <b>uniforme</b> (vitesse constante). "
    "<b>MRUV</b> : mouvement rectiligne <b>uniformément varié</b> (accélération constante non nulle). "
    "<b>MRUA</b> : mouvement rectiligne <b>uniformément accéléré</b> (cas particulier du MRUV où la vitesse augmente).", "info"))

# ---- 19.1 MRU
story.append(h2("19.1 Mouvement rectiligne uniforme (MRU)"))
story.append(para(
    "Dans un <b>MRU</b>, la vitesse est <b>constante</b> en valeur et en direction : le mobile parcourt des "
    "<b>distances égales pendant des durées égales</b>. Son accélération est nulle."))
story += bullets([
    "Trajectoire : <b>rectiligne</b> ;",
    "Vitesse : <b>constante</b>, v = v₀ ;",
    "Accélération : <b>nulle</b>, a = 0 ;",
    "Abscisse : x(t) est une fonction <b>affine</b> (sa représentation est une droite).",
])
story.append(note_box("Exemple concret",
    "Un train qui roule à 120 km/h sur une portion rectiligne et horizontale de voie ; un véhicule dont le "
    "<i>cruise control</i> maintient une vitesse constante sur autoroute.", "example"))
story.append(figure("mru_schema.png",
    "Schéma 1 — MRU : positions successives à intervalles de temps égaux Δt ; les vecteurs vitesse sont identiques."))
story.append(figure("mru_graphs.png",
    "Schéma 2 — MRU : x(t) est une droite, v(t) une horizontale, a(t) est nulle (confondue avec l'axe des temps)."))
story.append(formula_box("Formulaire — MRU", [
    (r"$a = 0$", "Accélération nulle : la vitesse ne change ni en valeur ni en direction. a en m·s⁻²."),
    (r"$v = \frac{\Delta x}{\Delta t}$", "Vitesse (moyenne, ici aussi instantanée) : Δx variation d'abscisse en m, Δt durée en s ; v en m·s⁻¹."),
    (r"$x(t) = v\,t + x_0$", "Équation horaire du mouvement : x₀ abscisse initiale (m), v vitesse constante (m·s⁻¹), t temps (s), x abscisse à l'instant t (m)."),
    (r"$d = v\,\Delta t$", "Distance parcourue pendant la durée Δt, à la vitesse constante v. d en m."),
    (r"$t = \frac{d}{v}$", "Durée nécessaire pour parcourir la distance d à la vitesse v. t en s."),
]))

# ---- 19.2 MRUV
story.append(h2("19.2 Mouvement rectiligne uniformément varié (MRUV)"))
story.append(para(
    "Dans un <b>MRUV</b>, l'accélération est <b>constante et non nulle</b>. Le signe du produit scalaire a · v "
    "(produit des projections sur l'axe du mouvement) indique l'allure du mouvement :"))
story += bullets([
    "<b>a · v &gt; 0</b> (accélération et vitesse de même sens) : le mobile <b>accélère</b>, sa vitesse augmente ;",
    "<b>a · v &lt; 0</b> (accélération et vitesse de sens opposés) : le mobile <b>ralentit</b> — on parle de décélération ou de freinage ;",
    "La vitesse varie <b>affinement</b> avec le temps : v(t) est une fonction affine de pente a.",
])
story.append(note_box("Exemple concret",
    "Une voiture qui freine avec une décélération constante ; un objet lancé verticalement vers le haut ralentit "
    "pendant la montée puis accélère pendant la descente, dans un champ de pesanteur g constant.", "example"))
story.append(figure("mruv_schema.png",
    "Schéma 3 — MRUV ralenti (freinage) : accélération constante opposée à la vitesse ; les distances Δx raccourcissent."))
story.append(figure("mruv_graphs.png",
    "Schéma 4 — MRUV : x(t) est une parabole, v(t) une droite de pente a, a(t) une horizontale constante."))
story.append(formula_box("Formulaire — MRUV", [
    (r"$a(t) = a_0 = \mathrm{cste} \neq 0$", "Accélération constante non nulle, en m·s⁻²."),
    (r"$v(t) = a\,t + v_0$", "Vitesse à l'instant t : v₀ vitesse initiale (m·s⁻¹), a accélération constante (m·s⁻²)."),
    (r"$x(t) = \frac{1}{2}a\,t^2 + v_0\,t + x_0$", "Équation horaire du mouvement : abscisse en m, parabole d'équation du second degré."),
    (r"$v^2 - v_0^2 = 2a\,(x - x_0)$", "Relation <b>indépendante du temps</b>, très utile lorsque t est inconnu ou non demandé."),
    (r"$v_{\mathrm{moy}} = \frac{v_0 + v}{2}$", "Vitesse moyenne entre l'instant initial et l'instant final (accélération constante)."),
    (r"$a = \frac{v - v_0}{\Delta t}$", "Accélération (moyenne et, ici, constante) : variation de vitesse sur variation de temps, en m·s⁻²."),
]))

# ---- 19.3 MRUA
story.append(h2("19.3 Mouvement rectiligne uniformément accéléré (MRUA)"))
story.append(para(
    "Le <b>MRUA</b> est le <b>cas particulier du MRUV</b> où la vitesse <b>augmente</b> : le vecteur accélération a la "
    "<b>même direction et le même sens</b> que le vecteur vitesse (a · v &gt; 0, avec a &gt; 0 dans le sens du mouvement). "
    "À chaque intervalle de temps égal, le mobile parcourt une distance <b>plus grande</b> que lors de l'intervalle précédent."))
story.append(note_box("Exemple concret",
    "La chute libre d'un corps, avec a = g ≈ 9,81 m·s⁻² ; un véhicule qui démarre avec une accélération constante.", "example"))
story.append(figure("mrua_schema.png",
    "Schéma 5 — MRUA : distances Δx de plus en plus grandes, vecteurs vitesse croissants, accélération constante dans le sens du mouvement."))
story.append(figure("mrua_graphs.png",
    "Schéma 6 — MRUA : x(t) parabole concave vers le haut, v(t) affine croissante, a(t) constante positive."))
story.append(formula_box("Formulaire — MRUA", [
    (r"$v(t) = v_0 + a\,t$", "Vitesse à l'instant t : elle <b>augmente</b> linéairement puisque a &gt; 0 (m·s⁻¹)."),
    (r"$x(t) = x_0 + v_0\,t + \frac{1}{2}a\,t^2$", "Équation horaire du mouvement (m)."),
    (r"$d = v_0\,t + \frac{1}{2}a\,t^2$", "Distance parcourue en une durée t depuis l'origine des temps (x₀ = 0). d en m."),
    (r"$a = \frac{v - v_0}{\Delta t}$", "Accélération constante : variation de vitesse sur variation de temps (m·s⁻²)."),
    (r"$t = \frac{v - v_0}{a}$", "Durée nécessaire pour passer de la vitesse v₀ à la vitesse v. t en s."),
    (r"$v^2 - v_0^2 = 2a\,d$", "Relation sans le temps, avec d = x − x₀ la distance parcourue."),
]))
story.append(PageBreak())

# ===== Chapitre 20 =====
story += h1("Chapitre 20 — La cinématique du point")
story.append(para(
    "En deux ou trois dimensions, le point matériel se déplace dans un repère cartésien (O, i, j) — ou (O, i, j, k). "
    "Ses vecteurs position, vitesse et accélération se manipulent comme des vecteurs : on les <b>dérive</b> et on les "
    "<b>intègre</b> composante par composante."))

story.append(h2("20.1 Vecteur position"))
story.append(para(
    "Le <b>vecteur position</b> OM(t) relie l'origine O du repère, à l'instant t, au point M. Ses <b>composantes "
    "cartésiennes</b> sont les coordonnées du point ; sa <b>norme</b> est la distance entre O et M."))
story.append(formula_box("Formulaire — Vecteur position", [
    (r"$\overrightarrow{OM}(t) = x(t)\,\vec{\imath} + y(t)\,\vec{\jmath}$",
     "Écriture cartésienne : x(t) et y(t) sont les coordonnées de M, en mètres (m)."),
    (r"$OM = \|\overrightarrow{OM}\| = \sqrt{x^2 + y^2}$",
     "Norme du vecteur position : distance OM à l'origine O, en mètres (m)."),
]))
story.append(figure("position.png",
    "Schéma 7 — Vecteur position OM et ses projections cartésiennes x et y.", max_w=205))

story.append(h2("20.2 Vecteur vitesse"))
story.append(para(
    "La <b>vitesse moyenne</b> entre deux dates est le quotient de la variation de position par la durée écoulée. "
    "La <b>vitesse instantanée</b> est la limite lorsque cet intervalle de temps tend vers zéro : c'est la "
    "<b>dérivée du vecteur position</b> par rapport au temps. Le vecteur vitesse est <b>tangent à la trajectoire</b> "
    "et orienté dans le sens du mouvement."))
story.append(formula_box("Formulaire — Vecteur vitesse", [
    (r"$\vec{v}_{\mathrm{moy}} = \frac{\Delta \overrightarrow{OM}}{\Delta t} = \frac{\overrightarrow{OM}_2 - \overrightarrow{OM}_1}{t_2 - t_1}$",
     "Vitesse moyenne entre les dates t₁ et t₂ (m·s⁻¹)."),
    (r"$\vec{v}(t) = \frac{d\overrightarrow{OM}}{dt}$",
     "Vitesse instantanée : dérivée du vecteur position par rapport au temps (m·s⁻¹)."),
    (r"$\vec{v} = \frac{dx}{dt}\,\vec{\imath} + \frac{dy}{dt}\,\vec{\jmath} = v_x\,\vec{\imath} + v_y\,\vec{\jmath}$",
     "Composantes cartésiennes de la vitesse (m·s⁻¹)."),
    (r"$v = \|\vec{v}\| = \sqrt{v_x^2 + v_y^2}$",
     "Norme du vecteur vitesse : la <b>valeur</b> de la vitesse, en m·s⁻¹."),
]))
story.append(figure("vitesse.png",
    "Schéma 8 — Le vecteur vitesse est tangent à la trajectoire ; ΔOM sert à définir la vitesse moyenne."))

story.append(h2("20.3 Vecteur accélération"))
story.append(para(
    "L'<b>accélération moyenne</b> mesure la variation du vecteur vitesse par unité de temps. L'<b>accélération "
    "instantanée</b> est la dérivée du vecteur vitesse, donc la <b>dérivée seconde du vecteur position</b>. Elle "
    "caractérise la variation de la vitesse, <b>en valeur et en direction</b>."))
story.append(formula_box("Formulaire — Vecteur accélération", [
    (r"$\vec{a}_{\mathrm{moy}} = \frac{\Delta \vec{v}}{\Delta t}$",
     "Accélération moyenne entre deux dates (m·s⁻²)."),
    (r"$\vec{a}(t) = \frac{d\vec{v}}{dt} = \frac{d^2\overrightarrow{OM}}{dt^2}$",
     "Accélération instantanée : dérivée de la vitesse, dérivée seconde de la position (m·s⁻²)."),
    (r"$\vec{a} = \frac{dv_x}{dt}\,\vec{\imath} + \frac{dv_y}{dt}\,\vec{\jmath} = a_x\,\vec{\imath} + a_y\,\vec{\jmath}$",
     "Composantes cartésiennes de l'accélération (m·s⁻²)."),
    (r"$a = \|\vec{a}\| = \sqrt{a_x^2 + a_y^2}$",
     "Norme du vecteur accélération, en m·s⁻²."),
]))
story.append(figure("acceleration.png",
    "Schéma 9 — Accélération : la variation Δv = v₂ − v₁ des vecteurs vitesse donne la direction de a."))

story.append(h2("20.4 Repère de Frenet (mouvement curviligne)"))
story.append(para(
    "Pour un mouvement <b>curviligne</b>, on utilise un repère mobile local : le <b>repère de Frenet</b>. En chaque point M "
    "de la trajectoire, uₜ est le <b>vecteur unitaire tangent</b> (dans le sens du mouvement) et uₙ le <b>vecteur "
    "unitaire normal</b>, dirigé vers le <b>centre de courbure</b> C ; la distance CM = R est le <b>rayon de courbure</b>. "
    "La vitesse est purement tangentielle, tandis que l'accélération se décompose en une composante tangentielle et "
    "une composante normale."))
story.append(formula_box("Formulaire — Repère de Frenet", [
    (r"$\vec{v} = v\,\vec{u}_t$", "La vitesse est portée par la tangente à la trajectoire (m·s⁻¹)."),
    (r"$\vec{a} = a_t\,\vec{u}_t + a_n\,\vec{u}_n$", "Décomposition de l'accélération sur les deux vecteurs orthogonaux de Frenet."),
    (r"$a_t = \frac{dv}{dt}$", "Accélération <b>tangentielle</b> : elle fait varier la <b>valeur</b> de v (m·s⁻²)."),
    (r"$a_n = \frac{v^2}{R}$", "Accélération <b>normale (centripète)</b>, dirigée vers C : elle courbe la trajectoire (m·s⁻²)."),
    (r"$a = \sqrt{a_t^2 + a_n^2}$", "Norme de l'accélération : aₜ et aₙ étant orthogonales."),
]))
story.append(figure("frenet.png",
    "Schéma 10 — Repère de Frenet : vecteurs unitaires uₜ et uₙ, centre de courbure C, rayon R, décomposition de v et de a.",
    max_w=450))

story.append(h2("20.5 Lien entre dérivées et primitives"))
story.append(para(
    "La position, la vitesse et l'accélération sont reliées par des <b>dérivations</b> successives. L'opération inverse "
    "est l'<b>intégration</b> : elle redonne la grandeur inférieure en faisant apparaître une <b>constante</b>, déterminée "
    "par les <b>conditions initiales</b> (position et vitesse à t = 0)."))
story.append(formula_box("Formulaire — Dérivation et primitives", [
    (r"$\vec{v}(t) = \vec{v}_0 + \int_{0}^{t} \vec{a}(\tau)\,d\tau$",
     "Retrouver la vitesse en intégrant l'accélération : v₀ est la constante d'intégration (condition initiale)."),
    (r"$\overrightarrow{OM}(t) = \overrightarrow{OM}_0 + \int_{0}^{t} \vec{v}(\tau)\,d\tau$",
     "Retrouver la position en intégrant la vitesse : OM₀ est la position initiale."),
]))
story.append(figure("derivation.png",
    "Schéma 11 — Dérivation (vers la droite) et intégration (vers la gauche) des grandeurs cinématiques."))

story.append(h2("20.6 Mouvement circulaire : grandeurs angulaires"))
story.append(para(
    "Pour un point en <b>mouvement circulaire</b> de rayon R autour du centre O, on décrit la position par "
    "l'<b>abscisse curviligne</b> s (longueur d'arc parcourue) et par l'<b>angle</b> θ, mesuré en radians. Les grandeurs "
    "angulaires ω (vitesse angulaire) et α (accélération angulaire) se relient simplement aux grandeurs vectorielles."))
story.append(formula_box("Formulaire — Mouvement circulaire", [
    (r"$s = R\,\theta$", "Abscisse curviligne (m) : θ en radians (rad), R en m."),
    (r"$\omega = \frac{d\theta}{dt}$", "Vitesse angulaire, en rad·s⁻¹."),
    (r"$\alpha = \frac{d\omega}{dt}$", "Accélération angulaire, en rad·s⁻²."),
    (r"$v = R\,\omega$ et $a_t = R\,\alpha$", "Liens entre grandeurs angulaires et grandeurs cinématiques vectorielles."),
    (r"$a_n = \frac{v^2}{R} = R\,\omega^2$", "Accélération normale (centripète), dirigée vers O (m·s⁻²)."),
    (r"$T = \frac{2\pi}{\omega}$ et $f = \frac{1}{T} = \frac{\omega}{2\pi}$",
     "Période T en secondes (s) et fréquence f en hertz (Hz = s⁻¹)."),
]))
story.append(figure("circulaire.png",
    "Schéma 12 — Mouvement circulaire : angle θ, abscisse curviligne s, vitesse tangentielle v et accélération centripète aₙ.",
    max_w=245))
story.append(PageBreak())

# ===== Tableau récapitulatif =====
story += h1("Tableau récapitulatif — MRU, MRUV et MRUA")
story.append(para(
    "Ce tableau compare les trois mouvements rectilignes étudiés au chapitre 19. Dans tous les cas : x en mètres (m), "
    "v en m·s⁻¹, a en m·s⁻² et t en secondes (s)."))


def cell(tex, note=None, fs=9.5):
    flows = [formula_image(tex, fs=fs)]
    if note:
        flows.append(Spacer(1, 2))
        flows.append(Paragraph(note, S["tiny"]))
    return flows


head = [Paragraph("Grandeur", S["cellHead"]), Paragraph("MRU", S["cellHead"]),
        Paragraph("MRUV (ralenti)", S["cellHead"]), Paragraph("MRUA (accéléré)", S["cellHead"])]
rows = [
    [Paragraph("Accélération", S["boxDescB"]),
     cell(r"$a = 0$"), cell(r"$a = \mathrm{cste} \neq 0$", "opposée à la vitesse (freinage)"),
     cell(r"$a = \mathrm{cste} > 0$", "dans le sens du mouvement")],
    [Paragraph("Vitesse", S["boxDescB"]),
     cell(r"$v = v_0 = \mathrm{cste}$"), cell(r"$v(t) = v_0 + a\,t$", "affine, décroissante"),
     cell(r"$v(t) = v_0 + a\,t$", "affine, croissante")],
    [Paragraph("Position (équation horaire)", S["boxDescB"]),
     cell(r"$x(t) = x_0 + v\,t$"), cell(r"$x(t) = x_0 + v_0\,t + \frac{1}{2}a\,t^2$"),
     cell(r"$x(t) = x_0 + v_0\,t + \frac{1}{2}a\,t^2$")],
    [Paragraph("Forme de x(t)", S["boxDescB"]),
     Paragraph("Droite (affine)", S["boxDesc"]), Paragraph("Parabole", S["boxDesc"]), Paragraph("Parabole", S["boxDesc"])],
    [Paragraph("Forme de v(t)", S["boxDescB"]),
     Paragraph("Horizontale", S["boxDesc"]), Paragraph("Droite de pente a < 0", S["boxDesc"]),
     Paragraph("Droite de pente a > 0", S["boxDesc"])],
    [Paragraph("Forme de a(t)", S["boxDescB"]),
     Paragraph("Nulle (sur l'axe des temps)", S["boxDesc"]), Paragraph("Horizontale, négative", S["boxDesc"]),
     Paragraph("Horizontale, positive", S["boxDesc"])],
    [Paragraph("Vitesse moyenne", S["boxDescB"]),
     cell(r"$v_{\mathrm{moy}} = v$"), cell(r"$v_{\mathrm{moy}} = \frac{v_0 + v}{2}$"),
     cell(r"$v_{\mathrm{moy}} = \frac{v_0 + v}{2}$")],
    [Paragraph("Relation sans le temps", S["boxDescB"]),
     Paragraph("Sans objet (a = 0)", S["boxDesc"]), cell(r"$v^2 - v_0^2 = 2a\,(x - x_0)$"),
     cell(r"$v^2 - v_0^2 = 2a\,d$", "d = distance parcourue")],
]
recap = Table([head] + rows, colWidths=[92, 104, CW - 346, 150])
recap.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
    ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
    ("BOX", (0, 0), (-1, -1), 0.8, BOX_BORDER),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 7),
    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story.append(recap)
story.append(Spacer(1, 6))
story.append(Paragraph(
    "Lecture : en MRUV ralenti, a · v &lt; 0 (accélération opposée à la vitesse, freinage) ; en MRUA accéléré, "
    "a · v &gt; 0 (accélération dans le sens du mouvement).", S["tiny"]))
story.append(Paragraph("Fin du support de cours — Cinématique du point et mouvements rectilignes.", S["end"]))

# ------------------------------------------------------------------ build
doc = SimpleDocTemplate(OUT_PDF, pagesize=A4, leftMargin=ML, rightMargin=MR,
                        topMargin=MT, bottomMargin=MB,
                        title="Cinématique du point et mouvements rectilignes",
                        author="Support de cours — Physique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("PDF written:", OUT_PDF)
