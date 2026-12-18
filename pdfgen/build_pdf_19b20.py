import os
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, Image as RLImage, KeepTogether, PageBreak,
                                NextPageTemplate, Flowable)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
ROOT = os.path.dirname(HERE)
OUT_PDF = os.environ.get("PDF_19B20_OUT", os.path.join(ROOT, "Calcul_vectoriel_actions_mouvement.pdf"))

MPL_FONTS = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
pdfmetrics.registerFont(TTFont("DVS", os.path.join(MPL_FONTS, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Bold", os.path.join(MPL_FONTS, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVS-Obl", os.path.join(MPL_FONTS, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVS-BoldObl", os.path.join(MPL_FONTS, "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFont(TTFont("SERIF", os.path.join(MPL_FONTS, "DejaVuSerif.ttf")))
registerFontFamily("DVS", normal="DVS", bold="DVS-Bold", italic="DVS-Obl", boldItalic="DVS-BoldObl")

TAG_BG = colors.HexColor("#173f52")
TITLE = colors.HexColor("#17384a")
SUBTITLE = colors.HexColor("#5a6e78")
SECTION = colors.HexColor("#173f52")
BAR_ORANGE = colors.HexColor("#b98247")
GROUP = colors.HexColor("#56707b")
FORMULA = colors.HexColor("#172b35")
BODY = colors.HexColor("#4f626b")
RULE = colors.HexColor("#d8e2e6")
HEAD_RULE = colors.HexColor("#b9cbd3")
CARD_BORDER = colors.HexColor("#c9d6dc")
CARD_BG = colors.HexColor("#f6f9fa")
BOX_HEAD = colors.HexColor("#e7f0f3")
GREEN = colors.HexColor("#3c7a62")
GREEN_BG = colors.HexColor("#f3f8f5")
GREEN_TITLE = colors.HexColor("#2e634f")
ORANGE_BG = colors.HexColor("#fff5e7")
ORANGE_TITLE = colors.HexColor("#7f532b")
BLUE_ACC = colors.HexColor("#456b7a")
BLUE_TITLE = colors.HexColor("#244b5b")
FOOTER = colors.HexColor("#84949c")

FORMULA_HEX = "#172b35"
plt.rcParams["mathtext.fontset"] = "dejavuserif"

PAGE_W, PAGE_H = A4
CARD_TOP = 67.9
CARD_BOTTOM = 822.4
FRAME_TOP = CARD_TOP + 8
FRAME_BOTTOM_PAD = 10
FRAME_H = (PAGE_H - FRAME_TOP) - (PAGE_H - CARD_BOTTOM + FRAME_BOTTOM_PAD)
LEFT_CARD_X, LEFT_CARD_W = 28.9, 265.5
RIGHT_CARD_X, RIGHT_CARD_W = 306.4, 260.2
FULL_CARD_X, FULL_CARD_W = 28.9, 537.7
FULL_FW = FULL_CARD_W - 16


def st(name, **kw):
    base = dict(fontName="DVS", fontSize=8.2, leading=11.4, textColor=BODY,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": st("body"),
    "bullet": st("bullet", leftIndent=11, bulletIndent=1, spaceAfter=2),
    "section": st("section", fontName="DVS-Bold", fontSize=10.5, leading=13,
                  textColor=SECTION, spaceAfter=0),
    "group": st("group", fontName="DVS-Bold", fontSize=7, leading=9, textColor=GROUP, spaceAfter=0),
    "ftitle": st("ftitle", fontName="DVS-Bold", fontSize=8.2, leading=10.5,
                 textColor=SECTION, spaceAfter=0),
    "util": st("util", fontSize=7.6, leading=10.2, spaceAfter=0),
    "caption": st("caption", fontName="DVS-Obl", fontSize=7.2, leading=9.6,
                  textColor=SUBTITLE, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8),
    "th": st("th", fontName="DVS-Bold", fontSize=7.6, leading=9.6, textColor=SECTION, spaceAfter=0),
    "td": st("td", fontSize=7.6, leading=9.8, spaceAfter=0),
    "end": st("end", fontName="DVS-Obl", fontSize=8, textColor=SUBTITLE,
              alignment=TA_CENTER, spaceBefore=14),
}

DPI = 300


def _rl_from_path(path, dpi=DPI, max_w=None):
    with PILImage.open(path) as im:
        w, h = im.size
    width = w * 72.0 / dpi
    height = h * 72.0 / dpi
    if max_w and width > max_w:
        height = height * max_w / width
        width = max_w
    return RLImage(path, width=width, height=height)


def formula_image(tex, fs=11, max_w=None):
    key = hashlib.md5(f"{tex}|{fs}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=FORMULA_HEX)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    return _rl_from_path(path, max_w=max_w)


def matrix_image(rows, prefix=None, sub=None, delimiter="[]", fs=11, max_w=None):
    key = hashlib.md5((repr(rows) + repr(prefix) + repr(sub) + delimiter + str(fs)).encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, "m" + key + ".png")
    if not os.path.exists(path):
        nrows = len(rows)
        ncols = max(len(r) for r in rows)
        cw, ch = 1.0, 0.62
        unit_pt = 0.42 * 72
        W, Hh = ncols * cw, nrows * ch
        x0, y0 = 1.9, 0.45
        fig_w = (W + x0 + 1.4) * 0.42
        fig_h = (Hh + y0 + 0.9) * 0.42
        fig = plt.figure(figsize=(fig_w, fig_h))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, W + x0 + 1.4)
        ax.set_ylim(0, Hh + y0 + 0.9)
        ax.axis("off")
        for i, row in enumerate(rows):
            for j, tex in enumerate(row):
                cx = x0 + j * cw + cw / 2
                cy = y0 + (nrows - 1 - i) * ch + ch / 2
                t = tex if tex.startswith("$") else "$" + tex + "$"
                ax.text(cx, cy, t, fontsize=fs, color=FORMULA_HEX, ha="center", va="center")
        top = y0 + Hh + 0.1
        bot = y0 - 0.1
        lx = x0 - 0.24
        rx = x0 + W + 0.24
        midy = y0 + Hh / 2
        if delimiter in ("[]", "{}"):
            lch, rch = ("[", "]") if delimiter == "[]" else ("{", "}")
            brace_fs = Hh * unit_pt + 8
            ax.text(lx, midy, lch, fontsize=brace_fs, color=FORMULA_HEX,
                    ha="center", va="center", fontfamily="DejaVu Sans")
            ax.text(rx, midy, rch, fontsize=brace_fs, color=FORMULA_HEX,
                    ha="center", va="center", fontfamily="DejaVu Sans")
        else:
            ax.plot([lx, lx], [bot, top], color=FORMULA_HEX, lw=1.1)
            ax.plot([rx, rx], [bot, top], color=FORMULA_HEX, lw=1.1)
        if prefix:
            ax.text(x0 - 0.5, midy, prefix, fontsize=fs, color=FORMULA_HEX, ha="right", va="center")
        if sub:
            ax.text(rx + 0.3, y0 + 0.02, "$" + sub + "$", fontsize=fs * 0.85,
                    color=FORMULA_HEX, ha="left", va="center")
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.04)
        plt.close(fig)
    return _rl_from_path(path, max_w=max_w)


class ChapterMarker(Flowable):
    def __init__(self, tag, title, subtitle):
        super().__init__()
        self.tag, self.title, self.subtitle = tag, title, subtitle
        self.width = 0
        self.height = 0

    def draw(self):
        pass


class ChapterBanner(Flowable):
    def __init__(self, tag, title, subtitle):
        super().__init__()
        self.tag, self.title, self.subtitle = tag, title, subtitle

    def wrap(self, aw, ah):
        self.width = aw
        self.height = 44
        return aw, 44

    def draw(self):
        c = self.canv
        c.setFillColor(TAG_BG)
        c.setFont("DVS-Bold", 6.5)
        tag_w = c.stringWidth(self.tag, "DVS-Bold", 6.5) + 16
        c.roundRect(0, 29, tag_w, 15, 3, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.drawString(8, 34.3, self.tag)
        fs = 14.5
        while fs > 10 and c.stringWidth(self.title, "DVS-Bold", fs) > self.width - tag_w - 20:
            fs -= 0.5
        c.setFillColor(TITLE)
        c.setFont("DVS-Bold", fs)
        c.drawString(tag_w + 11, 33.5, self.title)
        sfs = 7.2
        while sfs > 5.8 and c.stringWidth(self.subtitle, "DVS", sfs) > self.width - tag_w - 20:
            sfs -= 0.2
        c.setFillColor(SUBTITLE)
        c.setFont("DVS", sfs)
        c.drawString(tag_w + 11, 20, self.subtitle)
        c.setStrokeColor(HEAD_RULE)
        c.setLineWidth(0.7)
        c.line(0, 10, self.width, 10)


class SectionTitle(Flowable):
    def __init__(self, text):
        super().__init__()
        self.par = Paragraph(text, S["section"])
        self.spaceBefore = 7
        self.spaceAfter = 5

    def wrap(self, aw, ah):
        self.width = aw
        w, h = self.par.wrap(aw - 10, ah)
        self.height = h
        return aw, h

    def draw(self):
        self.canv.setFillColor(BAR_ORANGE)
        self.canv.rect(0, 0, 3, self.height, stroke=0, fill=1)
        self.par.drawOn(self.canv, 9, 0)


class Callout(Flowable):
    def __init__(self, title, text, kind="green"):
        super().__init__()
        palette = {
            "green": (GREEN, GREEN_BG, GREEN_TITLE),
            "orange": (BAR_ORANGE, ORANGE_BG, ORANGE_TITLE),
            "blue": (BLUE_ACC, BOX_HEAD, BLUE_TITLE),
        }
        self.accent, self.bg, self.tcolor = palette[kind]
        self.par = Paragraph(
            f"<b><font color='{self.tcolor.hexval()}'>{title}</font></b>&nbsp;&nbsp;{text}", S["body"])
        self.spaceBefore = 4
        self.spaceAfter = 8

    def wrap(self, aw, ah):
        self.width = aw
        w, h = self.par.wrap(aw - 26, ah)
        self.height = h + 14
        return aw, self.height

    def draw(self):
        self.canv.setFillColor(self.bg)
        self.canv.rect(0, 0, self.width, self.height, stroke=0, fill=1)
        self.canv.setFillColor(self.accent)
        self.canv.rect(0, 0, 3, self.height, stroke=0, fill=1)
        self.par.drawOn(self.canv, 12, 7)


def para(text):
    return Paragraph(text, S["body"])


def bullets(items):
    return [Paragraph(t, S["bullet"], bulletText="•") for t in items]


def group_box(label, items, fw=FULL_FW, keep=False):
    max_w = fw - 20
    data = [[Paragraph(label, S["group"])]]
    kinds = ["head"]
    for item in items:
        title, formula, util = item
        if isinstance(formula, str):
            img = formula_image(formula, fs=11, max_w=max_w)
        else:
            img = formula
            if img.drawWidth > max_w:
                img.drawHeight *= max_w / img.drawWidth
                img.drawWidth = max_w
        data.append([Paragraph(title, S["ftitle"])])
        kinds.append("title")
        data.append([img])
        kinds.append("formula")
        data.append([Paragraph(util, S["util"])])
        kinds.append("util")
    t = Table(data, colWidths=[fw], repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (0, 0), BOX_HEAD),
        ("BACKGROUND", (0, 1), (0, -1), CARD_BG),
        ("BOX", (0, 0), (-1, -1), 0.75, CARD_BORDER),
        ("LINEBELOW", (0, 0), (0, 0), 0.7, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    for r in range(1, len(data)):
        if kinds[r] == "title":
            style.append(("LINEABOVE", (0, r), (0, r), 0.4, RULE))
            style.append(("TOPPADDING", (0, r), (0, r), 6))
    t.setStyle(TableStyle(style))
    w, h = t.wrap(fw, FRAME_H)
    if keep and h <= FRAME_H - 12:
        return KeepTogether([t, Spacer(1, 10)])
    t.spaceAfter = 10
    return t


def figure(name, caption):
    path = os.path.join(ASSETS, name)
    with PILImage.open(path) as im:
        w, h = im.size
    natural = w * 72.0 / 220
    width = min(natural, FULL_FW)
    height = h * width / w
    img = RLImage(path, width=width, height=height)
    img.hAlign = "CENTER"
    return KeepTogether([img, Paragraph(caption, S["caption"])])


def make_table(header, rows, colWidths):
    data = [[Paragraph(h, S["th"]) for h in header]]
    for row in rows:
        cells = []
        for c in row:
            if isinstance(c, str):
                cells.append(Paragraph(c, S["td"]))
            elif isinstance(c, list):
                cells.append(c)
            else:
                cells.append(c)
        data.append(cells)
    t = Table(data, colWidths=colWidths)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), RULE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, CARD_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, CARD_BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    t.spaceAfter = 8
    return t


def draw_cards(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.white)
    canvas.setStrokeColor(CARD_BORDER)
    canvas.setLineWidth(0.75)
    canvas.roundRect(FULL_CARD_X, PAGE_H - CARD_BOTTOM, FULL_CARD_W,
                     CARD_BOTTOM - CARD_TOP, 4, stroke=1, fill=1)
    canvas.restoreState()


def draw_header_footer(canvas, doc):
    tag, title, subtitle = doc.page_header
    canvas.saveState()
    canvas.setFillColor(TAG_BG)
    canvas.setFont("DVS-Bold", 6.5)
    tag_w = canvas.stringWidth(tag, "DVS-Bold", 6.5) + 16
    canvas.roundRect(28.5, PAGE_H - 24.8 - 15.7, tag_w, 15.7, 3, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.drawString(28.5 + 8, PAGE_H - (24.8 + 15.7 / 2 + 0.35 * 6.5), tag)
    fs = 14.5
    while fs > 10 and canvas.stringWidth(title, "DVS-Bold", fs) > 567 - 116.2:
        fs -= 0.5
    canvas.setFillColor(TITLE)
    canvas.setFont("DVS-Bold", fs)
    canvas.drawString(116.2, PAGE_H - 36.8, title)
    sfs = 7.2
    while sfs > 5.8 and canvas.stringWidth(subtitle, "DVS", sfs) > 567 - 116.2:
        sfs -= 0.2
    canvas.setFillColor(SUBTITLE)
    canvas.setFont("DVS", sfs)
    canvas.drawString(116.2, PAGE_H - 50.5, subtitle)
    canvas.setStrokeColor(HEAD_RULE)
    canvas.setLineWidth(0.7)
    canvas.line(28.5, PAGE_H - 58.5, 567, PAGE_H - 58.5)
    canvas.setFillColor(FOOTER)
    canvas.setFont("DVS", 6)
    total = doc.total_pages or "?"
    canvas.drawRightString(567, 10, f"{canvas.getPageNumber()} / {total}")
    canvas.restoreState()


def make_templates():
    f = Frame(FULL_CARD_X + 8, PAGE_H - CARD_BOTTOM + FRAME_BOTTOM_PAD, FULL_FW,
              FRAME_H, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="full")
    full = PageTemplate(id="full", frames=[f], onPage=draw_cards, onPageEnd=draw_header_footer)
    return [full]


HEADER_19B = ("CHAPITRE 19b", "Calcul vectoriel, repères et torseurs",
              "Produits scalaire, vectoriel et mixte, moment d'une force, torseurs d'actions mécaniques.")
HEADER_20 = ("CHAPITRE 20", "Mouvement : cinématique du point",
             "Coordonnées cartésiennes et polaires, MRUA, repère de Frenet, MCU et MCUV.")


def to_full(story):
    pass


def to_two(story):
    pass


def two_col_table(items):
    rows = []
    spans = []
    k = 0
    r = 0
    while k < len(items):
        item = items[k]
        if isinstance(item, SectionTitle):
            rows.append([item, "", ""])
            spans.append(r)
            r += 1
            k += 1
            continue
        if k + 1 < len(items) and not isinstance(items[k + 1], SectionTitle):
            rows.append([item, "", items[k + 1]])
            k += 2
        else:
            rows.append([item, "", ""])
            k += 1
        r += 1
    if not rows:
        return None
    t = Table(rows, colWidths=[249.4, 27.9, 244.2])
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]
    for r in spans:
        style.append(("SPAN", (0, r), (2, r)))
    t.setStyle(TableStyle(style))
    t.spaceAfter = 8
    return t


class StoryBuilder:
    def __init__(self):
        self.blocks = []
        self.text = []
        self.started = False

    def append(self, item):
        if isinstance(item, ChapterMarker):
            self.flush()
            self.blocks.append(item)
            if self.started:
                self.blocks.append(ChapterBanner(item.tag, item.title, item.subtitle))
            self.started = True
            return
        if isinstance(item, (Paragraph, SectionTitle, Callout)):
            self.text.append(item)
            return
        if isinstance(item, list):
            self.text.extend(item)
            return
        self.flush()
        self.blocks.append(item)
        self.started = True

    def __iadd__(self, items):
        for it in items:
            self.append(it)
        return self

    def flush(self):
        if self.text:
            t = two_col_table(self.text)
            if t is not None:
                self.blocks.append(t)
            self.text = []

    def finalize(self):
        self.flush()
        return self.blocks


def make_story():
    story = StoryBuilder()
    story.append(ChapterMarker(*HEADER_19B))
    story.append(SectionTitle("19b.1 Calcul vectoriel et repères"))
    story.append(para(
        "Un <b>repère orthonormé direct</b> (O, i, j, k) est formé d'un point O et de trois vecteurs unitaires "
        "(<b>norme 1</b>) deux à deux <b>orthogonaux</b>. Il est <b>direct</b> lorsque i ∧ j = k : c'est la convention "
        "qui fixe le <b>sens positif</b> des angles et des moments (règle de la main droite). Dans le plan (O, i, j), "
        "le vecteur k sort du plan."))
    story += bullets([
        "<b>Produit scalaire</b> u · v : un <b>scalaire</b> (nombre) qui mesure une projection ; il intervene dans le travail, l'angle et l'orthogonalité.",
        "<b>Produit vectoriel</b> u ∧ v : un <b>vecteur</b> orthogonal au plan (u, v) ; il sert pour le moment d'une force et l'aire.",
        "<b>Produit mixte</b> (u, v, w) : un <b>scalaire</b> qui mesure un volume et teste la coplanéité de trois vecteurs.",
    ])
    story.append(Callout("À retenir",
        "Du plus fondamental au plus composé : d'abord le <b>produit scalaire</b> (angle, orthogonalité), puis le "
        "<b>produit vectoriel</b> (direction orthogonale, colinéarité), ensuite le <b>produit mixte</b> (volume) et "
        "le <b>double produit vectoriel</b> (formule BAC-CAB).", "blue"))

    to_full(story)
    story.append(figure("repere.png",
        "Schéma 1 — Repère orthonormé direct (O, i, j, k) en 3D et plan (O, i, j) : sens direct et vecteur k sortant."))
    story.append(figure("produit_scalaire.png",
        "Schéma 2 — Produit scalaire : u · v = ‖u‖ × (projection de v sur u) = ‖u‖‖v‖cosθ."))
    story.append(group_box("REPÈRE ORTHONORMÉ DIRECT", [
        ("Définition d'une base orthonormée",
         r"$\|\vec{\imath}\|=\|\vec{\jmath}\|=\|\vec{k}\|=1\quad\mathrm{et}\quad \vec{\imath}\cdot\vec{\jmath}=0$",
         "Garantit que les coordonnées se lisent directement comme des projections ; ces vecteurs sont sans unité."),
        ("Caractère direct du repère",
         r"$\vec{\imath}\wedge\vec{\jmath}=\vec{k}$",
         "Définit le sens positif des angles et des moments (règle de la main droite)."),
    ]))
    story.append(group_box("PRODUIT SCALAIRE", [
        ("Expression trigonométrique",
         r"$\vec{u}\cdot\vec{v}=\|\vec{u}\|\,\|\vec{v}\|\cos\theta$",
         "Calcule un scalaire à partir des normes et de l'angle θ ; sert notamment au travail W = F · AB (en joules, J)."),
        ("Expression analytique en coordonnées",
         r"$\vec{u}\cdot\vec{v}=u_xv_x+u_yv_y+u_zv_z$",
         "Calcul rapide dès que les coordonnées sont connues, sans mesurer d'angle."),
        ("Condition d'orthogonalité",
         r"$\vec{u}\cdot\vec{v}=0\ \Longleftrightarrow\ \vec{u}\perp\vec{v}\quad(\vec{u},\vec{v}\neq\vec{0})$",
         "Tester si deux vecteurs non nuls sont perpendiculaires."),
        ("Calcul de l'angle entre deux vecteurs",
         r"$\theta=\arccos\left(\dfrac{\vec{u}\cdot\vec{v}}{\|\vec{u}\|\,\|\vec{v}\|}\right)$",
         "Retrouver l'angle θ (en radians ou degrés) lorsque le produit scalaire et les normes sont connus."),
    ]))
    story.append(figure("produit_vectoriel.png",
        "Schéma 3 — Produit vectoriel : u ∧ v est orthogonal au plan, sens donné par la main droite ; il est nul si u et v sont colinéaires."))
    story.append(group_box("PRODUIT VECTORIEL", [
        ("Définition et norme",
         r"$\|\vec{u}\wedge\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\,|\sin\theta|$",
         "Donne un vecteur orthogonal au plan (u, v) ; sa norme est l'aire du parallélogramme construit sur u et v."),
        ("Expression analytique (déterminant)",
         matrix_image([ [r"\vec{\imath}", r"\vec{\jmath}", r"\vec{k}"], ["u_x", "u_y", "u_z"], ["v_x", "v_y", "v_z"] ],
                      prefix=r"$\vec{u}\wedge\vec{v}=$", delimiter="||"),
         "Calculer les trois composantes de u ∧ v directement à partir des coordonnées."),
        ("Théorème du parallélisme (colinéarité)",
         r"$\vec{u}\wedge\vec{v}=\vec{0}\ \Longleftrightarrow\ \vec{u}\parallel\vec{v}$",
         "Vérifier que deux vecteurs ont la même direction (ou sont nuls)."),
    ]))
    story.append(figure("produit_mixte.png",
        "Schéma 4 — Produit mixte : le volume du parallélépipède construit sur u, v, w est la valeur absolue du produit mixte."))
    story.append(group_box("PRODUIT MIXTE ET DOUBLE PRODUIT VECTORIEL", [
        ("Définition du produit mixte",
         r"$(\vec{u},\vec{v},\vec{w})=\vec{u}\cdot(\vec{v}\wedge\vec{w})$",
         "Scalaire associé à trois vecteurs ; il est nul si et seulement s'ils sont coplanaires."),
        ("Interprétation géométrique (volume)",
         r"$V=\left|(\vec{u},\vec{v},\vec{w})\right|$",
         "Volume du parallélépipède construit sur u, v et w (schéma 4), en unités cubes."),
        ("Expression en déterminant",
         matrix_image([["u_x", "u_y", "u_z"], ["v_x", "v_y", "v_z"], ["w_x", "w_y", "w_z"]],
                      prefix=r"$(\vec{u},\vec{v},\vec{w})=$", delimiter="||"),
         "Calculer le produit mixte, et donc le volume, par un déterminant 3 × 3."),
        ("Invariance par permutation circulaire",
         r"$(\vec{u},\vec{v},\vec{w})=(\vec{v},\vec{w},\vec{u})=(\vec{w},\vec{u},\vec{v})$",
         "Changer l'ordre des vecteurs par permutation circulaire ne change pas le résultat."),
        ("Formule BAC-CAB (double produit vectoriel)",
         r"$\vec{u}\wedge(\vec{v}\wedge\vec{w})=(\vec{u}\cdot\vec{w})\,\vec{v}-(\vec{u}\cdot\vec{v})\,\vec{w}$",
         "Développer un double produit vectoriel en une combinaison linéaire de v et w."),
    ]))

    to_two(story)
    story.append(SectionTitle("19b.2 Modélisation des actions mécaniques et repérage d'une force"))
    story.append(para(
        "Un solide (ou un système) est caractérisé par sa <b>masse totale m</b> (en kg) et son <b>centre de gravité G</b> : "
        "point d'application de son <b>poids</b> P = m g. Le poids est une force verticale dirigée vers le bas, de "
        "norme en <b>newtons (N)</b> ; g = 9,81 m·s⁻² est le champ de pesanteur."))
    story.append(Callout("Méthode pour schématiser une force à partir de l'énoncé",
        "1) Repérer le <b>point d'application A</b>. 2) Lire la <b>direction</b> : horizontale, verticale ou inclinée. "
        "3) Repérer l'<b>angle θ</b> et par rapport à quelle référence (horizontale ou verticale). "
        "4) Placer le <b>sens de la flèche</b> (droite/gauche, haut/bas). 5) Projeter ensuite sur i et j.", "green"))
    story.append(para(
        "Le <b>texte de l'énoncé</b>, le <b>schéma</b> et la <b>formule</b> doivent être cohérents : « vers la gauche "
        "et le bas » correspond au <b>quadrant 3</b>, donc à deux composantes <b>négatives</b>. Si l'angle α est donné "
        "par rapport à la <b>verticale</b> au lieu de l'horizontale, on utilise θ = 90° − α : les rôles de cos et sin "
        "sont alors échangés."))

    to_full(story)
    story.append(figure("poids.png",
        "Schéma 5 — Centre de gravité G et poids P = m g d'un solide de masse totale m."))
    story.append(group_box("POIDS", [
        ("Relation du poids",
         r"$\vec{P}=m\,\vec{g}$",
         "Poids d'un solide de masse m (kg) : ‖P‖ en newtons (N), g = 9,81 m·s⁻², direction verticale vers le bas."),
    ]))
    story.append(figure("force_projection.png",
        "Schéma 6 — Repérage d'une force F dans le plan (O, i, j) : angle θ avec l'horizontale et projections Fcosθ et Fsinθ."))
    story.append(group_box("PROJECTION D'UNE FORCE DANS LE PLAN (O, i, j)", [
        ("Flèche vers la droite et le haut (quadrant 1)",
         r"$\vec{F}=F\cos\theta\,\vec{\imath}+F\sin\theta\,\vec{\jmath}$",
         "θ est l'angle entre F et l'horizontale (i), en degrés ; les deux composantes sont positives (en N)."),
        ("Flèche vers la gauche et le haut (quadrant 2)",
         r"$\vec{F}=-F\cos\theta\,\vec{\imath}+F\sin\theta\,\vec{\jmath}$",
         "Avec cos(180° − θ) = −cosθ et sin(180° − θ) = +sinθ : composante en x négative, en y positive."),
        ("Flèche vers la gauche et le bas (quadrant 3)",
         r"$\vec{F}=-F\cos\theta\,\vec{\imath}-F\sin\theta\,\vec{\jmath}$",
         "Avec cos(180° + θ) = −cosθ et sin(180° + θ) = −sinθ : les deux composantes sont négatives."),
        ("Flèche vers la droite et le bas (quadrant 4)",
         r"$\vec{F}=F\cos\theta\,\vec{\imath}-F\sin\theta\,\vec{\jmath}$",
         "Avec cos(360° − θ) = cosθ et sin(360° − θ) = −sinθ : x positif, y négatif."),
        ("Forces purement horizontale ou verticale",
         r"$\vec{F}=\pm F\,\vec{\imath}\quad\mathrm{ou}\quad\vec{F}=\pm F\,\vec{\jmath}$",
         "Cas particuliers : une seule composante non nulle, le signe donnant le sens."),
    ]))
    story.append(figure("force_quadrants.png",
        "Schéma 7 — Signs des composantes de F selon le quadrant et l'angle θ (en degrés) avec l'horizontale."))
    corr_rows = [
        ["« inclinée de θ au-dessus de l'horizontale, vers la droite »", "Quadrant 1 : droite / haut",
         formula_image(r"$\vec{F}=F\cos\theta\,\vec{\imath}+F\sin\theta\,\vec{\jmath}$", fs=9, max_w=200)],
        ["« vers la gauche et le haut, angle θ avec l'horizontale »", "Quadrant 2 : gauche / haut",
         formula_image(r"$\vec{F}=-F\cos\theta\,\vec{\imath}+F\sin\theta\,\vec{\jmath}$", fs=9, max_w=200)],
        ["« vers la gauche et le bas »", "Quadrant 3 : gauche / bas",
         formula_image(r"$\vec{F}=-F\cos\theta\,\vec{\imath}-F\sin\theta\,\vec{\jmath}$", fs=9, max_w=200)],
        ["« vers la droite et le bas »", "Quadrant 4 : droite / bas",
         formula_image(r"$\vec{F}=F\cos\theta\,\vec{\imath}-F\sin\theta\,\vec{\jmath}$", fs=9, max_w=200)],
        ["« inclinée de α par rapport à la verticale »", "θ = 90° − α avec l'horizontale",
         Paragraph("On échange cos et sin : F<sub>x</sub> = F sinα, F<sub>y</sub> = F cosα (signes selon le quadrant).", S["td"])],
    ]
    story.append(make_table(["Texte de l'énoncé", "Schéma", "Écriture de la force"], corr_rows, [190, 135, FULL_FW - 325]))

    to_two(story)
    story.append(SectionTitle("19b.3 Moment d'une force et torseurs d'actions mécaniques"))
    story.append(para(
        "Le <b>moment d'une force F par rapport à un point A</b> mesure sa tendens à faire tourner le solide autour de A. "
        "Le <b>bras de levier d</b> est la distance de A à la <b>ligne d'action</b> de F. Le signe est <b>positif pour une "
        "rotation trigonométrique</b> (sens direct), négatif sinon. Le moment s'exprime en <b>N·m</b>."))
    story.append(para(
        "Le <b>torseur d'une action mécanique</b> au point P rassemble la <b>résultante R</b> (la force elle-même) et le "
        "<b>moment M_P</b> en P. Il permet de modéliser une force ou un couple en un point quelconque, notamment pour "
        "écrire les équations d'équilibre ou de mouvement d'un solide."))

    to_full(story)
    story.append(figure("moment_bras_levier.png",
        "Schéma 8 — Moment scalaire : M_A(F) = ± F × d, avec d le bras de levier (distance de A à la ligne d'action)."))
    story.append(figure("moment_varignon.png",
        "Schéma 9 — Relation de transport (Varignon) : passer du moment en A au moment en B avec M_B = M_A + BA ∧ F."))
    story.append(group_box("MOMENT D'UNE FORCE PAR RAPPORT À UN POINT A", [
        ("Formule scalaire (bras de levier)",
         r"$M_A(\vec{F})=\pm F\times d$",
         "Calculer le moment sans vecteurs : F en N, d (bras de levier) en m, M_A en N·m ; + si rotation trigonométrique."),
        ("Formule vectorielle",
         r"$\vec{M}_A(\vec{F})=\overrightarrow{AP}\wedge\vec{F}$",
         "Calcul vectoriel du moment : P point d'application de F, A point où l'on calcule le moment ; résultat en N·m."),
        ("Relation de transport (Varignon / BABAR)",
         r"$\vec{M}_B(\vec{F})=\vec{M}_A(\vec{F})+\overrightarrow{BA}\wedge\vec{F}$",
         "Passer du moment calculé en A au moment en B lorsque l'on change de point."),
    ]))
    story.append(figure("torseur.png",
        "Schéma 10 — Inscrire une force dans un torseur : moment nul en P si la ligne d'action passe par P, non nul sinon."))
    story.append(group_box("TORSEUR D'UNE ACTION MECANIQUE", items=[
        ("Torseur au point P (résultante et moment)",
         r"$\{\mathcal{T}_{A\to B}\}_P=\left\{\vec{R}\,;\,\vec{M}_P\right\}_P$",
         "R est la résultante (la force F) et M_P le moment en P ; l'indice P précise le point de calcul."),
        ("Notation en colonne : composantes de R et de M_P",
         matrix_image([["X", "L"], ["Y", "M"], ["Z", "N"]],
                      prefix=r"$\{\mathcal{T}_{A\to B}\}_P=$", sub="{}_P", delimiter="{}"),
         "X, Y, Z sont les composantes de R ; L, M, N celles du moment M_P au point P."),
        ("Inscrire la force F dans le torseur",
         r"$\vec{R}=\vec{F}\quad\mathrm{et}\quad \vec{M}_P=\overrightarrow{PA}\wedge\vec{F}$",
         "Projetez F si elle est inclinée ; si F passe par P alors M_P = 0, sinon M_P = PA ∧ F (A point d'application)."),
        ("Torseur glisseur",
         r"$\vec{R}\neq\vec{0}\ \mathrm{et}\ \exists\,P:\ \vec{M}_P=\vec{0}$",
         "Une force unique : il existe un point P (sur sa ligne d'action) où le moment est nul."),
        ("Couple",
         r"$\vec{R}=\vec{0}\ \mathrm{et}\ \vec{M}\neq\vec{0}$",
         "Deux forces opposées : le moment est le même en tout point de l'espace."),
        ("Torseur nul",
         r"$\vec{R}=\vec{0}\ \mathrm{et}\ \vec{M}_P=\vec{0}$",
         "Action mécanique nulle ; c'est la condition d'équilibre pour cette action seule."),
    ]))

    to_two(story)
    story.append(ChapterMarker(*HEADER_20))
    story.append(Callout("Choisir sa formule",
        "<b>MRUA</b> : trajectoire rectiligne et a constante. <b>MCU</b> : cercle et ω constante (a_t = 0). "
        "<b>MCUV</b> : cercle et α constante. <b>Repère de Frenet</b> : toute trajectoire curviligne, pour séparer "
        "variation de la valeur de v et variation de sa direction.", "blue"))
    story.append(SectionTitle("20.1 Cinématique du point : repères et calcul d'un point dans le plan"))
    story.append(para(
        "Pour localiser un point M dans un plan, on peut choisir des <b>coordonnées cartésiennes (x, y)</b> ou des "
        "<b>coordonnées polaires (r, θ)</b>. Les cartésiennes sont pratiques pour toute trajectoire en plan ; les "
        "polaires sont naturelles pour une trajectoire <b>circulaire</b> ou un mouvement avec une base locale tournante "
        "(u_r, u_θ)."))

    to_full(story)
    story.append(figure("coord_cart.png",
        "Schéma 11 — Coordonnées cartésiennes : vecteur position OM et ses projections x, y ; vitesse v et ses composantes vx, vy."))
    story.append(group_box("COORDONNÉES CARTÉSIENES (x, y)", [
        ("Vecteur position",
         r"$\overrightarrow{OM}=x\,\vec{\imath}+y\,\vec{\jmath}$",
         "Localiser le point M par ses coordonnées x et y, en mètres (m)."),
        ("Norme du vecteur position",
         r"$OM=\sqrt{x^2+y^2}$",
         "Distance entre O et M, en mètres (m)."),
        ("Vitesse",
         r"$\vec{v}=\dot{x}\,\vec{\imath}+\dot{y}\,\vec{\jmath}$",
         "Dériver les coordonnées par rapport au temps : v en m·s⁻¹."),
        ("Accélération",
         r"$\vec{a}=\ddot{x}\,\vec{\imath}+\ddot{y}\,\vec{\jmath}$",
         "Dériver deux fois les coordonnées : a en m·s⁻²."),
    ]))
    story.append(figure("coord_polaires.png",
        "Schéma 12 — Coordonnées polaires : r = OM, angle θ, et base locale (u_r, u_θ) en M."))
    story.append(group_box("COORDONNÉES POLAIRES (r, θ)", [
        ("Passage cartésien ↔ polaire",
         r"$x=r\cos\theta\quad\mathrm{et}\quad y=r\sin\theta$",
         "Convertir les coordonnées ; réciproquement r = √(x² + y²) et θ est l'angle de OM avec l'axe des x (en rad)."),
        ("Dérivée du vecteur unitaire u_r",
         r"$\dot{\vec{u}}_r=\dot{\theta}\,\vec{u}_\theta$",
         "La base locale tourne : u_r pivote vers u_θ lorsque θ augmente."),
        ("Dérivée du vecteur unitaire u_θ",
         r"$\dot{\vec{u}}_\theta=-\dot{\theta}\,\vec{u}_r$",
         "Complète les dérivées des vecteurs unitaires d'une base mobile."),
        ("Position",
         r"$\overrightarrow{OM}=r\,\vec{u}_r$",
         "Le vecteur position est toujours radial, de norme r en m."),
        ("Vitesse",
         r"$\vec{v}=\dot{r}\,\vec{u}_r+r\dot{\theta}\,\vec{u}_\theta$",
         "Composante radiale (variation de r) + composante orthoradiale (rotation) ; v en m·s⁻¹."),
        ("Accélération",
         r"$\vec{a}=(\ddot{r}-r\dot{\theta}^2)\,\vec{u}_r+(r\ddot{\theta}+2\dot{r}\dot{\theta})\,\vec{u}_\theta$",
         "Décomposer l'accélération en composantes radiale et orthoradiale ; a en m·s⁻²."),
    ]))
    comp_rows = [
        ["Trajectoire rectiligne en plan", "Cartésiennes (x, y)", "x(t) et y(t) s'écrivent simplement, dérivation composante par composante."],
        ["Trajectoire circulaire ou rotation autour de O", "Polaire (r, θ)", "r constant ou angle θ naturel ; base locale (u_r, u_θ)."],
        ["Mouvement avec vitesse centripète (vers un centre)", "Polaire ou Frenet", "Fait apparaître directement la composante normale v²/R."],
        ["Calcul général de v et a en plan", "Cartésiennes", "Il suffit de dériver x(t) et y(t) deux fois."],
        ["Point connu par une distance et un angle", "Polaire", "x = r cosθ et y = r sinθ donnent directement les cartésiennes."],
    ]
    story.append(make_table(["Situation", "Système recommandé", "Pourquoi"], comp_rows,
                            [180, 130, FULL_FW - 310]))

    to_two(story)
    story.append(SectionTitle("Comment savoir si un demi-tour (ou un changement de sens) est effectué"))
    story += bullets([
        "<b>1)</b> Résoudre <b>v(t) = 0</b> pour trouver le ou les instants critiques t₁.",
        "<b>2)</b> Vérifier le <b>changement de signe de v(t)</b> autour de t₁ : c'est lui qui prouve l'inversion du sens.",
        "<b>3)</b> Calculer <b>x(t₁)</b> pour connaître la <b>position exacte</b> du demi-tour.",
    ])
    story.append(Callout("Attention",
        "v(t) = 0 ne suffit pas : si v ne change pas de signe (par exemple v(t) = (t − 1)²), le mobile s'arrête "
        "instantanément mais ne fait <b>pas demi-tour</b>.", "orange"))
    story.append(SectionTitle("20.2 Transition vers le mouvement rectiligne et déchiffrement de l'énoncé"))
    story.append(para(
        "Pour <b>lire une équation horaire x(t)</b> : si x(t) est <b>affine</b>, le mouvement est <b>rectiligne uniforme</b> "
        "(a = 0) ; si x(t) est un <b>polynôme du second degré</b>, l'accélération est <b>constante</b> (MRUV ou MRUA) ; "
        "sinon l'accélération varie avec le temps. De même, v(t) affine signifie a constante, et v(t) constante signifie "
        "MRU. Le <b>signe de a par rapport à v</b> indique si le mobile accélère (a · v > 0) ou ralentit (a · v < 0)."))

    to_full(story)
    story.append(figure("demi_tour.png",
        "Schéma 13 — Demi-tour : v(t) s'annule et change de signe en t₁ ; la position du demi-tour est x(t₁), maximum de x(t)."))
    story.append(figure("mrua_positions.png",
        "Schéma 14 — MRUA : positions à intervalles de temps égaux, distances Δx croissantes, vecteurs vitesse croissants et accélération constante."))
    story.append(figure("mrua_graphs.png",
        "Schéma 15 — MRUA : x(t) parabole, v(t) affine croissante, a(t) constante positive."))
    story.append(group_box("MRUA — FORMULAIRE (ORDRE CROISSANT)", [
        ("Accélération constante",
         r"$a(t)=a=\mathrm{cste}>0\quad\mathrm{et}\quad a=\dfrac{\Delta v}{\Delta t}$",
         "Accélération positive dans le sens du mouvement ; a en m·s⁻², Δv en m·s⁻¹, Δt en s."),
        ("Vitesse",
         r"$v(t)=a\,t+v_0$",
         "Vitesse à l'instant t : v₀ vitesse initiale en m·s⁻¹, t en s."),
        ("Vitesse moyenne",
         r"$v_{\mathrm{moy}}=\dfrac{v_0+v}{2}$",
         "Vitesse moyenne sur un intervalle lorsque l'accélération est constante."),
        ("Position (équation horaire)",
         r"$x(t)=\dfrac{1}{2}a\,t^2+v_0\,t+x_0$",
         "Abscisse à l'instant t : x₀ abscisse initiale en m, t en s, x en m."),
        ("Distance parcourue",
         r"$d=v_0\,t+\dfrac{1}{2}a\,t^2$",
         "Distance depuis l'origine des temps (x₀ = 0), en mètres (m)."),
        ("Relation indépendante du temps",
         r"$v^2-v_0^2=2a\,(x-x_0)$",
         "Relier vitesses et position <b>sans connaître t</b>, très utile dans les énoncés."),
        ("Formules inverses (temps)",
         r"$t=\dfrac{v-v_0}{a}\quad\mathrm{et}\quad t=\dfrac{-v_0\pm\sqrt{v_0^2+2a(x-x_0)}}{a}$",
         "Temps nécessaire pour atteindre une vitesse v ou une position x donnée."),
    ]))

    to_two(story)
    story.append(SectionTitle("20.3 Vecteur accélération instantanée et repère de Frenet (T, N)"))
    story.append(para(
        "En un point M d'une <b>trajectoire curviligne</b>, le repère de Frenet est formé de <b>T</b>, vecteur unitaire "
        "<b>tangent</b> dans le sens du mouvement, et <b>N</b>, vecteur unitaire <b>normal</b> dirigé vers le <b>centre de "
        "courbure C</b> ; la distance CM = R est le <b>rayon de courbure</b>. La vitesse est toujours tangentielle ; "
        "l'accélération se décompose en une partie tangentielle (variation de la <b>valeur</b> de v) et une partie "
        "normale (variation de la <b>direction</b> de v)."))

    to_full(story)
    story.append(figure("frenet.png",
        "Schéma 16 — Repère de Frenet : T tangent, N normal vers C, rayon R ; décomposition de v et de a sur (T, N)."))
    story.append(group_box("REPÈRE DE FRENET", [
        ("Vitesse tangentielle",
         r"$\vec{v}=v\,\vec{T}$",
         "La vitesse est toujours portée par la tangente à la trajectoire, en m·s⁻¹."),
        ("Décomposition de l'accélération",
         r"$\vec{a}=a_t\,\vec{T}+a_n\,\vec{N}$",
         "Séparer la variation de la valeur de v (a_t) de celle de sa direction (a_n)."),
        ("Accélération tangentielle",
         r"$a_t=\dfrac{dv}{dt}$",
         "Responsable de la variation de la <b>valeur</b> de la vitesse, en m·s⁻²."),
        ("Accélération normale (centripète)",
         r"$a_n=\dfrac{v^2}{R}$",
         "Responsable du <b>changement de direction</b> de v, dirigée vers C, en m·s⁻²."),
        ("Norme globale de l'accélération",
         r"$a=\|\vec{a}\|=\sqrt{a_t^2+a_n^2}$",
         "Norme de l'accélération totale, a_t et a_n étant orthogonales, en m·s⁻²."),
    ]))

    to_two(story)
    story.append(SectionTitle("20.4 Mouvement circulaire uniforme (MCU)"))
    story.append(para(
        "En <b>MCU</b>, le mobile décrit un cercle de rayon R avec une <b>vitesse angulaire ω constante</b> : la norme de "
        "la vitesse v est constante, donc a_t = 0 et seule subsiste l'<b>accélération centripète</b> a_n dirigée vers le "
        "centre O. L'angle θ se mesure en <b>radians (rad)</b>, ω en rad·s⁻¹, la période T en secondes (s) et la fréquence "
        "f en <b>hertz (Hz)</b>."))

    to_full(story)
    story.append(figure("mcu.png",
        "Schéma 17 — MCU : cercle de rayon R, angle θ, abscisse curviligne s, vecteurs T, N, v et accélération centripète a_n."))
    story.append(group_box("MCU — FORMULAIRE (ORDRE CROISSANT)", [
        ("Abscisse curviligne et angle",
         r"$s=R\,\theta$",
         "Longueur d'arc parcourue (m) : θ en radians (rad), R en m."),
        ("Vitesse angulaire constante",
         r"$\omega=\dfrac{d\theta}{dt}=\dfrac{\Delta\theta}{\Delta t}=\mathrm{cste}$",
         "Angle parcouru par unité de temps, en rad·s⁻¹."),
        ("Équation horaire angulaire",
         r"$\theta(t)=\omega\,t+\theta_0$",
         "Angle à l'instant t : θ₀ angle initial en rad, t en s."),
        ("Lien avec la vitesse linéaire",
         r"$v=R\,\omega$",
         "Vitesse tangentielle en m·s⁻¹ à partir de ω en rad·s⁻¹ et R en m."),
        ("Période et fréquence",
         r"$T=\dfrac{2\pi}{\omega}=\dfrac{2\pi R}{v}\quad\mathrm{et}\quad f=\dfrac{1}{T}=\dfrac{\omega}{2\pi}$",
         "Durée d'un tour T en s et nombre de tours par seconde f en Hz."),
        ("Accélération",
         r"$a_t=0,\quad a_n=\dfrac{v^2}{R}=R\omega^2,\quad \vec{a}=R\omega^2\,\vec{N}$",
         "En MCU, seule l'accélération centripète subsiste, dirigée vers O, en m·s⁻²."),
    ]))
    story.append(Callout("Application chiffrée",
        "Une roue de rayon R = 0,30 m tourne à 600 tr/min. Alors ω = 600 × 2π / 60 = 20π ≈ <b>62,8 rad·s⁻¹</b> ; "
        "v = Rω ≈ <b>18,8 m·s⁻¹</b> ; a_n = Rω² ≈ <b>1 184 m·s⁻²</b> ; T = 2π/ω = <b>0,10 s</b> et f = <b>10 Hz</b>.", "green"))

    to_two(story)
    story.append(SectionTitle("20.5 Mouvement circulaire uniformément varié (MCUV)"))
    story.append(para(
        "En <b>MCUV</b>, l'<b>accélération angulaire α est constante</b> (non nulle) : ω varie donc affine ment avec le "
        "temps. Le vecteur accélération n'est <b>plus dirigé uniquement vers le centre</b> : il a une composante "
        "tangentielle a_t = Rα et une composante normale a_n = Rω²."))

    to_full(story)
    story.append(figure("mcuv.png",
        "Schéma 18 — MCUV : a_t ≠ 0 et a_n ≠ 0 ; le vecteur accélération a n'est plus dirigé vers le centre O."))
    story.append(group_box("MCUV — FORMULAIRE (ORDRE CROISSANT, AVEC DÉRUIVATION ET INTÉGRATION)", [
        ("Accélération angulaire constante",
         r"$\alpha=\dfrac{d\omega}{dt}=\dfrac{d^2\theta}{dt^2}=\mathrm{cste}$",
         "Variation de ω par unité de temps, en rad·s⁻²."),
        ("Vitesse angulaire (intégration de α)",
         r"$\omega(t)=\alpha\,t+\omega_0$",
         "ω à l'instant t : ω₀ vitesse angulaire initiale en rad·s⁻¹."),
        ("Position angulaire (intégration de ω)",
         r"$\theta(t)=\dfrac{1}{2}\alpha\,t^2+\omega_0\,t+\theta_0$",
         "Angle à l'instant t, en radians (rad)."),
        ("Relation indépendante du temps",
         r"$\omega^2-\omega_0^2=2\alpha\,(\theta-\theta_0)$",
         "Relier vitesses angulaires et angle <b>sans connaître t</b>."),
        ("Position / abscisse curviligne",
         r"$s(t)=R\,\theta(t)$",
         "Passer de l'angle à la longueur d'arc parcourue, en m."),
        ("Vitesse linéaire",
         r"$v(t)=R\,\omega(t)=\dfrac{ds}{dt}$",
         "Vitesse tangentielle à l'instant t, en m·s⁻¹."),
        ("Accélération tangentielle",
         r"$a_t=R\,\alpha=\dfrac{dv}{dt}$",
         "Variation de la <b>valeur</b> de v due à α, en m·s⁻²."),
        ("Accélération normale",
         r"$a_n=\dfrac{v^2}{R}=R\omega^2$",
         "Accélération centripète toujours présente, en m·s⁻²."),
        ("Vecteur accélération dans le repère de Frenet",
         r"$\vec{a}=R\alpha\,\vec{T}+R\omega^2\,\vec{N}$",
         "a_t et a_n sont tous deux non nuls : a n'est plus dirigé vers le centre."),
        ("Norme globale de l'accélération",
         r"$\|\vec{a}\|=\sqrt{a_t^2+a_n^2}=R\sqrt{\alpha^2+\omega^4}$",
         "Norme de l'accélération totale en MCUV, en m·s⁻²."),
    ]))

    return story


class Doc(BaseDocTemplate):
    def handle_pageBegin(self):
        super().handle_pageBegin()
        self.marker_done = False
        self.page_header = self.header_info

    def afterFlowable(self, flowable):
        if isinstance(flowable, ChapterMarker):
            self.header_info = (flowable.tag, flowable.title, flowable.subtitle)
            if not self.marker_done:
                self.page_header = self.header_info
                self.marker_done = True


def build(total_pages, out):
    doc = Doc(out, pagesize=A4, leftMargin=0, rightMargin=0, topMargin=0, bottomMargin=0,
              title="Calcul vectoriel, actions mécaniques et mouvement — Chapitres 19b et 20",
              author="Support de cours — Physique")
    doc.header_info = HEADER_19B
    doc.page_header = HEADER_19B
    doc.marker_done = False
    doc.total_pages = total_pages
    doc.addPageTemplates(make_templates())
    doc.build(make_story().finalize())
    return doc.page


if __name__ == "__main__":
    n = build(0, "/tmp/pass1_19b20.pdf")
    print("pass 1 pages:", n)
    build(n, OUT_PDF)
    print("PDF written:", OUT_PDF, "pages:", n)
