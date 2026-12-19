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
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Image as RLImage, KeepTogether, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get("CONDENSATEURS_OUT", os.path.join(HERE, "_condensateurs_tmp.pdf"))
PAGE_OFFSET = int(os.environ.get("PAGE_OFFSET", "0"))

FONT_DIR = os.path.join(HERE, "fonts")
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

TEAL_DARK = colors.HexColor("#12383D")
BLUE = colors.HexColor("#336B8C")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_BORDER = colors.HexColor("#9DC3E6")
WHITE = colors.white
FORMULA_HEX = "#16324F"

plt.rcParams["mathtext.fontset"] = "dejavusans"

PAGE_W, PAGE_H = A4
ML = MR = 16 * mm
MT = 20 * mm
MB = 16 * mm
CW = PAGE_W - ML - MR


def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.5, leading=13.5, textColor=INK,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=16, leading=22,
                    textColor=WHITE, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=9, leading=12, textColor=colors.HexColor("#E4EDED"),
                  leftIndent=21.5, spaceAfter=0),
    "secTitle": st("secTitle", fontName="Inter-Bold", fontSize=12, leading=15,
                   textColor=BLUE, spaceBefore=10, spaceAfter=6),
    "cardTitle": st("cardTitle", fontName="Inter-Bold", fontSize=9.5, leading=12,
                    textColor=TEAL_DARK, spaceAfter=3),
    "units": st("units", fontSize=7.8, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.4, leading=11.5, textColor=INK, spaceAfter=0),
}

DPI = 400


def formula_image(tex, fs=10, color=FORMULA_HEX):
    key = hashlib.md5(f"{tex}|{fs}|{color}".encode()).hexdigest()[:12]
    path = os.path.join(FORM_DIR, key + ".png")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, tex, fontsize=fs, color=color)
        fig.savefig(path, dpi=DPI, bbox_inches="tight", transparent=True, pad_inches=0.03)
        plt.close(fig)
    with PILImage.open(path) as im:
        w, h = im.size
    return RLImage(path, width=w * 72.0 / DPI, height=h * 72.0 / DPI)


def chapter_band(num, title, subtitle=None):
    heading = Paragraph(
        f'<font name="Inter-Bold" size="16" color="#A5C4C2">{num}</font>'
        f'<font name="Inter-Bold" size="16" color="#FFFFFF">&nbsp;{title}</font>',
        S["bandTitle"],
    )
    content = [heading]
    if subtitle:
        content.append(Paragraph(subtitle, S["bandSub"]))
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL_DARK),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 16),
        ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    return KeepTogether([t, Spacer(1, 12)])


def formula_card(title, tex, units, desc, fs=10):
    content = [Paragraph(title, S["cardTitle"]), formula_image(tex, fs=fs)]
    if units:
        content.append(Spacer(1, 3))
        content.append(Paragraph(units, S["units"]))
    if desc:
        content.append(Spacer(1, 3))
        content.append(Paragraph(desc, S["desc"]))
    t = Table([[content]], colWidths=[CW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BOX_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, BOX_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return KeepTogether([t, Spacer(1, 7)])


def section(title):
    return Paragraph(title, S["secTitle"])


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Inter", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 11 * mm, "Recueil technique — formulaire d’ingénierie")
    canvas.setStrokeColor(colors.HexColor("#D6E4F0"))
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawCentredString(PAGE_W / 2, 8 * mm, str(canvas.getPageNumber() + PAGE_OFFSET))
    canvas.restoreState()


story = [
    chapter_band("23", "Condensateurs",
                 "Composant isolé, géométrie, associations et régimes transitoires"),
    section("Formules de base (composant isolé)"),
    formula_card("Charge d'un condensateur",
        r"$Q = C\,U \quad ; \quad C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}$",
        "Q : C (coulomb) ; C : F (farad) ; U : V (volt)",
        "La charge stockée est proportionnelle à la tension ; les trois écritures sont équivalentes."),
    formula_card("Capacité d'un condensateur plan",
        r"$C = \frac{\varepsilon S}{e} \quad ; \quad \varepsilon = \frac{C\,e}{S} \quad ; \quad S = \frac{C\,e}{\varepsilon} \quad ; \quad e = \frac{\varepsilon S}{C}$",
        "C : F ; ε : F·m⁻¹ ; S : m² ; e : m",
        "La capacité augmente avec la surface des armatures et la permittivité, diminue avec l'épaisseur du diélectrique."),
    formula_card("Courant et tension dynamique",
        r"$i = C\,\frac{du}{dt} \quad ; \quad u(t) = u(0) + \frac{1}{C}\int i(t)\,dt$",
        "i : A ; C : F ; u : V ; t : s",
        "Le courant dépend de la vitesse de variation de la tension ; une tension continue idéale ne produit aucun courant."),
    formula_card("Énergie stockée",
        r"$E = \frac{1}{2} C U^2 \quad ; \quad E = \frac{Q^2}{2C} \quad ; \quad E = \frac{1}{2} Q U$",
        "E : J ; C : F ; U : V ; Q : C",
        "L'énergie est emmagasinée dans le champ électrique et libérée lors de la décharge."),
    section("Régime sinusoïdal (alternatif)"),
    formula_card("Impédance et réactance capacitive",
        r"$Z_C = \frac{1}{C\omega} = \frac{1}{2\pi f C} \quad ; \quad X_C = \frac{1}{C\omega}$",
        "Z_C, X_C : Ω ; C : F ; ω : rad·s⁻¹ ; f : Hz",
        "Le condensateur bloque davantage les basses fréquences ; son impédance diminue quand la fréquence augmente."),
    PageBreak(),
    section("Associations"),
    formula_card("Condensateurs en série",
        r"$\frac{1}{C_{eq}} = \sum_i \frac{1}{C_i} \quad ; \quad C_{eq} = \frac{C_1 C_2}{C_1 + C_2} \; \text{(cas de deux)}$",
        "C_eq, C_i : F",
        "En série, les condensateurs se comportent comme des résistances en parallèle pour la capacité équivalente."),
    formula_card("Condensateurs en parallèle",
        r"$C_{eq} = \sum_i C_i$",
        "C_eq, C_i : F",
        "Les capacités s'additionnent ; la tension aux bornes est commune."),
    section("Régime transitoire (circuit RC)"),
    formula_card("Constante de temps RC",
        r"$\tau = R\,C$",
        "τ : s ; R : Ω ; C : F",
        "Temps caractéristique de charge ou de décharge ; au bout de τ, environ 63 % du régime final est atteint."),
    formula_card("Charge et décharge d'un condensateur",
        r"$u_C(t) = E\left(1 - e^{-t/\tau}\right) \quad ; \quad u_C(t) = E\,e^{-t/\tau}$",
        "u_C : V ; E : V ; t : s ; τ : s",
        "Réponse à un échelon de tension : la charge tend vers E, la décharge décroît exponentiellement."),
]

doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Chapitre 23 — Condensateurs", author="Recueil technique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("written", OUT_PDF)
