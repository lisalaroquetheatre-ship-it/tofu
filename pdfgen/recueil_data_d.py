# Chapters 19-21 — Recueil technique (données)

CHAPTERS = [
    {
        "num": "19", "title": "Le mouvement et la cinématique",
        "subtitle": "Décrire le mouvement sans utiliser les forces",
        "intro": [
            "La cinématique étudie le mouvement sans se soucier des forces. Un mouvement est la succession des positions "
            "d'un point M dans le temps. Le référentiel est le corps par rapport auquel on observe ; le repère d'espace "
            "(O, i, j) et l'horloge (t en s) permettent de décrire sa position.",
            "La trajectoire peut être rectiligne, circulaire ou curviligne. Les équations horaires x(t) et y(t) donnent les "
            "coordonnées du point à chaque instant. Le couple (repère, date) localise le point M à chaque instant.",
        ],
        "sections": [
            {"id": "19A", "title": "Repérage cartésien (x, y)", "blocks": [
                {"t": "p", "text": "Dans le plan (O, i, j), le point M est repéré par ses coordonnées x et y. Les projections du "
                     "vecteur position sur les axes donnent x et y ; la position, la vitesse et l'accélération se dérivent "
                     "composante par composante."},
                {"t": "fig", "name": "coord_cart.png", "caption": "Schéma 19.1 — Plan (O, i, j) : point M, projections x et y, vecteur position OM."},
                {"t": "fbox", "title": "Position, vitesse, accélération cartésiennes", "rows": [
                    (r"$\vec{OM}(t) = x(t)\,\vec{i} + y(t)\,\vec{j}$", "<b>Vecteur position cartésien</b> — x(t), y(t), OM : m ; t : s. Localiser M à l'instant t par ses coordonnées cartésiennes."),
                    (r"$OM = \|\vec{OM}\| = \sqrt{x^2 + y^2}$", "<b>Distance à l'origine (norme)</b> — m. Calculer la distance OM entre O et M à partir des coordonnées."),
                    (r"$\vec{v}(t) = \frac{d\vec{OM}}{dt} = \dot{x}\,\vec{i} + \dot{y}\,\vec{j}$", "<b>Vecteur vitesse instantanée</b> — m·s⁻¹. Dériver la position pour obtenir la vitesse instantanée du point."),
                    (r"$v = \|\vec{v}\| = \sqrt{v_x^2 + v_y^2}$", "<b>Norme de la vitesse</b> — m·s⁻¹. Calculer la valeur scalaire de la vitesse à partir de ses composantes."),
                    (r"$\vec{a}(t) = \frac{d\vec{v}}{dt} = \ddot{x}\,\vec{i} + \ddot{y}\,\vec{j}$", "<b>Vecteur accélération instantanée</b> — m·s⁻². Dériver la vitesse, ou deux fois la position, pour obtenir l'accélération."),
                    (r"$a = \|\vec{a}\| = \sqrt{a_x^2 + a_y^2}$", "<b>Norme de l'accélération</b> — m·s⁻². Calculer la valeur scalaire de l'accélération à partir de ses composantes."),
                ]},
            ]},
            {"id": "19B", "title": "Repérage polaire (r, θ)", "blocks": [
                {"t": "p", "text": "En coordonnées polaires, M est repéré par la distance r = OM, en mètres (m), et par l'angle θ, "
                     "en radians (rad). La base locale (u_r, u_θ) est mobile : elle tourne avec le point M."},
                {"t": "fig", "name": "coord_polaires.png", "caption": "Schéma 19.2 — Repérage polaire : O, M, rayon r, angle θ et base locale mobile (u_r, u_θ)."},
                {"t": "fbox", "title": "Position, vitesse, accélération polaires", "rows": [
                    (r"$x = r\cos\theta \quad \text{et} \quad y = r\sin\theta$", "<b>Passage polaires → cartésiennes</b> — r, x, y : m ; θ : rad. Convertir les coordonnées polaires en cartésiennes."),
                    (r"$\frac{d\vec{u}_r}{dt} = \dot{\theta}\,\vec{u}_\theta \quad ; \quad \frac{d\vec{u}_\theta}{dt} = -\dot{\theta}\,\vec{u}_r$", "<b>Dérivées des vecteurs unitaires polaires</b> — θ : rad ; dθ/dt : rad·s⁻¹. Tenir compte de la rotation de la base locale lors de la dérivation."),
                    (r"$\vec{OM}(t) = r(t)\,\vec{u}_r$", "<b>Vecteur position polaire</b> — r, OM : m. Écrire la position radiale du point M."),
                    (r"$\vec{v}(t) = \dot{r}\,\vec{u}_r + r\dot{\theta}\,\vec{u}_\theta$", "<b>Vecteur vitesse en polaire</b> — v : m·s⁻¹. Décomposer la vitesse en composante radiale et orthoradiale."),
                    (r"$\vec{a}(t) = (\ddot{r} - r\dot{\theta}^2)\,\vec{u}_r + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\,\vec{u}_\theta$", "<b>Vecteur accélération en polaire</b> — a : m·s⁻². Décomposer l'accélération en radiale et orthoradiale, base locale mobile comprise."),
                ]},
            ]},
            {"id": "19C", "title": "Repère de Frenet (T, N)", "blocks": [
                {"t": "p", "text": "Sur une trajectoire curviligne, en M, T est le vecteur unitaire tangent dans le sens du mouvement "
                     "et N le vecteur unitaire normal, dirigé vers le centre de courbure C. La distance CM = R est le rayon de "
                     "courbure, en mètres (m)."},
                {"t": "fig", "name": "frenet.png", "caption": "Schéma 19.3 — Repère de Frenet : M, centre de courbure C, rayon R, vecteurs T et N."},
                {"t": "fbox", "title": "Vitesse et accélération dans Frenet", "rows": [
                    (r"$\vec{v} = v\,\vec{T}$", "<b>Vecteur vitesse dans Frenet</b> — v : m·s⁻¹. Écrire la vitesse toujours tangente à la trajectoire."),
                    (r"$\vec{a} = a_t\vec{T} + a_n\vec{N} = \frac{dv}{dt}\vec{T} + \frac{v^2}{R}\vec{N}$", "<b>Vecteur accélération dans Frenet</b> — a, a_t, a_n : m·s⁻² ; v : m·s⁻¹ ; R : m. Séparer la variation de la valeur de v (a_t) et le changement de direction (a_n)."),
                    (r"$a = \sqrt{a_t^2 + a_n^2}$", "<b>Norme globale de l'accélération</b> — m·s⁻². Calculer la norme de l'accélération puisque T et N sont orthogonaux."),
                ]},
            ]},
            {"id": "19D", "title": "Tableau comparatif cartésienne / polaire", "blocks": [
                {"t": "p", "text": "Le choix du repère dépend de la trajectoire et des grandeurs recherchées."},
                {"t": "table",
                 "head": ["Critère", "Cartésienne (x, y)", "Polaire (r, θ)"],
                 "rows": [
                     ["Quand l'utiliser", "Trajectoire quelconque dans le plan ; calculs généraux de la position, de la vitesse et de l'accélération.", "Rotation autour de O, trajectoire circulaire ou mouvement avec une accélération centripète."],
                     ["Type de base", "Base fixe (i, j) : les vecteurs de base ne tournent pas.", "Base locale mobile (u_r, u_θ) : elle tourne avec le point M."],
                     ["Points forts", "Dérivation simple composante par composante ; x(t) et y(t) se lisent directement.", "Fait apparaître r, θ, la vitesse radiale/orthoradiale et l'accélération centripète."],
                 ]},
            ]},
            {"id": "19E1", "title": "Mouvement rectiligne uniforme (MRU)", "blocks": [
                {"t": "p", "text": "Dans un MRU, la vitesse est constante en valeur et en direction : le mobile parcourt des distances "
                     "égales pendant des durées égales. Son accélération est nulle."},
                {"t": "fig", "name": "mru_schema.png", "caption": "Schéma 19.4 — MRU : positions successives à intervalles de temps égaux et vecteurs vitesse identiques."},
                {"t": "fig", "name": "mru_graphs.png", "caption": "Graphiques 19.1 — MRU : x(t) est une droite, v(t) est constante et a(t) est nulle."},
                {"t": "fbox", "title": "Formulaire — MRU", "rows": [
                    (r"$a = 0$", "<b>Accélération nulle</b> — m·s⁻². Ni la valeur ni la direction de la vitesse ne changent."),
                    (r"$v = \frac{d}{t}$", "<b>Vitesse constante</b> — v : m·s⁻¹ ; d : m ; t : s. Calculer la vitesse à partir de la distance et de la durée."),
                    (r"$d = v \cdot t$", "<b>Distance parcourue</b> — d : m. Calculer la distance parcourue à vitesse constante."),
                    (r"$t = \frac{d}{v}$", "<b>Durée</b> — t : s. Durée nécessaire pour parcourir d à la vitesse v."),
                    (r"$x(t) = v \cdot t + x_0$", "<b>Équation horaire</b> — x, x₀ : m ; v : m·s⁻¹ ; t : s. Décrire la position du mobile à chaque instant."),
                ]},
            ]},
            {"id": "19E2", "title": "Mouvement rectiligne uniformément varié (MRUV)", "blocks": [
                {"t": "p", "text": "Dans un MRUV, l'accélération est constante et non nulle. Si a·v &gt; 0, le mobile accélère ; si "
                     "a·v &lt; 0, il décélère : c'est le freinage."},
                {"t": "fig", "name": "mruv_schema.png", "caption": "Schéma 19.5 — MRUV : cas accéléré (a·v > 0) et cas décéléré (a·v < 0)."},
                {"t": "fig", "name": "mruv_graphs.png", "caption": "Graphiques 19.2 — MRUV : x(t), v(t) et a(t) dans les cas accéléré et décéléré."},
                {"t": "fbox", "title": "Formulaire — MRUV", "rows": [
                    (r"$a = \frac{\Delta v}{\Delta t}$", "<b>Accélération constante</b> — a : m·s⁻². Calculer l'accélération à partir de la variation de vitesse."),
                    (r"$v(t) = v_0 + a t$", "<b>Vitesse</b> — v, v₀ : m·s⁻¹ ; a : m·s⁻² ; t : s. Calculer la vitesse à l'instant t."),
                    (r"$v_{\text{moy}} = \frac{v_0 + v}{2}$", "<b>Vitesse moyenne</b> — m·s⁻¹. Vitesse moyenne sur un intervalle à accélération constante."),
                    (r"$x(t) = x_0 + v_0 t + \frac{1}{2} a t^2$", "<b>Position (équation horaire)</b> — x, x₀ : m. Calculer la position à l'instant t."),
                    (r"$v^2 - v_0^2 = 2a(x - x_0)$", "<b>Relation sans le temps</b> — Relier vitesses et position sans connaître le temps."),
                ]},
            ]},
            {"id": "19E3", "title": "Mouvement rectiligne uniformément accéléré (MRUA)", "blocks": [
                {"t": "p", "text": "Le MRUA est le cas particulier du MRUV où la vitesse augmente : a &gt; 0 dans le sens du mouvement."},
                {"t": "fig", "name": "mrua_schema.png", "caption": "Schéma 19.6 — MRUA : distances de plus en plus grandes et vecteurs vitesse croissants."},
                {"t": "fig", "name": "mrua_graphs.png", "caption": "Graphiques 19.3 — MRUA : x(t) parabole, v(t) affine croissante et a(t) constante positive."},
                {"t": "fbox", "title": "Formulaire — MRUA", "rows": [
                    (r"$a(t) = a = \mathrm{cste} > 0$", "<b>Accélération positive constante</b> — m·s⁻². Accélération constante dans le sens du mouvement."),
                    (r"$v(t) = v_0 + a t$", "<b>Vitesse</b> — Calculer la vitesse croissante à l'instant t."),
                    (r"$d = v_0 t + \frac{1}{2} a t^2$", "<b>Distance parcourue</b> — d : m. Distance parcourue depuis l'origine des temps."),
                    (r"$v^2 - v_0^2 = 2 a d$", "<b>Relation sans le temps</b> — Relier les vitesses et la distance sans connaître t."),
                    (r"$t = \frac{v - v_0}{a}$", "<b>Temps pour atteindre une vitesse</b> — t : s. Durée nécessaire pour passer de v₀ à v."),
                ]},
            ]},
            {"id": "19E4", "title": "Grandeurs globales, freinage et arrêt", "blocks": [
                {"t": "fbox", "title": "Grandeurs globales et arrêt", "rows": [
                    (r"$v_{\text{moy}} = \frac{d_{\text{parcourue}}}{\Delta t}$", "<b>Vitesse moyenne globale</b> — m·s⁻¹. Vitesse moyenne totale, quelle que soit la variation intermédiaire de la vitesse."),
                    (r"$d_{\text{dép}} = \sqrt{(x_f - x_i)^2 + (y_f - y_i)^2}$", "<b>Norme du déplacement</b> — m. Distance en ligne droite entre position initiale et position finale."),
                    (r"$a_{\text{arrêt}} = \frac{v_0^2}{2d}$", "<b>Décélération nécessaire à l'arrêt</b> — m·s⁻². Décélération constante permettant de s'arrêter sur une distance d donnée."),
                    (r"$d_{\text{arrêt}} = v_0 t_r + \frac{v_0^2}{2a}$", "<b>Distance d'arrêt avec temps de réaction</b> — m. Additionner la distance de réaction et la distance de freinage."),
                ]},
                {"t": "note", "kind": "warn", "title": "UNITÉS À SURVEILLER",
                 "text": "Vitesse en m·s⁻¹, accélération en m·s⁻², distances en m, temps en s."},
                {"t": "note", "kind": "info", "title": "DISTINCTION CRITIQUE",
                 "text": "La distance parcourue suit la trajectoire ; la norme du déplacement relie seulement les positions initiale et finale."},
            ]},
            {"id": "19F", "title": "Méthode du demi-tour", "blocks": [
                {"t": "p", "text": "Pour détecter un demi-tour, suivre les trois étapes dans l'ordre."},
                {"t": "fig", "name": "demi_tour.png", "caption": "Schéma 19.7 — Demi-tour : v(t) s'annule et change de signe en t₀ ; position exacte x(t₀)."},
                {"t": "fbox", "title": "Détection du demi-tour", "rows": [
                    (r"$v(t_0) = 0$", "<b>1 · Résoudre v(t) = 0</b> — t₀ : s. Trouver l'instant t₀ de l'arrêt instantané."),
                    (r"$v(t_0 - \varepsilon)\, v(t_0 + \varepsilon) < 0$", "<b>2 · Vérifier le changement de signe de v(t)</b> — Prouver que le sens du mouvement s'inverse autour de t₀."),
                    (r"$x(t_0)$", "<b>3 · Calculer x(t₀)</b> — x(t₀) : m. Obtenir la position exacte du demi-tour dans l'équation horaire."),
                ]},
                {"t": "note", "kind": "warn", "title": "PIÈGE CLASSIQUE",
                 "text": "v(t₀) = 0 ne suffit pas : sans changement de signe, il n'y a pas de demi-tour."},
            ]},
        ],
    },
    {
        "num": "20", "title": "Les fonctions binaires",
        "subtitle": "Codage binaire, logique et interfaces électriques",
        "intro": [
            "Une <b>fonction binaire</b> associe à des entrées logiques des sorties logiques. Un <b>bit</b> vaut 0 ou 1 ; avec n "
            "bits, on peut coder 2ⁿ valeurs distinctes. Les tables de vérité donnent toutes les combinaisons lorsqu'elles "
            "évitent une ambiguïté.",
        ],
        "sections": [
            {"id": "20A", "title": "Définitions et codage binaire", "blocks": [
                {"t": "fbox", "title": "Codage binaire", "rows": [
                    (r"$N = 2^n$", "<b>Nombre de combinaisons binaires</b> — N sans unité ; n : nombre de bits. Déterminer le nombre de valeurs distinctes codables avec n bits."),
                ]},
                {"t": "table",
                 "head": ["Sens", "Grandeur transportée", "Exemple de codage", "Point de contrôle"],
                 "rows": [
                     ["Émission", "Information numérique", "Octet, trame, niveau logique", "Niveau de sortie compatible avec le support."],
                     ["Support", "Signal physique", "Tension, courant, lumière, radio", "Bruit, atténuation, bande passante."],
                     ["Réception", "Information restituée", "Comparaison à un seuil", "Niveau d'entrée et marge de bruit."],
                 ]},
            ]},
            {"id": "20B", "title": "Fonctions ET, OU et NON", "blocks": [
                {"t": "fbox", "title": "Portes logiques élémentaires", "rows": [
                    (r"$S = A \cdot B$", "<b>Fonction ET</b> — A, B, S : logique (0 ou 1). Sortie égale à 1 seulement si toutes les entrées valent 1."),
                    (r"$S = A + B$", "<b>Fonction OU</b> — Sortie égale à 1 dès qu'au moins une entrée vaut 1."),
                    (r"$S = \bar{A}$", "<b>Fonction NON</b> — Inverser le niveau logique de l'entrée."),
                ]},
                {"t": "table",
                 "head": ["A", "B", "S = A ET B", "S = A OU B", "S = NON A"],
                 "rows": [
                     ["0", "0", "0", "0", "1"],
                     ["0", "1", "0", "1", "1"],
                     ["1", "0", "0", "1", "0"],
                     ["1", "1", "1", "1", "0"],
                 ],
                 "widths": [0.12, 0.12, 0.26, 0.26, 0.24]},
                {"t": "fig", "name": "recueil_portes.png", "caption": "Schéma 20.1 — Schémas normalisés des portes ET, OU et NON avec leurs équations."},
            ]},
            {"id": "20C", "title": "Lois de De Morgan", "blocks": [
                {"t": "fbox", "title": "Lois de De Morgan", "rows": [
                    (r"$\overline{A \cdot B} = \overline{A} + \overline{B} \quad \text{et} \quad \overline{A + B} = \overline{A} \cdot \overline{B}$",
                     "<b>Lois de De Morgan</b> — A, B : logique. Transformer une combinaison de portes sans changer la fonction logique."),
                ]},
            ]},
            {"id": "20D", "title": "Niveaux électriques d'interface", "blocks": [
                {"t": "p", "text": "Les seuils dépendent de la famille logique ; les marges doivent être positives."},
                {"t": "fbox", "title": "Seuils et marges", "rows": [
                    (r"$V_e \leq V_{IL}$", "<b>Niveau bas d'entrée V_IL</b> — V. Vérifier qu'une tension d'entrée est reconnue comme niveau bas."),
                    (r"$V_e \geq V_{IH}$", "<b>Niveau haut d'entrée V_IH</b> — V. Vérifier qu'une tension d'entrée est reconnue comme niveau haut."),
                    (r"$V_s \leq V_{OL}$", "<b>Niveau bas de sortie V_OL</b> — V. Vérifier que la tension de sortie reste dans la plage basse."),
                    (r"$V_s \geq V_{OH}$", "<b>Niveau haut de sortie V_OH</b> — V. Vérifier que la tension de sortie reste dans la plage haute."),
                    (r"$V_{IL} - V_{OL} > 0 \quad ; \quad V_{OH} - V_{IH} > 0$", "<b>Marges basse et haute</b> — V. Vérifier que les sorties restent distinctes des seuils d'entrée."),
                ]},
                {"t": "fig", "name": "recueil_niveaux.png", "caption": "Schéma 20.2 — Niveaux d'entrée et de sortie, zone indéterminée et marges de bruit."},
                {"t": "note", "kind": "warn", "title": "PIÈGE CLASSIQUE",
                 "text": "Un niveau logique n'est pas une tension idéale unique : il existe une plage basse et une plage haute, avec "
                         "des seuils d'entrée et de sortie distincts. Une tension intermédiaire est indéterminée et ne doit pas être "
                         "utilisée comme niveau logique."},
            ]},
        ],
    },
    {
        "num": "21", "title": "Les fonctions linéaires",
        "subtitle": "Proportionnalité, méthodes de calcul et représentation graphique",
        "intro": [
            "Une fonction linéaire est de la forme f(x) = a·x. Elle décrit une proportionnalité directe : sa représentation "
            "graphique est une droite passant par l'origine.",
        ],
        "sections": [
            {"id": "21A", "title": "Définition et coefficient directeur", "blocks": [
                {"t": "fbox", "title": "Écriture d'une fonction linéaire", "rows": [
                    (r"$f(x) = a \cdot x$", "<b>Fonction linéaire</b> — a : unité de f(x) / unité de x. Décrire une proportionnalité directe ; a fixe la croissance, la décroissance ou la constance."),
                ]},
                {"t": "p", "text": "Le coefficient a joue un rôle essentiel : <b>a &gt; 0</b> donne une fonction croissante, <b>a &lt; 0</b> "
                     "une fonction décroissante, et <b>a = 0</b> une fonction constante."},
            ]},
            {"id": "21B", "title": "Méthodes de calcul étape par étape", "blocks": [
                {"t": "fbox", "title": "Méthodes de calcul", "rows": [
                    (r"$f(x_0) = a \cdot x_0$", "<b>Calcul d'une image</b> — Calculer f(x₀) en multipliant x₀ par a."),
                    (r"$x_0 = \frac{f(x_0)}{a} \quad (a \neq 0)$", "<b>Recherche d'un antécédent</b> — Trouver x₀ tel que f(x₀) ait la valeur demandée, lorsque a est non nul."),
                    (r"$a = \frac{f(x_0)}{x_0} \quad (x_0 \neq 0)$", "<b>Calcul du coefficient directeur</b> — Calculer a à partir d'un point (x₀, f(x₀)) du graphique ou d'un tableau."),
                    (r"$a = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$", "<b>Coefficient directeur avec deux points</b> — Calculer a à partir de deux points distincts du graphique."),
                ]},
                {"t": "p", "text": "<b>Lecture graphique :</b> lire les coordonnées d'un point, vérifier que la droite passe par "
                     "l'origine, puis calculer a avec deux points distincts."},
            ]},
            {"id": "21C", "title": "Tableau de valeurs et tracé graphique", "blocks": [
                {"t": "p", "text": "<b>Méthode :</b> 1) choisir des valeurs de x et calculer leurs images ; 2) reporter les couples "
                     "(x, f(x)) dans un repère gradué ; 3) tracer la droite passant par l'origine et ces points."},
                {"t": "table",
                 "head": ["x (m)", "f(x) = 2x (m)"],
                 "rows": [
                     ["-2", "-4"], ["-1", "-2"], ["0", "0"], ["1", "2"], ["2", "4"], ["3", "6"],
                 ],
                 "widths": [0.3, 0.3]},
                {"t": "fig", "name": "recueil_fonction_2x.png", "caption": "Graphique 21.1 — f(x) = 2x : droite passant par l'origine et les points (-2, -4), (0, 0) et (3, 6)."},
            ]},
            {"id": "21D", "title": "Exemples et exercices corrigés", "blocks": [
                {"t": "p", "text": "<b>Exercice 1 :</b> soit f(x) = 2x, avec x et f(x) en mètres."},
                {"t": "fbox", "title": "Exercice 1 — f(x) = 2x", "rows": [
                    (r"$f(3) = 2 \times 3 = 6$", "<b>Image de 3 m</b> — 3 : m ; coefficient 2 : sans unité ; f(3) : m."),
                    (r"$x = \frac{10}{2} = 5$", "<b>Antécédent de 10 m</b> — 10 : m ; x : m."),
                    (r"$a = \frac{4}{2} = 2$", "<b>Coefficient directeur</b> — à partir du point (2 m, 4 m) ; a : sans unité."),
                ]},
                {"t": "p", "text": "<b>Exercice 2 :</b> soit f(x) = 3x, avec x en secondes (s) et f(x) en mètres (m)."},
                {"t": "fbox", "title": "Exercice 2 — f(x) = 3x", "rows": [
                    (r"$f(2) = 3 \times 2 = 6$", "<b>Image de 2 s</b> — 2 : s ; coefficient 3 : m·s⁻¹ ; f(2) : m."),
                    (r"$x = \frac{12}{3} = 4$", "<b>Antécédent de 12 m</b> — 12 : m ; x : s."),
                    (r"$a = \frac{3}{1} = 3$", "<b>Coefficient directeur</b> — à partir du point (1 s, 3 m) ; a : m·s⁻¹."),
                ]},
                {"t": "p", "text": "<b>Exercice 3 :</b> soit f(x) = −1,5x ; a &lt; 0, la fonction est décroissante."},
                {"t": "fbox", "title": "Exercice 3 — f(x) = −1,5x", "rows": [
                    (r"$f(4) = -1{,}5 \times 4 = -6$", "<b>Image de 4</b> — calculer l'image d'un nombre avec un coefficient négatif."),
                    (r"$x = \frac{6}{-1{,}5} = -4$", "<b>Antécédent de 6</b> — trouver l'antécédent lorsque a est négatif."),
                ]},
                {"t": "note", "kind": "warn", "title": "POINT DE VIGILANCE",
                 "text": "Pour déterminer un antécédent ou le coefficient directeur, le dénominateur doit être non nul."},
            ]},
        ],
    },
]
