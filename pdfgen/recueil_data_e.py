# Chapter 22 — Les lois de Newton (données, style Recueil)

CHAPTERS = [
    {
        "num": "22", "title": "Les lois de Newton",
        "subtitle": "Forces, accélération et équilibre dans un référentiel galiléen",
        "intro": [
            "Les <b>lois de Newton</b> relient les forces extérieures à l'accélération d'un solide. En <b>statique</b>, le "
            "solide est en équilibre ; en <b>dynamique</b>, sa vitesse ou sa direction change. Le principe fondamental de "
            "la dynamique est valable dans un <b>référentiel galiléen</b>.",
            "Lien causal avec le <b>Chapitre 19</b> : les forces créent l'accélération ; cette accélération modifie ensuite "
            "la vitesse et la position. Après avoir trouvé une accélération constante a, on utilise les équations horaires "
            "du Chapitre 19.",
        ],
        "sections": [
            {"id": "22A", "title": "Principe fondamental de la dynamique (PFD)", "blocks": [
                {"t": "p", "text": "Faire le <b>bilan des forces extérieures</b>, choisir le référentiel galiléen, puis projeter "
                     "les forces sur les axes avant d'appliquer le PFD."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$\sum \vec{F} = m \vec{a}$", "<b>Principe fondamental de la dynamique</b> — ΣF : N ; m : kg ; a : m·s⁻². Dans un "
                     "référentiel galiléen, la résultante des forces extérieures produit l'accélération du centre de gravité G."),
                ]},
                {"t": "fig", "name": "recueil_solide_isole.png",
                 "caption": "Schéma 22.1 — Solide isolé avec G au centre. P vertical vers le bas, Rn vertical vers le haut, F "
                            "horizontal vers la droite, f horizontal vers la gauche et a diagonal vers le haut et la droite."},
                {"t": "p", "text": "Les forces extérieures sont projetées avant d'appliquer le PFD."},
                {"t": "note", "kind": "warn", "title": "POINT DE VIGILANCE — RÉFÉRENTIEL GALILÉEN",
                 "text": "Le PFD ΣF = m·a n'est applicable que dans un <b>référentiel galiléen</b>. Identifier le référentiel "
                         "avant de faire le bilan des forces."},
            ]},
            {"id": "22B", "title": "Les forces usuelles", "blocks": [
                {"t": "p", "text": "Les forces usuelles se représentent par des vecteurs appliqués au solide. Leur direction et "
                     "leur sens sont lus sur le schéma et dans l'énoncé."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$\vec{P} = m \vec{g}$", "<b>Poids P</b> — P : N ; m : kg ; g : m·s⁻². Force verticale vers le bas, appliquée "
                     "au centre de gravité G. Calculer le poids d'un solide de masse m."),
                    (r"$R_n \perp \text{support}$", "<b>Réaction normale Rn</b> — Rn : N ; angle avec le support : 90°. Force de "
                     "contact du support, perpendiculaire à la surface de contact."),
                    (r"$f = \mu R_n$", "<b>Frottements f</b> — f, Rn : N ; μ : sans unité. Modèle simplifié de Coulomb ; la force "
                     "est opposée au mouvement. Estimer l'intensité des frottements."),
                    (r"$\vec{T} \parallel \text{fil}$", "<b>Tension T d'un fil</b> — T : N. Force de traction dirigée le long du "
                     "fil, aux deux extrémités. Définir la direction de la traction."),
                ]},
                {"t": "note", "kind": "warn", "title": "PIÈGE CLASSIQUE — MASSE ET POIDS",
                 "text": "La masse m est en kilogrammes (kg) ; le poids P est une force en newtons (N). Ne pas écrire P = m : "
                         "la relation est P = m·g."},
                {"t": "fig", "name": "recueil_forces_usuelles.png",
                 "caption": "Schéma 22.2 — Quatre panneaux : poids vertical depuis G ; réaction normale perpendiculaire au "
                            "support ; frottement opposé à v ; tension T le long du fil aux deux extrémités."},
            ]},
            {"id": "22C", "title": "Applications types", "blocks": [
                {"t": "p", "text": "Pour chaque cas : dessiner le solide isolé, faire le bilan des forces, choisir un axe positif, "
                     "projeter le PFD, puis calculer a. Les accélérations sont constantes dans les modèles présentés."},
                {"t": "h3", "text": "Passerelle avec les équations horaires du Chapitre 19"},
                {"t": "fbox", "title": None, "rows": [
                    (r"$v(t) = v_0 + a t$", "<b>Vitesse</b> — v, v0 : m·s⁻¹ ; a : m·s⁻² ; t : s."),
                    (r"$x(t) = x_0 + v_0 t + \frac{1}{2} a t^2$", "<b>Position</b> — x, x0 : m. Convertir une accélération constante "
                     "obtenue par Newton en vitesse et position, avec les équations du Chapitre 19."),
                ]},
            ]},
            {"id": "22C.1", "title": "Chute libre verticale", "blocks": [
                {"t": "p", "text": "Sans frottement, seul le poids agit. Avec frottement, la force f s'oppose au mouvement vers le "
                     "bas. On choisit l'axe vertical positif vers le bas."},
                {"t": "fig", "name": "recueil_chute_libre.png",
                 "caption": "Schéma 22.3 — Deux panneaux de chute libre. À gauche, P et a verticaux vers le bas. À droite, f "
                            "vertical vers le haut, opposé à v vers le bas, tandis que P reste vers le bas."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$\sum F_z = m g \Rightarrow a = g$", "<b>Chute libre sans frottement</b> — F : N ; m : kg ; a, g : m·s⁻². "
                     "Déterminer l'accélération d'une chute libre sans frottement."),
                    (r"$m g - f = m a \Rightarrow a = g - \frac{f}{m}$", "<b>Chute libre avec frottement</b> — f, P : N ; m : kg ; "
                     "a, g : m·s⁻². Calculer l'accélération lorsque le frottement f s'oppose à la chute."),
                ]},
                {"t": "p", "text": "Comme a est constant, la passerelle du Chapitre 19 donne directement v(t) et x(t) avec la "
                     "valeur d'accélération trouvée."},
            ]},
            {"id": "22C.2", "title": "Mouvement sur un plan incliné", "blocks": [
                {"t": "p", "text": "On choisit l'axe x positif vers le bas du plan et l'axe y positif perpendiculairement vers "
                     "l'extérieur du support. Le poids est décomposé en une composante parallèle au plan et une composante "
                     "perpendiculaire."},
                {"t": "fig", "name": "recueil_plan_incline.png",
                 "caption": "Schéma 22.4 — Plan incliné d'angle α. P vertical vers le bas, Rn perpendiculaire au plan, f remonte "
                            "le plan et a descend le plan ; à droite, décomposition de P en Px et Py."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$P_x = m g \sin \alpha \quad ; \quad P_y = m g \cos \alpha$", "<b>Décomposition du poids</b> — Px, Py, P : N ; "
                     "m : kg ; g : m·s⁻² ; α : rad. Projeter le poids sur l'axe du plan et sur la normale."),
                    (r"$R_n - m g \cos \alpha = 0 \Rightarrow R_n = m g \cos \alpha$", "<b>Réaction normale sur le plan incliné</b> — "
                     "Rn, P : N. Calculer Rn lorsque l'accélération perpendiculaire au plan est nulle."),
                    (r"$m g \sin \alpha = m a \Rightarrow a = g \sin \alpha$", "<b>Accélération sans frottement</b> — P : N ; m : kg ; "
                     "a, g : m·s⁻² ; α : rad. Déterminer l'accélération du glissement sans frottement."),
                    (r"$m g \sin \alpha - f = m a \Rightarrow a = g(\sin \alpha - \mu \cos \alpha)$", "<b>Accélération avec frottement</b> "
                     "— f, P : N ; μ : sans unité. Tenir compte des frottements opposés au glissement vers le bas."),
                ]},
                {"t": "p", "text": "L'accélération étant constante, la passerelle du Chapitre 19 fournit v(t) et x(t) le long du "
                     "plan avec le a calculé."},
            ]},
            {"id": "22C.3", "title": "Système de deux corps liés par un fil — Atwood", "blocks": [
                {"t": "p", "text": "On suppose le fil et la poulie sans masse ni frottement : la tension T est la même dans le fil "
                     "et les deux accélérations ont la même norme a. Si m₁ &gt; m₂, on choisit m₁ descendant et m₂ montant."},
                {"t": "fig", "name": "recueil_atwood.png",
                 "caption": "Schéma 22.5 — Poulie en haut et fil vertical des deux côtés. P₁ et P₂ vers le bas, T vers le haut le "
                            "long du fil, a₁ vers le bas et a₂ vers le haut."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$m_1 g - T = m_1 a$", "<b>Atwood — corps 1</b> — P₁, T : N ; m₁ : kg ; a, g : m·s⁻². PFD pour m₁ avec l'axe "
                     "positif vers le bas."),
                    (r"$T - m_2 g = m_2 a$", "<b>Atwood — corps 2</b> — P₂, T : N ; m₂ : kg. PFD pour m₂ avec l'axe positif vers le haut."),
                    (r"$a = \frac{(m_1 - m_2)\, g}{m_1 + m_2}$", "<b>Atwood — accélération commune</b> — m₁, m₂ : kg ; a, g : m·s⁻². "
                     "Calculer a en additionnant les deux équations projetées."),
                    (r"$T = \frac{2 m_1 m_2\, g}{m_1 + m_2}$", "<b>Atwood — tension du fil</b> — T : N ; m₁, m₂ : kg ; g : m·s⁻². "
                     "Calculer la tension commune après avoir déterminé a."),
                ]},
                {"t": "note", "kind": "warn", "title": "POINT DE VIGILANCE — CONVENTIONS D'AXES",
                 "text": "Les signes des équations projetées dépendent de l'axe positif choisi. Conserver les mêmes conventions "
                         "pour les forces, l'accélération et les équations horaires."},
            ]},
            {"id": "22D", "title": "Statique — cas particulier du PFD", "blocks": [
                {"t": "p", "text": "À l'équilibre, l'accélération est nulle. Le PFD donne alors la condition d'équilibre des "
                     "forces. L'équilibre peut correspondre à un solide immobile ou à un mouvement rectiligne uniforme."},
                {"t": "fbox", "title": None, "rows": [
                    (r"$\sum \vec{F} = \vec{0} \Rightarrow \vec{a} = \vec{0}$", "<b>Condition d'équilibre</b> — ΣF : N ; a : m·s⁻². "
                     "Cas particulier du PFD lorsque l'accélération du solide est nulle. Caractériser l'équilibre d'un solide."),
                    (r"$R_n - m g = 0 \Rightarrow R_n = m g$", "<b>Équilibre vertical sur plan horizontal</b> — Rn, P : N ; m : kg ; "
                     "g : m·s⁻². Calculer la réaction normale d'un objet immobile sur un plan horizontal."),
                ]},
                {"t": "fig", "name": "recueil_equilibre_horizontal.png",
                 "caption": "Schéma 22.6 — Objet immobile sur un plan horizontal. P est vertical vers le bas et Rn vertical vers le "
                            "haut avec la même longueur ; la résultante ΣF est nulle."},
                {"t": "note", "kind": "info", "title": "DISTINCTION CRITIQUE — ÉQUILIBRE",
                 "text": "ΣF = 0 implique a = 0, donc une vitesse constante : le solide peut être immobile ou en mouvement "
                         "rectiligne uniforme."},
                {"t": "note", "kind": "example", "title": "MÉTHODE DE RÉSOLUTION",
                 "text": "Relier les forces, choisir le référentiel et les axes, projeter le PFD, calculer a, puis appliquer les "
                         "équations horaires du Chapitre 19."},
            ]},
        ],
    },
]
