# Chapters 06-10 — Recueil technique (données)

CHAPTERS = [
    {
        "num": "06", "title": "Géométrie et cinématique",
        "subtitle": "Repères, trajectoires et relations utiles",
        "intro": [
            "Les relations de géométrie servent à décrire les positions et les trajectoires. Les mouvements simples "
            "sont regroupés par type pour éviter de mélanger vitesse moyenne, vitesse instantanée et accélération.",
        ],
        "sections": [
            {"id": "6A", "title": "Géométrie du point et du cercle", "blocks": [
                {"t": "fbox", "title": "Géométrie du point et du cercle", "rows": [
                    (r"$d = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$", "<b>Distance entre deux points</b> — m. Longueur du segment AB dans un repère orthonormé."),
                    (r"$\cos\theta = \frac{a}{h} \quad ; \quad \sin\theta = \frac{o}{h} \quad ; \quad \tan\theta = \frac{o}{a}$",
                     "<b>Relations trigonométriques</b> — sans unité. Valables dans un triangle rectangle ; θ est un angle aigu."),
                    (r"$x^2 + y^2 = r^2$", "<b>Cercle centré à l'origine</b> — m. Équation cartésienne d'un cercle de rayon r."),
                    (r"$L = 2\pi r \quad ; \quad A = \pi r^2$", "<b>Périmètre et aire du cercle</b> — m ; m². Grandeurs géométriques de base."),
                    (r"$s = r\theta$", "<b>Longueur d'arc</b> — m ; m ; rad. θ doit être exprimé en radians."),
                ]},
            ]},
            {"id": "6B", "title": "Mouvements simples", "blocks": [
                {"t": "fbox", "title": "Mouvements simples", "rows": [
                    (r"$v = \frac{d}{t} \quad ; \quad d = vt \quad ; \quad t = \frac{d}{v}$", "<b>Mouvement rectiligne uniforme</b> — m/s ; m ; s. Vitesse constante ; la distance parcourue est proportionnelle à la durée."),
                    (r"$v = v_0 + at \quad ; \quad x = x_0 + v_0 t + \frac{1}{2}at^2 \quad ; \quad v^2 - v_0^2 = 2a(x - x_0)$",
                     "<b>Mouvement rectiligne uniformément varié</b> — m/s ; m/s² ; m. Accélération constante ; les trois relations sont équivalentes avec les mêmes conditions initiales."),
                    (r"$v_{\text{moy}} = \frac{d_{\text{parcourue}}}{\Delta t}$", "<b>Vitesse moyenne</b> — m/s. Rapport entre distance totale parcourue et durée totale, indépendamment des variations intermédiaires."),
                    (r"$d_{\mathrm{dép}} = \sqrt{(x_f - x_i)^2 + (y_f - y_i)^2}$", "<b>Norme du déplacement</b> — m. Le déplacement relie la position finale à la position initiale ; il ne dépend pas du chemin suivi."),
                    (r"$v_{\mathrm{arrêt}} = \frac{v_0^2}{2d}$", "<b>Décélération nécessaire à l'arrêt</b> — m/s². Modèle à décélération constante ; d est la distance d'arrêt disponible."),
                    (r"$d_{\mathrm{arrêt}} = v_0 t_r + \frac{v_0^2}{2a}$", "<b>Distance d'arrêt</b> — m. Additionne la distance de réaction pendant le temps tᵣ et la distance de freinage."),
                ]},
            ]},
            {"id": "6C", "title": "Demi-tour, fonctions et seuils", "blocks": [
                {"t": "fbox", "title": "Demi-tour, fonctions et seuils", "rows": [
                    (r"$x(t) = x_0 + v_0 t + \frac{1}{2} a t^2 \quad ; \quad v(t) = v_0 + a t$", "<b>Demi-tour ou inversion</b> — m ; m/s. L'inversion du signe de la vitesse correspond au passage par un extremum de position si l'accélération reste constante."),
                    (r"$y = ax + b$", "<b>Fonction affine</b> — selon les grandeurs. a est la pente et b l'ordonnée à l'origine ; une droite ne passe pas nécessairement par l'origine."),
                    (r"$y = kx$", "<b>Fonction linéaire</b> — selon les grandeurs. Cas particulier de fonction affine avec b = 0 ; la grandeur est proportionnelle."),
                    (r"$x_{\text{seuil}} = \frac{y_{\text{seuil}} - b}{a}$", "<b>Seuil d'une fonction affine</b> — selon les grandeurs. Valeur d'entrée pour laquelle la sortie atteint un seuil donné ; a doit être non nul."),
                ]},
            ]},
        ],
    },
    {
        "num": "07", "title": "Signaux, logique et binaire",
        "subtitle": "Du signal physique à la décision logique",
        "intro": [
            "Cette partie sépare le signal, le codage binaire et la fonction logique. Les tables de vérité et de "
            "transfert sont données en entier lorsqu'elles évitent une ambiguïté.",
        ],
        "sections": [
            {"id": "7A", "title": "Signal, échantillonnage et codage", "blocks": [
                {"t": "fbox", "title": "Signal, échantillonnage et codage", "rows": [
                    (r"$T_e = \frac{1}{f_e} \quad ; \quad f_e = \frac{1}{T_e}$", "<b>Période et fréquence d'échantillonnage</b> — s ; Hz. Une période d'échantillonnage trop grande fait perdre l'information rapide du signal."),
                    (r"$N = 2^n$", "<b>Nombre de combinaisons binaires</b> — sans unité. Avec n bits, on peut coder 2ⁿ valeurs distinctes."),
                    (r"$D = \frac{\Delta}{2^n}$", "<b>Quantum d'un convertisseur</b> — unité du signal. Plus le nombre de bits est grand, plus le pas de quantification est fin."),
                    (r"$SNR \approx 6{,}02n + 1{,}76$", "<b>Rapport signal-bruit idéal</b> — dB. Estimation pour un convertisseur parfait ; le résultat dépend de la définition du signal et du bruit."),
                ]},
            ]},
            {"id": "7B", "title": "Algèbre booléenne et portes", "blocks": [
                {"t": "fbox", "title": "Algèbre booléenne et portes", "rows": [
                    (r"$S = A \cdot B$", "<b>Fonction ET</b> — logique. La sortie vaut 1 seulement si toutes les entrées valent 1."),
                    (r"$S = A + B$", "<b>Fonction OU</b> — logique. La sortie vaut 1 dès qu'au moins une entrée vaut 1."),
                    (r"$S = \overline{A}$", "<b>Fonction NON</b> — logique. La sortie est l'inverse logique de l'entrée."),
                    (r"$\overline{A \cdot B} = \overline{A} + \overline{B} \quad ; \quad \overline{A + B} = \overline{A} \cdot \overline{B}$",
                     "<b>Lois de De Morgan</b> — logique. Permettent de transformer une combinaison de portes en une autre sans changer la fonction."),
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
                {"t": "p", "text": "<i>Pour NON, la colonne A suffit : la colonne B n'a pas d'effet sur la sortie.</i>"},
                {"t": "fig", "name": "recueil_portes.png",
                 "caption": "Schéma 7.1 — ET, OU et NON : symbole, équation et lecture de la sortie."},
            ]},
            {"id": "7C", "title": "Temps, bruit et niveaux électriques", "blocks": [
                {"t": "fbox", "title": "Temps, bruit et niveaux électriques", "rows": [
                    (r"$T = t_r + t_f + t_{\text{haut}} + t_{\text{bas}}$", "<b>Période d'un signal logique</b> — s. Somme des temps de montée, de descente et des plateaux ; dépend de la forme réelle du signal."),
                    (r"$t_{pd} = \frac{t_{pHL} + t_{pLH}}{2}$", "<b>Temps de propagation moyen</b> — s. Moyenne des temps de propagation vers l'état bas et vers l'état haut."),
                    (r"$t_{\text{marge}} = T - t_{su} - t_h$", "<b>Marge de temps</b> — s. Illustre la contrainte entre période, temps d'établissement et temps de maintien."),
                    (r"$P_{\text{dyn}} = \alpha C V^2 f$", "<b>Puissance dynamique</b> — W. Puissance liée aux commutations ; α est l'activité, C la capacité commutée et f la fréquence."),
                    (r"$P_{\text{stat}} = V I_{\text{fuite}}$", "<b>Puissance statique</b> — W. Puissance dissipée hors commutation, liée aux courants de fuite."),
                ]},
                {"t": "table",
                 "head": ["Sens", "Grandeur transportée", "Exemple de codage", "Point de contrôle"],
                 "rows": [
                     ["Émission", "Information numérique", "Octet, trame, niveau logique", "Niveau de sortie compatible avec le support."],
                     ["Support", "Signal physique", "Tension, courant, lumière, radio", "Bruit, atténuation, bande passante."],
                     ["Réception", "Information restituée", "Comparaison à un seuil", "Niveau d'entrée et marge de bruit."],
                 ]},
                {"t": "p", "text": "La chaîne de transfert se lit toujours dans le sens émetteur → support → récepteur."},
                {"t": "table",
                 "head": ["Paramètre", "Signification", "Condition utile"],
                 "rows": [
                     ["V_IL", "Tension d'entrée garantie comme niveau bas", "V_e ≤ V_IL"],
                     ["V_IH", "Tension d'entrée garantie comme niveau haut", "V_e ≥ V_IH"],
                     ["V_OL", "Tension de sortie maximale au niveau bas", "V_s ≤ V_OL"],
                     ["V_OH", "Tension de sortie minimale au niveau haut", "V_s ≥ V_OH"],
                     ["Marge basse", "Écart entre seuil d'entrée bas et sortie basse", "V_IL − V_OL > 0"],
                     ["Marge haute", "Écart entre sortie haute et seuil d'entrée haut", "V_OH − V_IH > 0"],
                 ]},
                {"t": "note", "kind": "warn", "title": "PIÈGE CLASSIQUE",
                 "text": "Un niveau logique n'est pas une tension idéale unique : il existe une plage basse et une plage haute, "
                         "avec des seuils d'entrée et de sortie distincts. Une tension intermédiaire est indéterminée et ne doit "
                         "pas être utilisée comme niveau logique."},
            ]},
        ],
    },
    {
        "num": "08", "title": "Outils : organigramme, SysML, algorithme et Python",
        "subtitle": "De l'analyse du besoin au code",
        "intro": [
            "Les outils sont présentés par usage : décrire un processus, décrire un système, puis écrire un "
            "algorithme. Les schémas et les tableaux se lisent de gauche à droite ou de haut en bas selon le type "
            "de représentation.",
        ],
        "sections": [
            {"id": "8A", "title": "Organigramme", "blocks": [
                {"t": "table",
                 "head": ["Forme", "Fonction", "Quand l'utiliser", "Exemple"],
                 "rows": [
                     ["Ovale", "Début ou fin", "Ouvrir et fermer le processus", "Début"],
                     ["Rectangle", "Action ou traitement", "Calcul, affectation, appel", "Calculer P = U × I"],
                     ["Losange", "Décision", "Test avec deux sorties", "P > seuil ?"],
                     ["Parallélogramme", "Entrée ou sortie", "Lire ou afficher une donnée", "Lire U, I"],
                     ["Flèche", "Sens du flux", "Relier les étapes", "Suite du processus"],
                 ]},
            ]},
            {"id": "8B", "title": "SysML", "blocks": [
                {"t": "table",
                 "head": ["Diagramme", "Question traitée", "Éléments typiques"],
                 "rows": [
                     ["Contexte", "Qui utilise le système et dans quel environnement ?", "Acteurs, système, flux externes"],
                     ["Exigences", "Que doit faire le système et sous quelles contraintes ?", "Exigence, contrainte, dérivation"],
                     ["Blocs", "De quoi le système est-il composé ?", "Blocs, ports, interfaces"],
                     ["Activités", "Quel est l'enchaînement des actions ?", "Action, décision, flux"],
                     ["États", "Comment le système évolue-t-il ?", "État, transition, événement"],
                 ]},
                {"t": "p", "text": "Le diagramme de blocs fixe la structure ; le pseudo-code fixe la logique ; l'organigramme rend cette logique visible."},
                {"t": "p", "text": "<i>Flux d'information : besoin → exigences → architecture → commande → traitement → sortie.</i>"},
                {"t": "p", "text": "Le modèle SysML décrit le système ; le pseudo-code fixe l'algorithme ; l'organigramme rend le contrôle visible."},
            ]},
            {"id": "8C", "title": "Pseudo-code, Python et correspondance", "blocks": [
                {"t": "table",
                 "head": ["Idée", "Pseudo-code", "Python"],
                 "rows": [
                     ["Lire une valeur", "Lire U", "U = float(input(\"U : \"))"],
                     ["Affecter", "P ← U × I", "P = U * I"],
                     ["Tester", "Si P > seuil alors", "if P > seuil:"],
                     ["Répéter", "Pour i de 1 à n faire", "for i in range(1, n + 1):"],
                     ["Afficher", "Afficher P", "print(P)"],
                 ]},
                {"t": "p", "text": "Le pseudo-code reste indépendant du langage ; Python ajoute les détails de syntaxe et de typage."},
                {"t": "p", "text": "<i>Exemple : lire deux grandeurs, calculer, comparer à un seuil, puis conclure.</i>"},
            ]},
        ],
    },
    {
        "num": "09", "title": "Innovation et analyse fonctionnelle",
        "subtitle": "Vocabulaire normalisé et critères de décision",
        "intro": [
            "Les notions voisines sont distinguées par leur objet et leur résultat. Une innovation n'est pas seulement "
            "une idée nouvelle : elle doit être mise en œuvre et produire un effet reconnu.",
        ],
        "sections": [
            {"id": None, "title": "Définitions indispensables", "blocks": [
                {"t": "table",
                 "head": ["Notion", "Définition", "Critère de reconnaissance"],
                 "rows": [
                     ["Innovation", "Mise en œuvre réussie d'une nouveauté qui apporte une valeur d'usage.", "Nouveauté + mise en œuvre + valeur perçue."],
                     ["Invention", "Création technique ou conceptuelle nouvelle, pas nécessairement diffusée.", "Nouveauté et faisabilité, sans exigence de diffusion."],
                     ["Amélioration", "Progrès incrémental sur une solution existante.", "Gain mesurable sans changer le principe."],
                     ["Conception", "Activité qui transforme un besoin en solution.", "Démarche de définition, pas nécessairement nouveauté."],
                     ["Fonction", "Service rendu par une solution pour répondre à un besoin.", "Formulée par un verbe et un objet."],
                     ["Fonction d'usage", "Effet attendu par l'utilisateur.", "Répond au besoin perçu."],
                     ["Fonction technique", "Effet interne nécessaire au fonctionnement.", "Contribue à la fonction d'usage."],
                     ["Contrainte", "Condition imposée au système.", "Limite le domaine des solutions."],
                     ["Besoin", "Écart entre une situation constatée et une situation souhaitée.", "Formulé sans solution imposée."],
                     ["Valeur", "Bénéfice perçu rapporté au coût ou à l'effort.", "Jugement d'usage, pas simple caractéristique."],
                 ]},
            ]},
            {"id": None, "title": "Innovation : comparaison avec les notions voisines", "blocks": [
                {"t": "table",
                 "head": ["Notion", "Nouveauté", "Mise en œuvre", "Valeur d'usage", "Diffusion"],
                 "rows": [
                     ["Innovation", "Oui", "Oui", "Oui", "Oui, au moins locale"],
                     ["Invention", "Oui", "Pas toujours", "Pas toujours", "Non exigée"],
                     ["Amélioration", "Relative", "Oui", "Gain incrémental", "Selon le cas"],
                     ["Conception", "Variable", "Oui", "Vise la réponse au besoin", "Non exigée"],
                 ]},
                {"t": "p", "text": "Une invention peut rester sans diffusion ; une innovation suppose une mise en œuvre et un effet utile."},
                {"t": "note", "kind": "warn", "title": "DISTINCTION CRITIQUE",
                 "text": "Innover ne signifie pas inventer un objet entièrement nouveau. Une innovation peut combiner des "
                         "solutions existantes, à condition que la mise en œuvre produise un changement d'usage ou de valeur identifiable."},
            ]},
        ],
    },
    {
        "num": "10", "title": "Conversions exhaustives",
        "subtitle": "Tableaux de conversion et pièges d'unités",
        "intro": [
            "Les conversions sont regroupées par grandeur. Toujours convertir avant de calculer, puis vérifier "
            "l'ordre de grandeur du résultat.",
        ],
        "sections": [
            {"id": None, "title": "Préfixes du Système international", "blocks": [
                {"t": "table",
                 "head": ["Préfixe", "Symbole", "Facteur", "Exemple"],
                 "rows": [
                     ["téra", "T", "10¹²", "1 THz = 10¹² Hz"],
                     ["giga", "G", "10⁹", "1 GW = 10⁹ W"],
                     ["méga", "M", "10⁶", "1 MΩ = 10⁶ Ω"],
                     ["kilo", "k", "10³", "1 kW = 10³ W"],
                     ["hecto", "h", "10²", "1 hPa = 10² Pa"],
                     ["déci", "d", "10⁻¹", "1 dm = 10⁻¹ m"],
                     ["centi", "c", "10⁻²", "1 cm = 10⁻² m"],
                     ["milli", "m", "10⁻³", "1 mA = 10⁻³ A"],
                     ["micro", "μ", "10⁻⁶", "1 μF = 10⁻⁶ F"],
                     ["nano", "n", "10⁻⁹", "1 ns = 10⁻⁹ s"],
                     ["pico", "p", "10⁻¹²", "1 pF = 10⁻¹² F"],
                 ]},
            ]},
            {"id": None, "title": "Longueurs, surfaces et volumes", "blocks": [
                {"t": "table",
                 "head": ["Grandeur", "Relation", "Exemple"],
                 "rows": [
                     ["Longueur", "1 km = 1 000 m ; 1 cm = 0,01 m ; 1 mm = 0,001 m", "2,5 cm = 0,025 m"],
                     ["Surface", "1 m² = 10⁴ cm² = 10⁶ mm²", "3 mm² = 3 × 10⁻⁶ m²"],
                     ["Volume", "1 m³ = 1 000 L ; 1 L = 1 dm³ = 10⁻³ m³", "2 L = 2 × 10⁻³ m³"],
                     ["Angle", "180° = π rad ; 1 tr = 2π rad", "90° = π/2 rad"],
                 ]},
            ]},
            {"id": None, "title": "Masse, temps et fréquence", "blocks": [
                {"t": "table",
                 "head": ["Grandeur", "Relation", "Exemple"],
                 "rows": [
                     ["Masse", "1 kg = 1 000 g ; 1 t = 1 000 kg", "450 g = 0,450 kg"],
                     ["Temps", "1 h = 60 min = 3 600 s ; 1 ms = 10⁻³ s", "2 h 15 min = 8 100 s"],
                     ["Fréquence", "1 kHz = 10³ Hz ; 1 MHz = 10⁶ Hz", "50 Hz = 0,05 kHz"],
                     ["Période", "T = 1/f ; f = 1/T", "f = 50 Hz donne T = 0,02 s"],
                 ]},
            ]},
            {"id": None, "title": "Énergie, puissance, pression et débit", "blocks": [
                {"t": "table",
                 "head": ["Grandeur", "Relation", "Exemple"],
                 "rows": [
                     ["Énergie", "1 kWh = 3,6 × 10⁶ J ; 1 cal ≈ 4,18 J", "2 kWh = 7,2 × 10⁶ J"],
                     ["Puissance", "1 kW = 10³ W ; 1 ch ≈ 735,5 W", "1,5 kW = 1 500 W"],
                     ["Pression", "1 bar = 10⁵ Pa ; 1 atm ≈ 1,013 × 10⁵ Pa", "2 bar = 2 × 10⁵ Pa"],
                     ["Débit volumique", "1 m³/s = 1 000 L/s", "0,5 L/s = 5 × 10⁻⁴ m³/s"],
                     ["Température", "T(K) = θ(°C) + 273,15", "20 °C = 293,15 K"],
                 ]},
            ]},
        ],
    },
]
