import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import KeepTogether

import build_pdf_19b20 as style

ROOT = os.path.dirname(style.HERE)
OUT_PDF = os.environ.get("CINEMATIQUE_PLAN_OUT", os.path.join(ROOT, "Cinematique_du_point_plan.pdf"))

HEADER = (
    "CINÉMATIQUE",
    "Cinématique du point dans le plan",
    "Référentiel, coordonnées cartésiennes, polaires et repère de Frenet.",
)

para = style.para
bullets = style.bullets
SectionTitle = style.SectionTitle
Callout = style.Callout
ChapterMarker = style.ChapterMarker
StoryBuilder = style.StoryBuilder
figure = style.figure
group_box = style.group_box
make_table = style.make_table


def section_block(title, paragraphs, image, caption):
    items = [SectionTitle(title)] + [para(text) for text in paragraphs]
    return KeepTogether([style.two_col_table(items), figure(image, caption)])


def make_story():
    story = StoryBuilder()
    story.append(ChapterMarker(*HEADER))

    story.append(SectionTitle("1. Introduction et définitions de base"))
    story.append(para(
        "La <b>cinématique du point</b> étudie le mouvement <b>sans se soucier des forces</b>. "
        "On modélise l’objet par un <b>point matériel M</b> et on cherche à répondre à trois questions : "
        "<i>où</i> se trouve-t-il ? <i>comment</i> se déplace-t-il ? <i>comment</i> sa vitesse change-t-elle ?"))
    story += bullets([
        "<b>Référentiel + repère d’espace</b> : le corps de référence et le plan (O, i, j), avec O l’origine et i, j deux vecteurs unitaires orthogonaux.",
        "<b>Horloge</b> : elle donne la <b>date t</b>, exprimée en secondes (s).",
        "<b>Équations horaires</b> : x(t) et y(t) donnent les coordonnées de M à chaque instant t, en mètres (m).",
    ])
    story.append(Callout("À retenir",
        "Le mouvement est <b>relatif au référentiel choisi</b>. En cinématique, on décrit la position, la vitesse "
        "et l’accélération sans utiliser les forces.", "blue"))
    story.append(figure("cinematique_intro.png",
        "Schéma 1 — Les trois éléments indispensables : référentiel + repère, horloge et équations horaires."))

    story.append(SectionTitle("2. Repérage cartésien (x, y)"))
    story.append(para(
        "Dans le plan (O, i, j), le point M est repéré par ses <b>coordonnées x et y</b>. Les projections de "
        "overrightarrow{OM} sur les axes donnent x et y ; la position, la vitesse et l’accélération se dérivent "
        "composante par composante."))
    story.append(figure("coord_cart.png",
        "Schéma 2 — Repérage cartésien : point M, projections x et y, vecteur position OM et composantes de la vitesse."))
    story.append(group_box("COORDONNÉES CARTÉSIENNES — FORMULAIRE (ORDRE CROISSANT)", [
        ("Vecteur position cartésien",
         r"$\overrightarrow{OM}(t)=x(t)\,\vec{\imath}+y(t)\,\vec{\jmath}$",
         "Localiser M à l’instant t : x et y sont en mètres (m) ; i et j sont sans unité."),
        ("Distance à l’origine (norme)",
         r"$OM=\|\overrightarrow{OM}\|=\sqrt{x^2+y^2}$",
         "Calculer la distance OM en mètres (m) à partir des coordonnées x et y (m)."),
        ("Vecteur vitesse instantanée",
         r"$\vec{v}(t)=\dfrac{d\overrightarrow{OM}}{dt}=\dot{x}\,\vec{\imath}+\dot{y}\,\vec{\jmath}=v_x\,\vec{\imath}+v_y\,\vec{\jmath}$",
         "Dériver la position pour trouver la vitesse : vx et vy sont en m·s⁻¹, t en s."),
        ("Norme de la vitesse",
         r"$v=\|\vec{v}\|=\sqrt{v_x^2+v_y^2}=\sqrt{\dot{x}^2+\dot{y}^2}$",
         "Obtenir la valeur scalaire de la vitesse, en m·s⁻¹, à partir de ses composantes."),
        ("Vecteur accélération instantanée",
         r"$\vec{a}(t)=\dfrac{d\vec{v}}{dt}=\dfrac{d^2\overrightarrow{OM}}{dt^2}=\ddot{x}\,\vec{\imath}+\ddot{y}\,\vec{\jmath}=a_x\,\vec{\imath}+a_y\,\vec{\jmath}$",
         "Dériver la vitesse, ou deux fois la position, pour trouver l’accélération : ax et ay sont en m·s⁻²."),
        ("Norme de l’accélération",
         r"$a=\|\vec{a}\|=\sqrt{a_x^2+a_y^2}=\sqrt{\ddot{x}^2+\ddot{y}^2}$",
         "Obtenir la valeur scalaire de l’accélération, en m·s⁻², à partir de ses composantes."),
    ]))

    story.append(section_block(
        "3. Repérage polaire (r, θ)",
        [
            "En coordonnées polaires, M est repéré par la distance <b>r = OM</b>, en mètres (m), et par l’<b>angle θ</b>, en radians (rad).",
            "La base locale (u_r, u_θ) est <b>mobile</b> : elle tourne avec le point M.",
        ],
        "coord_polaires.png",
        "Schéma 3 — Repérage polaire : origine O, point M, rayon r, angle θ et base locale mobile (u_r, u_θ).",
    ))
    story.append(group_box("COORDONNÉES POLAIRES — FORMULAIRE (ORDRE CROISSANT)", [
        ("Passage polaires → cartésiennes",
         r"$x=r\cos\theta\quad\mathrm{et}\quad y=r\sin\theta$",
         "Convertir le rayon r (m) et l’angle θ (rad) en coordonnées cartésiennes x et y (m)."),
        ("Dérivées des vecteurs unitaires polaires",
         r"$\dfrac{d\vec{u}_r}{dt}=\dot{\theta}\,\vec{u}_\theta\quad\mathrm{et}\quad \dfrac{d\vec{u}_\theta}{dt}=-\dot{\theta}\,\vec{u}_r$",
         "Tenir compte de la rotation de la base locale : θ est en rad et dθ/dt en rad·s⁻¹."),
        ("Vecteur position polaire",
         r"$\overrightarrow{OM}(t)=r(t)\,\vec{u}_r$",
         "Écrire le vecteur position radial : r est en mètres (m)."),
        ("Vecteur vitesse en polaire",
         r"$\vec{v}(t)=\dot{r}\,\vec{u}_r+r\dot{\theta}\,\vec{u}_\theta$",
         "Décomposer la vitesse en radiale et orthoradiale : dr/dt et r·dθ/dt sont en m·s⁻¹."),
        ("Vecteur accélération en polaire",
         r"$\vec{a}(t)=(\ddot{r}-r\dot{\theta}^2)\,\vec{u}_r+(r\ddot{\theta}+2\dot{r}\dot{\theta})\,\vec{u}_\theta$",
         "Décomposer l’accélération en radiale et orthoradiale : d²r/dt² et r·(dθ/dt)² sont en m·s⁻² ; d²θ/dt² en rad·s⁻²."),
    ]))

    story.append(section_block(
        "4. Repérage de Frenet (T, N)",
        [
            "Sur une <b>trajectoire curviligne</b>, en M, le vecteur T est <b>tangent</b> dans le sens du mouvement.",
            "Le vecteur N est <b>normal</b>, dirigé vers le <b>centre de courbure C</b> ; la distance CM = R est le <b>rayon de courbure</b>, en mètres (m).",
        ],
        "frenet.png",
        "Schéma 4 — Repère de Frenet : point M, centre de courbure C, rayon R, vecteurs tangent T et normal N.",
    ))
    story.append(group_box("REPÈRE DE FRENET — FORMULAIRE (ORDRE CROISSANT)", [
        ("Vecteur vitesse dans Frenet",
         r"$\vec{v}=v\,\vec{T}$",
         "Écrire la vitesse tangentielle : v en m·s⁻¹ et T est un vecteur unitaire sans unité."),
        ("Vecteur accélération dans Frenet",
         r"$\vec{a}=a_t\,\vec{T}+a_n\,\vec{N}=\dfrac{dv}{dt}\,\vec{T}+\dfrac{v^2}{R}\,\vec{N}$",
         "Décomposer l’accélération : a_t = dv/dt décrit la variation de la valeur de v et a_n = v²/R le changement de direction ; tous deux en m·s⁻², R en m."),
        ("Norme globale de l’accélération",
         r"$a=\sqrt{a_t^2+a_n^2}$",
         "Calculer la norme de l’accélération en m·s⁻², car T et N sont orthogonaux."),
    ]))

    comparative_rows = [
        ["Quand l’utiliser",
         "Trajectoire quelconque dans le plan ; calculs généraux de la position, de la vitesse et de l’accélération.",
         "Rotation autour de O, trajectoire circulaire ou mouvement avec une accélération centripète."],
        ["Type de base",
         "Base fixe (i, j) : les vecteurs de base ne tournent pas.",
         "Base locale mobile (u_r, u_θ) : elle tourne avec le point M."],
        ["Points forts",
         "Dérivation simple composante par composante ; x(t) et y(t) se lisent directement.",
         "Fait apparaître r, θ, la vitesse radiale/orthoradiale et l’accélération centripète."],
        ["Point de vigilance",
         "Les composantes changent si le repère change.",
         "Il faut dériver aussi les vecteurs unitaires de la base locale."],
    ]
    story.append(KeepTogether([
        style.two_col_table([
            SectionTitle("5. Cartésienne vs Polaire : tableau comparatif"),
            para("Le choix du repère dépend de la <b>trajectoire</b> et des <b>grandeurs recherchées</b>."),
            para("Les deux systèmes permettent de décrire le même mouvement, mais avec des calculs différents."),
        ]),
        make_table(["Critère", "Cartésienne (x, y)", "Polaire (r, θ)"], comparative_rows,
                   [110, 205, style.FULL_FW - 315]),
    ]))

    story.append(KeepTogether([
        section_block(
            "6. Savoir si le point fait un demi-tour (changement de sens)",
            [
                "Un <b>arrêt instantané ne suffit pas</b> : il faut prouver que le sens du mouvement s’inverse.",
                "La méthode rigoureuse se fait en <b>trois étapes numérotées</b>.",
            ],
            "demi_tour.png",
            "Schéma 5 — Demi-tour : v(t) s’annule et change de signe en t₀ ; la position exacte est x(t₀).",
        ),
        group_box("DEMI-TOUR — MÉTHODE EN 3 ÉTAPES", [
            ("1. Résoudre v(t) = 0",
             r"$v(t_0)=0$",
             "Trouver l’instant t₀ de l’arrêt instantané : t₀ en s et v en m·s⁻¹."),
            ("2. Vérifier le changement de signe de v(t)",
             r"$v(t_0-\varepsilon)\,v(t_0+\varepsilon)<0$",
             "Vérifier que v change de signe autour de t₀ (ε > 0) : c’est la preuve du changement de sens."),
            ("3. Calculer x(t₀)",
             r"$x(t_0)$",
             "Évaluer l’abscisse à t₀ pour obtenir la position exacte du demi-tour, en mètres (m)."),
        ]),
        Callout("Attention",
            "Si v ne change pas de signe, le point s’arrête instantanément mais <b>ne fait pas demi-tour</b>.", "orange"),
    ]))
    return story


def build(total_pages, out):
    doc = style.Doc(
        out,
        pagesize=A4,
        leftMargin=0,
        rightMargin=0,
        topMargin=0,
        bottomMargin=0,
        title="Cinématique du point : toutes les façons d’étudier un point dans le plan",
        author="Support de cours — Physique",
    )
    doc.header_info = HEADER
    doc.page_header = HEADER
    doc.marker_done = False
    doc.total_pages = total_pages
    doc.addPageTemplates(style.make_templates())
    doc.build(make_story().finalize())
    return doc.page


if __name__ == "__main__":
    n = build(0, "/tmp/pass1_cinematique_plan.pdf")
    print("pass 1 pages:", n)
    build(n, OUT_PDF)
    print("PDF written:", OUT_PDF, "pages:", n)
