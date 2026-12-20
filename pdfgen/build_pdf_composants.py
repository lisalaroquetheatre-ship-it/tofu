#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Formulaire des composants : résistance, condensateur, bobine, diode, transistor.

Même mise en page que Formulaire_composants.pdf (charte Recueil technique) :
bandeaux de chapitres teal foncé, cartes de formules non sécables avec titre,
formule LaTeX, unités SI et phrase d'utilité. Chaque composant a son titre
central (bandeau) et chaque formule son titre et son explication.
"""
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
    base["spaceAfter"] = kw.get("spaceAfter", 5)
    return ParagraphStyle(name, **base)

S = {
    "bandTitle": st("bandTitle", fontName="Inter-Bold", fontSize=16, leading=22,
                    textColor=WHITE, spaceAfter=0),
    "bandSub": st("bandSub", fontSize=9, leading=12, textColor=colors.HexColor("#E4EDED"),
                  leftIndent=12.7, spaceAfter=0),
    "secTitle": st("secTitle", fontName="Inter-Bold", fontSize=12, leading=15,
                   textColor=BLUE, spaceBefore=10, spaceAfter=6, keepWithNext=1),
    "cardTitle": st("cardTitle", fontName="Inter-Bold", fontSize=9.5, leading=12,
                    textColor=TEAL_DARK, spaceAfter=3),
    "units": st("units", fontSize=7.8, leading=10, textColor=GRAY, spaceAfter=2),
    "desc": st("desc", fontSize=8.4, leading=11.5, textColor=INK, spaceAfter=0),
    "body": st("body"),
    "caption": st("caption", fontName="Inter-Italic", fontSize=8.3, leading=11,
                  textColor=GRAY, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8),
}

# ------------------------------------------------------------------ formules LaTeX -> image haute résolution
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
    canvas.drawRightString(PAGE_W - MR, PAGE_H - 11 * mm,
                           "Composants : résistance, condensateur, bobine, diode, transistor")
    canvas.setStrokeColor(colors.HexColor("#D6E4F0"))
    canvas.setLineWidth(0.6)
    canvas.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
    canvas.line(ML, 12 * mm, PAGE_W - MR, 12 * mm)
    canvas.drawRightString(PAGE_W - MR, 8 * mm, f"Page {canvas.getPageNumber()}")
    canvas.restoreState()


# ------------------------------------------------------------------ CONTENU : 5 composants, toutes les formules
story = []

# ============================ 1. RÉSISTANCE ============================
story.append(chapter_band("1", "Résistance (R)",
                          "Loi d'Ohm, puissances, géométrie, associations et lois de circuits"))

story.append(section("Loi d'Ohm, puissances et énergie"))
story.append(formula_card("Loi d'Ohm (formes isolées)",
    r"$U = R\,I \quad ; \quad I = \frac{U}{R} \quad ; \quad R = \frac{U}{I}$",
    "U : V ; I : A ; R : Ω",
    "Relie tension, courant et résistance en continu ou en valeur efficace."))
story.append(formula_card("Puissances (active, effet Joule)",
    r"$P = U I = R I^2 = \frac{U^2}{R} \quad ; \quad U = \sqrt{P R} \quad ; \quad I = \sqrt{\frac{P}{R}} \quad ; \quad R = \frac{U^2}{P}$",
    "P : W ; U : V ; I : A ; R : Ω",
    "Toutes les façons de calculer la puissance dissipée ou d'en isoler une grandeur."))
story.append(formula_card("Énergie dissipée",
    r"$W = P t = U I t = R I^2 t = \frac{U^2}{R} t$",
    "W : J ; P : W ; t : s",
    "Énergie thermique produite pendant une durée t."))

story.append(section("Géométrie, conductivité et température"))
story.append(formula_card("Résistance géométrique et section",
    r"$R = \rho \frac{L}{S} \quad ; \quad S = \pi r^2 = \frac{\pi d^2}{4}$",
    "R : Ω ; ρ : Ω·m ; L : m ; S : m² ; r, d : m",
    "Dépend de la résistivité ρ, de la longueur L et de la section du fil."))
story.append(formula_card("Conductance et conductivité",
    r"$G = \frac{1}{R} \quad ; \quad I = G U \quad ; \quad \sigma = \frac{1}{\rho} \quad ; \quad G = \sigma \frac{S}{L}$",
    "G : S (siemens) ; σ : S·m⁻¹ ; R : Ω",
    "Formules inverses utiles pour l'analyse nodale."))
story.append(formula_card("Variation thermique d'une résistance",
    r"$R(T) = R_0 [1 + \alpha (T - T_0)] \quad ; \quad \alpha = \frac{R(T) - R_0}{R_0 (T - T_0)}$",
    "R : Ω ; T : °C ou K ; α : K⁻¹ ; R_0 : Ω à T_0",
    "Variation thermique d'une résistance (CTN, CTP, cuivre) ; α s'isole de la mesure."))

story.append(section("Associations et diviseurs"))
story.append(formula_card("Résistances en série et en parallèle",
    r"$R_{\mathrm{s\acute{e}r}} = \sum_{k=1}^{n} R_k \quad ; \quad \frac{1}{R_{\mathrm{par}}} = \sum_{k=1}^{n} \frac{1}{R_k} \quad ; \quad R_{\mathrm{par},2} = \frac{R_1 R_2}{R_1 + R_2}$",
    "R : Ω ; n : sans unité",
    "Réduction des associations de résistances ; en parallèle, formule produit sur somme pour deux branches."))
story.append(formula_card("Ponts diviseurs (tension, courant, résistance)",
    r"$U_2 = E \frac{R_2}{R_1 + R_2} \quad ; \quad I_1 = I_{\mathrm{tot}} \frac{R_2}{R_1 + R_2} \quad ; \quad R_2 = R_1 \frac{U_2}{E - U_2}$",
    "U, E : V ; I : A ; R : Ω",
    "Dimensionnement rapide des diviseurs à vide."))

story.append(section("Lois de circuits et bruit thermique"))
story.append(formula_card("Kirchhoff, Thévenin et Norton",
    r"$\sum U_k = 0 \quad ; \quad \sum I_k = 0 \quad ; \quad R_{TH} = R_N \quad ; \quad I_N = \frac{V_{TH}}{R_{TH}} \quad ; \quad V_{TH} = R_N I_N$",
    "U, V : V ; I : A ; R : Ω",
    "Lois de circuits et équivalences de sources."))
story.append(formula_card("Bruit thermique (Johnson-Nyquist)",
    r"$v_n = \sqrt{4 k_B T R \Delta f} \quad ; \quad i_n = \sqrt{\frac{4 k_B T \Delta f}{R}}$",
    "v_n : V ; i_n : A ; T : K ; Δf : Hz ; R : Ω ; k_B : J·K⁻¹",
    "Tension et courant de bruit thermique sur une bande passante Δf."))
story.append(PageBreak())

# ============================ 2. CONDENSATEUR ============================
story.append(chapter_band("2", "Condensateur (C)",
                          "Charge, géométrie, associations, transitoire RC, alternatif et filtres"))

story.append(section("Formules de base (composant isolé)"))
story.append(formula_card("Charge, tension et capacité",
    r"$Q = C U \quad ; \quad C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}$",
    "Q : C (coulomb) ; C : F (farad) ; U : V (volt)",
    "Relations fondamentales en régime statique ; les trois écritures sont équivalentes."))
story.append(formula_card("Régime à courant constant",
    r"$Q = I t \quad ; \quad \Delta U = \frac{I t}{C} \quad ; \quad t = \frac{C \Delta U}{I}$",
    "Q : C ; I : A ; t : s ; C : F ; ΔU : V",
    "Charge ou décharge linéaire (ex. ondulation d'alimentation)."))
story.append(formula_card("Relations différentielles et intégrales",
    r"$i(t) = C \frac{du(t)}{dt} \quad ; \quad u(t) = \frac{1}{C}\int_{t_0}^{t} i(\tau)\,d\tau + U(t_0)$",
    "i : A ; C : F ; u : V ; t : s",
    "Le courant dépend de la vitesse de variation de la tension ; une tension continue idéale ne produit aucun courant."))
story.append(formula_card("Condensateur plan et champ électrique",
    r"$C = \varepsilon_0 \varepsilon_r \frac{S}{d} \quad ; \quad E_{\mathrm{champ}} = \frac{U}{d}$",
    "C : F ; ε₀ : F·m⁻¹ ; ε_r : sans unité ; S : m² ; d : m",
    "Géométrie des armatures et champ interne ; la capacité augmente avec la surface et diminue avec l'épaisseur du diélectrique."))
story.append(formula_card("Énergies stockées",
    r"$E = \frac{1}{2} C U^2 = \frac{1}{2} Q U = \frac{Q^2}{2C}$",
    "E : J ; C : F ; U : V ; Q : C",
    "Énergie électrostatique emmagasinée dans le champ électrique."))

story.append(section("Associations"))
story.append(formula_card("Groupements série et parallèle",
    r"$C_{\mathrm{par}} = \sum C_k \quad ; \quad \frac{1}{C_{\mathrm{s\acute{e}r}}} = \sum \frac{1}{C_k} \quad ; \quad C_{\mathrm{s\acute{e}r},2} = \frac{C_1 C_2}{C_1 + C_2}$",
    "C : F ; n : sans unité",
    "Associations série et parallèle ; en série, les condensateurs se comportent comme des résistances en parallèle."))

story.append(section("Régime transitoire (circuit RC)"))
story.append(formula_card("Transitoire RC (charge, décharge, temps)",
    r"$\tau = R C \quad ; \quad u_C(t) = E\left(1 - e^{-t/\tau}\right) \quad ; \quad u_C(t) = U_0 e^{-t/\tau} \quad ; \quad t = -\tau \ln\!\left(1 - \frac{u_C}{E}\right)$",
    "τ : s ; R : Ω ; C : F ; u_C, U_0, E : V ; t : s",
    "Évolution temporelle et inversion du temps ; au bout de τ, environ 63 % du régime final est atteint."))

story.append(section("Alternatif, redressement et filtres"))
story.append(formula_card("Alternatif, ESR et pertes diélectriques",
    r"$X_C = \frac{1}{2\pi f C} \quad ; \quad \underline{Z}_C = \mathrm{ESR} - \frac{j}{2\pi f C} \quad ; \quad \tan\delta = \frac{1}{Q_C} = \mathrm{ESR} \cdot 2\pi f C \quad ; \quad P_{\mathrm{ESR}} = \mathrm{ESR} \cdot I_{\mathrm{eff}}^2$",
    "X_C, Z_C : Ω ; f : Hz ; ESR : Ω ; Q_C : sans unité ; P_ESR : W ; I_eff : A",
    "Impédance réelle avec résistance série équivalente et pertes diélectriques."))
story.append(formula_card("Redressement et filtrage (ondulation)",
    r"$V_{\mathrm{ond}} \approx \frac{I_{\mathrm{charge}}}{f_{\mathrm{ond}} C} \quad ; \quad V_{\mathrm{dc}} \approx V_{\mathrm{cr\^ete}} - \frac{V_{\mathrm{ond}}}{2}$",
    "V : V ; I : A ; f : Hz ; C : F",
    "Estimation de l'ondulation résiduelle après pont de diodes."))
story.append(formula_card("Filtres RC (coupure et gain)",
    r"$f_c = \frac{1}{2\pi R C} \quad ; \quad H(j\omega)_{\mathrm{PB}} = \frac{1}{1 + j\frac{f}{f_c}} \quad ; \quad H(j\omega)_{\mathrm{PH}} = \frac{j\frac{f}{f_c}}{1 + j\frac{f}{f_c}}$",
    "f_c : Hz ; f : Hz ; H : sans unité ; R : Ω ; C : F",
    "Fréquences de coupure et fonctions de transfert passe-bas / passe-haut."))
story.append(PageBreak())

# ============================ 3. BOBINE ============================
story.append(chapter_band("3", "Bobine / Inductance (L)",
                          "Magnétisme, associations, couplage, transformateur et transitoire RL"))

story.append(section("Formules de base (composant isolé)"))
story.append(formula_card("Relations différentielles et intégrales",
    r"$u(t) = L \frac{di(t)}{dt} \quad ; \quad i(t) = \frac{1}{L}\int_{t_0}^{t} u(\tau)\,d\tau + I(t_0)$",
    "u : V ; L : H (henry) ; i : A ; t : s",
    "La bobine s'oppose aux variations de courant ; une variation brutale crée une surtension."))
story.append(formula_card("Modèle réel et pertes fer/cuivre",
    r"$u(t) = r i(t) + L \frac{di(t)}{dt} \quad ; \quad P_{\mathrm{cuivre}} = r I_{\mathrm{eff}}^2$",
    "r : Ω ; L : H ; u : V ; i : A ; P_cuivre : W",
    "Inclut la résistance du bobinage ; pertes Joule dans le fil."))
story.append(formula_card("Magnétisme (flux, champ, Faraday, Lenz)",
    r"$\Phi = B S \cos\theta \quad ; \quad N\Phi = L I \quad ; \quad e = -N\frac{d\Phi}{dt} = -L\frac{di}{dt} \quad ; \quad H = \frac{N I}{l}$",
    "Φ : Wb (weber) ; B : T (tesla) ; S : m² ; N : sans unité ; H : A·m⁻¹ ; l : m",
    "Relie excitation magnétique, flux et force contre-électromotrice (lois de Faraday et Lenz)."))
story.append(formula_card("Géométrie et énergie",
    r"$L = \mu_0 \mu_r \frac{N^2 S}{l} \quad ; \quad E = \frac{1}{2} L I^2$",
    "L : H ; μ₀ : H·m⁻¹ ; μ_r : sans unité ; N : sans unité ; S : m² ; l : m ; E : J",
    "Inductance d'un solénoïde et énergie magnétique stockée."))

story.append(section("Associations et couplage mutuel"))
story.append(formula_card("Groupements et couplage entre deux bobines",
    r"$L_{\mathrm{s\acute{e}r}} = \sum L_k \quad ; \quad M = k\sqrt{L_1 L_2} \quad ; \quad L_{\mathrm{\acute{e}q}} = L_1 + L_2 \pm 2M \quad ; \quad v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}$",
    "L, M : H ; k : sans unité ; v_1 : V ; i_1, i_2 : A",
    "Associations et couplage entre deux bobines ; le signe ± dépend du sens d'enroulement."))
story.append(formula_card("Transformateur idéal (rapports)",
    r"$\frac{U_2}{U_1} = \frac{N_2}{N_1} = m \quad ; \quad \frac{I_2}{I_1} = \frac{1}{m} \quad ; \quad Z_{\mathrm{primaire}} = \frac{Z_{\mathrm{charge}}}{m^2}$",
    "U : V ; I : A ; Z : Ω ; N, m : sans unité",
    "Transformation de tension, courant et impédance."))

story.append(section("Régime transitoire (circuit RL)"))
story.append(formula_card("Transitoire RL (établissement, coupure, surtension)",
    r"$\tau = \frac{L}{R} \quad ; \quad i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right) \quad ; \quad i(t) = I_0 e^{-t/\tau} \quad ; \quad u_{\mathrm{pic}} = L\frac{di}{dt}$",
    "τ : s ; L : H ; R : Ω ; E : V ; i, I_0 : A ; u_pic : V",
    "Établissement, coupure et surtension de commutation."))

story.append(section("Alternatif, résonance et facteur de qualité"))
story.append(formula_card("Impédance, résonance et sélectivité",
    r"$X_L = 2\pi f L \quad ; \quad \underline{Z}_L = r + j L\omega \quad ; \quad f_0 = \frac{1}{2\pi\sqrt{LC}} \quad ; \quad Q = \frac{X_L}{r} = \frac{f_0}{\Delta f}$",
    "X_L, Z_L : Ω ; r : Ω ; f_0 : Hz ; Q : sans unité ; Δf : Hz ; L : H ; C : F",
    "Impédance, résonance série/parallèle et sélectivité."))
story.append(PageBreak())

# ============================ 4. DIODE ============================
story.append(chapter_band("4", "Diode",
                          "Jonction PN, modèles, capacité, thermique, LED et diode Zener"))

story.append(section("Modèle de jonction PN"))
story.append(formula_card("Équation de Shockley et tension thermique",
    r"$I_D = I_S\left(e^{\frac{V_D}{n V_T}} - 1\right) \quad ; \quad V_T = \frac{k_B T}{q} \quad ; \quad V_D = n V_T \ln\!\left(\frac{I_D}{I_S} + 1\right)$",
    "I_D, I_S : A ; V_D, V_T : V ; n : sans unité ; T : K ; q : C",
    "Modèle exponentiel de la jonction PN ; V_T est la tension thermique."))
story.append(formula_card("Courant inverse et fuite thermique",
    r"$I_R \approx I_S \quad ; \quad I_S(T_2) \approx I_S(T_1) \cdot 2^{\frac{T_2 - T_1}{10}}$",
    "I_R, I_S : A ; T : °C ou K",
    "Ordre de grandeur de l'augmentation du courant de fuite avec la température (doublement tous les 10 °C)."))
story.append(formula_card("Modèles en conduction et résistance dynamique",
    r"$V_{AK} = V_d + r_d I_D \quad ; \quad r_d = \frac{n V_T}{I_D} \quad ; \quad P_D = V_D I_D$",
    "V_AK, V_d : V ; r_d : Ω ; I_D : A ; P_D : W ; n : sans unité",
    "Approximation linéaire, pente en petits signaux et dissipation."))
story.append(formula_card("Capacité de jonction (transition et diffusion)",
    r"$C_j(V_R) = \frac{C_{j0}}{\left(1 + \frac{V_R}{V_{bi}}\right)^m} \quad ; \quad C_d = \tau_T \frac{I_D}{V_T}$",
    "C_j, C_j0, C_d : F ; V_R, V_bi : V ; m : sans unité ; τ_T : s",
    "Effets capacitifs en polarisation inverse (varicap) et en directe."))
story.append(formula_card("Thermique de jonction",
    r"$T_J = T_A + R_{th(JA)} P_D \quad ; \quad P_{D\max} = \frac{T_{J\max} - T_A}{R_{th(JA)}}$",
    "T_J, T_A, T_Jmax : °C ou K ; R_th(JA) : K/W ; P_D : W",
    "Vérification de la température maximale admissible de la jonction."))

story.append(section("Applications : LED et diode Zener"))
story.append(formula_card("LED et résistance de série",
    r"$R = \frac{V_{CC} - V_{LED}}{I_{LED}} \quad ; \quad V_{\mathrm{tot}} = \sum V_{LED,k}$",
    "R : Ω ; V_CC, V_LED : V ; I_LED : A",
    "Résistance série de limitation et somme des chutes de tension directes."))
story.append(formula_card("Zener (régulation et limites)",
    r"$I_Z = \frac{V_{CC} - V_Z}{R_S} - \frac{V_Z}{R_L} \quad ; \quad R_{S\min} = \frac{V_{CC\max} - V_Z}{I_{Z\max} + I_{L\min}} \quad ; \quad R_{S\max} = \frac{V_{CC\min} - V_Z}{I_{Z\min} + I_{L\max}}$",
    "I_Z, I_L : A ; R_S, R_L : Ω ; V_CC, V_Z : V",
    "Calcul des bornes de la résistance série de régulation Zener."))
story.append(PageBreak())

# ============================ 5. TRANSISTOR ============================
story.append(chapter_band("5", "Transistor bipolaire — NPN et PNP",
                          "Courants, gains, polarisation, commutation, thermique et petits signaux"))

story.append(section("Courants, gains et effets de second ordre"))
story.append(formula_card("Lois des courants et gains",
    r"$I_E = I_B + I_C \quad ; \quad \beta = \frac{I_C}{I_B} \quad ; \quad \alpha = \frac{I_C}{I_E} = \frac{\beta}{\beta + 1} \quad ; \quad \beta = \frac{\alpha}{1 - \alpha}$",
    "I_B, I_C, I_E : A ; β, α : sans unité",
    "Relations fondamentales communes, avec les signes respectés selon le type NPN ou PNP."))
story.append(formula_card("Courants de fuite (I_CBO / I_CEO)",
    r"$I_C = \beta I_B + (\beta + 1) I_{CBO} = \beta I_B + I_{CEO}$",
    "I_C, I_B, I_CBO, I_CEO : A ; β : sans unité",
    "Contribution du courant inverse collecteur-base."))
story.append(formula_card("Effet Early (pente de sortie)",
    r"$I_C = \beta I_B \left(1 + \frac{V_{CE}}{V_A}\right) \quad ; \quad r_o = \frac{V_A}{I_C}$",
    "I_C : A ; V_CE, V_A : V ; r_o : Ω ; β : sans unité",
    "Modulation de la largeur de base et résistance de sortie dynamique."))

story.append(section("Mailles et polarisation (NPN)"))
story.append(formula_card("Mailles et potentiels avec V_CC (NPN)",
    r"$V_E = R_E I_E \quad ; \quad V_B = V_E + V_{BE} \quad ; \quad V_C = V_{CC} - R_C I_C \quad ; \quad V_{CE} = V_C - V_E$",
    "V : V ; R : Ω ; I : A",
    "Potentiels par rapport à la masse et tension collecteur-émetteur."))
story.append(formula_card("Commutation et saturation (NPN)",
    r"$I_{C\mathrm{sat}} = \frac{V_{CC} - V_{CE\mathrm{sat}}}{R_C + R_E} \quad ; \quad I_{B,\mathrm{sat}} = k \frac{I_{C\mathrm{sat}}}{\beta} \quad ; \quad R_B = \frac{V_{\mathrm{cmd}} - V_{BE\mathrm{sat}} - R_E I_E}{I_{B,\mathrm{sat}}}$",
    "I : A ; R : Ω ; V : V ; β, k : sans unité",
    "Dimensionnement de la commande avec coefficient de sursaturation k."))
story.append(formula_card("Polarisation par pont (Thévenin)",
    r"$V_{TH} = V_{CC}\frac{R_2}{R_1 + R_2} \quad ; \quad R_{TH} = \frac{R_1 R_2}{R_1 + R_2} \quad ; \quad I_B = \frac{V_{TH} - V_{BE}}{R_{TH} + (\beta + 1)R_E}$",
    "V : V ; R : Ω ; I_B : A ; β : sans unité",
    "Point de repos stabilisé par contre-réaction d'émetteur."))

story.append(section("PNP, thermique et petits signaux"))
story.append(formula_card("Notations et mailles PNP",
    r"$V_{EB} = V_E - V_B \quad ; \quad V_{EC} = V_E - V_C \quad ; \quad V_{CC} = V_{EC} + R_C I_C + R_E I_E \quad ; \quad R_B = \frac{V_{CC} - V_{EB} - V_{\mathrm{cmd}}}{I_B}$",
    "V : V ; R : Ω ; I_B : A",
    "Équations adaptées à la polarité inverse d'un PNP."))
story.append(formula_card("Puissance et thermique",
    r"$P_T = V_{CE} I_C + V_{BE} I_B \quad ; \quad T_J = T_A + R_{th(JA)} P_T$",
    "P_T : W ; V : V ; I : A ; T_J, T_A : °C ou K ; R_th(JA) : K/W",
    "Dissipation totale et température de jonction."))
story.append(formula_card("Petits signaux (modèle hybride-π / h)",
    r"$g_m = \frac{I_C}{V_T} \quad ; \quad r_\pi = h_{11} = \frac{\beta}{g_m} \quad ; \quad A_v = -g_m (R_C \parallel R_L \parallel r_o) \quad ; \quad f_T = \frac{g_m}{2\pi (C_\pi + C_\mu)}$",
    "g_m : S (siemens) ; r_π, r_o : Ω ; A_v : sans unité ; f_T : Hz ; C_π, C_μ : F",
    "Transconductance, gain en tension et fréquence de transition."))

def group_sections(flowables):
    """Attache chaque titre de section à sa première carte (à plat) pour éviter les titres orphelins."""
    out = []
    i = 0
    while i < len(flowables):
        item = flowables[i]
        if isinstance(item, Paragraph) and item.style.name == "secTitle" and i + 1 < len(flowables):
            nxt = flowables[i + 1]
            content = [item]
            if isinstance(nxt, KeepTogether):
                content.extend(getattr(nxt, "_content", [nxt]))
            else:
                content.append(nxt)
            out.append(KeepTogether(content))
            i += 2
        else:
            out.append(item)
            i += 1
    return out


story = group_sections(story)

doc = SimpleDocTemplate(OUT_PDF, pagesize=A4,
                        leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                        title="Formulaire — Résistance, Condensateur, Bobine, Diode, Transistor",
                        author="Recueil technique")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("written", OUT_PDF)
