# Chapters 11-18 — Recueil technique (données, fiches de révision)

CHAPTERS = [
    {
        "num": "11", "title": "Mesures, incertitudes et organigramme",
        "subtitle": "De la mesure brute à une conclusion compatible avec une référence ou un cahier des charges",
        "intro": [
            "Mesurande : grandeur que l'on cherche à connaître. x : valeur mesurée, xi : mesure brute, N : nombre de "
            "répétitions. x̂ : moyenne, sₙ₋₁ : écart-type expérimental, u(x) : incertitude-type, uA : type A, uB : type B, "
            "uc : composée, U(x) : élargie, ur : relative. Toutes les incertitudes sont dans l'unité de x.",
        ],
        "sections": [
            {"id": "11A", "title": "Incertitudes et compatibilité", "blocks": [
                {"t": "fbox", "title": "Moyennes, incertitudes et compatibilité", "rows": [
                    (r"$\hat{x} = \frac{1}{N} \sum x_i \quad ; \quad s_{n-1} = \sqrt{\frac{1}{N-1} \sum (x_i - \hat{x})^2}$",
                     "<b>Moyenne et dispersion</b> — x̂ et sₙ₋₁ dans l'unité de x ; N sans unité."),
                    (r"$u_A(\hat{x}) = \frac{s_{n-1}}{\sqrt{N}}$", "<b>Incertitude de type A</b> — Diminue quand N augmente ; caractérise la dispersion des répétitions."),
                    (r"$u_B = \frac{\Delta}{\sqrt{3}} \;\; ; \;\; \frac{q}{\sqrt{12}} \;\; ; \;\; \frac{\Delta}{\sqrt{6}} \;\; ; \;\; \frac{U_{\text{const}}}{k}$",
                     "<b>Incertitude de type B</b> — uniforme ; résolution q ; triangulaire ; certificat. Δ : demi-tolérance constructeur ; q : plus petite graduation ; k : facteur de couverture."),
                    (r"$u_c(y) = \sqrt{\sum (\partial f/\partial x_i)^2 \, u(x_i)^2} \quad ; \quad U(x) = k \, u_c(x)$",
                     "<b>Incertitude composée et élargie</b> — Entrées indépendantes ; k = 2 ≈ 95 %, k = 3 ≈ 99,7 %. Les dérivées ∂f/∂xi sont les coefficients de sensibilité."),
                    (r"$z = \frac{|\hat{x} - x_{\text{réf}}|}{u(x)} \quad ; \quad \text{compatible si } z \leq 2$", "<b>Compatibilité avec une référence</b> — z sans unité ; xréf et u(x̂) dans l'unité de x."),
                ]},
                {"t": "p", "text": "<b>Règle d'arrondi et écriture finale :</b> arrondir u(x) au supérieur à 1 ou 2 chiffres "
                     "significatifs, puis arrondir x̂ à la même décimale que u(x). Écrire x = x̂ ± u(x) [unité] ou "
                     "x = x̂ ± U(x) [unité] (k = ...). Ne jamais écrire plus de décimales que l'incertitude ne le permet."},
            ]},
            {"id": "11B", "title": "Organigramme de la démarche de mesure", "blocks": [
                {"t": "ol", "items": [
                    "Placer l'ovale « Début » en haut, puis descendre verticalement : le sens de lecture est haut → bas.",
                    "Utiliser un losange pour toute question à deux issues ; écrire « Oui » à gauche et « Non » à droite.",
                    "Employer un rectangle pour un calcul ou un traitement, un parallélogramme pour une entrée/sortie.",
                    "Faire converger les branches après le calcul de u_c, sans croiser les flèches ; terminer par un ovale « Fin ».",
                ]},
                {"t": "note", "kind": "warn", "title": "ERREUR À ÉVITER",
                 "text": "Une branche sans issue ou une flèche qui traverse un bloc. Chaque décision doit avoir exactement "
                         "deux sorties."},
            ]},
            {"id": "11C", "title": "Formulaire — Mesures et écarts", "blocks": [
                {"t": "fbox", "title": "Statistiques et incertitudes", "rows": [
                    (r"$\hat{x} = \frac{1}{N}\Sigma x_i \; ; \; s^2 = \frac{1}{N-1}\Sigma (x_i - \hat{x})^2$", "x_i, x̂, s dans l'unité de x ; s² dans l'unité de x au carré."),
                    (r"$s_{n-1} = \sqrt{s^2} \; ; \; \sigma = \sqrt{\frac{1}{N}\Sigma (x_i - \hat{x})^2}$", "sₙ₋₁ : écart-type expérimental ; σ : écart-type de population ; même unité que x."),
                    (r"$CV\,(\%) = \frac{s_{n-1}}{|\hat{x}|} \times 100 \; ; \; u_A(\hat{x}) = \frac{s_{n-1}}{\sqrt{N}}$", "CV sans unité (ou %) ; u_A dans l'unité de x."),
                    (r"$u_c^2(y) = \Sigma (\partial f/\partial x_i)^2 u(x_i)^2 \; ; \; U = k\,u_c$", "Entrées indépendantes ; U dans l'unité de y ; k sans unité."),
                    (r"$u_r = \frac{u(x)}{|x|} \; ; \; U_r = \frac{U(x)}{|x|} \; ; \; x = \hat{x} \pm U(x)\,[\text{unité}]$", "u_r et U_r sans unité ; écriture finale avec l'unité de x et k précisé."),
                ]},
                {"t": "fbox", "title": "Écarts, erreurs et qualité", "rows": [
                    (r"$E_j = \hat{x} - x_{\text{réf}} \; ; \; C = -E_j$", "E_j : erreur de justesse ; C : correction à ajouter ; unité de x."),
                    (r"$e_{\text{abs}} = |x_{\text{mes}} - x_{\text{réf}}| \; ; \; e_{\text{rel}} = \frac{|x_{\text{mes}} - x_{\text{réf}}|}{|x_{\text{réf}}|} \times 100$", "e_abs dans l'unité de x ; e_rel en %."),
                    (r"$z = \frac{|x_{\text{mes}} - x_{\text{réf}}|}{u} \; ; \; E_N = \frac{|x_1 - x_2|}{\sqrt{u_1^2 + u_2^2}} \; ; \; E_n = \frac{|x_1 - x_2|}{\sqrt{U_1^2 + U_2^2}}$",
                     "z ≤ 2 : compatible ; E_N ≤ 2 : compatible ; E_n ≤ 1 : compatible."),
                    (r"$P_i = \frac{(\partial f/\partial x_i)^2\, u(x_i)^2}{u_c(y)^2} \times 100\,\%$", "Part de variance de la contribution xi à l'incertitude composée."),
                ]},
                {"t": "table",
                 "head": ["Question", "Critère", "Décision"],
                 "rows": [
                     ["La mesure est-elle compatible avec la référence ?", "z ≤ 2", "Compatible ; sinon écart significatif à analyser."],
                     ["Deux résultats sont-ils compatibles ?", "E_N ≤ 2 ou E_n ≤ 1", "Comparables selon le niveau d'incertitude choisi."],
                     ["Le produit respecte-t-il la tolérance ?", "LSL ≤ y_mes − U et y_mes + U ≤ USL", "Conforme si tout l'intervalle élargi est dans les limites."],
                     ["Quelle source domine l'incertitude ?", "P_i la plus grande", "Prioriser l'action sur cette contribution."],
                 ]},
                {"t": "p", "text": "Fidélité : dispersion faible. Justesse : moyenne proche de la référence. Exactitude : les deux à la fois."},
            ]},
            {"id": "11D", "title": "Démarche — Prévoir, Mesurer, Traiter, Valider, Analyser", "blocks": [
                {"t": "fbox", "title": "Formules de chaque étape", "rows": [
                    (r"$y_{\text{mod}} = f(x_1, \dots, x_m) \; ; \; m_{\text{inf}} = y_{\text{mod}} - y_{\text{min}} \; ; \; m_{\text{sup}} = y_{\text{max}} - y_{\text{mod}}$", "<b>1 Prévoir</b> — Modèle, marges théoriques et écart admissible avant mesure."),
                    (r"$x_{\text{corr},i} = x_{\text{lu},i} + C \; ; \; u_q = q/\sqrt{12} \; ; \; u_{\text{tol}} = \Delta/\sqrt{3} \; ; \; R = x_{\max} - x_{\min}$", "<b>2 Mesurer</b> — Correction d'étalonnage, incertitudes instrument et étendue brute."),
                    (r"$\hat{x} = \frac{1}{N}\Sigma x_i \; ; \; u_A = s_{n-1}/\sqrt{N} \; ; \; U = k\,u_c \; ; \; y = ax + b\,(a, b, R^2)$", "<b>3 Traiter les données</b> — Statistiques, combinaison, régression et présentation du résultat."),
                    (r"$e_{\text{rel}} = \frac{e_{\text{abs}}}{|x_{\text{réf}}|} \times 100\,\% \; ; \; z = |x_{\text{mes}} - x_{\text{réf}}|/u \leq 2$", "<b>4 Valider</b> — Comparer à la référence, au cahier des charges et aux tolérances (E_N ≤ 2, E_n ≤ 1)."),
                    (r"$P_i = \frac{(\partial f/\partial x_i)^2 u(x_i)^2}{u_c(y)^2} \times 100\,\% \; ; \; E_j = \hat{x} - x_{\text{réf}} \; ; \; CV = \frac{s_{n-1}}{|\hat{x}|} \times 100\,\%$", "<b>5 Analyser</b> — Contribution dominante, effet de N, justesse, dispersion, critique du modèle et amélioration."),
                ]},
                {"t": "note", "kind": "info", "title": "BOUCLE D'AMÉLIORATION",
                 "text": "Analyser → Prévoir / Mesurer lorsque l'hypothèse, le capteur ou le protocole doit être revu. Ne pas "
                         "valider avant de traiter les données, ni analyser sans revenir sur les hypothèses."},
            ]},
        ],
    },
    {
        "num": "12", "title": "Carte heuristique — structurer et mémoriser",
        "subtitle": "Organiser des idées autour d'un thème central",
        "intro": [
            "La carte heuristique organise des idées autour d'un thème central. Elle sert à structurer des idées, "
            "mémoriser un cours, cadrer un projet ou explorer les causes d'un problème, sans imposer une lecture linéaire.",
        ],
        "sections": [
            {"id": None, "title": "Comment construire ce schéma", "blocks": [
                {"t": "ol", "items": [
                    "Placer le <b>thème central</b> au milieu : un mot-clé court, encadré ou illustré.",
                    "Tracer <b>4 à 7 branches principales</b> épaisses et courbées ; une couleur distincte par branche.",
                    "Ajouter des <b>sous-branches</b> plus fines pour les détails, formules et exemples.",
                    "Garder <b>un mot-clé court par branche</b> ; éviter les phrases longues.",
                    "Respecter la <b>hiérarchie visuelle</b> : trait et texte plus fins en s'éloignant du centre ; lecture dans le sens horaire.",
                    "Ajouter des <b>pictogrammes</b> et des <b>liens transversaux en pointillés</b> entre branches reliées.",
                ]},
                {"t": "note", "kind": "warn", "title": "ERREURS À ÉVITER",
                 "text": "Phrases complètes, surcharge de texte, couleurs aléatoires, branches non hiérarchisées."},
            ]},
            {"id": None, "title": "Lecture pédagogique", "blocks": [
                {"t": "p", "text": "Une branche principale répond à une question de premier niveau. Les sous-branches précisent le "
                     "« quoi », le « comment » ou le « pourquoi ». Le lien en pointillés signale une dépendance ou un critère "
                     "commun, pas une simple proximité."},
                {"t": "p", "text": "<i>Exemple : concevoir un système connecté — une couleur par branche, un mot-clé par nœud, "
                     "lecture horaire. La position, l'épaisseur et la couleur portent la hiérarchie ; le lien en pointillés relie "
                     "« Tests » aux critères du besoin.</i>"},
            ]},
        ],
    },
    {
        "num": "13", "title": "Méthode Agile et tableau Kanban",
        "subtitle": "Itérer par petits cycles, rendre le flux visible et limiter le travail en cours",
        "intro": [],
        "sections": [
            {"id": None, "title": "Méthode Agile", "blocks": [
                {"t": "p", "text": "L'agilité est <b>itérative et incrémentale</b> : des cycles courts, les <b>sprints</b> de 1 à 4 "
                     "semaines, produisent des livrables testés fréquemment. Elle accepte le changement et préfère une version "
                     "utilisable à un plan figé."},
                {"t": "p", "text": "<b>Rôles Scrum :</b> <b>Product Owner</b> : porte le besoin et priorise le backlog. "
                     "<b>Scrum Master</b> : facilite, protège le cadre et lève les blocages. <b>Équipe</b> : conçoit, réalise et teste l'incrément."},
                {"t": "p", "text": "<b>Cérémonies :</b> Sprint Planning → Daily Stand-up (15 min) → Sprint Review (démonstration) "
                     "→ Sprint Retrospective (amélioration)."},
            ]},
            {"id": None, "title": "Tableau Kanban", "blocks": [
                {"t": "p", "text": "Le Kanban est un pilotage visuel en <b>flux tiré</b> : on avance une carte quand une place se "
                     "libère, pas pour remplir une colonne. Il rend l'avancement et la surcharge visibles."},
                {"t": "ol", "items": [
                    "Définir les <b>colonnes d'état</b>, du début à « Terminé ».",
                    "Créer des <b>cartes tâches</b> : identifiant, titre court, responsable, priorité.",
                    "Fixer une <b>limite WIP</b> : nombre maximal de cartes simultanées dans une colonne.",
                    "Faire avancer les cartes de gauche à droite dès qu'une place se libère : <b>flux tiré</b>.",
                    "Repérer les <b>goulots</b> : une colonne saturée ou une carte bloquée.",
                ]},
                {"t": "fbox", "title": "Indicateur de flux", "rows": [
                    (r"$\text{Temps de cycle moyen} = \frac{\text{WIP}}{\text{Débit}}$",
                     "WIP : nombre de tâches en cours ; débit : tâches terminées par unité de temps ; temps de cycle dans la même unité de temps."),
                ]},
                {"t": "p", "text": "<b>Comment construire ces schémas :</b> cycle — partir du Product Backlog, suivre les flèches "
                     "dans le sens du sprint, puis revenir par Review/Rétro. Kanban — colonnes d'état de gauche à droite, cartes de "
                     "même taille, limite WIP affichée dans l'en-tête, goulot signalé par une couleur et une flèche. <b>Erreur :</b> "
                     "confondre colonne et responsable, ou remplir une colonne au-delà du WIP."},
            ]},
        ],
    },
    {
        "num": "14", "title": "Méthode 6-3-5 — brainwriting",
        "subtitle": "Produire un grand nombre d'idées en silence, par écrit, puis les enrichir par rotation",
        "intro": [],
        "sections": [
            {"id": None, "title": "Principe et déroulé", "blocks": [
                {"t": "p", "text": "La méthode 6-3-5 est une technique de <b>créativité collective écrite</b> : elle évite qu'une "
                     "seule voix monopolise la parole. <b>6</b> participants, <b>3</b> idées par tour, <b>5</b> minutes par tour. "
                     "Le calcul complet est <b>6 × 3 × 6 = 108 idées</b> en 30 minutes d'écriture."},
                {"t": "ol", "items": [
                    "<b>Cadrage</b> : écrire une question ouverte précise en haut de chaque feuille — « Comment pourrions-nous... ? ».",
                    "<b>Tour 1 (5 min, silence)</b> : chaque participant écrit 3 idées sur la ligne 1.",
                    "<b>Rotation</b> : passer sa feuille au voisin de droite.",
                    "<b>Tours 2 à 6</b> : lire les idées déjà écrites, puis ajouter 3 nouvelles idées en rebondissant, combinant ou améliorant.",
                    "<b>Clôture</b> : regrouper, supprimer les doublons, classer par thèmes, voter et choisir les actions.",
                ]},
                {"t": "p", "text": "<b>Règles d'or :</b> silence total pendant l'écriture, aucun jugement, idées courtes et "
                     "claires. <b>Erreur :</b> évaluer une idée pendant le tour, ou écrire une phrase complète illisible."},
            ]},
            {"id": None, "title": "Pourquoi ça fonctionne", "blocks": [
                {"t": "p", "text": "L'écrit protège l'égalité de parole ; la rotation force la lecture des productions des autres ; "
                     "la contrainte de temps réduit l'autocensure. La qualité vient après la quantité, lors du tri collectif."},
            ]},
            {"id": None, "title": "Grille de rotation (exemple)", "blocks": [
                {"t": "table",
                 "head": ["", "Idée 1", "Idée 2", "Idée 3"],
                 "rows": [
                     ["Tour 1", "carte unique pour tous", "badge d'accès sans contact", "école qui guide"],
                     ["Tour 2", "carte + 3/6 de secours", "badge + carte temporaire", "école + retour voisin"],
                     ["Tour 3", "—", "—", "—"],
                     ["Tour 4", "—", "—", "—"],
                     ["Tour 5", "—", "—", "—"],
                     ["Tour 6", "—", "—", "—"],
                 ]},
                {"t": "p", "text": "<i>3 idées par tour, 6 tours : enrichissement par retour. Tracer 3 colonnes et 6 lignes, numéroter "
                     "les tours ; le cercle de rotation se lit dans le sens horaire. <b>Erreur :</b> ajouter une 4ᵉ idée ou sortir du "
                     "silence pendant le tour.</i>"},
            ]},
        ],
    },
    {
        "num": "15", "title": "Scénario d'usage et storyboard",
        "subtitle": "Raconter l'interaction, puis la traduire en vignettes lisibles",
        "intro": [],
        "sections": [
            {"id": None, "title": "Scénario d'usage — à l'écrit", "blocks": [
                {"t": "p", "text": "Le scénario raconte l'interaction d'un utilisateur avec le système. Il précise le contexte, "
                     "l'objectif et les réactions ; il ne décrit pas encore l'écran."},
                {"t": "ol", "items": [
                    "<b>Persona</b> : qui ? besoins, contraintes, niveau technique.",
                    "<b>Contexte</b> : où, quand, environnement, appareil, humeur.",
                    "<b>Déclencheur et objectif</b> : pourquoi agit-il ?",
                    "<b>Étapes chronologiques</b> : action utilisateur → réponse système → émotion.",
                    "<b>Cas limite</b> : panne, erreur, oubli, perte de réseau.",
                    "<b>Résultat final</b> : bénéfice concret obtenu.",
                ]},
            ]},
            {"id": None, "title": "Storyboard — en images", "blocks": [
                {"t": "p", "text": "Le storyboard traduit le scénario en <b>vignettes façon bande dessinée</b>. Il rend visibles "
                     "l'ordre, les actions et les points de friction."},
                {"t": "ol", "items": [
                    "Découper le scénario en <b>4 à 8 vignettes numérotées</b>.",
                    "Dessiner un <b>croquis simple</b> : bonshommes bâtons suffisent, l'action doit être claire.",
                    "Ajouter <b>1 à 2 phrases de légende</b>, l'émotion et les annotations d'interface.",
                ]},
                {"t": "p", "text": "<b>Comment construire ce schéma :</b> commencer par le contexte, puis le déclencheur, l'action, "
                     "l'interaction écran, l'imprévu et le résultat. Garder le même personnage et le même appareil d'une case à "
                     "l'autre. <b>Erreur :</b> dessiner des détails décoratifs qui masquent l'action."},
            ]},
            {"id": None, "title": "Storyboard complet en six cases (exemple)", "blocks": [
                {"t": "table",
                 "head": ["Case", "Contenu", "Annotation"],
                 "rows": [
                     ["1 · Contexte", "Nadia, 34 ans, pressée, dans un hall bruyant.", "bruit, urgence"],
                     ["2 · Déclencheur", "Elle cherche une salle sur son téléphone.", "besoin de localiser"],
                     ["3 · Action", "Elle lance l'application et saisit « B204 ».", "saisie de la salle"],
                     ["4 · Interaction écran", "L'écran montre le plan et un bouton « Y aller ».", "plan = CTA"],
                     ["5 · Imprévu / ajustement", "Le réseau coupe : elle utilise le plan hors ligne.", "mode hors ligne"],
                     ["6 · Résultat", "Elle arrive à temps : soulagement, salle trouvée.", "objectif atteint"],
                 ]},
                {"t": "p", "text": "Le storyboard garde le même personnage, le même appareil et une action par case. Les cases 5 et 6 "
                     "montrent que l'imprévu fait partie du scénario, pas seulement le chemin idéal."},
            ]},
        ],
    },
    {
        "num": "16", "title": "Conception universelle et maquette d'interface",
        "subtitle": "Concevoir pour le plus grand nombre dès l'origine, puis vérifier la structure avant les couleurs",
        "intro": [],
        "sections": [
            {"id": None, "title": "Les sept principes de Ronald Mace", "blocks": [
                {"t": "p", "text": "La conception universelle vise des objets et interfaces utilisables par <b>le plus grand nombre "
                     "dès l'origine</b>, sans adaptation stigmatisante. Chaque principe s'illustre dans l'interface."},
                {"t": "ol", "items": [
                    "<b>Usage équitable</b> — mêmes moyens pour tous : commande vocale et boutons, sans imposer un seul canal.",
                    "<b>Souplesse d'emploi</b> — plusieurs chemins : recherche, favoris, navigation par catégories.",
                    "<b>Simplicité et intuition</b> — un objectif clair par écran, libellés explicites, pas de jargon.",
                    "<b>Information perceptible</b> — ne jamais dépendre que de la couleur : ajouter texte, icône, motif.",
                    "<b>Tolérance à l'erreur</b> — annuler, confirmer, messages qui expliquent la correction.",
                    "<b>Effort physique minimal</b> — cibles accessibles, gestes simples, pas de double saisie inutile.",
                    "<b>Dimensions et espace adaptés</b> — cibles tactiles ≥ 44 × 44 px, espacement suffisant, texte lisible.",
                ]},
            ]},
            {"id": None, "title": "Wireframe et progression", "blocks": [
                {"t": "ol", "items": [
                    "Lister les besoins et les tâches prioritaires ; choisir un écran par objectif.",
                    "Découper la page en grille : en-tête, contenu, action principale, navigation.",
                    "Hiérarchiser visuellement : titre, information, action ; tester la lecture sans couleur.",
                ]},
                {"t": "note", "kind": "warn", "title": "ERREUR",
                 "text": "Commencer par la charte graphique avant d'avoir vérifié la structure et les contrastes."},
                {"t": "p", "text": "<b>Progression :</b> <b>Croquis papier</b> → <b>wireframe</b> (gris, structure) → <b>mockup</b> "
                     "(couleurs, charte) → <b>prototype interactif</b> (cliquable). Le wireframe ne décore pas : il teste la "
                     "hiérarchie et la circulation. Les pastilles du wireframe annoté renvoient aux principes 1, 3, 4, 6 et 7."},
            ]},
        ],
    },
    {
        "num": "17", "title": "Ergonomie IHM — Fitts et contraste",
        "subtitle": "Prédire le temps de pointage et vérifier formellement la lisibilité des couleurs",
        "intro": [],
        "sections": [
            {"id": None, "title": "Loi de Fitts", "blocks": [
                {"t": "fbox", "title": "Loi de Fitts", "rows": [
                    (r"$T = a + b \cdot \log_2(D/W + 1) \quad ; \quad ID = \log_2(D/W + 1)$",
                     "T : temps de pointage (s) ; a : temps constant d'initiation (s) ; b : perte empirique (s/bit) ; D : distance "
                     "départ → centre de la cible ; W : largeur de la cible dans l'axe du mouvement ; ID : indice de difficulté (bits)."),
                    (r"$T = a + b \cdot \log_2(2D/W) \quad ; \quad IP = ID / T$",
                     "Formule historique ; IP : débit d'information (bits/s). Pour comparer des dispositifs, garder les mêmes unités pour D et W."),
                ]},
                {"t": "fig", "name": "recueil_fitts.png",
                 "caption": "Schéma 17.1 — Loi de Fitts : T croît linéairement avec ID = log₂(D/W + 1) ; agrandir W et réduire D."},
                {"t": "p", "text": "<b>Règles pratiques :</b> agrandir W et réduire D. Les bords et coins sont rapides à la souris ; "
                     "la zone du pouce est rapide sur mobile tactile. Une cible étroite au fond d'un écran est défavorable."},
                {"t": "p", "text": "<b>Exemple chiffré :</b> D = 300 px, W = 60 px → D/W = 5 ; ID = log₂(6) = 2,585 bits. Avec "
                     "a = 0,20 s et b = 0,10 s/bit ; T = 0,20 + 0,10 × 2,585 = 0,459 s. Si W passe à 120 px, ID = 1,585 bit et "
                     "T = 0,359 s ; la cible plus large réduit le temps. D se mesure jusqu'au centre de la cible ; W est la largeur "
                     "dans l'axe du mouvement."},
                {"t": "p", "text": "<b>Comment construire / lire :</b> placer le curseur de départ à gauche, tracer D jusqu'au centre "
                     "de la cible, puis coter W perpendiculairement à l'axe du mouvement. Tracer la droite T en fonction de ID avec "
                     "les mêmes unités. <b>Erreur :</b> mesurer W perpendiculairement au mouvement ou oublier le +1 dans la forme Shannon."},
            ]},
            {"id": None, "title": "Contraste formel — WCAG 2.1/2.2 et RGAA", "blocks": [
                {"t": "fbox", "title": "Luminance et ratio de contraste", "rows": [
                    (r"$R_{sRGB} = R/255 \; ; \; G_{sRGB} = G/255 \; ; \; B_{sRGB} = B/255$", "Composantes 8 bits (0 à 255) ramenées à [0, 1]."),
                    (r"$c = c_{sRGB}/12{,}92 \; (c_{sRGB} \leq 0{,}04045) \; ; \; c = \left(\frac{c_{sRGB} + 0{,}055}{1{,}055}\right)^{2{,}4} \; (\text{sinon})$",
                     "Linéarisation de chaque composante avant le calcul de la luminance."),
                    (r"$L = 0{,}2126\,R + 0{,}7152\,G + 0{,}0722\,B \quad ; \quad CR = \frac{L_1 + 0{,}05}{L_2 + 0{,}05}$",
                     "L : luminance relative (0 noir à 1 blanc) ; L₁ ≥ L₂ ; CR sans unité, de 1:1 à 21:1."),
                ]},
                {"t": "p", "text": "<b>Seuils :</b> AA texte normal ≥ 4,5:1 ; grand texte / composants UI ≥ 3:1. AAA texte normal ≥ 7:1 ; "
                     "grand texte ≥ 4,5:1. Ne jamais utiliser la couleur seule pour porter une information."},
                {"t": "note", "kind": "warn", "title": "ERREURS DE CALCUL À ÉVITER",
                 "text": "Linéariser chaque composante avant L ; ne pas appliquer la formule sRGB directement à la moyenne ; ordonner "
                         "L₁ ≥ L₂ ; arrondir seulement à la fin. Le ratio n'est pas un pourcentage : 4,5:1 ne signifie pas 4,5 %."},
            ]},
        ],
    },
    {
        "num": "18", "title": "Analyse système — besoins, contexte, cycle de vie et SysML",
        "subtitle": "Choisir la représentation selon la question posée, pas selon l'habitude",
        "intro": [],
        "sections": [
            {"id": None, "title": "Les six représentations", "blocks": [
                {"t": "table",
                 "head": ["Représentation", "Quand :", "Construire :"],
                 "rows": [
                     ["1 · Bête à cornes", "Exprimer le besoin, au début, sans solution technique.", "Système au centre ; répondre à « À qui rend-il service ? », « Sur quoi agit-il ? », « Dans quel but ? » avec trois flèches."],
                     ["2 · Diagramme de contexte", "Délimiter le système et ses échanges avec l'extérieur.", "Système au centre ; acteurs/milieux autour ; flèches nommées matière, énergie, information."],
                     ["3 · Cycle de vie", "Lire les phases et les impacts d'un produit sur sa durée de vie.", "Chaîne Conception → Production → Distribution → Utilisation → Maintenance → Fin de vie / Recyclage ; ajouter les flux clés."],
                     ["4 · SysML — exigences", "Relier le besoin à des exigences vérifiables.", "Blocs avec id et text : relations deriveReqt, satisfy, verify, refine ; une exigence doit être testable."],
                     ["5 · SysML — comportement", "Décrire ce que fait le système et dans quel ordre.", "Choisir le diagramme selon la question : cas d'utilisation (uc), séquence (sd), états (stm), activité (act)."],
                     ["6 · SysML — structure", "Décrire l'architecture, la composition et les flux internes.", "bdd pour la composition ; ibd pour le câblage interne, les ports et les interfaces."],
                 ]},
            ]},
            {"id": None, "title": "Quelle question → quel diagramme", "blocks": [
                {"t": "table",
                 "head": ["Quelle question je me pose ?", "Quel diagramme choisir ?", "Réponse attendue"],
                 "rows": [
                     ["À qui le système rend-il service ?", "Bête à cornes", "Besoin, usagers, milieu"],
                     ["Quelles sont les frontières et les échanges ?", "Contexte", "Acteurs, flux externes"],
                     ["Que doit faire le système ?", "Exigences / cas d'utilisation", "Exigences vérifiables, acteurs"],
                     ["Comment se comporte-t-il dans le temps ?", "Séquence / états / activité", "Scénario, transition, flux"],
                     ["Comment est-il construit et câblé ?", "bdd / ibd", "Composition, ports, interfaces"],
                 ]},
            ]},
        ],
    },
]
