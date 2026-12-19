# Chapters 02-06 — Composants séparés, un chapitre par composant (données)
# Formules de base + calculs chiffrés détaillés pour chaque composant.

CHAPTERS = [
    {
        "num": "02", "title": "Conducteur et résistance",
        "subtitle": "Formules de base et calcul de la résistance d'un fil",
        "intro": [
            "Un <b>conducteur ohmique</b> suit la loi d'ohm. Sa résistance dépend de sa longueur L, de sa "
            "section S et de la résistivité du matériau ρ.",
        ],
        "sections": [
            {"id": "2A", "title": "Formules de base", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$R = \frac{\rho L}{S}$", "<b>Résistance d'un conducteur</b> — R : Ω ; ρ : Ω·m ; L : m ; S : m². La résistance croît avec la longueur et la résistivité, diminue avec la section."),
                    (r"$U = RI \quad ; \quad I = \frac{U}{R} \quad ; \quad R = \frac{U}{I}$", "<b>Loi d'ohm</b> — U : V ; I : A ; R : Ω. Les trois écritures sont équivalentes."),
                    (r"$\Delta U = RI$", "<b>Chute de tension</b> — ΔU : V. Pour une liaison aller-retour : ΔU = 2RI."),
                    (r"$P_J = RI^2 \quad ; \quad P = UI$", "<b>Pertes Joule et puissance</b> — P : W. Toute résistance transforme l'énergie électrique en chaleur."),
                    (r"$G = \frac{1}{R} \quad ; \quad R(T) = R_0[1 + \alpha(T - T_0)]$", "<b>Conductance et dépendance thermique</b> — G : S ; α : K⁻¹. Modèle linéaire au premier ordre."),
                ]},
            ]},
            {"id": "2B", "title": "Exemple chiffré — calcul complet", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$R = \frac{1{,}7 \times 10^{-8} \times 10}{1{,}5 \times 10^{-6}} \approx 0{,}113\ \Omega$",
                     "<b>Étape 1 — résistance du fil</b> — Cuivre ρ = 1,7×10⁻⁸ Ω·m ; L = 10 m ; S = 1,5 mm² = 1,5×10⁻⁶ m²."),
                    (r"$\Delta U = RI = 0{,}113 \times 2 \approx 0{,}23\ \mathrm{V}$", "<b>Étape 2 — chute de tension</b> — pour I = 2 A."),
                    (r"$P_J = RI^2 = 0{,}113 \times 2^2 \approx 0{,}45\ \mathrm{W}$", "<b>Étape 3 — pertes Joule</b> — puissance dissipée en chaleur."),
                ]},
                {"t": "note", "kind": "warn", "title": "UNITÉS À SURVEILLER",
                 "text": "Convertir la section en m² (1 mm² = 10⁻⁶ m²) et la longueur en m avant de calculer, sinon le "
                         "résultat est faux d'un facteur 10 ou plus."},
            ]},
        ],
    },
    {
        "num": "03", "title": "Condensateur",
        "subtitle": "Charge, capacité et énergie stockée",
        "intro": [
            "Un <b>condensateur</b> stocke une charge Q proportionnelle à la tension U aux bornes de sa "
            "capacité C. La capacité dépend de la géométrie et du diélectrique.",
        ],
        "sections": [
            {"id": "3A", "title": "Formules de base", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$Q = CU \quad ; \quad C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}$", "<b>Charge d'un condensateur</b> — Q : C ; C : F ; U : V. Les trois écritures sont équivalentes."),
                    (r"$C = \frac{\varepsilon S}{e}$", "<b>Capacité d'un condensateur plan</b> — C : F ; ε : F/m ; S : m² ; e : m. Augmente avec la surface et la permittivité."),
                    (r"$i = C \frac{du}{dt}$", "<b>Courant dans un condensateur</b> — i : A. Le courant dépend de la vitesse de variation de la tension ; en continu idéal, i = 0."),
                    (r"$E = \frac{1}{2} C U^2 \quad ; \quad E = \frac{Q^2}{2C}$", "<b>Énergie stockée</b> — E : J. Énergie emmagasinée dans le champ électrique, libérée à la décharge."),
                ]},
            ]},
            {"id": "3B", "title": "Exemple chiffré — calcul complet", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$Q = CU = 100 \times 10^{-6} \times 12 = 1{,}2 \times 10^{-3}\ \mathrm{C}$", "<b>Étape 1 — charge</b> — C = 100 µF ; U = 12 V : Q = 1,2 mC."),
                    (r"$E = \frac{1}{2} C U^2 = \frac{1}{2} \times 100 \times 10^{-6} \times 12^2 \approx 7{,}2 \times 10^{-3}\ \mathrm{J}$", "<b>Étape 2 — énergie stockée</b> — E = 7,2 mJ."),
                    (r"$E = \frac{Q^2}{2C} = \frac{(1{,}2 \times 10^{-3})^2}{2 \times 100 \times 10^{-6}} \approx 7{,}2 \times 10^{-3}\ \mathrm{J}$", "<b>Vérification</b> — la seconde écriture redonne la même énergie."),
                ]},
            ]},
        ],
    },
    {
        "num": "04", "title": "Bobine",
        "subtitle": "Tension, énergie magnétique et impédance",
        "intro": [
            "Une <b>bobine</b> (inductance L) s'oppose aux variations de courant : sa tension aux bornes est "
            "proportionnelle à la dérivée du courant.",
        ],
        "sections": [
            {"id": "4A", "title": "Formules de base", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$u = L \frac{di}{dt}$", "<b>Tension aux bornes d'une bobine</b> — u : V ; L : H ; di/dt : A/s. Une variation brutale de courant crée une surtension."),
                    (r"$E = \frac{1}{2} L i^2$", "<b>Énergie stockée</b> — E : J. Énergie stockée dans le champ magnétique, proportionnelle au carré du courant."),
                    (r"$Z_L = L\omega \quad ; \quad \omega = 2\pi f$", "<b>Impédance inductive</b> — Z_L : Ω. La bobine bloque davantage les hautes fréquences."),
                ]},
            ]},
            {"id": "4B", "title": "Exemple chiffré — calcul complet", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$E = \frac{1}{2} L i^2 = \frac{1}{2} \times 10 \times 10^{-3} \times 2^2 = 20 \times 10^{-3}\ \mathrm{J}$", "<b>Étape 1 — énergie</b> — L = 10 mH ; i = 2 A : E = 20 mJ."),
                    (r"$\omega = 2\pi f = 2\pi \times 50 \approx 314\ \mathrm{rad/s}$", "<b>Étape 2 — pulsation</b> — pour f = 50 Hz."),
                    (r"$Z_L = L\omega = 10 \times 10^{-3} \times 314 \approx 3{,}14\ \Omega$", "<b>Étape 3 — impédance</b> — la bobine s'oppose au courant alternatif."),
                ]},
            ]},
        ],
    },
    {
        "num": "05", "title": "Diode",
        "subtitle": "Modèle exponentiel et modèle de seuil",
        "intro": [
            "Une <b>diode</b> laisse passer le courant dans un seul sens. Au-delà de son seuil de conduction, "
            "le courant augmente très vite.",
        ],
        "sections": [
            {"id": "5A", "title": "Formules de base", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$I = I_S\left(e^{\frac{U}{nU_T}} - 1\right)$", "<b>Modèle exponentiel</b> — I : A ; I_S : A ; U : V ; n : sans unité ; U_T : V. Décrit la conduction dans le sens passant."),
                    (r"$U \approx U_D$", "<b>Modèle de seuil simplifié</b> — U_D : V (≈ 0,7 V pour le silicium). La diode passante impose une chute presque constante."),
                    (r"$I = \frac{E - U_D}{R}$", "<b>Courant dans un circuit série diode-résistance</b> — I : A ; E : V ; R : Ω. Déduit de la loi des mailles."),
                ]},
            ]},
            {"id": "5B", "title": "Exemple chiffré — calcul complet", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$I = \frac{E - U_D}{R} = \frac{5 - 0{,}7}{330} \approx 13\ \mathrm{mA}$", "<b>Calcul du courant</b> — E = 5 V ; U_D = 0,7 V (silicium) ; R = 330 Ω : I ≈ 13 mA."),
                    (r"$P = U_D I = 0{,}7 \times 13 \times 10^{-3} \approx 9 \times 10^{-3}\ \mathrm{W}$", "<b>Puissance dissipée dans la diode</b> — P ≈ 9 mW, à comparer aux limites du composant."),
                ]},
            ]},
        ],
    },
    {
        "num": "06", "title": "Transistor bipolaire",
        "subtitle": "Régime actif, commutation et dissipation",
        "intro": [
            "Un <b>transistor bipolaire</b> est piloté par le courant de base I_B : le courant de collecteur "
            "I_C vaut β fois I_B en régime actif. En commutation, il faut garantir la saturation.",
        ],
        "sections": [
            {"id": "6A", "title": "Formules de base", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$I_C = \beta I_B \quad ; \quad I_E = I_C + I_B$", "<b>Régime actif</b> — I : A ; β : sans unité. Le courant de collecteur est piloté par le courant de base."),
                    (r"$I_B > \frac{I_C}{\beta_{\min}}$", "<b>Condition de saturation (commutation)</b> — garantir un courant de base suffisant avec une marge de sécurité."),
                    (r"$P_C = U_{CE} I_C$", "<b>Dissipation du transistor</b> — P_C : W. Puissance dissipée dans le transistor, à comparer aux limites thermiques du boîtier."),
                ]},
            ]},
            {"id": "6B", "title": "Exemple chiffré — calcul complet", "blocks": [
                {"t": "fbox", "title": None, "rows": [
                    (r"$I_C = \beta I_B = 100 \times 20 \times 10^{-6} = 2 \times 10^{-3}\ \mathrm{A}$", "<b>Étape 1 — courant de collecteur</b> — β = 100 ; I_B = 20 µA : I_C = 2 mA."),
                    (r"$I_B > \frac{I_C}{\beta_{\min}} = \frac{2 \times 10^{-3}}{50} = 40\ \mu\mathrm{A}$", "<b>Étape 2 — vérification de saturation</b> — avec β_min = 50, il faudrait I_B > 40 µA : avec 20 µA le transistor n'est pas saturé."),
                    (r"$P_C = U_{CE} I_C = 5 \times 2 \times 10^{-3} = 10 \times 10^{-3}\ \mathrm{W}$", "<b>Étape 3 — dissipation</b> — pour U_CE = 5 V : P_C = 10 mW."),
                ]},
            ]},
        ],
    },
]
