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
                                Image as RLImage, KeepTogether, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FORM_DIR = os.path.join(ASSETS, "formulas")
os.makedirs(FORM_DIR, exist_ok=True)
OUT_PDF = os.environ.get("COMPOSANTS_OUT", os.path.join(HERE, "Formulaire_composants.pdf"))

# ------------------------------------------------------------------ fontes
FONT_DIR = os.path.join(HERE, "fonts")
for name, file in [("Inter", "Inter-Regular.ttf"), ("Inter-SemiBold", "Inter-SemiBold.ttf"),
                   ("Inter-Bold", "Inter-Bold.ttf"), ("Inter-Italic", "Inter-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, file)))
registerFontFamily("Inter", normal="Inter", bold="Inter-Bold", italic="Inter-Italic")

# ------------------------------------------------------------------ couleurs (charte Recueil technique)
TEAL_DARK = colors.HexColor("#12383D")
TEAL = colors.HexColor("#1F6B67")
BLUE = colors.HexColor("#336B8C")
GOLD = colors.HexColor("#D9A33A")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")
BOX_BG = colors.HexColor("#F4F8FC")
BOX_BORDER = colors.HexColor("#9DC3E6")
BOX_HEAD = colors.HexColor("#DCE9F5")
WHITE = colors.white
FORMULA_HEX = "#16324F"

plt.rcParams["mathtext.fontset"] = "dejavusans"

# ------------------------------------------------------------------ géométrie A4 vertical
PAGE_W, PAGE_H = A4
ML = MR = 16 * mm
MT = 20 * mm
MB = 16 * mm
CW = PAGE_W - ML - MR

# ------------------------------------------------------------------ styles
def st(name, **kw):
    base = dict(fontName="Inter", fontSize=9.5, leading=13.5, textColor=INK,
                alignment=TA_LEFT, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "bandNum": st("bandNum", fontName="Inter-Bold", fontSize=30, leading=33,
                  textColor=colors.HexColor("#A5C4C2"), spaceAfter=0),
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=18, leading=22,
                    textColor=WHITE, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=9, leading=12, textColor=colors.HexColor("#E4EDED"), spaceAfter=0),
    "secTitle": st("secTitle", fontName="Inter-Bold", fontSize=12, leading=15,
                   textColor=BLUE, spaceBefore=10, spaceAfter=6),
    "cardTitle": st("cardTitle", fontName="Inter-Bold", fontSize=9.5, leading=12,
                    textColor=TEAL_DARK, spaceAfter=3),
    "units": st("units", fontSize=7.8, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.4, leading=11.5, textColor=INK, spaceAfter=0),
    "body": st("body"),
    "caption": st("caption", fontName="Inter-Italic", fontSize=8.3, leading=11,
                  textColor=GRAY, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8),
}

# ------------------------------------------------------------------ formules LaTeX -> image vectorielle rastérisée haute résolution
DPI = 400

def formula_image(tex, fs=12, color=FORMULA_HEX):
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

# ------------------------------------------------------------------ helpers
def chapter_band(num, title, subtitle=None):
    left = Paragraph(num, S["bandNum"])
    right = [Paragraph(title, S["bandTitle"])]
    if subtitle:
        right.append(Paragraph(subtitle, S["bandSub"]))
    t = Table([[left, right]], colWidths=[52, CW - 52])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), TEAL_DARK),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (0, 0), 16),
        ("LEFTPADDING", (1, 0), (1, 0), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ]))
    return KeepTogether([t, Spacer(1, 12)])


def formula_card(title, tex, units, desc, fs=12):
    """Encadré non sécable à 4 éléments : titre, formule, unités SI, phrase d'utilité."""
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

# ------------------------------------------------------------------ en-tête / pied de page
def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Inter", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawString(ML, PAGE_H - 11 * mm, "Recueil technique — formulaire d'ingénierie")
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm, "Composants : condensateur, bobine, diode, transistor")
    canvas.setStrokeColor(colors.HexColor("#D6E4F0"))
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()

# ------------------------------------------------------------------ CONTENU : 4 composants uniquement
story = []

# ============================ 1. CONDENSATEUR ============================
story.append(chapter_band("01", "Condensateur",
                          "Composant isolé, géométrie, associations et régimes transitoires"))

story.append(section("Formules de base (composant isolé)"))
story.append(formula_card("Charge d'un condensateur",
    r"$Q = C\,U \quad ; \quad C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}$",
    "Q : C (coulomb) ; C : F (farad) ; U : V (volt)",
    "La charge stockée est proportionnelle à la tension ; les trois écritures sont équivalentes."))
story.append(formula_card("Capacité d'un condensateur plan",
    r"$C = \frac{\varepsilon S}{e} \quad ; \quad \varepsilon = \frac{C\,e}{S} \quad ; \quad S = \frac{C\,e}{\varepsilon} \quad ; \quad e = \frac{\varepsilon S}{C}$",
    "C : F ; ε : F·m⁻¹ ; S : m² ; e : m",
    "La capacité augmente avec la surface des armatures et la permittivité, diminue avec l'épaisseur du diélectrique."))
story.append(formula_card("Courant et tension dynamique",
    r"$i = C\,\frac{du}{dt} \quad ; \quad u(t) = u(0) + \frac{1}{C}\int i(t)\,dt$",
    "i : A ; C : F ; u : V ; t : s",
    "Le courant dépend de la vitesse de variation de la tension ; une tension continue idéale ne produit aucun courant."))
story.append(formula_card("Énergie stockée",
    r"$E = \frac{1}{2} C U^2 \quad ; \quad E = \frac{Q^2}{2C} \quad ; \quad E = \frac{1}{2} Q U$",
    "E : J ; C : F ; U : V ; Q : C",
    "L'énergie est emmagasinée dans le champ électrique et libérée lors de la décharge."))

story.append(section("Régime sinusoïdal (alternatif)"))
story.append(formula_card("Impédance et réactance capacitive",
    r"$Z_C = \frac{1}{C\omega} = \frac{1}{2\pi f C} \quad ; \quad X_C = \frac{1}{C\omega}$",
    "Z_C, X_C : Ω ; C : F ; ω : rad·s⁻¹ ; f : Hz",
    "Le condensateur bloque davantage les basses fréquences ; son impédance diminue quand la fréquence augmente."))

story.append(section("Associations"))
story.append(formula_card("Condensateurs en série",
    r"$\frac{1}{C_{eq}} = \sum_i \frac{1}{C_i} \quad ; \quad C_{eq} = \frac{C_1 C_2}{C_1 + C_2} \; \text{(cas de deux)}$",
    "C_eq, C_i : F",
    "En série, les condensateurs se comportent comme des résistances en parallèle pour la capacité équivalente."))
story.append(formula_card("Condensateurs en parallèle",
    r"$C_{eq} = \sum_i C_i$",
    "C_eq, C_i : F",
    "Les capacités s'additionnent ; la tension aux bornes est commune."))

story.append(section("Régime transitoire (circuit RC)"))
story.append(formula_card("Constante de temps RC",
    r"$\tau = R\,C$",
    "τ : s ; R : Ω ; C : F",
    "Temps caractéristique de charge ou de décharge ; au bout de τ, environ 63 % du régime final est atteint."))
story.append(formula_card("Charge et décharge d'un condensateur",
    r"$u_C(t) = E\left(1 - e^{-t/\tau}\right) \quad ; \quad u_C(t) = E\,e^{-t/\tau}$",
    "u_C : V ; E : V ; t : s ; τ : s",
    "Réponse à un échelon de tension : la charge tend vers E, la décharge décroît exponentiellement."))
story.append(PageBreak())

# ============================ 2. BOBINE ============================
story.append(chapter_band("02", "Bobine / Inductance",
                          "Composant isolé, associations et régimes transitoires"))

story.append(section("Formules de base (composant isolé)"))
story.append(formula_card("Flux et inductance",
    r"$\Phi = L\,I \quad ; \quad L = \frac{\Phi}{I} \quad ; \quad I = \frac{\Phi}{L}$",
    "Φ : Wb (weber) ; L : H (henry) ; I : A",
    "Le flux magnétique embrassé est proportionnel au courant ; l'inductance L caractérise la bobine."))
story.append(formula_card("Comportement dynamique",
    r"$u = L\,\frac{di}{dt} \quad ; \quad i(t) = i(0) + \frac{1}{L}\int u(t)\,dt$",
    "u : V ; L : H ; i : A ; t : s",
    "La bobine s'oppose aux variations de courant ; une variation brutale crée une surtension."))
story.append(formula_card("Énergie stockée",
    r"$E = \frac{1}{2} L i^2 \quad ; \quad E = \frac{\Phi^2}{2L}$",
    "E : J ; L : H ; i : A ; Φ : Wb",
    "L'énergie est stockée dans le champ magnétique et dépend du carré du courant."))

story.append(section("Régime sinusoïdal (alternatif)"))
story.append(formula_card("Impédance et réactance inductive",
    r"$Z_L = L\omega = 2\pi f L \quad ; \quad X_L = L\omega$",
    "Z_L, X_L : Ω ; L : H ; ω : rad·s⁻¹ ; f : Hz",
    "La bobine bloque davantage les hautes fréquences ; son impédance croît avec la fréquence."))

story.append(section("Associations (sans couplage magnétique)"))
story.append(formula_card("Bobines en série",
    r"$L_{eq} = \sum_i L_i$",
    "L_eq, L_i : H",
    "Les inductances s'additionnent lorsqu'elles sont parcourues par le même courant."))
story.append(formula_card("Bobines en parallèle",
    r"$\frac{1}{L_{eq}} = \sum_i \frac{1}{L_i} \quad ; \quad L_{eq} = \frac{L_1 L_2}{L_1 + L_2} \; \text{(cas de deux)}$",
    "L_eq, L_i : H",
    "La conductance inductive s'additionne ; formule valable sans couplage magnétique."))

story.append(section("Régime transitoire (circuit RL)"))
story.append(formula_card("Constante de temps RL",
    r"$\tau = \frac{L}{R}$",
    "τ : s ; L : H ; R : Ω",
    "τ caractérise la montée du courant dans une bobine ; le courant ne s'établit pas instantanément."))
story.append(formula_card("Établissement et coupure du courant",
    r"$i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right) \quad ; \quad i(t) = \frac{E}{R}\,e^{-t/\tau}$",
    "i : A ; E : V ; R : Ω ; t : s ; τ : s",
    "À l'établissement le courant croît exponentiellement vers E/R ; à la coupure il décroît exponentiellement."))
story.append(PageBreak())

# ============================ 3. DIODE ============================
story.append(chapter_band("03", "Diode",
                          "Sens de conduction, modèles et diode Zener"))

story.append(section("Sens de conduction"))
story.append(formula_card("Sens passant — seuil simplifié",
    r"$U \approx U_D \quad (I > 0)$",
    "U, U_D : V ; I : A",
    "La diode passante impose une chute de tension presque constante, voisine du seuil U_D (≈ 0,7 V pour le silicium)."))
story.append(formula_card("Sens bloquant",
    r"$I \approx 0 \quad (U < U_D)$",
    "I : A ; U, U_D : V",
    "En polarisation inverse ou sous le seuil, la diode ne conduit pratiquement pas."))
story.append(formula_card("Modèle exponentiel complet",
    r"$I = I_S\left(e^{\frac{U}{n U_T}} - 1\right)$",
    "I, I_S : A ; U, U_T : V ; n : sans unité",
    "Décrit la conduction dans le sens passant ; le courant croît très vite au-delà du seuil."))
story.append(formula_card("Puissance dissipée",
    r"$P_D = U_D \cdot I$",
    "P_D : W ; U_D : V ; I : A",
    "Puissance transformée en chaleur dans la diode passante ; à comparer aux limites du composant."))

story.append(section("Diode Zener (polarisation inverse)"))
story.append(formula_card("Tension stabilisée et résistance de limitation",
    r"$U \approx U_Z \quad ; \quad R = \frac{E - U_Z}{I_Z}$",
    "U, U_Z, E : V ; I_Z : A ; R : Ω",
    "En polarisation inverse, la Zener maintient une tension quasi constante U_Z ; R limite le courant."))
story.append(PageBreak())

# ============================ 4. TRANSISTOR ============================
story.append(chapter_band("04", "Transistor bipolaire — NPN et PNP",
                          "Sens de courant, régime actif et commutation"))

story.append(section("Sens de courant et de tension"))
story.append(formula_card("Transistor NPN",
    r"$U_{BE} > 0 \quad ; \quad U_{CE} > 0$",
    "I_B entre par la base, I_C entre par le collecteur, I_E sort par l'émetteur ; tensions en V",
    "Dans le NPN, les courants I_B et I_C entrent dans le transistor et I_E en sort ; les jonctions sont polarisées en direct."))
story.append(formula_card("Transistor PNP",
    r"$U_{EB} > 0 \quad ; \quad U_{EC} > 0$",
    "I_B sort par la base, I_C sort par le collecteur, I_E entre par l'émetteur ; tensions en V",
    "Dans le PNP, les sens sont inversés : I_B et I_C sortent, I_E entre ; les tensions sont mesurées dans l'autre sens."))

story.append(section("Régime actif (linéaire)"))
story.append(formula_card("Courants et gain en courant",
    r"$I_C = \beta I_B \quad ; \quad I_E = I_C + I_B = (\beta + 1) I_B \quad ; \quad \alpha = \frac{I_C}{I_E} = \frac{\beta}{\beta + 1}$",
    "I_B, I_C, I_E : A ; β, α : sans unité",
    "Le courant de collecteur est piloté par le courant de base ; α et β caractérisent le gain en courant."))

story.append(section("Commutation / saturation"))
story.append(formula_card("Condition de saturation",
    r"$I_B > \frac{I_C}{\beta_{\min}}$",
    "I_B, I_C : A ; β_min : sans unité",
    "Pour commuter en saturation, il faut garantir un courant de base suffisant, avec une marge de sécurité."))
story.append(formula_card("Puissance dissipée",
    r"$P_C = U_{CE}\,I_C \; \text{(NPN)} \quad ; \quad P_C = U_{EC}\,I_C \; \text{(PNP)}$",
    "P_C : W ; U_CE, U_EC : V ; I_C : A",
    "Puissance dissipée dans le transistor ; à comparer aux limites thermiques du boîtier."))

doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Formulaire — Condensateur, Bobine, Diode, Transistor",
                        author="Recueil technique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("written", OUT_PDF)
