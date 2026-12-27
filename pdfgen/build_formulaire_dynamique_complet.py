import os
from pathlib import Path

import build_formulaire_mecanique as style
import build_formulaire_conversions as base
import build_chapitre_cao as BC

BODY = 9
LEAD = 11.5
OUT = Path(os.environ.get("DYNAMIQUE_OUT", style.HERE / "Formulaire_dynamique_complet.pdf"))
style.BODY = BODY
style.LEAD = LEAD
style.BC.BODY = BODY
style.BC.LEAD = LEAD
style.BC.FORMULA_PT = BODY
base.BODY = BODY
base.LEAD = LEAD
style.HEADER = "Recueil technique — dynamique du solide et torseurs"
style._bv.HEADER = style.HEADER
base.FORMULA_SEEN = set()
base.FORMULA_COUNTER = 0
FORMULA_KEYS = set()
IMAGE_COUNTER = 0


def image_pour(tex, prefix, max_width):
    global IMAGE_COUNTER
    IMAGE_COUNTER += 1
    name = f"{'dx' if prefix == 'cv' else 'dt'}_{IMAGE_COUNTER:03d}"
    image = BC.formula_image(tex, name)
    natural_width = image.getSize()[0] * 72 / BC.FORMULA_DPI
    if natural_width > max_width:
        raise ValueError(f"Formule trop large pour 9 pt : {natural_width:.1f} > {max_width:.1f} : {tex}")
    FORMULA_KEYS.add("".join(tex.split()))
    return image


base.image_pour = image_pour


def cover(r):
    c = r.c
    r.page_no = 1
    c.setFillColor(style.TEAL_DARK)
    c.rect(0, 0, style.PAGE_W, style.PAGE_H, fill=1, stroke=0)
    c.setFillColor(style.GOLD)
    c.rect(0, 0, 12, style.PAGE_H, fill=1, stroke=0)
    c.setFillColor(style.TEAL_MID)
    c.rect(519, 0, style.PAGE_W - 519, style.PAGE_H, fill=1, stroke=0)
    c.setFont("Inter-Bold", BODY)
    c.setFillColor(style.GOLD)
    c.drawString(style.ML, style.PAGE_H - 80, "DOCUMENT TECHNIQUE")
    c.setFillColor(style.WHITE)
    c.drawString(style.ML, style.PAGE_H - 110, "FORMULAIRE DYNAMIQUE COMPLET")
    c.setFillColor(style.GOLD)
    c.drawString(style.ML, style.PAGE_H - 130, "Quatre torseurs et cinématique")
    c.setFillColor(style.LIGHT_RL)
    c.drawString(style.ML, style.PAGE_H - 155, "Translation · rotation · cartésien · polaire")
    c.drawString(style.ML, style.PAGE_H - 175, "Formules, usages, différences et conversions")
    c.showPage()
    r.page_no = 2
    style.draw_header(c)
    r.y = style.PAGE_H - 56


def cartes(r, items):
    for titre, tex, quand in items:
        base.carte(r, titre, tex, quand)


def notes(r, items):
    for titre, texte in items:
        r.note(titre, texte, "astuce")


TORSEUR_V = [
    ("Ω — rotation et axes", r"$\vec{\Omega}=\omega\vec{k}\quad(\mathrm{axe\ fixe})\qquad \vec{\Omega}=\dot{\theta}\vec{k}\quad(\mathrm{polaire})\qquad \vec{\Omega}=\vec{0}\quad(\mathrm{translation})$", "Ligne du haut de {V} et calcul des vitesses. Différence : vecteur de direction axe de rotation et de norme ω."),
    ("Ω — base cartésienne", r"$\vec{\Omega}=\omega_x\vec{i}+\omega_y\vec{j}+\omega_z\vec{k}$", "Projekter la rotation sur les trois axes. Différence avec V_A : Ω ne dépend pas du point choisi."),
    ("V_A — vitesse cartésienne", r"$\vec{V}_A=\dot{x}_A\vec{i}+\dot{y}_A\vec{j}+\dot{z}_A\vec{k}$", "Ligne du bas de {V}. Différence : V_A dépend du point A, contrairement à Ω."),
    ("V_M — vitesse polaire ou cylindrique", r"$\vec{V}_M=\dot{r}\vec{e}_r+r\dot{\theta}\vec{e}_\theta+\dot{z}\vec{k}$", "Décrire les composantes radiale, tangentielle et axiale. V_G sert ensuite à calculer p = mV_G."),
    ("Transport et norme de vitesse", r"$\vec{V}_B=\vec{V}_A+\vec{\Omega}\wedge\overrightarrow{AB}\qquad \left\|\vec{V}_M\right\|=r\omega$", "Changer de point ou calculer la vitesse périphérique en rotation autour d'un axe fixe."),
]

TORSEUR_T = [
    ("R — résultante d'action mécanique", r"$\vec{R}=\sum\vec{F}_{1\to2}$", "Ligne du haut de {T}, puis PFD ou PFS. Différence : somme des efforts de translation, invariante lors d'un changement de point."),
    ("R — composantes", r"$\vec{R}=(X,Y,Z)\quad\mathrm{ou}\quad(R_r,R_\theta,R_z)$", "Exprimer la résultante dans la base cartésienne ou polaire/cylindrique."),
    ("Transport du moment", r"$\vec{M}_A=\vec{M}_B+\overrightarrow{AB}\wedge\vec{R}$", "Changer le point de réduction. Le moment dépend du point, sauf pour un couple pur."),
    ("Moment plan et composantes", r"$M_A=\pm Fd=x_{AB}F_y-y_{AB}F_x$", "Calculer un moment dans le plan. En cartésien : (L_A, M_A, N_A) ; en polaire : (M_Ar, M_Aθ, M_Az)."),
    ("Moment en rotation autour d'un axe fixe", r"$C\vec{k}+\vec{M}_{\perp}$", "Regrouper le couple autour de l'axe et le moment perpendiculaire."),
]

TORSEUR_K = [
    ("p — quantité de mouvement", r"$\vec{p}=m\vec{V}_G$", "Ligne du haut de {K}. Différence : p est proportionnel à V_G, pas à a_G."),
    ("p — forme cartésienne", r"$m(\dot{x}_G\vec{i}+\dot{y}_G\vec{j}+\dot{z}_G\vec{k})$", "Exprimer la quantité de mouvement selon les trois axes."),
    ("p — forme polaire", r"$m(\dot{r}_G\vec{e}_r+r_G\dot{\theta}_G\vec{e}_\theta)$", "Exprimer la quantité de mouvement dans la base mobile."),
    ("σ_G — moment cinétique en G", r"$\vec{\sigma}_G=J_G\omega\vec{k}=J_G\dot{\theta}\vec{k}$", "Ligne du bas de {K} en rotation autour d'un axe fixe."),
    ("Transport du moment cinétique", r"$\vec{\sigma}_A=\vec{\sigma}_G+\overrightarrow{AG}\wedge(m\vec{V}_G)$", "Changer le point du moment cinétique. Différence avec p : σ mesure aussi l'inertie de rotation."),
    ("σ en translation pure", r"$\vec{\sigma}_A=\overrightarrow{AG}\wedge(m\vec{V})$", "Calculer le moment cinétique dû au déport de G."),
]

TORSEUR_D = [
    ("m a_G — résultante dynamique", r"$m\vec{a}_G$", "Ligne du haut de {D} et PFD. Différence : c'est dp/dt en galiléen ; en d'Alembert on utilise −m a_G."),
    ("Dynamique — cartésienne", r"$m(\ddot{x}_G\vec{i}+\ddot{y}_G\vec{j}+\ddot{z}_G\vec{k})$", "Poser la résultante dynamique selon les trois axes."),
    ("Dynamique — polaire ou cylindrique", r"$m(\ddot{r}_G-r_G\dot{\theta}_G^2)\vec{e}_r+m(r_G\ddot{\theta}_G+2\dot{r}_G\dot{\theta}_G)\vec{e}_\theta$", "Inclure les termes centripète et de Coriolis."),
    ("δ_G — moment dynamique en G", r"$\vec{\delta}_G=J_G\vec{\alpha}=J_G\ddot{\theta}\vec{k}$", "Ligne du bas de {D} en rotation. Différence avec σ : δ est lié à l'accélération angulaire."),
    ("Transport du moment dynamique", r"$\vec{\delta}_A=\vec{\delta}_G+\overrightarrow{AG}\wedge(m\vec{a}_G)$", "Ajouter le couplage lorsque A ≠ G."),
    ("δ en translation pure", r"$\vec{\delta}_G=\vec{0}\qquad \vec{\delta}_A=\overrightarrow{AG}\wedge(m\vec{a}_G)$", "Le moment dynamique en G est nul, mais pas nécessairement en A."),
]

ASSOCIEES = [
    ("Masse m", r"$m=\frac{P}{g}$", "Traduit le poids en masse pour les torseurs de translation."),
    ("Moments d'inertie", r"$J=\sum m_i r_i^2\qquad J_{\mathrm{disque}}=\frac{1}{2}mR^2\qquad J_{\mathrm{anneau}}=mR^2\qquad J_{\mathrm{ponctuelle}}=mR^2$", "Interviennent dans σ_G et δ_G pour la rotation."),
    ("Accélération angulaire α", r"$\vec{\alpha}=\dot{\omega}\vec{k}=\ddot{\theta}\vec{k}$", "Intervient dans δ_G et dans le PFD de rotation."),
]

CINEMATIQUE = [
    ("Position x(t) — MRU et MRUV", r"$x(t)=v_0t+x_0\quad(\mathrm{MRU})\qquad x(t)=\frac{1}{2}at^2+v_0t+x_0\quad(\mathrm{MRUV})$", "Repérer l'avancement en translation. x est une longueur en mètres."),
    ("Position angulaire θ(t)", r"$\theta(t)=\omega_0t+\theta_0\quad(\mathrm{MRU})\qquad \theta(t)=\frac{1}{2}\alpha t^2+\omega_0t+\theta_0\quad(\mathrm{MRUV})$", "Repérer la rotation. θ est un angle en radians, contrairement à x."),
    ("Couplage position", r"$x=R\theta\qquad \theta=\frac{x}{R}$", "Convertir un déplacement linéaire en angle pour une roue ou un tambour."),
    ("Vitesse linéaire v(t)", r"$v=v_0\quad(\mathrm{MRU})\qquad v=\dot{x}=\frac{dx}{dt}\qquad v=at+v_0\quad(\mathrm{MRUV})\qquad v^2-v_0^2=2a(x-x_0)$", "Décrire l'avance d'un point et relier vitesse et déplacement."),
    ("Vitesse angulaire ω(t)", r"$\omega=\dot{\theta}=\frac{d\theta}{dt}\qquad \omega=\frac{2\pi N}{60}\qquad \omega=\alpha t+\omega_0\quad(\mathrm{MRUV})\qquad \omega^2-\omega_0^2=2\alpha(\theta-\theta_0)$", "Décrire la rotation et convertir N en tr/min. Différence avec v : flux angulaire en rad/s."),
    ("Fréquence de rotation N", r"$N=\frac{60\omega}{2\pi}=60f$", "Convertir une vitesse angulaire en tr/min ou en hertz."),
    ("Accélération linéaire a(t)", r"$a=\dot{v}=\ddot{x}=\frac{dv}{dt}=\frac{d^2x}{dt^2}$", "Étudier un démarrage, un freinage ou un régime transitoire. Différence avec α : a mesure la variation de v, α celle de ω."),
    ("Accélérations tangentielle et normale", r"$a_t=R\alpha\qquad a_n=R\omega^2$", "Séparer les effets tangentiels et centripètes en rotation."),
    ("Rapport de réduction k", r"$k=\frac{\omega_{\mathrm{sortie}}}{\omega_{\mathrm{moteur}}}=\frac{N_{\mathrm{sortie}}}{N_{\mathrm{moteur}}}\qquad \omega_{\mathrm{sortie}}=k\omega_m$", "Relier entrée et sortie d'un réducteur. k est cinématique, contrairement à η qui est énergétique."),
    ("Rendement η", r"$\eta=\frac{P_{\mathrm{utile}}}{P_{\mathrm{absorb\'ee}}}=\frac{P_{\mathrm{ch}}}{P_m}$", "Corriger les couples ou puissances avec les pertes."),
    ("Vitesse de couplage", r"$v=R\omega\qquad v=p\frac{N}{60}$", "Convertir une rotation en translation pour une roue, un tambour ou une vis-écrou."),
    ("Force et couple de couplage", r"$C=F R\qquad F=\frac{C}{R}$", "Convertir une force tangentielle en couple et inversement."),
]

PFD = [
    ("PFD en translation", r"$\sum\vec{F}_{\mathrm{ext}}=m\vec{a}\qquad \sum F_x=ma=m\ddot{x}$", "Appliquer le PFD en régime accéléré et projeter sur l'axe choisi."),
    ("Résistances à l'avancement", r"$F_c=fN\qquad F_v=cv\qquad F_a=\frac{1}{2}\rho S C_xv^2$", "Modéliser frottement sec, visqueux ou aérodynamique. Ces efforts s'opposent au glissement ou à la vitesse."),
    ("Différence entre les actions", r"$P=mg\qquad T\leq f_0N\qquad T=fN\qquad T_{\max}=f_0N$", "P est vertical vers le bas ; T suit le câble ou le contact ; Fc, Fv et Fa s'opposent au glissement ou à la vitesse."),
    ("Ascenseur — cabine", r"$T-m_cg=m_ca$", "Isoler la cabine montant avec accélération a."),
    ("Ascenseur — contrepoids", r"$m_{cp}g-T=m_{cp}a$", "Isoler le contrepoids descendant avec la même accélération."),
    ("PFD en rotation", r"$\sum\vec{M}_{\Delta,\mathrm{ext}}=J_\Delta\vec{\alpha}\qquad C_m-C_r=J\alpha\ \Longleftrightarrow\ C_m=C_r+J\alpha$", "Écrire le PFD autour d'un axe fixe et relier couple moteur et couple résistant."),
    ("PFS en translation", r"$\sum\vec{F}_{\mathrm{ext}}=\vec{0}\ \Longrightarrow\ \sum F_x=0$", "Utiliser l'équilibre ou la vitesse constante avec a = 0."),
    ("PFS en rotation", r"$\sum\vec{M}_{\Delta,\mathrm{ext}}=\vec{0}\ \Longrightarrow\ \sum C_\Delta=0$", "Utiliser l'équilibre ou la rotation uniforme avec α = 0."),
]

MOTEUR = [
    ("Inertie équivalente à l'arbre moteur", r"$J_{\mathrm{eq}}=J_{\mathrm{moteur}}+k^2J_{\mathrm{charge}}+m(Rk)^2$", "Ramener toute la chaîne cinématique au moteur avec k = ω_sortie/ω_moteur < 1. Différence : m est la translation, J la rotation d'une pièce, J_eq la somme ramenée au moteur."),
    ("Couple résistant équivalent", r"$C_{r,\mathrm{eq}}=\frac{kC_{r,\mathrm{charge}}}{\eta}$", "Tenir compte de la réduction et du rendement pour dimensionner le moteur."),
    ("Caractéristique moteur CC", r"$C_m(\omega)=C_0\left(1-\frac{\omega}{\omega_0}\right)$", "Modéliser un moteur à courant continu."),
    ("Équation unifiée et mouvement imposé", r"$J_{\mathrm{eq}}\alpha_m=C_m-C_{r,\mathrm{eq}}\ \Longleftrightarrow\ C_m=J_{\mathrm{eq}}\alpha+C_{r,\mathrm{eq}}$", "Choisir la démarche de dimensionnement lorsque le mouvement est imposé."),
    ("Effort imposé", r"$J\frac{d\omega}{dt}=C_m(\omega)-C_r(\omega)$", "Prédire ω(t), τ et le régime permanent lorsque les couples sont connus."),
]

ENERGIE = [
    ("Énergie cinétique", r"$E_c=\frac{1}{2}mv^2\quad(\mathrm{translation})\qquad E_c=\frac{1}{2}J\omega^2\quad(\mathrm{rotation})$", "Faire les bilans énergétiques en translation ou en rotation."),
    ("Puissance effort × flux", r"$P=Fv=C\omega\qquad P_m=C_m\omega_m\qquad P_{\mathrm{ch}}=C_{\mathrm{ch}}\omega_{\mathrm{ch}}$", "Vérifier la puissance mécanique en translation ou en rotation."),
    ("Puissances moteur et charge en translation", r"$P_m=Fv\qquad P_{\mathrm{ch}}=F_{\mathrm{ch}}v_{\mathrm{ch}}$", "Comparer la puissance fournie par le moteur et celle reçue par la charge."),
    ("Lien énergie, puissance et travail", r"$P=\frac{dE_c}{dt}=C\omega\qquad W=\Delta E_c=C\theta$", "Relier la variation d'énergie cinétique à la puissance et au travail."),
    ("Travail", r"$W=Fd=C\theta\qquad W_{\mathrm{ch}}=C_{\mathrm{ch}}\theta_{\mathrm{ch}}\ \mathrm{ou}\ F_{\mathrm{ch}}x$", "Calculer l'énergie fournie sur un déplacement ou un angle."),
    ("Travail de frottement", r"$W_f=F_cd\ \mathrm{ou}\ C_f\theta$", "Calculer l'énergie dissipée par le frottement."),
]


def build():
    r = style.RecueilRenderer(OUT)
    r.c.setTitle("Formulaire dynamique complet")
    r.c.setAuthor("Recueil technique")
    cover(r)
    r.paragraph("Fiche complète rangée dans l’ordre du message, avec les explications et le tableau des torseurs. Tous les textes et toutes les formules sont en 9 pt.", size=BODY, color=style.GRAY, space_after=10)

    style.partie(r, "1 · GRANDEURS DES QUATRE TORSEURS")
    style.sous_section(r, "1.1 · Ω et V — torseur cinématique {V}")
    cartes(r, TORSEUR_V)
    style.sous_section(r, "1.2 · R et M_A — torseur d'action mécanique {T}")
    cartes(r, TORSEUR_T)
    style.sous_section(r, "1.3 · p et σ — torseur cinétique {K}")
    cartes(r, TORSEUR_K)
    style.sous_section(r, "1.4 · m a_G et δ — torseur dynamique {D}")
    cartes(r, TORSEUR_D)
    style.sous_section(r, "1.5 · Grandeurs inertielles et angulaires")
    cartes(r, ASSOCIEES)

    style.partie(r, "2 · GRANDEURS, FORMES DE FORMULES, DIFFÉRENCES ET USAGES")
    cartes(r, CINEMATIQUE)
    cartes(r, [PFD[1], PFD[7]])
    notes(r, [
        ("Couples et moments", "C_m, C_r et C_r,eq sont détaillés dans les parties 7 et 8. Un couple pur est invariant en tout point ; un moment dépend du point choisi."),
        ("Différence entre les grandeurs", "m concerne la translation, J la rotation d'une pièce et J_eq la somme ramenée à l'arbre moteur."),
    ])
    cartes(r, ENERGIE)

    style.partie(r, "3 · LIEN DIRECT AVEC LES QUATRE TORSEURS")
    base.mixte_table(r, ["Torseur", "Rôle", "Translation", "Rotation axe fixe", "Cartésien / polaire"], [
        ["{V} — cinématique", "Mouvement du solide", "Ω = 0 ; V_A identique en tout point", "Ω = ωk ; vitesse en A", "Ω projeté et V_M cartésien ou polaire"],
        ["{T} — action", "Efforts et liaisons", "R et moment de transport", "R et Ck + M_perp", "Composantes X,Y,Z et L,M,N ou r,θ,z"],
        ["{K} — cinétique", "Quantité de mouvement", "mV et moment AG ∧ mV", "mV_G et J_Gωk", "Composantes cartésiennes ou polaires de p et σ"],
        ["{D} — dynamique", "Inertie accélérée", "ma et moment AG ∧ ma", "ma_G et J_Gα", "Accélérations cartésiennes ou polaires"],
    ], [style.CW * 0.16, style.CW * 0.20, style.CW * 0.22, style.CW * 0.22, style.CW * 0.20])

    style.partie(r, "4 · RAPPELS DE BASE : TRANSLATION ET ROTATION 1D")
    style.sous_section(r, "4.1 à 4.3 · Translation rectiligne")
    cartes(r, [CINEMATIQUE[i] for i in [0, 3, 6]])
    style.sous_section(r, "4.4 à 4.6 · Rotation autour d'un axe fixe")
    cartes(r, [CINEMATIQUE[i] for i in [1, 4, 5]])
    base.carte(r, "Accélération angulaire α — forme scalaire", r"$\alpha=\dot{\omega}=\ddot{\theta}=\frac{d\omega}{dt}$", "Mesurer la variation de ω en rad/s² et l'utiliser dans le PFD de rotation.")

    style.partie(r, "5 · CONVERSIONS TRANSLATION ↔ ROTATION")
    style.sous_section(r, "5.1 · Cinématique de couplage")
    cartes(r, [CINEMATIQUE[i] for i in [10, 7, 2, 8]])
    style.sous_section(r, "5.2 · Efforts et couples de couplage")
    cartes(r, [CINEMATIQUE[11]])

    style.partie(r, "6 · PFD EN TRANSLATION RECTILIGNE")
    style.sous_section(r, "6.1 · Équations fondamentales")
    cartes(r, [PFD[0]])
    style.sous_section(r, "6.2 · Modèles de résistance")
    cartes(r, [PFD[1]])
    style.sous_section(r, "6.3 · Ascenseur et énergie")
    cartes(r, [PFD[2], PFD[3], ENERGIE[0]])
    style.sous_section(r, "6.4 · Méthode de modélisation")
    notes(r, [
        ("1. Frontière", "Tracer une ligne fermée autour du solide isolé."),
        ("2. Actions extérieures", "Lister le poids, les tensions, les frottements et les actions de liaison."),
        ("3. Axe", "Orienter l'axe dans le sens de l'accélération supposée."),
        ("4. Projection", "Écrire la somme des forces projetées égale à m a."),
        ("5. Résolution", "Isoler l'inconnue recherchée et vérifier les unités."),
    ])

    style.partie(r, "7 · PFD DE ROTATION ET INERTIE")
    style.sous_section(r, "7.1 · Équations et énergie de rotation")
    cartes(r, [PFD[4], ENERGIE[0], ENERGIE[3]])
    style.sous_section(r, "7.2 · Moments d'inertie et arbre équivalent")
    cartes(r, [ASSOCIEES[1], MOTEUR[0]])
    r.note("Convention de réduction", "Avec k = ω_sortie/ω_moteur < 1, l'inertie de charge ramenée est k²J_charge. Cette convention est utilisée pour J_eq et pour les couples équivalents.", "astuce")

    style.partie(r, "8 · COUPLE, MOTEUR ET ARBRE MOTEUR")
    style.sous_section(r, "8.1 · Formules couple et moteur")
    cartes(r, [PFD[4], MOTEUR[2], MOTEUR[1]])
    style.sous_section(r, "8.2 · Équation unifiée à l'arbre moteur")
    cartes(r, [MOTEUR[3]])
    r.note("Méthode arbre moteur", "1. Écrire les PFD de translation et de rotation ; 2. ramener J_eq et C_r,eq au moteur ; 3. utiliser l'équation unifiée.", "astuce")
    style.sous_section(r, "8.3 · Mouvement imposé et effort imposé")
    cartes(r, [MOTEUR[4]])

    style.partie(r, "9 · EFFORT, FLUX, PUISSANCE ET TRAVAIL")
    style.sous_section(r, "9.1 · Relations effort / flux / puissance")
    cartes(r, [ENERGIE[1], ENERGIE[2], CINEMATIQUE[9]])
    style.sous_section(r, "9.2 · Travail et pertes")
    cartes(r, [ENERGIE[3], ENERGIE[4], ENERGIE[5]])

    style.partie(r, "10 · PFD ET PFS : DIFFÉRENCES ET FORMULES")
    cartes(r, [PFD[5], PFD[6], PFD[0], PFD[4]])
    r.note("Passage PFD ↔ PFS", "Poser a = 0 et α = 0 pour revenir aux équations d'équilibre du PFS.", "astuce")

    style.partie(r, "11 · RÉCAPITULATIF DES GRANDEURS ET DE LEURS FORMULES")
    base.mixte_table(r, ["Grandeur", "Rôle principal", "Section"], [
        ["Ω et V", "Vitesse de rotation et vitesse en un point", "1.1"],
        ["R et M_A", "Résultante et moment des actions", "1.2"],
        ["p et σ", "Quantité de mouvement et moment cinétique", "1.3"],
        ["m a_G et δ", "Résultante et moment dynamiques", "1.4"],
        ["m, J et α", "Grandeurs inertielles et angulaires", "1.5"],
        ["x, θ, v, ω, a, α", "Cinématique de base", "2 et 4"],
        ["k et η", "Réduction et rendement", "2 et 5"],
        ["P, T, Fc, Fv et Fa", "Forces et résistances à l'avancement", "2 et 6"],
        ["C_m, C_r et C_r,eq", "Couples moteur, résistant et équivalent", "2 et 8"],
        ["PFD et PFS", "Dynamique et équilibre", "6, 7 et 10"],
        ["J_eq et C_r,eq", "Chaîne cinématique ramenée au moteur", "7 et 8"],
        ["E_c, P et W", "Énergie, puissance et travail", "2, 7 et 9"],
        ["P_m, P_ch, W_ch et W_f", "Puissances et travaux côté moteur, charge et frottement", "9"],
    ], [style.CW * 0.28, style.CW * 0.48, style.CW * 0.24])
    r.finish()
    return r.page_no, len(FORMULA_KEYS)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pages, formulas = build()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {pages}")
    print(f"Formules uniques : {formulas}")


if __name__ == "__main__":
    main()
