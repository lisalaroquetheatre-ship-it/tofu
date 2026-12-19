import os
from recueil_style import RecueilPDF
from reportlab.lib import colors

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
ROOT = os.path.dirname(HERE)
OUT_PDF = os.environ.get("PDF_23_OUT", os.path.join(ROOT, "Chapitre_23_Synthese_des_mouvements.pdf"))
RUST = colors.HexColor("#8a5b38")
TEAL = colors.HexColor("#1f6b67")
OLIVE = colors.HexColor("#6b6a34")
BLUE = colors.HexColor("#336b8c")


def img(name):
    return os.path.join(ASSETS, name)


def new_section_page(pdf, code, title):
    pdf.current_subsection = None
    pdf.new_page()
    pdf.start_subsection(code, title, first=False)


def formula_row(concept, definition, tex, units, utility, fs=12):
    return {
        "concept": concept,
        "definition": definition,
        "tex": tex,
        "units": units,
        "utility": utility,
        "fs": fs,
    }


def chapter23(pdf):
    pdf.c.setTitle("Chapitre 23 — Synthèse des mouvements")
    pdf.new_page(
        chapter_start=True,
        number="23",
        title="Synthèse des mouvements",
        subtitle="Translation, rotation, liaisons et transmission",
        accent=RUST,
    )
    pdf.paragraph(
        "La synthèse des mouvements passe de l’étude du <b>point matériel</b> (Chapitres 19 et 22) à celle du "
        "<b>solide indéformable</b>. Une liaison mécanique contraint les mouvements relatifs entre les solides et "
        "détermine leur nombre de <b>degrés de liberté (DDL)</b>."
    )
    pdf.paragraph(
        "Relier les grandeurs linéaires (m ; m·s⁻¹ ; m·s⁻²) aux grandeurs angulaires (rad ; rad·s⁻¹ ; rad·s⁻²), "
        "puis appliquer ces relations aux roulements, aux systèmes articulés et aux transmissions."
    )

    pdf.start_subsection("23A", "Liaisons mécaniques et degrés de liberté (DDL)", first=True)
    pdf.paragraph(
        "Associer chaque liaison au mouvement relatif autorisé. Compter les DDL avant d’appliquer les relations de vitesse."
    )
    pdf.formula_table([
        formula_row(
            "Encastrement",
            "Bloquer les translations et les rotations relatives.",
            r"$0\ \mathrm{DDL}$",
            "DDL : sans unité",
            "Immobiliser le solide relatif au support.",
        ),
        formula_row(
            "Pivot",
            "Autoriser une rotation autour d’un axe.",
            r"$1\ \mathrm{DDL}\ :\ \mathrm{rotation}$",
            "DDL : sans unité ; angle : rad",
            "Caractériser un mouvement de rotation pure.",
        ),
        formula_row(
            "Glissière",
            "Autoriser une translation suivant un axe.",
            r"$1\ \mathrm{DDL}\ :\ \mathrm{translation}$",
            "DDL : sans unité ; distance : m",
            "Caractériser un mouvement de translation pure.",
        ),
        formula_row(
            "Pivot-glissant",
            "Autoriser une rotation et une translation couplées.",
            r"$2\ \mathrm{DDL}\ :\ \mathrm{hélicoïdal}$",
            "DDL : sans unité ; angle : rad ; distance : m",
            "Décrire une liaison hélicoïdale avec deux mouvements liés.",
            fs=11,
        ),
    ], accent=RUST)
    pdf.figure(
        img("ch23_liaisons.png"),
        "Schéma 23.1 — Représentation normalisée des liaisons. Encastrement : support hachuré et solide bloqué ; pivot : cercle avec flèche de rotation ; "
        "glissière : rectangle guidé avec double flèche de translation ; pivot-glissant : rotation et translation couplées. Les axes de liberté sont indiqués en couleur.",
        max_h=165,
    )
    pdf.alert(
        "POINT DE VIGILANCE — DDL COUPLÉS",
        "Un pivot-glissant possède <b>2 DDL</b>, mais sa rotation et sa translation sont liées par le pas de la liaison hélicoïdale : "
        "elles ne constituent pas deux mouvements indépendants.",
        RUST,
    )

    new_section_page(pdf, "23B", "Passage translation ↔ rotation — roulement sans glissement")
    pdf.paragraph(
        "Pour une roue de rayon R roulant sans glissement sur un support fixe, relier la vitesse du centre, la vitesse angulaire "
        "et l’accélération tangentielle. Le point de contact C a une vitesse instantanée nulle."
    )
    pdf.formula_table([
        formula_row(
            "Vitesse du centre de la roue",
            "Relier la translation du centre à la rotation.",
            r"$v=R\,\omega$",
            "v : m·s⁻¹ ; R : m ; ω : rad·s⁻¹",
            "Calculer la vitesse linéaire du centre à partir de la rotation.",
        ),
        formula_row(
            "Accélération tangentielle",
            "Relier la variation de la vitesse linéaire à l’accélération angulaire.",
            r"$a_t=R\,\alpha$",
            "a_t : m·s⁻² ; R : m ; α : rad·s⁻²",
            "Calculer l’accélération tangentielle d’un point de la roue.",
        ),
    ], accent=RUST)
    pdf.figure(
        img("ch23_roulement.png"),
        "Schéma 23.2 — Roue de rayon R roulant sans glissement. O est le centre, C le contact avec le sol fixe et A un point de la circonférence. "
        "v_O est horizontal, v_A est tangent au cercle, ω est représenté par une flèche de rotation dont l’axe est perpendiculaire au plan ; v_C = 0.",
        max_h=205,
    )
    pdf.formula_table([
        formula_row(
            "Conversion tr/min → rad/s",
            "Convertir une fréquence de rotation en vitesse angulaire.",
            r"$\omega=\dfrac{2\pi N}{60}$",
            "ω : rad·s⁻¹ ; N : tr·min⁻¹",
            "Convertir N en tr/min avant d’appliquer v = R·ω.",
        ),
        formula_row(
            "Distance parcourue par une roue",
            "Relier l’angle de rotation à la distance parcourue.",
            r"$d=R\,\theta$",
            "d, R : m ; θ : rad",
            "Calculer la distance parcourue sans glissement.",
        ),
        formula_row(
            "Condition de non-glissement",
            "Vérifier la vitesse du point de contact sur un support fixe.",
            r"$v_C=v_O-R\,\omega=0$",
            "v_C, v_O : m·s⁻¹ ; R : m ; ω : rad·s⁻¹",
            "Contrôler la condition de roulement sans glissement.",
            fs=11,
        ),
    ], accent=TEAL)
    pdf.alert(
        "UNITÉS À SURVEILLER — CONVERSION",
        "Convertir <b>N en tr/min</b> et <b>ω en rad·s⁻¹</b> avant les calculs. Rappel : <b>1 tour = 2π rad</b>. "
        "Utiliser R en mètres et θ en radians.",
        OLIVE,
    )
    pdf.alert(
        "PIÈGE CLASSIQUE — RAYON ET DIAMÈTRE",
        "R désigne le <b>rayon</b>, pas le diamètre D. Si le diamètre est donné, utiliser <b>R = D/2</b> avant d’appliquer v = R·ω.",
        RUST,
    )

    new_section_page(pdf, "23C", "Mouvements composés et systèmes articulés")
    pdf.paragraph(
        "Pour un point A d’un solide mobile, composer les vitesses entre les référentiels. Identifier les mouvements de rotation "
        "et de translation avant d’utiliser le centre instantané de rotation."
    )
    pdf.formula_table([
        formula_row(
            "Composition des vitesses",
            "Relier les vitesses relatives d’un point et d’un solide mobile.",
            r"$\vec{v}_{A/\mathrm{Sol}}=\vec{v}_{A/\mathrm{Pièce}}+\vec{v}_{\mathrm{Pièce}/\mathrm{Sol}}$",
            "v : m·s⁻¹ pour chaque terme vectoriel",
            "Calculer la vitesse absolue d’un point d’un solide en mouvement.",
            fs=11,
        ),
        formula_row(
            "Centre instantané de rotation (CIR)",
            "Exploiter la rotation instantanée dans un mouvement plan.",
            r"$\vec{v}_A=\vec{\omega}\wedge\vec{r}_{\mathrm{CIR},A}$",
            "v_A : m·s⁻¹ ; ω : rad·s⁻¹ ; r_CIR,A : m",
            "Calculer v_A à partir de la distance au CIR ; r_CIR,A est le vecteur du CIR vers A et sa norme vaut ω fois cette distance.",
            fs=11,
        ),
    ], accent=RUST)
    pdf.paragraph(
        "<b>Méthode graphique du CIR :</b> 1) tracer les directions des vitesses de deux points ; 2) tracer les perpendiculaires "
        "en ces points ; 3) leur intersection donne le CIR ; 4) utiliser ω et les distances au CIR pour calculer les vitesses."
    )
    pdf.figure(
        img("ch23_bielle_manivelle.png"),
        "Schéma 23.3 — Système bielle-manivelle. La manivelle OA tourne autour de O ; le piston B est guidé en translation ; la bielle AB relie A à B "
        "et adopte un mouvement plan complexe. Les flèches bleues et sarcelles distinguent la rotation et la translation.",
        max_h=205,
    )
    pdf.alert(
        "POINT DE VIGILANCE — COMPOSITION VECTORIELLE",
        "Additionner les <b>vecteurs vitesse</b>, pas leurs normes en général. Choisir un référentiel unique et conserver les indices de composition.",
        RUST,
    )

    new_section_page(pdf, "23D", "Transmission de mouvement — engrenages et poulies")
    pdf.paragraph(
        "Appliquer les relations de rotation sans glissement. Distinguer les modules des vitesses et le sens de rotation dans un train d’engrenages."
    )
    pdf.formula_table([
        formula_row(
            "Rapport de réduction r (modules)",
            "Comparer les modules des vitesses de rotation et les nombres de dents.",
            r"$r=\dfrac{|\omega_{\mathrm{sortie}}|}{|\omega_{\mathrm{entrée}}|}=\dfrac{|N_{\mathrm{sortie}}|}{|N_{\mathrm{entrée}}|}=\dfrac{Z_{\mathrm{entrée}}}{Z_{\mathrm{sortie}}}$",
            "ω : rad·s⁻¹ ; N : tr·min⁻¹ ; Z : sans unité ; r : sans unité",
            "Calculer le rapport des modules de vitesse ; utiliser des unités cohérentes dans chaque rapport.",
            fs=10,
        ),
        formula_row(
            "Poulies et courroie",
            "Relier les vitesses angulaires de deux poulies sans glissement.",
            r"$v_{\mathrm{courroie}}=R_1\omega_1=R_2\omega_2$",
            "v : m·s⁻¹ ; R₁, R₂ : m ; ω₁, ω₂ : rad·s⁻¹",
            "Calculer la vitesse d’une poulie à partir de l’autre et de leurs rayons.",
            fs=11,
        ),
    ], accent=RUST)
    pdf.figure(
        img("ch23_engrenages.png"),
        "Schéma 23.4 — Train d’engrenages extérieurs simple. Les deux roues dentées sont en contact ; les flèches de rotation ω₁ et ω₂ sont de sens opposés. "
        "Z₁ et Z₂ sont les nombres de dents ; les rayons et les vitesses angulaires sont repérés sur les schémas de transmission.",
        max_h=190,
    )
    pdf.alert(
        "DISTINCTION CRITIQUE — VITESSE ANGULAIRE ET LINÉAIRE",
        "En rotation pure, <b>ω est identique pour tous les points du solide</b>. La vitesse linéaire dépend de la distance à l’axe : "
        "<b>v = R·ω</b>. Plus un point est loin de l’axe, plus sa vitesse linéaire est grande.",
        OLIVE,
    )
    pdf.alert(
        "PIÈGE CLASSIQUE — SIGNE ET NOTATION",
        "Pour deux engrenages extérieurs, le rapport signé est <b>ω<sub>sortie</sub>/ω<sub>entrée</sub> = −Z<sub>entrée</sub>/Z<sub>sortie</sub></b> ; r ci-dessus exprime les modules. "
        "N désigne ici une fréquence de rotation en tr/min ; Z désigne le nombre de dents.",
        RUST,
    )
    pdf.alert(
        "MÉTHODE DE SYNTHÈSE",
        "Identifier le solide et la liaison → compter les DDL → relier v et ω → convertir les unités → appliquer la transmission sans glissement.",
        TEAL,
    )


def main():
    out = OUT_PDF
    pdf = RecueilPDF(out, start_page=58)
    chapter23(pdf)
    pages = pdf.save()
    print(out)
    print("pages:", pages - 58 + 1, "last page number:", pages)


if __name__ == "__main__":
    main()
