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
OUT_PDF = os.environ.get("RECUEIL_OUT", os.path.join(HERE, "Recueil_technique.pdf"))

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
    "h3": st("h3", fontName="DVS-Bold", fontSize=10.5, leading=14, textColor=NAVY,
             spaceBefore=8, spaceAfter=4),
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


def h3(text):
    return Paragraph(text, S["h3"])


def para(text):
    return Paragraph(text, S["body"])


def bullets(items):
    return [Paragraph(t, S["bullet"], bulletText="•") for t in items]


def note_box(title, text, kind="info"):
    palette = {
        "info": (BLUE, colors.HexColor("#EAF1F8")),
        "example": (GREEN, colors.HexColor("#EDF3E8")),
        "key": (ORANGE, colors.HexColor("#FBEFE4")),
        "warn": (colors.HexColor("#B23A3A"), colors.HexColor("#FBECEC")),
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


def concept_table(rows, fs=10):
    """rows: list of (concept_html, [(tex, units_and_usage), ...])"""
    data = [[Paragraph("Concept / définition", S["cellHead"]),
             Paragraph("Formule et unités SI", S["cellHead"])]]
    for concept, formulas in rows:
        imgs = [formula_image(tex, fs=fs) for tex, _ in formulas]
        descs = [Paragraph(desc, S["boxDesc"]) for _, desc in formulas]
        left = Paragraph(concept, S["boxDesc"])
        right_cells = []
        for img, desc in zip(imgs, descs):
            right_cells.append([img, desc])
        inner = Table([[c] for c in right_cells], colWidths=[CW * 0.52])
        inner.setStyle(TableStyle([
            ("LEFTPADDING", (0, 0), (-1, -1), 2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 2),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
        data.append([left, inner])
    t = Table(data, colWidths=[CW * 0.44, CW * 0.56])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return KeepTogether([t, Spacer(1, 10)])


def data_table(head, rows, widths=None, fs=8.8):
    if widths is None:
        widths = [1.0 / len(head)] * len(head)
    widths = [w * CW for w in widths]  # widths are fractions of the content width
    head_cells = [Paragraph(f"<b>{h}</b>", S["cellHead"]) for h in head]
    body = [[Paragraph(str(c), S["boxDesc"]) for c in row] for row in rows]
    t = Table([head_cells] + body, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BOX_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, BOX_LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return KeepTogether([t, Spacer(1, 10)])


def figure(name, caption, max_w=CW, max_h=None):
    path = os.path.join(ASSETS, name)
    if not os.path.exists(path):
        return KeepTogether([])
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
    canvas.drawString(ML, PAGE_H - 11 * mm, "Recueil technique — formulaire d'ingénierie")
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm, "Physique · Sciences de l'ingénieur")
    canvas.setStrokeColor(BOX_LINE)
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawString(ML, 8 * mm, "Recueil technique — codes, formules, définitions, tableaux et schémas")
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()

# ------------------------------------------------------------------ data-driven chapter renderer
def render_block(story, b):
    t = b["t"]
    if t == "fbox":
        story.append(formula_box(b["title"], b["rows"]))
    elif t == "ctable":
        story.append(concept_table(b["rows"]))
    elif t == "note":
        story.append(note_box(b["title"], b["text"], b.get("kind", "info")))
    elif t == "p":
        story.append(para(b["text"]))
    elif t == "ul":
        story.extend(bullets(b["items"]))
    elif t == "ol":
        for i, item in enumerate(b["items"], 1):
            story.append(Paragraph(f"{i}. {item}", S["body"]))
    elif t == "table":
        story.append(data_table(b["head"], b["rows"], b.get("widths")))
    elif t == "fig":
        story.append(figure(b["name"], b["caption"]))
    elif t == "h3":
        story.append(h3(b["text"]))
    elif t == "pb":
        story.append(PageBreak())


def render_chapter(story, ch):
    story += h1(f"{ch['num']} {ch['title']}")
    if ch.get("subtitle"):
        story.append(para(f"<b>{ch['subtitle']}</b>"))
    for p in ch.get("intro", []):
        story.append(para(p))
    for sec in ch["sections"]:
        label = f"{sec['id']} — {sec['title']}" if sec.get("id") else sec["title"]
        story.append(h2(label))
        for b in sec["blocks"]:
            render_block(story, b)
    story.append(PageBreak())

# ------------------------------------------------------------------ content
story = []

# ===== Page 1 : titre =====
story.append(Paragraph("DOCUMENT TECHNIQUE", S["kicker"]))
story.append(Paragraph("Recueil technique", S["title"]))
story.append(Paragraph("Formulaire d'ingénierie", S["subtitle"]))
story.append(HRFlowable(width="100%", thickness=1.6, color=NAVY, spaceBefore=2, spaceAfter=10))
story.append(para("Codes, formules, définitions, tableaux et schémas — ordre global croissant."))
story.append(Spacer(1, 6))
story.append(para(
    "<b>01</b> Circuits · <b>02</b> Composants · <b>03</b> Associations · <b>04</b> Mécanique · "
    "<b>05</b> Thermique · <b>06</b> Géométrie · <b>07</b> Signaux · <b>08</b> Outils · "
    "<b>09</b> Innovation · <b>10</b> Conversions · <b>11</b> Mesures · <b>12</b> Carte heuristique · "
    "<b>13</b> Agile · <b>14</b> 6-3-5 · <b>15</b> Storyboard · <b>16</b> Conception universelle · "
    "<b>17</b> Ergonomie IHM · <b>18</b> Analyse système · <b>19</b> Cinématique · <b>20</b> Binaire · "
    "<b>21</b> Fonctions · <b>22</b> Lois de Newton"))
story.append(PageBreak())

# ===== Sommaire =====
story += h1("Sommaire")
sommaire = [
    ("01", "Circuits électriques", "Grandeurs, lois, générateurs, récepteurs, Millman, puissances"),
    ("02", "Composants séparés", "Conducteurs, résistances, condensateurs, bobines, diodes, transistors"),
    ("03", "Associations et circuits mixtes", "Séries, parallèles, diviseurs, régimes transitoires, résonance"),
    ("04", "Mécanique", "Efforts, moments, travail, énergie, rotation, passerelle électromécanique"),
    ("05", "Thermique, hydraulique et rendement", "Chaleur, changement d'état, pression, débit, pertes et rendements"),
    ("06", "Géométrie et cinématique", "Distances, trigonométrie, mouvements, demi-tour, arrêt, fonctions"),
    ("07", "Signaux, logique et binaire", "Échantillonnage, algèbre booléenne, portes, transferts, niveaux"),
    ("08", "Outils : organigramme, SysML, algorithme et Python", "Formes, méthodes, pseudo-code, syntaxe"),
    ("09", "Innovation et analyse fonctionnelle", "Définitions, distinctions et lecture d'un besoin"),
    ("10", "Conversions exhaustives", "Préfixes, longueurs, masses, temps, angles, énergie, puissance"),
    ("11", "Mesures, incertitudes et organigramme", "Statistiques, incertitudes type A/B, compatibilité"),
    ("12", "Carte heuristique", "Structurer et mémoriser les idées autour d'un thème"),
    ("13", "Méthode Agile et tableau Kanban", "Itérations, sprints, flux tiré, limite WIP"),
    ("14", "Méthode 6-3-5 — brainwriting", "Créativité collective écrite en rotation"),
    ("15", "Scénario d'usage et storyboard", "Raconter l'interaction en vignettes"),
    ("16", "Conception universelle et maquette", "Sept principes de Ronald Mace, wireframe"),
    ("17", "Ergonomie IHM — Fitts et contraste", "Loi de Fitts, contraste WCAG/RGAA"),
    ("18", "Analyse système et SysML", "Bête à cornes, contexte, cycle de vie, SysML"),
    ("19", "Le mouvement et la cinématique", "Repérage, MRU, MRUV, MRUA, arrêt, demi-tour"),
    ("20", "Les fonctions binaires", "ET, OU, NON, De Morgan, niveaux électriques"),
    ("21", "Les fonctions linéaires", "Coefficient directeur, méthodes de calcul, graphique"),
    ("22", "Les lois de Newton", "Forces, accélération, équilibre, PFD, statique"),
]
story.append(data_table(["N°", "Chapitre", "Contenu"],
                        [[f"**{n}**", f"**{t}**", d] for n, t, d in sommaire],
                        widths=[0.20, 0.42, 0.38]))
story.append(para(
    "Les blocs suivent une progression générique → nommé → cas particulier. Les formules sont "
    "regroupées lorsqu'elles sont des écritures équivalentes, afin d'éviter les doublons."))
story.append(PageBreak())

# ===== Chapitres 01 à 21 (données) =====
import recueil_data_a
import recueil_data_b
import recueil_data_c
import recueil_data_d

for module in (recueil_data_a, recueil_data_b, recueil_data_c, recueil_data_d):
    for ch in module.CHAPTERS:
        render_chapter(story, ch)

# ================================================================== CHAPTER 22
story += h1("22 Les lois de Newton")
story.append(para("<b>Forces, accélération et équilibre dans un référentiel galiléen</b>"))
story.append(para(
    "Les <b>lois de Newton</b> relient les forces extérieures à l'accélération d'un solide. En "
    "<b>statique</b>, le solide est en équilibre ; en <b>dynamique</b>, sa vitesse ou sa direction change. "
    "Le principe fondamental de la dynamique est valable dans un <b>référentiel galiléen</b>."))
story.append(para(
    "Lien causal avec le <b>Chapitre 19</b> : les forces créent l'accélération ; cette accélération modifie "
    "ensuite la vitesse et la position. Après avoir trouvé une accélération constante a, on utilise les "
    "équations horaires du Chapitre 19."))

story.append(h2("22A — Principe fondamental de la dynamique (PFD)"))
story.append(para(
    "Faire le <b>bilan des forces extérieures</b>, choisir le référentiel galiléen, puis projeter les forces "
    "sur les axes avant d'appliquer le PFD."))
story.append(concept_table([
    ("<b>Principe fondamental de la dynamique</b><br/>Dans un référentiel galiléen, la résultante des "
     "forces extérieures produit l'accélération du centre de gravité G.",
     [(r"$\sum \vec{F} = m \vec{a}$", "ΣF : N ; m : kg ; a : m·s⁻². Relier le bilan des forces extérieures à l'accélération du solide.")]),
]))
story.append(h3("Solide isolé — bilan des forces extérieures"))
story.append(figure("recueil_solide_isole.png",
    "Schéma 22.1 — Solide isolé avec G au centre. P vertical vers le bas, Rn vertical vers le haut, "
    "F horizontal vers la droite, f horizontal vers la gauche et a diagonal vers le haut et la droite."))
story.append(para("Les forces extérieures sont projetées avant d'appliquer le PFD."))
story.append(note_box("POINT DE VIGILANCE — RÉFÉRENTIEL GALILÉEN",
    "Le PFD ΣF = m·a n'est applicable que dans un <b>référentiel galiléen</b>. Identifier le référentiel "
    "avant de faire le bilan des forces.", "warn"))

story.append(h2("22B — Les forces usuelles"))
story.append(para(
    "Les forces usuelles se représentent par des vecteurs appliqués au solide. Leur direction et leur sens "
    "sont lus sur le schéma et dans l'énoncé."))
story.append(concept_table([
    ("<b>Poids P</b><br/>Force verticale vers le bas, appliquée au centre de gravité G.",
     [(r"$\vec{P} = m \vec{g}$", "P : N ; m : kg ; g : m·s⁻². Calculer le poids d'un solide de masse m.")]),
    ("<b>Réaction normale Rn</b><br/>Force de contact du support, perpendiculaire à la surface de contact.",
     [(r"$R_n \perp \text{support}$", "Rn : N ; angle avec le support : 90°. Caractériser la force du support perpendiculairement.")]),
    ("<b>Frottements f</b><br/>Modèle simplifié de Coulomb ; la force est opposée au mouvement.",
     [(r"$f = \mu R_n$", "f, Rn : N ; μ : sans unité. Estimer l'intensité des frottements.")]),
    ("<b>Tension T d'un fil</b><br/>Force de traction dirigée le long du fil, aux deux extrémités.",
     [(r"$\vec{T} \parallel \text{fil}$", "T : N ; direction du fil. Définir la direction de la traction le long du fil.")]),
]))
story.append(note_box("PIÈGE CLASSIQUE — MASSE ET POIDS",
    "La masse m est en kilogrammes (kg) ; le poids P est une force en newtons (N). Ne pas écrire P = m : "
    "la relation est P = m·g.", "warn"))
story.append(figure("recueil_forces_usuelles.png",
    "Schéma 22.2 — Quatre panneaux : poids vertical depuis G ; réaction normale perpendiculaire au support ; "
    "frottement opposé à v ; tension T le long du fil aux deux extrémités."))

story.append(h2("22C — Applications types"))
story.append(para(
    "Pour chaque cas : dessiner le solide isolé, faire le bilan des forces, choisir un axe positif, projeter "
    "le PFD, puis calculer a. Les accélérations sont constantes dans les modèles présentés."))
story.append(h3("Passerelle avec les équations horaires du Chapitre 19"))
story.append(formula_box("Équations horaires (accélération constante)", [
    (r"$v(t) = v_0 + a t$", "v, v0 : m·s⁻¹ ; a : m·s⁻² ; t : s."),
    (r"$x(t) = x_0 + v_0 t + \frac{1}{2} a t^2$", "x, x0 : m. Convertir une accélération constante obtenue par Newton en vitesse et position."),
]))

story.append(h3("22C.1 — Chute libre verticale"))
story.append(para(
    "Sans frottement, seul le poids agit. Avec frottement, la force f s'oppose au mouvement vers le bas. "
    "On choisit l'axe vertical positif vers le bas."))
story.append(figure("recueil_chute_libre.png",
    "Schéma 22.3 — Deux panneaux de chute libre. À gauche, P et a verticaux vers le bas. À droite, f vertical "
    "vers le haut, opposé à v vers le bas, tandis que P reste vers le bas."))
story.append(formula_box("Chute libre — projection verticale", [
    (r"$\sum F_z = m g \Rightarrow a = g$", "Sans frottement. F : N ; m : kg ; a, g : m·s⁻²."),
    (r"$m g - f = m a \Rightarrow a = g - \frac{f}{m}$", "Avec frottement f opposé à la chute. f, P : N ; m : kg ; a, g : m·s⁻²."),
]))
story.append(para(
    "Comme a est constant, la passerelle du Chapitre 19 donne directement v(t) et x(t) avec la valeur "
    "d'accélération trouvée."))

story.append(h3("22C.2 — Mouvement sur un plan incliné"))
story.append(para(
    "On choisit l'axe x positif vers le bas du plan et l'axe y positif perpendiculairement vers l'extérieur du "
    "support. Le poids est décomposé en une composante parallèle au plan et une composante perpendiculaire."))
story.append(figure("recueil_plan_incline.png",
    "Schéma 22.4 — Plan incliné d'angle α. P vertical vers le bas, Rn perpendiculaire au plan, f remonte le "
    "plan et a descend le plan. À droite, le parallélogramme en pointillés décompose P en Px et Py."))
story.append(formula_box("Plan incliné — décomposition et accélération", [
    (r"$P_x = m g \sin \alpha$ ; $P_y = m g \cos \alpha$", "Décomposition du poids. Px, Py, P : N ; α : rad."),
    (r"$R_n - m g \cos \alpha = 0 \Rightarrow R_n = m g \cos \alpha$", "Réaction normale (accélération perpendiculaire nulle)."),
    (r"$m g \sin \alpha = m a \Rightarrow a = g \sin \alpha$", "Accélération sans frottement."),
    (r"$m g \sin \alpha - f = m a \Rightarrow a = g (\sin \alpha - \mu \cos \alpha)$", "Accélération avec frottements opposés au glissement."),
]))
story.append(para(
    "L'accélération étant constante, la passerelle du Chapitre 19 fournit v(t) et x(t) le long du plan."))

story.append(h3("22C.3 — Système de deux corps liés par un fil (Atwood)"))
story.append(para(
    "On suppose le fil et la poulie sans masse ni frottement : la tension T est la même dans le fil et les deux "
    "accélérations ont la même norme a. Si m₁ &gt; m₂, on choisit m₁ descendant et m₂ montant."))
story.append(figure("recueil_atwood.png",
    "Schéma 22.5 — Poulie en haut et fil vertical des deux côtés. P₁ et P₂ vers le bas, T vers le haut le long "
    "du fil, a₁ vers le bas et a₂ vers le haut."))
story.append(formula_box("Atwood — projection et résultat", [
    (r"$m_1 g - T = m_1 a$", "Corps 1, axe positif vers le bas. P₁, T : N ; m₁ : kg."),
    (r"$T - m_2 g = m_2 a$", "Corps 2, axe positif vers le haut."),
    (r"$a = \frac{(m_1 - m_2)\, g}{m_1 + m_2}$", "Accélération commune en additionnant les deux équations."),
    (r"$T = \frac{2 m_1 m_2\, g}{m_1 + m_2}$", "Tension commune du fil après détermination de a."),
]))
story.append(note_box("POINT DE VIGILANCE — CONVENTIONS D'AXES",
    "Les signes des équations projetées dépendent de l'axe positif choisi. Conserver les mêmes conventions pour "
    "les forces, l'accélération et les équations horaires.", "warn"))

story.append(h2("22D — Statique : cas particulier du PFD"))
story.append(para(
    "À l'équilibre, l'accélération est nulle. Le PFD donne alors la condition d'équilibre des forces. L'équilibre "
    "peut correspondre à un solide immobile ou à un mouvement rectiligne uniforme."))
story.append(concept_table([
    ("<b>Condition d'équilibre</b><br/>Cas particulier du PFD lorsque l'accélération du solide est nulle.",
     [(r"$\sum \vec{F} = \vec{0} \Rightarrow \vec{a} = \vec{0}$", "ΣF : N ; a : m·s⁻². Caractériser l'équilibre d'un solide.")]),
]))
story.append(h3("Équilibre vertical sur plan horizontal"))
story.append(formula_box("Objet immobile sur un plan horizontal", [
    (r"$R_n - m g = 0 \Rightarrow R_n = m g$", "Rn, P : N ; m : kg ; g : m·s⁻². Réaction normale d'un objet immobile."),
    (r"$\sum \vec{F} = \vec{0}$", "Résultante des forces nulle à l'équilibre."),
]))
story.append(figure("recueil_equilibre_horizontal.png",
    "Schéma 22.6 — Objet immobile sur un plan horizontal. P vertical vers le bas et Rn vertical vers le haut "
    "avec la même longueur ; la résultante ΣF est nulle."))
story.append(note_box("DISTINCTION CRITIQUE — ÉQUILIBRE",
    "ΣF = 0 implique a = 0, donc une vitesse constante : le solide peut être immobile ou en mouvement rectiligne "
    "uniforme.", "info"))
story.append(note_box("MÉTHODE DE RÉSOLUTION",
    "Relier les forces, choisir le référentiel et les axes, projeter le PFD, calculer a, puis appliquer les "
    "équations horaires du Chapitre 19.", "example"))

story.append(Paragraph("Fin du recueil technique — chapitres 01 à 22", S["end"]))

# ------------------------------------------------------------------ build
doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Recueil technique — Formulaire d'ingénierie",
                        author="Recueil technique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("written", OUT_PDF)
