#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fiche « Mécanique du point » : repères cartésien et polaire.

Meme charte que les autres fiches du depot (polices Inter, palette teal/or,
corps de texte et formules a 8 pt). Chaque formule apparaît une seule fois,
avec ses exemples numeriques a leur place ; les derivations sont detaillees
sans repetition.

Usage :
    python3 pdfgen/build_mecanique_point.py

Sortie personnalisable avec :
    MEC_OUT=/chemin/Mecanique_du_point.pdf
"""
import os
from pathlib import Path

from reportlab.lib import colors

import build_sources_veille as _bv
import build_chapitre_cao as BC
from build_sources_veille import (wrap_text, ML, MR, CW, PAGE_W, PAGE_H, BOTTOM,
                                  TEAL_DARK, TEAL, GOLD, GOLD_BG, INK, GRAY, WHITE, HERE)

_bv.HEADER = "Mécanique du point — repères cartésien et polaire"

OUT = Path(os.environ.get("MEC_OUT", HERE / "Mecanique_du_point.pdf"))
LIGHT_RL = colors.HexColor("#D7E7E5")


def cover(r):
    c = r.c
    r.page_no = 1
    c.setFillColor(TEAL_DARK)
    c.rect(0, PAGE_H - 150, PAGE_W, 150, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(ML, PAGE_H - 52, 74, 4, fill=1, stroke=0)
    c.setFont("Inter-SemiBold", 12)
    c.setFillColor(GOLD)
    c.drawString(ML, PAGE_H - 74, "SCIENCES DE L'INGÉNIEUR · COURS COMPLET")
    c.setFont("Inter-Bold", 21)
    c.setFillColor(WHITE)
    c.drawString(ML, PAGE_H - 104, "MÉCANIQUE DU POINT")
    c.setFont("Inter-SemiBold", 12)
    c.setFillColor(LIGHT_RL)
    c.drawString(ML, PAGE_H - 130, "Repères cartésien et polaire · dérivations et exemples")
    r.y = PAGE_H - 172


def sous_section(r, titre):
    BC.etape(r, None, titre, [])


def texte(r, s, color=INK, font="Inter", space_after=4):
    r.paragraph(s, font=font, color=color, space_after=space_after)


def formule(r, tex, name):
    BC.draw_formula(r, tex, name)


def exemple(r, titre, lignes):
    BC.etape(r, None, "Exemple — " + titre, lignes)


def build_partie1(r):
    r.band("PARTIE 1 · LE REPÈRE CARTÉSIEN (PLAN OXY)")
    sous_section(r, "1.1 · Vecteur position")
    texte(r, "Les vecteurs e_x et e_y sont fixes : leurs dérivées par rapport au temps sont nulles "
             "(d e_x/dt = 0 et d e_y/dt = 0).")
    formule(r, r"$\frac{d\vec{e_x}}{dt}=\vec{0} \qquad \frac{d\vec{e_y}}{dt}=\vec{0}$", "mp1_base_fixe")
    formule(r, r"$\vec{OM}(t) = x(t)\,\vec{e_x} + y(t)\,\vec{e_y}$", "mp1_position")
    exemple(r, "Position à t = 1 s", ["On prend x(t) = 3t² + 2 et y(t) = 5t − 1. À t = 1 s :"])
    formule(r, r"$x(1) = 3(1)^2 + 2 = 5\ \mathrm{m} \qquad y(1) = 5(1) - 1 = 4\ \mathrm{m}$", "mp1_ex_pos")
    formule(r, r"$\vec{OM}(1) = 5\,\vec{e_x} + 4\,\vec{e_y}\ \mathrm{m}$", "mp1_ex_om")

    sous_section(r, "1.2 · Vecteur vitesse (dérivation étape par étape)")
    texte(r, "On dérive le vecteur position, puis on utilise la linéarité de la dérivation :")
    formule(r, r"$\vec{v}(t) = \frac{d\vec{OM}}{dt} = \frac{d}{dt}[x(t)\vec{e_x} + y(t)\vec{e_y}]$", "mp1_vit_etape1")
    formule(r, r"$\vec{v}(t) = \frac{d}{dt}[x(t)\vec{e_x}] + \frac{d}{dt}[y(t)\vec{e_y}]$", "mp1_vit_etape2")
    texte(r, "Comme e_x et e_y sont constants, la règle (k u)' = k' u + k u' donne :")
    formule(r, r"$\vec{v}(t) = \dot{x}(t)\,\vec{e_x} + \dot{y}(t)\,\vec{e_y}$", "mp1_vitesse")
    exemple(r, "Vitesse à t = 2 s", [
        "On dérive chaque composante de x(t) = 3t² + 2 et y(t) = 5t − 1.",
        "À t = 2 s :",
    ])
    formule(r, r"$\dot{x}(t)=\frac{d}{dt}(3t^2+2)=3\times2t+0=6t$", "mp1_ex_dx")
    formule(r, r"$\dot{y}(t)=\frac{d}{dt}(5t-1)=5-0=5$", "mp1_ex_dy")
    formule(r, r"$\dot{x}(2) = 12\ \mathrm{m/s} \qquad \dot{y}(2) = 5\ \mathrm{m/s}$", "mp1_ex_vit")
    formule(r, r"$\vec{v}(2) = 12\,\vec{e_x} + 5\,\vec{e_y}\ \mathrm{m/s}$", "mp1_ex_v")
    texte(r, "Norme de la vitesse :")
    formule(r, r"$v = \sqrt{\dot{x}^2 + \dot{y}^2} = \sqrt{12^2 + 5^2} = \sqrt{144 + 25}$", "mp1_norme")
    formule(r, r"$\sqrt{144 + 25} = \sqrt{169} = 13\ \mathrm{m/s}$", "mp1_norme_resultat")

    sous_section(r, "1.3 · Vecteur accélération (dérivation étape par étape)")
    texte(r, "On dérive la vitesse, puis on utilise à nouveau la linéarité et la constance de la base :")
    formule(r, r"$\vec{a}(t) = \frac{d\vec{v}}{dt} = \frac{d}{dt}[\dot{x}(t)\vec{e_x} + \dot{y}(t)\vec{e_y}]$", "mp1_acc_etape1")
    formule(r, r"$\vec{a}(t) = \frac{d}{dt}[\dot{x}(t)\vec{e_x}] + \frac{d}{dt}[\dot{y}(t)\vec{e_y}]$", "mp1_acc_etape2")
    formule(r, r"$\vec{a}(t) = \ddot{x}(t)\,\vec{e_x} + \ddot{y}(t)\,\vec{e_y}$", "mp1_acc")
    exemple(r, "Accélération", ["Avec ẋ(t) = 6t et ẏ(t) = 5, on dérive encore :"])
    formule(r, r"$\ddot{x}(t)=\frac{d}{dt}(6t)=6\ \mathrm{m/s^2}$", "mp1_ex_ddx")
    formule(r, r"$\ddot{y}(t)=\frac{d}{dt}(5)=0$", "mp1_ex_ddy")
    formule(r, r"$\vec{a}(t) = 6\,\vec{e_x} + 0\,\vec{e_y} = 6\,\vec{e_x}\ \mathrm{m/s^2}$", "mp1_ex_acc")

    sous_section(r, "1.4 · À retenir en cartésien")
    texte(r, "La base cartésienne étant fixe, les dérivations se font composante par composante : "
             "la vitesse est la dérivée de la position, l'accélération la dérivée de la vitesse.")
    formule(r, r"$\vec{a}=\frac{d^2\vec{OM}}{dt^2}$", "mp1_acc_seconde")


def build_partie2(r):
    r.start_page()
    r.band("PARTIE 2 · LE REPÈRE POLAIRE (PLAN Oθ)")
    sous_section(r, "2.1 · Vecteurs de base qui tournent")
    texte(r, "Contrairement au cartésien, les vecteurs e_r et e_θ tournent avec l'angle θ(t).")
    formule(r, r"$\vec{e_r} = \cos\theta\,\vec{e_x} + \sin\theta\,\vec{e_y}$", "mp2_er_def")
    formule(r, r"$\vec{e_\theta} = -\sin\theta\,\vec{e_x} + \cos\theta\,\vec{e_y}$", "mp2_et_def")
    exemple(r, "1 · Vecteurs à θ = π/4 (45°)", ["À l'instant où θ = π/4 :"])
    formule(r, r"$\vec{e_r} = \frac{\sqrt{2}}{2}\vec{e_x} + \frac{\sqrt{2}}{2}\vec{e_y}$", "mp2_ex_er")
    formule(r, r"$\vec{e_\theta} = -\frac{\sqrt{2}}{2}\vec{e_x} + \frac{\sqrt{2}}{2}\vec{e_y}$", "mp2_ex_et")
    texte(r, "On voit que e_r et e_θ sont perpendiculaires et de longueur 1.")

    exemple(r, "2 · Définition de la fonction θ(t) = 3t", [
        "On dérive l'expression cos(3t) ex + sin(3t) ey.",
    ])
    formule(r, r"$\frac{d}{dt}[\cos(3t)\vec{e_x}+\sin(3t)\vec{e_y}]$", "mp2_ex_er_fonction")
    texte(r, "Dérivation de e_r — étape A : mise en place :")
    formule(r, r"$\frac{d\vec{e_r}}{dt} = \frac{d}{dt}[\cos\theta\,\vec{e_x} + \sin\theta\,\vec{e_y}]$", "mp2_der_er_etapeA")
    texte(r, "Étape B : règle de la chaîne, avec (cos θ)' = −sin θ · θ̇ et (sin θ)' = cos θ · θ̇ :")
    formule(r, r"$\frac{d\vec{e_r}}{dt} = -\sin\theta\,\dot{\theta}\,\vec{e_x} + \cos\theta\,\dot{\theta}\,\vec{e_y}$", "mp2_der_er_etapeB")
    exemple(r, "3 · Dérivée brute avec θ(t) = 3t, à t = π/6", [
        "Alors θ = π/2 (90°) et θ̇ = 3 rad/s, avec sin(π/2) = 1 et cos(π/2) = 0.",
    ])
    formule(r, r"$\frac{d\vec{e_r}}{dt} = -(1)(3)\vec{e_x} + (0)(3)\vec{e_y} = -3\vec{e_x}$", "mp2_ex_er_der")
    texte(r, "Étape C : factorisation par θ̇. On reconnaît entre parenthèses la définition de e_θ :")
    formule(r, r"$\frac{d\vec{e_r}}{dt} = \dot{\theta}(-\sin\theta\,\vec{e_x} + \cos\theta\,\vec{e_y}) = \dot{\theta}\,\vec{e_\theta}$", "mp2_der_er_factor")
    exemple(r, "4 · Vérification de la factorisation", [
        "Reprenons θ̇ = 3 et θ = π/2. On a directement e_θ = −e_x, donc θ̇ e_θ = 3 × (−e_x) = −3 e_x.",
        "Cela correspond exactement au résultat brut de l'exemple 3.",
    ])
    formule(r, r"$\vec{e_\theta}(\pi/2)=-\vec{e_x} \qquad \dot{\theta}\vec{e_\theta}=3(-\vec{e_x})=-3\vec{e_x}$", "mp2_ex_er_verif")
    exemple(r, "Exemple complémentaire : θ(t) = 2t", ["Alors θ̇ = 2 rad/s :"])
    formule(r, r"$\dot{\theta}=2\ \mathrm{rad/s} \qquad \frac{d\vec{e_r}}{dt}=2\vec{e_\theta}$", "mp2_ex_er_2t")

    texte(r, "Dérivation de e_θ — étape D : mise en place :")
    formule(r, r"$\frac{d\vec{e_\theta}}{dt} = \frac{d}{dt}[-\sin\theta\,\vec{e_x} + \cos\theta\,\vec{e_y}]$", "mp2_der_et_etapeD")
    texte(r, "Étape E : règle de la chaîne, avec attention aux signes :")
    formule(r, r"$\frac{d\vec{e_\theta}}{dt} = -\cos\theta\,\dot{\theta}\,\vec{e_x} - \sin\theta\,\dot{\theta}\,\vec{e_y}$", "mp2_der_et_etapeE")
    exemple(r, "5 · Nouvelle fonction θ(t) = 2t²", [
        "À t = 1 s, on a θ = 2 rad et θ̇ = 4t = 4 rad/s.",
    ])
    formule(r, r"$\theta(1)=2\ \mathrm{rad} \qquad \dot{\theta}(1)=4\ \mathrm{rad/s}$", "mp2_ex_et_fonction")
    exemple(r, "6 · Dérivée brute à t = 1 s", ["Avec θ = 2 et θ̇ = 4 :"])
    formule(r, r"$\frac{d\vec{e_\theta}}{dt} = -4\cos(2)\vec{e_x} - 4\sin(2)\vec{e_y}$", "mp2_ex_et_der_brute")
    texte(r, "Étape F : factorisation par −θ̇. On reconnaît la définition de e_r :")
    formule(r, r"$\frac{d\vec{e_\theta}}{dt} = -\dot{\theta}(\cos\theta\,\vec{e_x} + \sin\theta\,\vec{e_y}) = -\dot{\theta}\,\vec{e_r}$", "mp2_der_et_factor")
    exemple(r, "7 · Vérification de la factorisation", [
        "À t = 1 s, e_r = cos(2) e_x + sin(2) e_y. La formule donne −θ̇ e_r = −4 cos(2) e_x − 4 sin(2) e_y,",
        "soit exactement le résultat brut de l'exemple 6.",
    ])
    formule(r, r"$-\dot{\theta}\vec{e_r}=-4\cos(2)\vec{e_x}-4\sin(2)\vec{e_y}$", "mp2_ex_et_verif")
    exemple(r, "8 · Interprétation physique", [
        "Sur un disque qui tourne, la pointe du vecteur e_r (du centre vers le point) se déplace tangentiellement,",
        "dans la direction de e_θ : c'est pourquoi d e_r/dt est proportionnel à e_θ.",
        "Inversement, la pointe de e_θ (vecteur tangent) « tombe » vers l'intérieur du disque, dans la direction",
        "opposée à e_r : d'où le signe moins dans −θ̇ e_r.",
    ])
    texte(r, "Résumé : d e_r/dt = θ̇ e_θ et d e_θ/dt = −θ̇ e_r. Cette rotation des vecteurs de base fait "
             "apparaître les termes supplémentaires (centripète et Coriolis) dans l'accélération polaire.")

    sous_section(r, "2.2 · Vecteur position")
    formule(r, r"$\vec{OM}(t) = r(t)\,\vec{e_r}$", "mp2_position")
    exemple(r, "Position à r = 3 m et θ = π/6", ["En cartésien :"])
    formule(r, r"$\vec{OM}=3\vec{e_r}\ \mathrm{m}$", "mp2_ex_om")
    formule(r, r"$x = 3\cos(\pi/6)=3\times\frac{\sqrt{3}}{2}\approx2{,}60\ \mathrm{m}$", "mp2_ex_x")
    formule(r, r"$y = 3\sin(\pi/6)=3\times0{,}5=1{,}5\ \mathrm{m}$", "mp2_ex_y")

    sous_section(r, "2.3 · Vecteur vitesse (dérivation étape par étape)")
    texte(r, "On applique la règle du produit (u v)' = u' v + u v' à OM = r e_r :")
    formule(r, r"$\vec{v}(t) = \frac{d}{dt}[r(t)\vec{e_r}] = \dot{r}\,\vec{e_r} + r\frac{d\vec{e_r}}{dt}$", "mp2_vit_etape1")
    texte(r, "On remplace d e_r/dt = θ̇ e_θ :")
    formule(r, r"$\vec{v}(t) = \dot{r}\,\vec{e_r} + r\dot{\theta}\,\vec{e_\theta}$", "mp2_vitesse")
    texte(r, "avec v_r = ṙ (vitesse radiale) et v_θ = rθ̇ (vitesse tangentielle).")
    exemple(r, "r(t) = 2t et θ(t) = 3t², à t = 1 s", ["On calcule les dérivées et les valeurs à t = 1 s :"])
    formule(r, r"$\dot{r}=\frac{d}{dt}(2t)=2\ \mathrm{m/s} \qquad r(1)=2\times1=2\ \mathrm{m}$", "mp2_ex_dr")
    formule(r, r"$\dot{\theta}=\frac{d}{dt}(3t^2)=6t \Rightarrow \dot{\theta}(1)=6\ \mathrm{rad/s}$", "mp2_ex_dtheta")
    formule(r, r"$v_r = 2\ \mathrm{m/s} \qquad v_\theta = r\dot{\theta} = 2 \times 6 = 12\ \mathrm{m/s}$", "mp2_ex_vcomp")
    formule(r, r"$\vec{v}(1) = 2\,\vec{e_r} + 12\,\vec{e_\theta}\ \mathrm{m/s}$", "mp2_ex_v")
    formule(r, r"$v = \sqrt{2^2 + 12^2} = \sqrt{148} \approx 12{,}17\ \mathrm{m/s}$", "mp2_ex_vnorme")

    sous_section(r, "2.4 · Vecteur accélération (dérivation étape par étape)")
    texte(r, "On dérive la vitesse terme par terme :")
    formule(r, r"$\vec{a}(t) = \frac{d}{dt}[\dot{r}\vec{e_r} + r\dot{\theta}\vec{e_\theta}]$", "mp2_acc_etape1")
    texte(r, "Premier terme, avec la règle du produit :")
    formule(r, r"$\frac{d}{dt}(\dot{r}\vec{e_r}) = \ddot{r}\vec{e_r} + \dot{r}\frac{d\vec{e_r}}{dt} = \ddot{r}\vec{e_r} + \dot{r}\dot{\theta}\vec{e_\theta}$", "mp2_acc_term1")
    exemple(r, "Premier terme avec ṙ = 2 et θ̇ = 6", ["On remplace d e_r/dt = θ̇ e_θ :"])
    formule(r, r"$\frac{d}{dt}(\dot{r}\vec{e_r})=\ddot{r}\vec{e_r}+12\vec{e_\theta}$", "mp2_ex_term1")
    texte(r, "Second terme, avec la règle du produit à trois facteurs (u v w)' = u' v w + u v' w + u v w' :")
    formule(r, r"$\frac{d}{dt}(r\dot{\theta}\vec{e_\theta}) = \dot{r}\dot{\theta}\vec{e_\theta} + r\ddot{\theta}\vec{e_\theta} + r\dot{\theta}\frac{d\vec{e_\theta}}{dt}$", "mp2_acc_term2a")
    texte(r, "On remplace d e_θ/dt = −θ̇ e_r et on regroupe :")
    formule(r, r"$\frac{d}{dt}(r\dot{\theta}\vec{e_\theta}) = -r\dot{\theta}^2\vec{e_r} + (\dot{r}\dot{\theta} + r\ddot{\theta})\vec{e_\theta}$", "mp2_acc_term2b")
    exemple(r, "Terme secondaire avec r = 2, ṙ = 2, θ̇ = 6 et θ̈ = 6", [
        "La composante radiale vaut −2 × 6² = −72 et la composante tangentielle vaut 2 × 6 + 2 × 6 = 24.",
    ])
    formule(r, r"$\frac{d}{dt}(r\dot{\theta}\vec{e_\theta})=-72\vec{e_r}+24\vec{e_\theta}$", "mp2_ex_term2")
    formule(r, r"$\vec{a}(t) = (\ddot{r} - r\dot{\theta}^2)\vec{e_r} + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\vec{e_\theta}$", "mp2_acc")
    texte(r, "avec a_r = r̈ − rθ̇² (accélération radiale, avec le terme centripète −rθ̇²) et "
             "a_θ = rθ̈ + 2ṙθ̇ (accélération tangentielle, avec le terme de Coriolis 2ṙθ̇).")
    exemple(r, "Application complète, à t = 1 s", [
        "On a r = 2 m, ṙ = 2 m/s, r̈ = 0, θ̇ = 6 rad/s et θ̈ = 6 rad/s².",
    ])
    formule(r, r"$a_r = 0 - 2 \times 6^2 = -72\ \mathrm{m/s^2}$", "mp2_ex_ar")
    formule(r, r"$a_\theta = 2 \times 6 + 2 \times 2 \times 6 = 12 + 24 = 36\ \mathrm{m/s^2}$", "mp2_ex_at")
    formule(r, r"$\vec{a}(1) = -72\,\vec{e_r} + 36\,\vec{e_\theta}\ \mathrm{m/s^2}$", "mp2_ex_a")

    sous_section(r, "2.5 · Cas particuliers")
    texte(r, "Cas 1 — mouvement circulaire (r = R constant, donc ṙ = 0 et r̈ = 0) :")
    texte(r, "On remplace ṙ = 0 et r̈ = 0 dans les expressions générales :")
    formule(r, r"$\vec{v}=0\cdot\vec{e_r}+R\dot{\theta}\vec{e_\theta}=R\dot{\theta}\vec{e_\theta}$", "mp2_cercle_v")
    formule(r, r"$\vec{a}=(0-R\dot{\theta}^2)\vec{e_r}+(R\ddot{\theta}+2\times0\times\dot{\theta})\vec{e_\theta}=-R\dot{\theta}^2\vec{e_r}+R\ddot{\theta}\vec{e_\theta}$", "mp2_cercle_a")
    exemple(r, "R = 0,5 m et ω = θ̇ = 4 rad/s constant", ["θ̈ = 0."])
    formule(r, r"$v = 0{,}5 \times 4 = 2\ \mathrm{m/s}$", "mp2_ex_cercle_v")
    formule(r, r"$a_r = -0{,}5 \times 4^2 = -8\ \mathrm{m/s^2} \qquad a_\theta = 0$", "mp2_ex_cercle_a")
    formule(r, r"$\vec{a}=-8\vec{e_r}\ \mathrm{m/s^2}$", "mp2_ex_cercle_a_vec")
    texte(r, "Cas 2 — mouvement rectiligne radial (θ constant, donc θ̇ = 0 et θ̈ = 0) :")
    formule(r, r"$\vec{v}=\dot{r}\vec{e_r}+r\times0\vec{e_\theta}=\dot{r}\vec{e_r}$", "mp2_radial_v")
    formule(r, r"$\vec{a}=(\ddot{r}-r\times0^2)\vec{e_r}+(r\times0+2\dot{r}\times0)\vec{e_\theta}=\ddot{r}\vec{e_r}$", "mp2_radial_a")
    exemple(r, "r(t) = 4t², à t = 2 s", ["On a ṙ = 8t et r̈ = 8."])
    formule(r, r"$v = 16\ \mathrm{m/s} \qquad a = 8\ \mathrm{m/s^2}$", "mp2_ex_radial")


def build_partie3(r):
    r.start_page()
    r.band("PARTIE 3 · CONVERSIONS CARTÉSIEN ↔ POLAIRE")
    sous_section(r, "3.1 · De polaire vers cartésien")
    texte(r, "Les coordonnées cartésiennes s'expriment avec le rayon et l'angle :")
    formule(r, r"$x = r\cos\theta \qquad y = r\sin\theta$", "mp3_coordonnees")
    texte(r, "Dérivation de la vitesse suivant x — règle du produit puis règle de la chaîne :")
    formule(r, r"$\dot{x} = \frac{d}{dt}(r\cos\theta) = \dot{r}\cos\theta + r\frac{d}{dt}(\cos\theta)$", "mp3_x_etape1")
    formule(r, r"$\frac{d}{dt}(\cos\theta)=-\sin\theta\,\dot{\theta} \Rightarrow \dot{x}=\dot{r}\cos\theta-r\dot{\theta}\sin\theta$", "mp3_x_chain")
    exemple(r, "r = 5 m, ṙ = 1 m/s, θ = π/3 et θ̇ = 2 rad/s", ["On remplace les valeurs dans la composante x :"])
    formule(r, r"$\dot{x}=1\times\cos(\pi/3)-5\times2\times\sin(\pi/3)=0{,}5-10\times\frac{\sqrt{3}}{2}$", "mp3_ex_x_etape1")
    formule(r, r"$\dot{x}=0{,}5-5\sqrt{3}\approx-8{,}16\ \mathrm{m/s}$", "mp3_ex_x")
    texte(r, "Dérivation de la vitesse suivant y — même démarche :")
    formule(r, r"$\dot{y} = \frac{d}{dt}(r\sin\theta) = \dot{r}\sin\theta + r\frac{d}{dt}(\sin\theta)$", "mp3_y_etape1")
    formule(r, r"$\frac{d}{dt}(\sin\theta)=\cos\theta\,\dot{\theta} \Rightarrow \dot{y}=\dot{r}\sin\theta+r\dot{\theta}\cos\theta$", "mp3_y_chain")
    exemple(r, "Avec les mêmes valeurs", ["On applique la même substitution :"])
    formule(r, r"$\dot{y}=1\times\sin(\pi/3)+5\times2\times\cos(\pi/3)=\frac{\sqrt{3}}{2}+10\times0{,}5$", "mp3_ex_y_etape1")
    formule(r, r"$\dot{y}=\frac{\sqrt{3}}{2}+5\approx5{,}87\ \mathrm{m/s}$", "mp3_ex_y")

    sous_section(r, "3.2 · De cartésien vers polaire")
    texte(r, "Le rayon est la norme du vecteur position et l'angle est donné par l'arctangente :")
    formule(r, r"$r = \sqrt{x^2 + y^2} \qquad \theta = \arctan\!\left(\frac{y}{x}\right)$", "mp3_retro")
    exemple(r, "x = 3 m et y = 4 m", ["On calcule le rayon puis l'angle :"])
    formule(r, r"$r = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5\ \mathrm{m}$", "mp3_ex_r")
    formule(r, r"$\theta = \arctan(4/3) \approx 0{,}93\ \mathrm{rad} \approx 53{,}1^\circ$", "mp3_ex_theta")


def build_partie4(r):
    r.start_page()
    r.band("PARTIE 4 · LE PFD DANS LES DEUX REPÈRES")
    sous_section(r, "4.1 · PFD en cartésien")
    texte(r, "Le principe fondamental de la dynamique s'écrit composante par composante :")
    formule(r, r"$\sum F_x = m\ddot{x} \qquad \sum F_y = m\ddot{y}$", "mp4_pfd_cart")
    exemple(r, "Projectile de masse m = 2 kg", [
        "Seule la pesanteur agit : F_x = 0 et F_y = −mg = −19,62 N.",
    ])
    formule(r, r"$F_x=0 \qquad F_y=-mg=-19{,}62\ \mathrm{N}$", "mp4_ex_forces")
    formule(r, r"$\ddot{x} = \frac{0}{m} = 0 \qquad \ddot{y} = \frac{-19{,}62}{2} = -9{,}81\ \mathrm{m/s^2}$", "mp4_ex_cart")

    sous_section(r, "4.2 · PFD en polaire")
    texte(r, "On projette le PFD sur les vecteurs de base polaires :")
    formule(r, r"$\sum F_r = m(\ddot{r} - r\dot{\theta}^2) \qquad \sum F_\theta = m(r\ddot{\theta} + 2\dot{r}\dot{\theta})$", "mp4_pfd_polaire")
    exemple(r, "Masse m = 1 kg à r = 2 m, avec θ̇ = 3 rad/s constant", [
        "On a r̈ = 0, θ̈ = 0 et ṙ = 0. Quelle force radiale faut-il ?",
    ])
    formule(r, r"$F_r = 1\times(0 - 2\times3^2) = -18\ \mathrm{N}$", "mp4_ex_fr")
    formule(r, r"$F_\theta=0$", "mp4_ex_ftheta")
    texte(r, "Il s'agit de la force centripète, dirigée vers le centre.")

    sous_section(r, "4.3 · Lien PFD ↔ PFS")
    texte(r, "Le PFS est un cas particulier du PFD lorsque l'accélération est nulle : en cartésien ΣF_x = ΣF_y = 0, "
             "et en polaire ΣF_r = ΣF_θ = 0.")
    formule(r, r"$\sum\vec{F} = \vec{0}$", "mp4_pfs")
    formule(r, r"$\sum F_x=0 \qquad \sum F_y=0$", "mp4_pfs_cart")
    formule(r, r"$\sum F_r=0 \qquad \sum F_\theta=0$", "mp4_pfs_polaire")
    exemple(r, "Masse m = 10 kg suspendue à un fil", ["Sur l'axe vertical, le PFS donne :"])
    formule(r, r"$T - mg = 0 \Rightarrow T = 10\times9{,}81 = 98{,}1\ \mathrm{N}$", "mp4_ex_pfs")


def build_partie5(r):
    r.start_page()
    r.band("PARTIE 5 · CHAMP CENTRAL (APPLICATION SPÉCIFIQUE)")
    sous_section(r, "5.1 · Conservation du moment cinétique")
    texte(r, "Pour une force centrale F = f(r) e_r, la projection sur e_θ donne m(rθ̈ + 2ṙθ̇) = 0. "
             "On veut montrer la conservation du moment cinétique.")
    formule(r, r"$m(r\ddot{\theta}+2\dot{r}\dot{\theta})=0$", "mp5_projection_theta")
    texte(r, "On dérive m r² θ̇ avec la règle du produit à trois facteurs :")
    formule(r, r"$\frac{d}{dt}(m r^2\dot{\theta}) = m\left[\frac{d(r^2)}{dt}\dot{\theta} + r^2\frac{d\dot{\theta}}{dt}\right]$", "mp5_der_L_etape1")
    texte(r, "Or d(r²)/dt = 2rṙ :")
    formule(r, r"$\frac{d(r^2)}{dt}=2r\dot{r}$", "mp5_der_r2")
    formule(r, r"$\frac{d}{dt}(m r^2\dot{\theta}) = m(2r\dot{r}\dot{\theta} + r^2\ddot{\theta}) = mr(2\dot{r}\dot{\theta} + r\ddot{\theta})$", "mp5_der_L_etape2")
    texte(r, "On reconnaît exactement le PFD sur e_θ, qui est nul pour une force centrale :")
    formule(r, r"$\frac{d}{dt}(m r^2\dot{\theta}) = mr(r\ddot{\theta} + 2\dot{r}\dot{\theta}) = 0$", "mp5_der_L_zero")
    formule(r, r"$L = m r^2\dot{\theta} = \mathrm{constante}$", "mp5_L")
    exemple(r, "m = 2 kg, r = 4 m et v_θ = 3 m/s", ["On calcule d'abord θ̇ :"])
    formule(r, r"$\dot{\theta} = \frac{v_\theta}{r} = \frac{3}{4} = 0{,}75\ \mathrm{rad/s}$", "mp5_ex_theta")
    formule(r, r"$L = m r^2\dot{\theta}=2\times4^2\times0{,}75=2\times16\times0{,}75=24\ \mathrm{kg\,m^2/s}$", "mp5_ex_L")
    formule(r, r"$L=mrv_\theta=2\times4\times3=24\ \mathrm{kg\,m^2/s}$", "mp5_ex_L_direct")

    sous_section(r, "5.2 · Équation radiale")
    texte(r, "La projection sur e_r donne m(r̈ − rθ̇²) = f(r). On élimine θ̇ avec L = m r² θ̇ :")
    formule(r, r"$\dot{\theta} = \frac{L}{m r^2} \Rightarrow \dot{\theta}^2 = \frac{L^2}{m^2r^4} \Rightarrow r\dot{\theta}^2 = \frac{L^2}{m^2r^3}$", "mp5_elimination")
    texte(r, "En remplaçant dans le PFD radial :")
    formule(r, r"$m\ddot{r}-m\times\frac{L^2}{m^2r^3}=f(r)$", "mp5_substitution")
    formule(r, r"$m\ddot{r} - \frac{L^2}{m r^3} = f(r) \Rightarrow m\ddot{r} = \frac{L^2}{m r^3} + f(r)$", "mp5_radiale")
    exemple(r, "Force gravitationnelle f(r) = −k/r²", [
        "Avec k = 8 N·m², L = 24 kg·m²/s et m = 2 kg :",
    ])
    formule(r, r"$2\ddot{r} = \frac{24^2}{2r^3} - \frac{8}{r^2} = \frac{576}{2r^3} - \frac{8}{r^2} = \frac{288}{r^3} - \frac{8}{r^2}$", "mp5_ex_radiale")

    sous_section(r, "5.3 · Énergie mécanique")
    texte(r, "L'énergie cinétique en polaire s'écrit d'abord avec les deux composantes de la vitesse :")
    formule(r, r"$E_c = \frac{1}{2}mv^2 = \frac{1}{2}m(v_r^2 + v_\theta^2) = \frac{1}{2}m(\dot{r}^2 + r^2\dot{\theta}^2)$", "mp5_ec_etape1")
    texte(r, "On remplace θ̇ = L/(m r²) :")
    formule(r, r"$r^2\dot{\theta}^2=\frac{L^2}{m^2r^2}$", "mp5_ec_theta2")
    formule(r, r"$E_c=\frac{1}{2}m\dot{r}^2+\frac{1}{2}m\times\frac{L^2}{m^2r^2}=\frac{1}{2}m\dot{r}^2+\frac{L^2}{2mr^2}$", "mp5_ec")
    texte(r, "Pour la force gravitationnelle, E_p = −k/r. L'énergie mécanique conservée est donc :")
    formule(r, r"$E_m = \frac{1}{2}m\dot{r}^2 + \frac{L^2}{2mr^2} - \frac{k}{r}$", "mp5_em")
    exemple(r, "À t = 0 : r = 4 m, ṙ = 0, L = 24, k = 8 et m = 2", ["On calcule les énergies :"])
    formule(r, r"$E_c=\frac{1}{2}\times2\times0^2+\frac{24^2}{2\times2\times4^2}=0+\frac{576}{64}=9\ \mathrm{J}$", "mp5_ex_ec")
    formule(r, r"$E_p=-\frac{8}{4}=-2\ \mathrm{J}$", "mp5_ex_ep")
    formule(r, r"$E_m = 9 - 2 = 7\ \mathrm{J}$", "mp5_ex_em")


def build_partie6(r):
    r.start_page()
    r.band("PARTIE 6 · FICHE RÉCAPITULATIVE FINALE")
    texte(r, "Cette synthèse rassemble la démarche sans répéter les formules déjà détaillées dans les parties 1 à 5.")
    sous_section(r, "Conversions")
    BC.etape(r, None, "Polaire → cartésien", [
        "Utiliser les fonctions cosinus et sinus de θ pour obtenir x et y.",
    ])
    BC.etape(r, None, "Cartésien → polaire", [
        "Calculer le rayon avec la norme du vecteur position, puis l'angle avec l'arctangente de y/x.",
    ])
    sous_section(r, "Cinématique")
    BC.etape(r, None, "Cartésien", ["Base fixe : dériver chaque composante de la position pour obtenir la vitesse, puis de la vitesse pour obtenir l'accélération."])
    BC.etape(r, None, "Polaire", ["Base tournante : faire apparaître les termes radiaux et tangentiels, dont le terme centripète et le terme de Coriolis."])
    sous_section(r, "Dynamique et statique")
    BC.etape(r, None, "PFD", ["Il relie les efforts au mouvement dans les deux repères."])
    BC.etape(r, None, "PFS", ["C'est le cas particulier du PFD lorsque l'accélération est nulle."])
    sous_section(r, "Champ central")
    BC.etape(r, None, "Trois grandeurs à connaître", [
        "Le moment cinétique L, l'équation radiale à une inconnue et l'énergie mécanique.",
    ])
    sous_section(r, "À retenir")
    BC.etape(r, None, None, [
        "Les dérivées relient position, vitesse et accélération.",
        "Cartésien : base fixe → dérivations simples composante par composante.",
        "Polaire : base qui tourne → termes supplémentaires centripète et de Coriolis.",
        "PFD : relie les efforts au mouvement ; PFS : cas particulier quand l'accélération est nulle.",
        "Champ central : conservation du moment cinétique et équation radiale à une inconnue.",
    ])


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    r = BC.CaoRenderer(OUT)
    cover(r)
    build_partie1(r)
    build_partie2(r)
    build_partie3(r)
    build_partie4(r)
    build_partie5(r)
    build_partie6(r)
    r.finish()
    print(f"PDF écrit : {OUT}")
    print(f"Pages : {r.page_no}")


if __name__ == "__main__":
    main()
