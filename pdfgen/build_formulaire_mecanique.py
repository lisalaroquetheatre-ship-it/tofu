import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from reportlab.lib import colors

import build_chapitre_cao as BC
import build_sources_veille as _bv
from build_sources_veille import (
    wrap_text, ML, MR, CW, PAGE_W, PAGE_H, BOTTOM, TEAL_DARK, TEAL, GOLD,
    GOLD_BG, INK, GRAY, WHITE, HERE,
)

plt.rcParams["mathtext.fontset"] = "cm"
BC.FORMULA_DPI = 300
BC.FORMULA_PT = 8
BC.BODY = 8
BC.LEAD = 10.5

BODY = 8
LEAD = 10.5
OUT = Path(os.environ.get("FORM_MEC_OUT", HERE / "Formulaire_mecanique.pdf"))
TEAL_DARK = colors.HexColor("#12383D")
TEAL_MID = colors.HexColor("#2E6261")
TEAL = colors.HexColor("#1F6B67")
GOLD = colors.HexColor("#D9A33A")
INK = colors.HexColor("#24221D")
GRAY = colors.HexColor("#6D6A61")
GRAY_LIGHT = colors.HexColor("#A8A59D")
MINT = colors.HexColor("#A5C4C2")
CARD_BG = WHITE
CARD_BORDER = colors.HexColor("#E5E0D5")
NOTE_BG = colors.HexColor("#EAF1F1")
CREAM = colors.HexColor("#FBF9F3")
LIGHT_RL = colors.HexColor("#CFE1DB")
HEADER = "Recueil technique — formulaire de mécanique"
_bv.HEADER = HEADER
BC.TEAL_DARK = TEAL_DARK
BC.TEAL = TEAL
BC.GOLD = GOLD
BC.INK = INK
BC.GRAY = GRAY
BC.CARD_BG = CREAM
BC.CARD_BORDER = CARD_BORDER
BC.GOLD_BG = NOTE_BG
BC.RED = TEAL
BC.RED_BG = NOTE_BG
FORMULA_SEEN = {}

BASES = [
    ("Moment par bras de levier", r"$M_A(F)=\pm F\cdot d$", "Distance perpendiculaire d entre A et la droite d'action connue ; + anti-horaire, − horaire."),
    ("Moment par composantes", r"$M_A(F)=x_{AB}F_y-y_{AB}F_x$", "Coordonnées de B par rapport à A et composantes de la force connues."),
    ("Couple pur", r"$C=F\cdot d$", "Rotation pure sans translation, comme un moteur ou deux forces opposées ; invariant en tout point."),
    ("Transport du moment — plan", r"$M_B=M_A+x_{BA}Y-y_{BA}X$", "Changer de point dans le plan pour faire disparaître une inconnue."),
    ("Transport du moment — vectoriel", r"$\vec{M}_B=\vec{M}_A+\overrightarrow{BA}\wedge\vec{R}$", "Transport d'un torseur en 3D ; l'orientation de BA est indispensable."),
    ("Torseur d'action mécanique (plan)", r"$\{T_{1\to2}\}_A=\left\{\substack{X_A \quad Y_A\\ M_A}\right\}_A$", "Regrouper les inconnues d'une liaison au point A avant d'appliquer le PFS."),
    ("Poids", r"$P=m\cdot g$", "Convertir une masse en force verticale vers le bas en G ; g ≈ 9,81 N/kg."),
    ("Centre de gravité d'un ensemble", r"$x_G=\frac{m_1x_1+m_2x_2+\ldots}{m_1+m_2+\ldots}=\frac{\sum m_i x_i}{\sum m_i}$", "Regrouper plusieurs pièces avant de calculer le moment de leur poids."),
    ("Effort d'un fluide sous pression", r"$F=p\cdot S$", "Vérin ou surface soumise à une pression p en Pa sur une aire S en m² ; 1 bar = 10⁵ Pa."),
    ("Adhérence sans glissement", r"$T\leq f_0\cdot N$", "Vérifier qu'un contact reste immobile ou trouver l'effort limite avant glissement."),
    ("Glissement et frottement sec", r"$T=f\cdot N$", "Contact déjà glissant ; on note aussi F_c=fN dans les bilans de translation."),
    ("Angle de frottement", r"$\tan(\varphi)=f$", "Tester graphiquement si la résultante reste dans le cône de frottement."),
    ("Équilibre sur plan incliné", r"$\tan(\alpha)\leq f_0$", "Savoir si un solide posé sur une pente α reste immobile ou glisse."),
    ("Traction maximale d'une roue motrice", r"$T_{\max}=f_0\cdot N$", "Borner l'effort propulsif avant patinage."),
    ("Frein à disque à deux plaquettes", r"$C_f=2\cdot f\cdot F_s\cdot R_m$", "Dimensionner un frein à disque de rayon moyen R_m."),
    ("Préhension par pince", r"$2\cdot f_0\cdot F_{\mathrm{serrage}}\geq m\cdot g$", "Calculer l'effort minimal de serrage pour retenir une charge verticale."),
    ("Charge linéique équivalente", r"$F=q\cdot L$", "Remplacer une charge répartie q en N/m par une force au milieu de la portée L."),
    ("Descente de charge", r"$q=p\cdot e$", "Passer d'une pression de plancher p en N/m² à la charge sur une poutre d'entraxe e."),
    ("Réactions sur deux appuis symétriques", r"$R_A=R_B=\frac{q\cdot L}{2}$", "Poutre uniformément chargée et symétrique sur deux appuis simples."),
    ("Combinaison ELU", r"$P_{\mathrm{ELU}}=1{,}35\,G+1{,}5\,Q$", "Vérification de résistance ou non-rupture avec coefficients de sécurité."),
    ("Combinaison ELS", r"$P_{\mathrm{ELS}}=G+Q$", "Vérification des déformations et de la flèche en service normal."),
]

TRANSLATION = [
    ("Position", r"$x(t)$", "Repérer l'avancement le long de l'axe du mouvement, en mètres."),
    ("Vitesse instantanée", r"$v(t)=\dot{x}=\frac{dx}{dt}$", "Déduire la vitesse de la loi horaire x(t), en m/s."),
    ("Accélération instantanée", r"$a(t)=\dot{v}=\ddot{x}=\frac{dv}{dt}=\frac{d^2x}{dt^2}$", "Calculer l'accélération à partir de v(t) ou x(t), en m/s²."),
    ("MRUV — vitesse", r"$v(t)=a\cdot t+v_0$", "Accélération constante et vitesse à l'instant t."),
    ("MRUV — position", r"$x(t)=\frac{1}{2}a\cdot t^2+v_0\cdot t+x_0$", "Accélération constante et position ou distance en fonction du temps."),
    ("MRUV — sans le temps", r"$v^2-v_0^2=2a(x-x_0)$", "Relier vitesse et déplacement lorsque t n'est ni donné ni demandé."),
    ("Torseur cinématique en translation", r"$\{V\}_A=\left\{\substack{\vec{0}\\ \vec{V}}\right\}_A$", "Mouvement sans rotation propre : Ω = 0 et le torseur est identique en tout point."),
    ("Action mécanique au point d'application", r"$\{T\}_B=\left\{\substack{\vec{R}\\ \vec{0}}\right\}_B$", "Une force ponctuelle appliquée en B a un moment nul en B."),
    ("Action mécanique transportée en A", r"$\{T\}_A=\left\{\substack{\vec{R}\\ \overrightarrow{AB}\wedge\vec{R}}\right\}_A$", "Transporter la force de son point d'application B vers un point A."),
    ("Torseur cinétique en G", r"$\{K\}_G=\left\{\substack{m\vec{V}\\ \vec{0}}\right\}_G$", "Exprimer la quantité de mouvement au centre de gravité."),
    ("Torseur cinétique transporté en A", r"$\{K\}_A=\left\{\substack{m\vec{V}\\ \overrightarrow{AG}\wedge(m\vec{V})}\right\}_A$", "Calculer le moment cinétique en un point A différent de G."),
    ("Torseur dynamique en G", r"$\{D\}_G=\left\{\substack{m\vec{a}\\ \vec{0}}\right\}_G$", "Poser le second membre du PFD au centre de gravité."),
    ("Torseur dynamique transporté en A", r"$\{D\}_A=\left\{\substack{m\vec{a}\\ \overrightarrow{AG}\wedge(m\vec{a})}\right\}_A$", "Le moment dynamique en A n'est pas nul lorsque A ≠ G."),
    ("Frottement visqueux", r"$F_v=c\cdot v$", "Amortissement proportionnel à la vitesse."),
    ("Traînée aérodynamique", r"$F_a=\frac{1}{2}\rho S C_x v^2$", "Résistance d'un fluide pour une vitesse notable, avec ρ, S et C_x."),
    ("Les 3 équations du PFS (plan)", r"$\sum\vec{F}_{\mathrm{ext}}=\vec{0},\ \sum\vec{M}_{A,\mathrm{ext}}=\vec{0}\quad\Longleftrightarrow\quad \sum X_i=0,\ \sum Y_i=0,\ \sum M_{A,i}=0$", "Solide immobile ou à vitesse constante ; écrire les trois équations du plan et vérifier les efforts dans les liaisons."),
    ("PFD — résultante", r"$\sum\vec{F}_{\mathrm{ext}}=m\vec{a}\ \Rightarrow\ \sum F_x=m\,a$", "Démarrage, freinage ou régime transitoire avec a ≠ 0."),
    ("PFD — moment en G", r"$\sum\vec{M}_{G,\mathrm{ext}}=\vec{0}$", "Écrire le moment dynamique au centre de gravité."),
    ("PFD — moment en A", r"$\sum\vec{M}_{A,\mathrm{ext}}=\overrightarrow{AG}\wedge(m\vec{a})$", "Écrire le moment dynamique en un point A différent de G."),
    ("Ascenseur — cabine", r"$T-m_c g=m_c a$", "Cabine montant avec accélération a ; isoler la cabine."),
    ("Ascenseur — contrepoids", r"$m_{cp}g-T=m_{cp}a$", "Contrepoids descendant avec la même accélération a."),
    ("Principe de d'Alembert", r"$\sum\{T_{\mathrm{ext}\to S}\}+\{T_{\mathrm{inertie}}\}=\left\{\substack{\vec{0}\\ \vec{0}}\right\}$", "Ramener un problème dynamique à un équilibre avec la force fictive −m a_G."),
    ("Énergie cinétique de translation", r"$E_c=\frac{1}{2}mv^2$", "Bilan énergétique ou vitesse atteinte sans passer par le temps."),
    ("Puissance de translation", r"$P=F\cdot v$", "Dimensionner l'effort propulsif à une vitesse donnée."),
    ("Travail de translation", r"$W=F\cdot d$", "Calculer l'énergie fournie sur un déplacement d."),
]

ROTATION = [
    ("Angle", r"$\theta(t)$", "Repérer la position angulaire autour d'un axe, en radians."),
    ("Vitesse angulaire", r"$\omega(t)=\dot{\theta}=\frac{d\theta}{dt}=\frac{2\pi N}{60}$", "Dériver θ(t) ou convertir une fréquence N en tr/min en rad/s."),
    ("Accélération angulaire", r"$\alpha(t)=\dot{\omega}=\ddot{\theta}=\frac{d\omega}{dt}$", "Mesurer la variation de la vitesse de rotation, en rad/s²."),
    ("MCUV — vitesse angulaire", r"$\omega(t)=\alpha\cdot t+\omega_0$", "Accélération angulaire constante."),
    ("MCUV — angle", r"$\theta(t)=\frac{1}{2}\alpha\cdot t^2+\omega_0\cdot t+\theta_0$", "Angle balayé sous accélération angulaire constante."),
    ("MCUV — sans le temps", r"$\omega^2-\omega_0^2=2\alpha(\theta-\theta_0)$", "Relier vitesse angulaire et angle sans utiliser t."),
    ("Vitesse d'un point M", r"$\vec{V}_M=\vec{\Omega}\wedge\overrightarrow{OM},\qquad v_M=R\omega$", "Vitesse périphérique d'un point à distance R de l'axe."),
    ("Accélération d'un point M", r"$\vec{a}_M=\vec{\alpha}\wedge\overrightarrow{OM}+\vec{\Omega}\wedge(\vec{\Omega}\wedge\overrightarrow{OM})$", "Séparer les composantes tangentielle et centripète."),
    ("Accélération tangentielle", r"$a_t=R\alpha=r\dot{\omega}$", "Composante tangentielle due à la variation de ω, avec R ou r distance à l'axe."),
    ("Accélération normale", r"$a_n=R\omega^2$", "Composante centripète dirigée vers l'axe."),
    ("Torseur cinématique en O", r"$\{V\}_O=\left\{\substack{\omega\vec{u}\\ \vec{0}}\right\}_O$", "Rotation pure autour de l'axe fixe en un point O de cet axe."),
    ("Torseur cinématique en A", r"$\{V\}_A=\left\{\substack{\omega\vec{u}\\ \omega\vec{u}\wedge\overrightarrow{OA}}\right\}_A$", "Décrire la rotation et la vitesse en un point A."),
    ("Action mécanique en O", r"$\{T\}_O=\left\{\substack{\vec{R}\\ C\vec{u}+\vec{M}_{O,\perp}}\right\}_O$", "Regrouper les efforts radiaux, axiaux et le couple autour de l'axe."),
    ("Action mécanique transportée en A", r"$\{T\}_A=\left\{\substack{\vec{R}\\ \vec{M}_O+\overrightarrow{AO}\wedge\vec{R}}\right\}_A$", "Transporter le torseur d'action de O vers A."),
    ("Torseur cinétique en O si G est sur l'axe", r"$\{K\}_O=\left\{\substack{\vec{0}\\ J_\Delta\omega\vec{u}}\right\}_O$", "Rotation avec centre de gravité sur l'axe."),
    ("Torseur cinétique général en G", r"$\{K\}_G=\left\{\substack{m\vec{V}_G\\ J_G\omega\vec{u}}\right\}_G$", "Cas général avec quantité de mouvement et moment cinétique en G."),
    ("Torseur dynamique en O si G est sur l'axe", r"$\{D\}_O=\left\{\substack{\vec{0}\\ J_\Delta\alpha\vec{u}}\right\}_O$", "Rotation avec centre de gravité sur l'axe."),
    ("Torseur dynamique général en G", r"$\{D\}_G=\left\{\substack{m\vec{a}_G\\ J_G\alpha\vec{u}}\right\}_G$", "Cas général pour poser l'inertie de rotation en G."),
    ("Torseur dynamique transporté en A", r"$\{D\}_A=\left\{\substack{m\vec{a}_G\\ J_G\alpha\vec{u}+\overrightarrow{AG}\wedge(m\vec{a}_G)}\right\}_A$", "Ajouter le transport du moment lorsque A ≠ G."),
    ("Moment d'inertie et expressions usuelles", r"$J=\sum m_i r_i^2\qquad J_{\mathrm{disque}}=\frac{1}{2}mR^2\qquad J_{\mathrm{anneau}}=mR^2$", "Quantifier la résistance à l'accélération angulaire pour un système, un disque ou un anneau."),
    ("Rapport de réduction", r"$k=\frac{\omega_{\mathrm{sortie}}}{\omega_{\mathrm{moteur}}}\ \Rightarrow\ \omega_{\mathrm{sortie}}=k\,\omega_m$", "Relier les vitesses d'entrée et de sortie d'un réducteur."),
    ("Inertie équivalente à l'arbre moteur", r"$J_{\mathrm{éq}}=J_{\mathrm{moteur}}+\frac{J_{\mathrm{charge}}}{k^2}+m(Rk)^2$", "Ramener toute la chaîne cinématique sur l'axe moteur."),
    ("Couple résistant équivalent", r"$C_{r,\mathrm{éq}}=\frac{k\,C_{r,\mathrm{charge}}}{\eta}$", "Tenir compte du rapport de réduction et du rendement η."),
    ("Caractéristique d'un moteur CC", r"$C_m(\omega)=C_0\left(1-\frac{\omega}{\omega_0}\right)$", "Simuler la dynamique d'un moteur à courant continu."),
    ("PFS en rotation", r"$\sum C_{\Delta,\mathrm{ext}}=0,\qquad \sum\vec{F}_{\mathrm{ext}}=\vec{0}$", "Équilibre ou rotation uniforme avec α = 0."),
    ("PFD en rotation", r"$\sum M_{\Delta,\mathrm{ext}}=J_\Delta\alpha\ \Rightarrow\ C_m-C_r=J\alpha$", "Phases d'accélération ou de freinage ; la résultante suit le PFD de translation."),
    ("Équation unifiée à l'arbre moteur", r"$J_{\mathrm{éq}}\alpha_m=C_m-C_{r,\mathrm{éq}}\ \Rightarrow\ C_m=J_{\mathrm{éq}}\alpha+C_{r,\mathrm{éq}}$", "Dimensionner le couple moteur pour un mouvement imposé ou prédire le mouvement pour un effort imposé."),
    ("Effort imposé en rotation", r"$J\frac{d\omega}{dt}=C_m(\omega)-C_r(\omega)$", "Prédire ω(t) lorsque les couples dépendent de la vitesse."),
    ("Énergie cinétique de rotation", r"$E_c=\frac{1}{2}J_\Delta\omega^2$", "Bilan énergétique d'un volant d'inertie ou d'un rotor."),
    ("Puissance rotative", r"$P=C\cdot\omega$", "Vérifier la puissance mécanique transmise."),
    ("Travail rotatif", r"$W=C\cdot\theta$", "Calculer l'énergie fournie sur un angle θ."),
]

CARTESIEN = [
    ("Position cartésienne", r"$\overrightarrow{OM}=x\vec{i}+y\vec{j}+z\vec{k}$", "Décrire la position dans la base (x, y, z)."),
    ("Vitesse cartésienne", r"$\vec{V}_M=\dot{x}\vec{i}+\dot{y}\vec{j}+\dot{z}\vec{k}$", "Dériver chaque composante de la position."),
    ("Accélération cartésienne", r"$\vec{a}_M=\ddot{x}\vec{i}+\ddot{y}\vec{j}+\ddot{z}\vec{k}$", "Dériver chaque composante de la vitesse."),
    ("Produit vectoriel de la base", r"$\vec{i}\wedge\vec{j}=\vec{k},\quad \vec{j}\wedge\vec{k}=\vec{i},\quad \vec{k}\wedge\vec{i}=\vec{j}\qquad \vec{a}\wedge\vec{b}=-\vec{b}\wedge\vec{a}$", "Calculer les produits vectoriels ; la permutation est circulaire et antisymétrique."),
    ("Vecteur rotation cartésien", r"$\vec{\Omega}=\Omega_x\vec{i}+\Omega_y\vec{j}+\Omega_z\vec{k}$", "Exprimer la rotation selon les trois axes."),
    ("Vitesse en A en base cartésienne", r"$\vec{V}_A=V_{Ax}\vec{i}+V_{Ay}\vec{j}+V_{Az}\vec{k}$", "Écrire les trois composantes de la vitesse en A."),
    ("Torseur d'action en base cartésienne", r"$\{T\}_A=\left\{\substack{X,\ L_A\\ Y,\ M_A\\ Z,\ N_A}\right\}_{(\vec{e}_x,\vec{e}_y,\vec{e}_z)}$", "Regrouper résultante et moments selon les trois axes."),
    ("Quantité de mouvement cartésienne", r"$\vec{p}=m\dot{x}_G\vec{i}+m\dot{y}_G\vec{j}+m\dot{z}_G\vec{k}$", "Exprimer la quantité de mouvement du centre de gravité."),
    ("Moment cinétique cartésien", r"$\vec{\sigma}_A=\sigma_{Ax}\vec{i}+\sigma_{Ay}\vec{j}+\sigma_{Az}\vec{k}$", "Exprimer les trois composantes du moment cinétique en A."),
    ("Force dynamique cartésienne", r"$m\vec{a}_G=m\ddot{x}_G\vec{i}+m\ddot{y}_G\vec{j}+m\ddot{z}_G\vec{k}$", "Poser la résultante dynamique selon les trois axes."),
    ("Moment dynamique cartésien", r"$\vec{\delta}_G=J_{Gx}\ddot{\theta}_x\vec{i}+J_{Gy}\ddot{\theta}_y\vec{j}+J_{Gz}\ddot{\theta}_z\vec{k}$", "Exprimer le moment dynamique en G dans la base cartésienne."),
]

POLAIRE = [
    ("Dérivation des bases mobiles", r"$\frac{d\vec{e}_r}{dt}=\dot{\theta}\vec{e}_\theta,\qquad \frac{d\vec{e}_\theta}{dt}=-\dot{\theta}\vec{e}_r$", "Dériver les vecteurs de base qui tournent avec θ(t)."),
    ("Position polaire ou cylindrique", r"$\overrightarrow{OM}=r\vec{e}_r+z\vec{k}$", "Décrire une position avec rayon, angle et coordonnée z."),
    ("Vitesse polaire ou cylindrique", r"$\vec{V}_M=\dot{r}\vec{e}_r+r\dot{\theta}\vec{e}_\theta+\dot{z}\vec{k}$", "Séparer les composantes radiale, tangentielle et axiale."),
    ("Accélération polaire ou cylindrique", r"$\vec{a}_M=(\ddot{r}-r\dot{\theta}^2)\vec{e}_r+(r\ddot{\theta}+2\dot{r}\dot{\theta})\vec{e}_\theta+\ddot{z}\vec{k}$", "Calculer l'accélération avec les termes centripète et de Coriolis."),
    ("Polaire vers cartésien", r"$x=r\cos\theta,\qquad y=r\sin\theta$", "Convertir un point polaire en coordonnées cartésiennes."),
    ("Cartésien vers polaire", r"$r=\sqrt{x^2+y^2},\qquad \theta=\arctan(y/x)$", "Retrouver le rayon et l'angle depuis x et y."),
    ("Base er en cartésien", r"$\vec{e}_r=\cos\theta\,\vec{i}+\sin\theta\,\vec{j}$", "Exprimer le vecteur radial dans la base fixe."),
    ("Base eθ en cartésien", r"$\vec{e}_\theta=-\sin\theta\,\vec{i}+\cos\theta\,\vec{j}$", "Exprimer le vecteur tangent dans la base fixe."),
    ("Vecteur rotation polaire", r"$\vec{\Omega}=\dot{\theta}\vec{k}$", "Décrire la rotation autour de l'axe z."),
    ("Torseur d'action en base polaire", r"$\{T\}_A=\left\{\substack{R_r,\ M_{Ar}\\ R_\theta,\ M_{A\theta}\\ R_z,\ M_{Az}}\right\}_{(\vec{e}_r,\vec{e}_\theta,\vec{e}_z)}$", "Regrouper les efforts et moments dans la base mobile."),
    ("Quantité de mouvement polaire", r"$\vec{p}=m\dot{r}_G\vec{e}_r+m r_G\dot{\theta}_G\vec{e}_\theta$", "Exprimer la quantité de mouvement en G dans la base polaire."),
    ("Moment cinétique polaire", r"$\vec{\sigma}_G=J_G\dot{\theta}\vec{k}$", "Exprimer le moment cinétique autour de l'axe."),
    ("Force dynamique polaire", r"$m\vec{a}_G=m(\ddot{r}_G-r_G\dot{\theta}_G^2)\vec{e}_r+m(r_G\ddot{\theta}_G+2\dot{r}_G\dot{\theta}_G)\vec{e}_\theta$", "Poser la résultante dynamique avec les termes radiaux et tangentiels."),
    ("Moment dynamique polaire", r"$\vec{\delta}_G=J_G\ddot{\theta}\vec{k}$", "Exprimer le moment dynamique autour de l'axe."),
]

COUPLAGE = [
    ("Couple au tambour ou à la roue", r"$C=F\cdot R$", "Convertir une force tangentielle en couple ; les liens v=Rω et a_t=Rα sont donnés en 2.1."),
    ("Vis-écrou", r"$v=p\cdot\frac{N}{60}$", "Transformer une rotation en avance axiale pour un pas p en m/tour."),
    ("Inertie équivalente d'un tambour", r"$J_{\mathrm{éq}}=J_m+mR^2$", "Cas particulier d'une masse m fixée au rayon R de l'arbre moteur."),
    ("Nombre d'inconnues d'une liaison", r"$N_{\mathrm{inc}}=\mathrm{DDL}_{\mathrm{totaux}}-\mathrm{DDL}_{\mathrm{restants}}$", "Dresser le torseur d'une liaison ; 3 inconnues en 2D et 6 en 3D."),
    ("Test d'isostaticité", r"$N_{\mathrm{inc}}=N_{\mathrm{eq}}\ \mathrm{isostatique},\quad N_{\mathrm{inc}}>N_{\mathrm{eq}}\ \mathrm{hyperstatique},\quad N_{\mathrm{inc}}<N_{\mathrm{eq}}\ \mathrm{hypostatique}$", "Comparer les inconnues aux équations scalaires disponibles."),
]

TRANSPORT_TORSEURS = [
    ("Transport du torseur cinématique", r"$\vec{V}_B=\vec{V}_A+\vec{\Omega}\wedge\overrightarrow{AB}$", "Changer le point d'expression du torseur cinématique."),
    ("Transport du moment cinétique", r"$\vec{\sigma}_B=\vec{\sigma}_A+\overrightarrow{BA}\wedge\vec{p}$", "Changer le point du moment cinétique en conservant la résultante p."),
    ("Transport du moment dynamique", r"$\vec{\delta}_B=\vec{\delta}_A+\overrightarrow{BA}\wedge(m\vec{a}_G)$", "Changer le point du moment dynamique en conservant m a_G."),
]

INDEX_ROWS = [
    ("Moments et couples", "Bras de levier, composantes, transport", "0.1"),
    ("Pesanteur et fluides", "Poids, centre de gravité, pression", "0.2"),
    ("Coulomb", "Adhérence, glissement, plan incliné, frein, pince", "0.3"),
    ("Structures", "Charge linéique, ELU et ELS", "0.4"),
    ("MRUV", "Vitesse, position et relation sans le temps", "1.1"),
    ("Torseurs en translation", "Cinématique, action, cinétique, dynamique", "1.2"),
    ("PFS / PFD", "Équilibre ou mouvement accéléré", "1.4 et 2.4"),
    ("d'Alembert", "Ramener la dynamique à un équilibre", "1.4"),
    ("MCUV", "Vitesse angulaire, angle et relation sans le temps", "2.1"),
    ("Rotation et points M", "Vitesse, accélération tangentielle et normale", "2.1"),
    ("Torseurs en rotation", "Axe fixe et transport en A", "2.2"),
    ("Réducteur et moteur", "Inertie équivalente, couple équivalent, moteur CC", "2.3"),
    ("Bases cartésienne et polaire", "Conversions, vitesse et accélération", "3 et 4"),
    ("Pont translation / rotation", "Tambour, roue, vis-écrou", "5"),
    ("Liaisons", "Inconnues et isostaticité", "5"),
    ("Énergétique", "Énergie, puissance et travail", "1.5 et 2.5"),
]

CATEGORY_INDEX_ROWS = [
    ("Catégorie 1 · Moments, couples et torseurs", "Formules 1 à 5", "0 · Bases communes"),
    ("Catégorie 2 · Pesanteur et actions réparties", "Formules 6 à 8", "0 · Bases communes"),
    ("Catégorie 3 · Principe Fondamental de la Statique", "Formules 9 à 10", "1.4 · PFS, PFD et d'Alembert"),
    ("Catégorie 4 · Frottement et loi de Coulomb", "Formules 11 à 17", "0 · Bases communes"),
    ("Catégorie 5 · Charges sur les structures", "Formules 18 à 22", "0 · Bases communes"),
]


def draw_header(c):
    c.setFont("Inter", BODY)
    c.setFillColor(GRAY)
    c.drawString(ML, PAGE_H - 22, HEADER)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.55)
    c.line(ML, PAGE_H - 35, PAGE_W - MR, PAGE_H - 35)


class RecueilRenderer(BC.CaoRenderer):
    def start_page(self, first=False):
        if self.page_no:
            self.footer()
            self.c.showPage()
        self.page_no += 1
        draw_header(self.c)
        self.y = PAGE_H - 56

    def footer(self):
        self.c.setFont("Inter", BODY)
        self.c.setFillColor(GRAY_LIGHT)
        self.c.drawCentredString(PAGE_W / 2, 28, str(self.page_no))

    def band(self, title):
        lines = wrap_text(title, "Inter-Bold", BODY, CW - 28)
        height = len(lines) * LEAD + 14
        if self.y - (height + 50) < BOTTOM:
            self.start_page()
        c = self.c
        c.setFillColor(TEAL)
        c.rect(ML, self.y - height, CW, height, fill=1, stroke=0)
        c.setFillColor(GOLD)
        c.rect(ML, self.y - height, 5, height, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Inter-Bold", BODY)
        y = self.y - 12
        for line in lines:
            c.drawString(ML + 14, y, line)
            y -= LEAD
        self.y -= height + 8

    def note(self, label, text, kind):
        lines = wrap_text(text, "Inter", BODY, CW - 24)
        height = len(lines) * LEAD + 20
        if self.y - height < BOTTOM:
            self.start_page()
        top = self.y
        c = self.c
        c.setFillColor(NOTE_BG)
        c.setStrokeColor(colors.HexColor("#D5E4E0"))
        c.setLineWidth(0.55)
        c.roundRect(ML, top - height, CW, height, 4, fill=1, stroke=1)
        c.setFillColor(TEAL)
        c.setFont("Inter-Bold", BODY)
        c.drawString(ML + 9, top - 12, label)
        c.setFillColor(INK)
        c.setFont("Inter", BODY)
        y = top - 12
        for line in lines:
            y -= LEAD
            c.drawString(ML + 9, y, line)
        self.y = top - height - 8


def cover(r):
    c = r.c
    r.page_no = 1
    c.setFillColor(TEAL_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, 0, 12, PAGE_H, fill=1, stroke=0)
    c.setFillColor(TEAL_MID)
    c.rect(519, 0, PAGE_W - 519, PAGE_H, fill=1, stroke=0)
    c.setFont("Inter-Bold", BODY)
    c.setFillColor(GOLD)
    c.drawString(ML, PAGE_H - 80, "DOCUMENT TECHNIQUE")
    c.setFillColor(WHITE)
    c.drawString(ML, PAGE_H - 110, "FORMULAIRE DE MÉCANIQUE")
    c.setFillColor(GOLD)
    c.drawString(ML, PAGE_H - 130, "Formulaire d'ingénierie")
    c.setFillColor(LIGHT_RL)
    c.drawString(ML, PAGE_H - 155, "Translation · rotation · torseurs · liaisons")
    c.drawString(ML, PAGE_H - 175, "Codes, formules, définitions, tableaux et cas d'usage")
    c.showPage()
    r.page_no = 2
    draw_header(c)
    r.y = PAGE_H - 56

def carte(r, titre, tex, quand):
    key = "".join(tex.split())
    if key in FORMULA_SEEN:
        raise ValueError(f"Formule dupliquée : {titre} / {FORMULA_SEEN[key]}")
    name = f"fm_{len(FORMULA_SEEN) + 1:03d}"
    FORMULA_SEEN[key] = titre
    image = BC.formula_image(tex, name)
    width, height = BC.formula_size(image, CW - 48)
    title_lines = wrap_text(titre, "Inter-SemiBold", BODY, CW - 24)
    use_lines = wrap_text("Quand l'utiliser : " + quand, "Inter", BODY, CW - 24)
    title_height = len(title_lines) * (LEAD + 2)
    use_height = len(use_lines) * LEAD
    card_height = title_height + height + use_height + 28
    if r.y - card_height < BOTTOM:
        r.start_page()
    top = r.y
    c = r.c
    c.setFillColor(CARD_BG)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(0.55)
    c.rect(ML, top - card_height, CW, card_height, fill=1, stroke=1)
    y = top - 8
    c.setFillColor(INK)
    c.setFont("Inter-SemiBold", BODY)
    for line in title_lines:
        y -= LEAD + 2
        c.drawString(ML + 10, y, line)
    y -= 8
    formula_bottom = y - height
    c.drawImage(image, ML + (CW - width) / 2, formula_bottom, width=width, height=height)
    y = formula_bottom - 6
    c.setFillColor(INK)
    c.setFont("Inter", BODY)
    for line in use_lines:
        y -= LEAD
        c.drawString(ML + 10, y, line)
    r.y = top - card_height - 7


def texte_regle(r, titre, texte):
    r.note(titre, texte, "astuce")


def section(r, titre, items):
    r.band(titre)
    for item in items:
        if item[0] == "regle":
            texte_regle(r, item[1], item[2])
        else:
            titre_formule, tex, quand = item
            carte(r, titre_formule, tex, quand)


def sous_section(r, titre):
    if r.y - BOTTOM < 240:
        r.start_page()
    BC.etape(r, None, titre, [])


def partie(r, titre):
    if r.y - BOTTOM < 360:
        r.start_page()
    r.band(titre)


def build():
    r = RecueilRenderer(OUT)
    r.c.setTitle("Formulaire de mécanique")
    r.c.setAuthor("Recueil technique")
    cover(r)
    r.paragraph("Cours consolidé dans l'ordre, sans expressions dupliquées. Chaque carte donne la formule, son titre et le cas où l'utiliser. Le tableau final est un index de révision : les expressions ne sont pas répétées.", color=GRAY, space_after=10)

    section(r, "0 · BASES COMMUNES — ACTIONS, PESANTEUR, FROTTEMENT ET STRUCTURES", BASES)
    texte_regle(r, "Conseil méthodologique", "Identifier la grandeur demandée, vérifier les unités (m, N, kg, Pa) et utiliser le moment par composantes pour un bras de levier oblique.")
    partie(r, "1 · TRANSLATION RECTILIGNE")
    sous_section(r, "1.1 · Cinématique et MRUV")
    for item in TRANSLATION[:6]:
        carte(r, *item)
    sous_section(r, "1.2 · Les quatre torseurs")
    for item in TRANSLATION[6:13]:
        carte(r, *item)
    sous_section(r, "1.3 · Résistances à l'avancement")
    for item in TRANSLATION[13:15]:
        carte(r, *item)
    sous_section(r, "1.4 · PFS, PFD et d'Alembert")
    for item in TRANSLATION[15:22]:
        carte(r, *item)
    texte_regle(r, "Règle du « solide à 2 forces »", "Si le poids est négligeable et que seulement deux forces agissent, elles sont opposées, de même norme et portées par la droite reliant leurs deux points d'application.")
    texte_regle(r, "Règle des trois forces", "Trois forces coplanaires en équilibre sont concourantes ou parallèles.")
    texte_regle(r, "Méthode d'isolement", "Tracer la frontière, lister les actions extérieures, orienter l'axe, projeter puis résoudre.")
    sous_section(r, "1.5 · Énergétique de translation")
    for item in TRANSLATION[22:25]:
        carte(r, *item)

    partie(r, "2 · ROTATION AUTOUR D'UN AXE FIXE")
    sous_section(r, "2.1 · Cinématique et MCUV")
    for item in ROTATION[:10]:
        carte(r, *item)
    sous_section(r, "2.2 · Les quatre torseurs")
    for item in ROTATION[10:19]:
        carte(r, *item)
    sous_section(r, "2.3 · Inertie, réduction et moteur")
    for item in ROTATION[19:24]:
        carte(r, *item)
    sous_section(r, "2.4 · PFS et PFD")
    for item in ROTATION[24:28]:
        carte(r, *item)
    sous_section(r, "2.5 · Énergétique de rotation")
    for item in ROTATION[28:31]:
        carte(r, *item)

    partie(r, "3 · BASE CARTÉSIENNE (x, y, z)")
    sous_section(r, "3.1 · Cinématique et produit vectoriel")
    for item in CARTESIEN[:4]:
        carte(r, *item)
    sous_section(r, "3.2 · Torseurs en base cartésienne")
    for item in CARTESIEN[4:]:
        carte(r, *item)

    partie(r, "4 · BASE POLAIRE / CYLINDRIQUE (r, θ, z)")
    sous_section(r, "4.1 · Cinématique et conversions")
    for item in POLAIRE[:8]:
        carte(r, *item)
    sous_section(r, "4.2 · Torseurs en base polaire")
    for item in POLAIRE[8:]:
        carte(r, *item)

    partie(r, "5 · PONT TRANSLATION ↔ ROTATION, LIAISONS ET ISOSTATICITÉ")
    for item in COUPLAGE:
        carte(r, *item)

    partie(r, "6 · RÉCAPITULATIF DES QUATRE TORSEURS")
    r.paragraph("Les résultats et les transports sont à distinguer : la ligne du haut ne change pas de point, seule la ligne du bas est transportée.", color=GRAY)
    for item in TRANSPORT_TORSEURS:
        carte(r, *item)
    r.table([
        ("Cinématique {V}", "Ω en haut ; V_A en bas", "Transport vectoriel ci-dessus", "2.1 et 3.2"),
        ("Action mécanique {T}", "R en haut ; M_A en bas", "Transport du moment en 0.1", "0.1, 1.2 et 2.2"),
        ("Cinétique {K}", "p = mV_G en haut ; σ_A en bas", "Transport vectoriel ci-dessus", "1.2, 2.2 et 3.2"),
        ("Dynamique {D}", "m a_G en haut ; δ_A en bas", "Transport vectoriel ci-dessus", "1.2, 2.2 et 3.2"),
    ], ["Torseur", "Contenu", "Changement de point", "Sections"], widths=[CW * 0.22, CW * 0.28, CW * 0.32, CW * 0.18])

    partie(r, "7 · TABLEAU RÉCAPITULATIF DES FORMULES ESSENTIELLES")
    r.paragraph("Index de révision : chaque expression est écrite une seule fois dans les cartes précédentes.", color=GRAY)
    r.table(INDEX_ROWS, ["Famille de formules", "À retenir", "Section"])
    texte_regle(r, "Priorité au centre de gravité G", "Calculer d'abord m a_G et le moment dynamique en G, puis transporter si nécessaire.")
    texte_regle(r, "Invariance de la résultante", "La résultante d'un torseur ne change jamais lorsque le point d'expression change.")
    partie(r, "8 · INDEX DES CATÉGORIES 1 À 5")
    r.paragraph("Les 22 formules de la liste demandée sont toutes représentées dans le formulaire, sans expression dupliquée.", color=GRAY)
    r.table(CATEGORY_INDEX_ROWS, ["Catégorie", "Formules", "Emplacement"])
    r.finish()
    return r.page_no, len(FORMULA_SEEN)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pages, formulas = build()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {pages}")
    print(f"Formules uniques : {formulas}")


if __name__ == "__main__":
    main()
