import os
from pathlib import Path

import build_formulaire_mecanique as style
import build_chapitre_cao as BC
from build_sources_veille import wrap_text, ML, CW, PAGE_W, PAGE_H, BOTTOM, HERE

BODY = 8
LEAD = 10.5
OUT = Path(os.environ.get("CONVERSIONS_OUT", HERE / "Formulaire_conversions_dynamique.pdf"))
style.HEADER = "Recueil technique — conversions et dynamique du solide"
style._bv.HEADER = style.HEADER
FORMULA_SEEN = set()
FORMULA_COUNTER = 0


def image_pour(tex, prefix, max_width):
    global FORMULA_COUNTER
    key = "".join(tex.split())
    if key in FORMULA_SEEN:
        raise ValueError(f"Formule dupliquée : {tex}")
    FORMULA_COUNTER += 1
    image = BC.formula_image(tex, f"{prefix}_{FORMULA_COUNTER:03d}")
    natural_width = image.getSize()[0] * 72 / BC.FORMULA_DPI
    if natural_width > max_width:
        raise ValueError(f"Formule trop large pour 8 pt : {natural_width:.1f} > {max_width:.1f} : {tex}")
    FORMULA_SEEN.add(key)
    return image


def carte(r, titre, tex, quand):
    image = image_pour(tex, "cv", CW - 48)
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
    c.setFillColor(style.CARD_BG)
    c.setStrokeColor(style.CARD_BORDER)
    c.setLineWidth(0.55)
    c.rect(ML, top - card_height, CW, card_height, fill=1, stroke=1)
    y = top - 8
    c.setFillColor(style.INK)
    c.setFont("Inter-SemiBold", BODY)
    for line in title_lines:
        y -= LEAD + 2
        c.drawString(ML + 10, y, line)
    y -= 8
    formula_bottom = y - height
    c.drawImage(image, ML + (CW - width) / 2, formula_bottom, width=width, height=height)
    y = formula_bottom - 6
    c.setFillColor(style.INK)
    c.setFont("Inter", BODY)
    for line in use_lines:
        y -= LEAD
        c.drawString(ML + 10, y, line)
    r.y = top - card_height - 7


def mixte_table(r, headers, rows, widths):
    if abs(sum(widths) - CW) > 0.1:
        raise ValueError("Les largeurs du tableau ne remplissent pas la page")
    prepared = []
    for row in rows:
        cells = []
        heights = []
        for cell, width in zip(row, widths):
            if isinstance(cell, tuple) and cell[0] == "formula":
                image = image_pour(cell[1], "ct", width - 10)
                w, h = BC.formula_size(image, width - 10)
                cells.append(("formula", image, w, h))
                heights.append(h + 9)
            else:
                lines = wrap_text(str(cell), "Inter", BODY, width - 10)
                cells.append(("text", lines))
                heights.append(len(lines) * LEAD + 9)
        prepared.append((cells, max(heights)))
    c = r.c

    def header():
        c.setFillColor(style.TEAL_DARK)
        c.rect(ML, r.y - 16, CW, 16, fill=1, stroke=0)
        c.setFillColor(style.WHITE)
        c.setFont("Inter-Bold", BODY)
        x = ML
        for text, width in zip(headers, widths):
            c.drawString(x + 5, r.y - 11.5, text)
            x += width
        r.y -= 16

    if r.y - (16 + prepared[0][1]) < BOTTOM:
        r.start_page()
    header()
    for index, (cells, height) in enumerate(prepared):
        if r.y - height < BOTTOM:
            r.start_page()
            header()
        c.setFillColor(style.CREAM if index % 2 == 0 else style.WHITE)
        c.rect(ML, r.y - height, CW, height, fill=1, stroke=0)
        c.setStrokeColor(style.CARD_BORDER)
        c.setLineWidth(0.4)
        c.line(ML, r.y - height, ML + CW, r.y - height)
        x = ML
        for cell, width in zip(cells, widths):
            if cell[0] == "text":
                c.setFont("Inter-SemiBold" if x == ML else "Inter", BODY)
                c.setFillColor(style.TEAL_DARK if x == ML else style.INK)
                ty = r.y - 6.5
                for line in cell[1]:
                    c.drawString(x + 5, ty - BODY + 1.6, line)
                    ty -= LEAD
            else:
                _, image, w, h = cell
                c.drawImage(image, x + (width - w) / 2, r.y - h - 4, width=w, height=h)
            x += width
        r.y -= height
    r.y -= 10


def cover(r):
    c = r.c
    r.page_no = 1
    c.setFillColor(style.TEAL_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(style.GOLD)
    c.rect(0, 0, 12, PAGE_H, fill=1, stroke=0)
    c.setFillColor(style.TEAL_MID)
    c.rect(519, 0, PAGE_W - 519, PAGE_H, fill=1, stroke=0)
    c.setFont("Inter-Bold", BODY)
    c.setFillColor(style.GOLD)
    c.drawString(ML, PAGE_H - 80, "DOCUMENT TECHNIQUE")
    c.setFillColor(style.WHITE)
    c.drawString(ML, PAGE_H - 110, "TABLEAU MAÎTRE DES CONVERSIONS")
    c.setFillColor(style.GOLD)
    c.drawString(ML, PAGE_H - 130, "Dynamique du solide")
    c.setFillColor(style.LIGHT_RL)
    c.drawString(ML, PAGE_H - 155, "Translation · rotation · arbre moteur · checklist")
    c.drawString(ML, PAGE_H - 175, "Formules, mécanismes et indications de résolution")
    c.showPage()
    r.page_no = 2
    style.draw_header(c)
    r.y = PAGE_H - 56


MASTER_ROWS = [
    ["Cinématique — vitesse", "v (m/s)", "ω (rad/s)", ("formula", r"$v=R\omega$"), "m/s ↔ rad/s"],
    ["Cinématique — accélération", "a (m/s²)", "α (rad/s²)", ("formula", r"$a=R\alpha$"), "m/s² ↔ rad/s²"],
    ["Inertie", "Masse m (kg)", "Moment d'inertie J (kg·m²)", ("formula", r"$J=mR^2$"), "kg ↔ kg·m²"],
    ["Actions mécaniques", "Force F ou T (N)", "Couple C ou M (N·m)", ("formula", r"$C=F R$"), "N ↔ N·m"],
    ["Énergie cinétique", ("formula", r"$E_c=\frac{1}{2}mv^2$"), ("formula", r"$E_c=\frac{1}{2}J\omega^2$"), "Via v = Rω", "Joule (J)"],
    ["Puissance", ("formula", r"$P=Fv$"), ("formula", r"$P=C\omega$"), ("formula", r"$P=(C/R)(R\omega)=C\omega$"), "Watt (W)"],
    ["Principe fondamental", ("formula", r"$\sum F_{\mathrm{ext}}=ma$"), ("formula", r"$\sum C_{\mathrm{ext}}=J\alpha$"), ("formula", r"$\sum C_{\mathrm{ext}}=(\sum F_{\mathrm{ext}})R$"), "N / N·m"],
]

MECANISME_ROWS = [
    ["Tambour / poulie / roue", "Cartes v et C ci-dessus", "Cartes v et C ci-dessus", "R = rayon (m)"],
    ["Pignon-crémaillère", ("formula", r"$v=R_p\omega=\frac{pZ}{2\pi}\omega$"), ("formula", r"$C=FR_p$"), "R_p : rayon primitif (m) ; Z : dents ; p : pas (m)"],
    ["Vis-écrou", ("formula", r"$v=\frac{p}{2\pi}\omega=\frac{pN}{60}$"), ("formula", r"$C=\frac{Fp}{2\pi}\eta_{\mathrm{vis}}$"), "p : pas (m/tour) ; N : tr/min ; η_vis : rendement"],
    ["Réducteur / engrenage", ("formula", r"$\omega_s=k\omega_m$"), ("formula", r"$C_s=\frac{\eta}{k}C_m$"), "k < 1 ; 0 < η ≤ 1"],
]

EQUIVALENT_ROWS = [
    ["Inertie de rotation (charge)", ("formula", r"$J_{\mathrm{eq,charge}}=k^2J_{\mathrm{charge}}$"), "Inertie de la charge ramenée au moteur"],
    ["Masse en translation", ("formula", r"$J_{\mathrm{eq,masse}}=m(Rk)^2$"), "Conversion en mR² puis réduction au carré"],
    ["Couple résistant de charge", ("formula", r"$C_{r,\mathrm{eq}}=\frac{k}{\eta}C_{r,\mathrm{charge}}$"), "Réduction du couple et pertes η"],
    ["Force résistante en translation", ("formula", r"$C_{r,\mathrm{eq}}=\frac{kR}{\eta}F_r$"), "Conversion force → couple puis réducteur"],
]

APPROACH_ROWS = [
    ["Données", "v(t), a(t), x(t)", "C_m(ω), J_eq, C_r,eq"],
    ["Outil", ("formula", r"$\alpha=\frac{d\omega}{dt}$"), ("formula", r"$J_{\mathrm{eq}}\frac{d\omega}{dt}=C_m(\omega)-C_{r,\mathrm{eq}}$")],
    ["Calcul", ("formula", r"$C_m=J_{\mathrm{eq}}\alpha+C_{r,\mathrm{eq}}$"), "Résoudre l'équation différentielle"],
    ["Résultat", "C_m,max et P_max pour choisir le moteur", ("formula", r"$\omega(t)=\omega_f(1-e^{-t/\tau})$")],
]


def build():
    r = style.RecueilRenderer(OUT)
    r.c.setTitle("Tableau maître des conversions — Dynamique du solide")
    r.c.setAuthor("Recueil technique")
    cover(r)
    r.paragraph("Tableau de révision consolidé : conversions translation/rotation, mécanismes, équivalence à l'arbre moteur et checklist. Formules vérifiées avec la convention k = ω_sortie/ω_moteur < 1 ; contrôler les unités dans l'énoncé.", color=style.GRAY, space_after=10)

    style.partie(r, "1 · TABLEAU MAÎTRE DES CONVERSIONS ET FORMULES")
    mixte_table(r, ["Domaine", "Translation", "Rotation", "Conversion", "Unités SI"], MASTER_ROWS,
                [CW * 0.12, CW * 0.18, CW * 0.18, CW * 0.34, CW * 0.18])
    carte(r, "Énergie cinétique en translation via la rotation", r"$E_{c,\mathrm{trans}}=\frac{1}{2}m(R\omega)^2=\frac{1}{2}(mR^2)\omega^2$", "Relier l'énergie de translation à l'inertie équivalente lorsque v = Rω.")

    style.partie(r, "2 · TABLEAU DES CONVERSIONS PAR MÉCANISME")
    mixte_table(r, ["Mécanisme", "Vitesse v ↔ ω", "Effort F ↔ C", "Paramètres clés"], MECANISME_ROWS,
                [CW * 0.22, CW * 0.31, CW * 0.27, CW * 0.20])
    carte(r, "Définition du rapport de réduction", r"$k=\frac{\omega_s}{\omega_m}<1$", "Relier la vitesse de sortie à la vitesse moteur et vérifier la convention de k.")

    style.partie(r, "3 · RAMENER À L'ARBRE MOTEUR")
    r.paragraph("Objectif : écrire une seule équation PFD vue depuis le moteur.", color=style.GRAY)
    carte(r, "Équation unique à l'arbre moteur", r"$J_{\mathrm{eq}}\alpha_m=C_m-C_{r,\mathrm{eq}}$", "Dimensionner le moteur ou vérifier son comportement à partir des grandeurs ramenées à son arbre.")
    mixte_table(r, ["Grandeur à ramener", "Formule équivalente", "Explication"], EQUIVALENT_ROWS,
                [CW * 0.25, CW * 0.43, CW * 0.32])
    carte(r, "Inertie équivalente totale", r"$J_{\mathrm{eq}}=J_{\mathrm{moteur}}+k^2J_{\mathrm{charge}}+m(Rk)^2$", "Additionner toutes les inerties ramenées à la vitesse du moteur.")
    r.note("Convention de réduction", "Avec k = ω_sortie/ω_moteur < 1, les relations avec k² et kR/η sont cohérentes ; contrôler les unités avant utilisation.", "astuce")

    style.partie(r, "4 · DEUX DÉMARCHES DE RÉSOLUTION")
    mixte_table(r, ["Étape", "Mouvement imposé — dimensionnement", "Effort imposé — vérification"], APPROACH_ROWS,
                [CW * 0.12, CW * 0.44, CW * 0.44])
    r.note("Choix de la démarche", "Si le mouvement est donné, utiliser la colonne de dimensionnement ; si le moteur et les efforts sont donnés, utiliser l'équation différentielle.", "astuce")
    r.note("Modèle exponentiel", "La forme ω(t) = ω_f(1 − e^(−t/τ)) correspond à une réponse du premier ordre avec ω(0) = 0.", "astuce")

    style.partie(r, "5 · CHECKLIST ET INDICATIONS")
    style.sous_section(r, "5.1 · Pièges classiques")
    carte(r, "Conversion des tr/min", r"$\omega=\frac{2\pi N}{60}$", "Convertir immédiatement une vitesse N en tr/min en rad/s.")
    r.note("Rapport de réduction k", "Avec k = ω_sortie/ω_moteur < 1, l'inertie de charge ramenée est multipliée par k², et non par k.", "astuce")
    r.note("Rendement η", "Le rendement s'applique aux puissances et aux couples/forces, jamais aux inerties J ou m.", "astuce")
    r.note("Signe des frottements", "Le frottement s'oppose au mouvement ou à la vitesse, pas nécessairement à l'accélération.", "astuce")

    style.sous_section(r, "5.2 · Méthodologie de rédaction")
    r.note("Indication 1 — Système", "Écrire 'On isole le système {S} = ...' et tracer sa frontière en pointillés.", "astuce")
    r.note("Indication 2 — Référentiel", "Préciser 'On se place dans le référentiel terrestre, supposé galiléen'.", "astuce")
    r.note("Indication 3 — Bilan BAME", "Lister toutes les actions extérieures : poids, actions de liaison, actions motrices.", "astuce")
    r.note("Indication 4 — Repère", "Définir l'axe de projection et son sens avant d'écrire les équations et les signes.", "astuce")
    carte(r, "Analyse dimensionnelle", r"[J\alpha]=[kg\,m^2\,s^{-2}]=[N\,m]", "Vérifier les unités à la fin du calcul littéral.")

    style.sous_section(r, "5.3 · Astuces de calcul et d'analyse")
    r.note("Tout au moteur", "Ramener J_eq et C_r,eq à l'arbre moteur dès le début pour réduire le nombre d'inconnues.", "astuce")
    carte(r, "Profil trapézoïdal", r"D=V_{\max}(T_{\mathrm{total}}-t_a)", "Calculer la distance totale pour un profil symétrique d'accélération et de décélération.")
    carte(r, "Vitesse limite", r"\frac{d\omega}{dt}=0", "Obtenir la vitesse finale en régime permanent sans résoudre toute l'équation différentielle.")
    r.note("Couple et puissance maximaux", "Le couple est maximal pendant l'accélération ; la puissance est maximale à la fin de cette phase, lorsque ω est maximale.", "astuce")

    style.sous_section(r, "5.4 · Vérification de vraisemblance")
    r.note("Ordre de grandeur", "Vérifier qu'un petit moteur de robot ne donne pas un couple absurde de 10 000 N·m.", "astuce")
    r.note("Signe du couple", "Pour soulever une masse, le couple moteur doit dépasser le couple résistant dû au poids.", "astuce")
    carte(r, "Cas limite statique", r"a=0,\quad\alpha=0\ \Rightarrow\ \mathrm{PFS}", "Retrouver le PFS lorsque l'accélération est nulle.")
    carte(r, "Conditions initiales", r"\omega(0)=0\quad\mathrm{ou}\quad v(0)=V_{\max}", "Utiliser les conditions de démarrage ou d'arrêt dans le PFD.")

    style.sous_section(r, "5.5 · Mots-clés qui déclenchent une méthode")
    r.note("Dimensionner le moteur", "Mouvement imposé : chercher C_m,max et P_max.", "astuce")
    r.note("Vérifier le cahier des charges", "Effort imposé : chercher τ et ω_f.", "astuce")
    r.note("Mouvement uniforme", "Vitesse constante : utiliser le PFS avec a = 0 et α = 0.", "astuce")
    r.note("Ramener à l'arbre moteur", "Utiliser les équivalences avec k² pour l'inertie et k/η pour le couple.", "astuce")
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
