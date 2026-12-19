# Chapters 01-05 — Recueil technique (données)

CHAPTERS = [
    {
        "num": "01", "title": "Circuits électriques",
        "subtitle": "Bases non nommées, notations nommées, régimes alternatifs",
        "intro": [
            "Lecture de haut en bas : les relations générales sont posées d'abord, puis les notations propres "
            "aux dipôles et aux réseaux. Les écritures équivalentes d'une même loi sont regroupées pour éviter "
            "les doublons.",
        ],
        "sections": [
            {"id": "1A", "title": "Grandeurs et relations de base", "blocks": [
                {"t": "fbox", "title": "Grandeurs et relations de base", "rows": [
                    (r"$U = RI \quad ; \quad I = \frac{U}{R} \quad ; \quad R = \frac{U}{I}$",
                     "<b>Loi d'ohm locale</b> — V ; A ; Ω. Relie la tension aux bornes d'un conducteur ohmique, "
                     "l'intensité qui le traverse et sa résistance. Les trois écritures sont équivalentes."),
                    (r"$G = \frac{1}{R}$", "<b>Conductance</b> — S. Inverse de la résistance ; elle mesure la facilité du passage du courant."),
                    (r"$Q = It \quad ; \quad I = \frac{Q}{t} \quad ; \quad t = \frac{Q}{I}$",
                     "<b>Charge transportée</b> — C ; A ; s. Charge traversant une section pendant une durée donnée. À intensité constante uniquement."),
                    (r"$Q = Ne \quad ; \quad N = \frac{Q}{e}$", "<b>Charge quantifiée</b> — C ; sans unité ; C. La charge est un multiple de la charge élémentaire e ; N est un nombre entier de porteurs."),
                    (r"$P = UI \quad ; \quad P = RI^2 \quad ; \quad P = \frac{U^2}{R}$",
                     "<b>Puissance électrique</b> — W ; V ; A ; Ω. Puissance absorbée ou fournie par un dipôle. Les deux dernières formes supposent un conducteur ohmique."),
                    (r"$W = Pt \quad ; \quad t = \frac{W}{P}$", "<b>Énergie électrique</b> — J ; W ; s. Énergie transférée pendant une durée. Pour les factures, le kilowattheure vaut 3,6 × 10⁶ J."),
                    (r"$p = ui$", "<b>Puissance instantanée</b> — W. Puissance à un instant donné, valable aussi lorsque tension et courant varient."),
                    (r"$T = \frac{1}{f} \quad ; \quad f = \frac{1}{T} \quad ; \quad \omega = 2\pi f = \frac{2\pi}{T}$",
                     "<b>Période, fréquence, pulsation</b> — s ; Hz ; rad/s. Caractérise un signal périodique ; la pulsation est la vitesse angulaire équivalente."),
                ]},
            ]},
            {"id": "1B", "title": "Tension, générateurs et récepteurs", "blocks": [
                {"t": "fbox", "title": "Tension, générateurs et récepteurs", "rows": [
                    (r"$U_{AB} = V_A - V_B$", "<b>Tension entre deux points</b> — V. Différence de potentiel orientée de A vers B ; une tension peut être négative selon l'orientation choisie."),
                    (r"$U = E - rI$", "<b>Générateur réel</b> — V ; V ; Ω ; A. La tension disponible diminue lorsque le courant débité augmente ; r représente la résistance interne."),
                    (r"$U = E' + rI$", "<b>Récepteur réel</b> — V ; V ; Ω ; A. La tension à appliquer doit vaincre la force électromotrice du récepteur et sa résistance interne."),
                    (r"$\sum I_{\text{entrant}} = \sum I_{\text{sortant}}$", "<b>Loi des nœuds</b> — A. La charge ne s'accumule pas à un nœud : ce qui entre ressort, en valeurs algébriques ou orientées."),
                    (r"$\sum \Delta U = 0$", "<b>Loi des mailles</b> — V. La somme des variations de potentiel le long d'une maille fermée est nulle, en respectant les orientations."),
                ]},
                {"t": "note", "kind": "warn", "title": "POINT DE VIGILANCE",
                 "text": "Une tension se mesure entre deux points, tandis qu'un courant traverse une branche. Ne jamais "
                         "confondre la flèche de tension et la flèche de courant : la convention récepteur les oriente en "
                         "sens opposés, la convention générateur les oriente dans le même sens."},
            ]},
            {"id": "1C", "title": "Réseaux : Thévenin, Millman, puissances", "blocks": [
                {"t": "fbox", "title": "Réseaux et puissances", "rows": [
                    (r"$U = E_{\text{Th}} - R_{\text{Th}}I$", "<b>Modèle de Thévenin</b> — V ; V ; Ω ; A. Tout réseau linéaire vu de deux bornes peut être remplacé par une source de tension et une résistance série."),
                    (r"$U_{AB} = \frac{\sum_{i} U_i/R_i}{\sum_{i} 1/R_i}$", "<b>Théorème de Millman</b> — V. Donne le potentiel d'un nœud à partir des branches qui y arrivent. Chaque branche est modélisée par une source Ui en série avec Ri."),
                    (r"$\eta = \frac{P_{\text{utile}}}{P_{\text{absorbée}}}$", "<b>Rendement</b> — sans unité. Rapport entre la puissance réellement utile et la puissance absorbée ; toujours ≤ 1 pour un convertisseur passif."),
                    (r"$P_{\text{utile}} = P_{\text{absorbée}} - P_{\text{pertes}}$", "<b>Bilan de puissance</b> — W. La puissance utile est ce qui reste après avoir retiré les pertes, principalement Joule et pertes de conversion."),
                    (r"$S = UI \quad ; \quad P = UI\cos\varphi \quad ; \quad Q = UI\sin\varphi$",
                     "<b>Puissances en alternatif</b> — VA ; W ; var. S est la puissance apparente, P la puissance active et Q la puissance réactive. Le facteur de puissance vaut cos φ."),
                ]},
            ]},
            {"id": "1D", "title": "Valeurs remarquables en régime sinusoïdal", "blocks": [
                {"t": "fbox", "title": "Valeurs remarquables en régime sinusoïdal", "rows": [
                    (r"$U_{\text{eff}} = \frac{U_{\text{max}}}{\sqrt{2}} \quad ; \quad U_{\text{max}} = U_{\text{eff}}\sqrt{2}$",
                     "<b>Tension efficace</b> — V. La valeur efficace produit le même effet thermique qu'une tension continue de même valeur."),
                    (r"$I_{\text{eff}} = \frac{I_{\text{max}}}{\sqrt{2}} \quad ; \quad I_{\text{max}} = I_{\text{eff}}\sqrt{2}$",
                     "<b>Courant efficace</b> — A. Même relation que pour la tension, valable pour un signal sinusoïdal pur."),
                    (r"$u(t) = U_{\text{max}}\sin(\omega t + \varphi)$", "<b>Expression temporelle</b> — V ; V ; rad/s ; rad. Décrit l'évolution instantanée d'une tension sinusoïdale ; φ fixe la position du signal à l'origine."),
                    (r"$U_{\text{crête}} = U_{\text{max}} \quad ; \quad U_{\text{crête à crête}} = 2U_{\text{max}}$",
                     "<b>Valeurs crête</b> — V. La valeur crête est l'amplitude maximale ; l'amplitude crête à crête vaut le double."),
                ]},
            ]},
        ],
    },
    {
        "num": "02", "title": "Composants séparés",
        "subtitle": "Modèles élémentaires et grandeurs physiques associées",
        "intro": [
            "Les composants sont présentés par familles. Les formules de conducteur sont détaillées avec leurs "
            "formes dérivées, car elles commandent les pertes en ligne et l'échauffement.",
        ],
        "sections": [
            {"id": "2A", "title": "Conducteur et résistance", "blocks": [
                {"t": "fbox", "title": "Conducteur et résistance", "rows": [
                    (r"$R = \frac{\rho L}{S} \quad ; \quad \rho = \frac{RS}{L} \quad ; \quad L = \frac{RS}{\rho} \quad ; \quad S = \frac{\rho L}{R}$",
                     "<b>Résistance d'un conducteur</b> — Ω ; Ω·m ; m ; m². La résistance croît avec la longueur et la résistivité, et diminue lorsque la section augmente."),
                    (r"$\Delta U = RI \quad ; \quad \Delta U_{\text{ligne}} = 2RI$", "<b>Chute de tension</b> — V. Pour une liaison aller-retour, la chute totale compte les deux conducteurs ; la formule à 2R suppose des conducteurs identiques."),
                    (r"$P_J = RI^2 \quad ; \quad P_{J,\text{ligne}} = 2RI^2$", "<b>Pertes Joule</b> — W. Toute résistance transforme une partie de l'énergie électrique en chaleur ; les pertes augmentent comme le carré du courant."),
                    (r"$R(T) = R_0[1 + \alpha(T - T_0)]$", "<b>Dépendance thermique</b> — Ω ; Ω ; K⁻¹ ; K. Modèle linéaire au premier ordre ; α peut être positif ou négatif selon le matériau."),
                    (r"$G = \frac{1}{R}$", "<b>Conductance d'un composant</b> — S. Plus la conductance est grande, plus le composant laisse passer le courant pour une tension donnée."),
                ]},
                {"t": "table",
                 "head": ["Matériau", "Résistivité indicative", "Emploi typique", "Remarque"],
                 "rows": [
                     ["Cuivre", "≈ 1,7 × 10⁻⁸ Ω·m", "Câbles, bobinages", "Très bon compromis conductivité/coût."],
                     ["Aluminium", "≈ 2,8 × 10⁻⁸ Ω·m", "Lignes et gros câbles", "Plus léger, mais moins conducteur que le cuivre."],
                     ["Argent", "≈ 1,6 × 10⁻⁸ Ω·m", "Contacts, mesures", "Meilleure conductivité, coût élevé."],
                     ["Or", "≈ 2,4 × 10⁻⁸ Ω·m", "Contacts fins", "Très stable, résiste à l'oxydation."],
                     ["Constantan", "≈ 49 × 10⁻⁸ Ω·m", "Résistances de mesure", "Résistivité élevée et peu variable."],
                     ["Nichrome", "≈ 110 × 10⁻⁸ Ω·m", "Éléments chauffants", "Supporte bien la température, résistance élevée."],
                 ]},
                {"t": "p", "text": "<i>Les valeurs sont indicatives : elles dépendent de la nuance, de la température et du traitement du matériau.</i>"},
                {"t": "note", "kind": "warn", "title": "UNITÉS À SURVEILLER",
                 "text": "Une section en mm² doit être convertie en m² avant le calcul : 1 mm² = 10⁻⁶ m². Une longueur en cm "
                         "doit être convertie en m. Sans ces conversions, la résistance calculée est fausse d'un facteur 10 ou plus."},
            ]},
            {"id": "2B", "title": "Condensateur et bobine", "blocks": [
                {"t": "fbox", "title": "Condensateur et bobine", "rows": [
                    (r"$Q = CU \quad ; \quad C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}$",
                     "<b>Charge d'un condensateur</b> — C ; F ; V. La charge stockée est proportionnelle à la tension ; la capacité dépend de la géométrie et du diélectrique."),
                    (r"$C = \frac{\varepsilon S}{e}$", "<b>Capacité d'un condensateur plan</b> — F ; F/m ; m² ; m. Augmente avec la surface des armatures et la permittivité, diminue lorsque l'épaisseur du diélectrique augmente."),
                    (r"$i = C \frac{du}{dt}$", "<b>Courant dans un condensateur</b> — A ; F ; V/s. Le courant dépend de la vitesse de variation de la tension ; une tension continue constante ne produit aucun courant idéal."),
                    (r"$E = \frac{1}{2} C U^2 \quad ; \quad E = \frac{Q^2}{2C}$", "<b>Énergie stockée dans un condensateur</b> — J. L'énergie est emmagasinée dans le champ électrique ; elle est libérée lors de la décharge."),
                    (r"$u = L \frac{di}{dt}$", "<b>Tension aux bornes d'une bobine</b> — V ; H ; A/s. La bobine s'oppose aux variations de courant ; une variation brutale de courant peut créer une surtension."),
                    (r"$E = \frac{1}{2} L i^2$", "<b>Énergie stockée dans une bobine</b> — J. L'énergie est stockée dans le champ magnétique ; elle dépend du carré du courant."),
                    (r"$Z_L = L\omega \quad ; \quad Z_C = \frac{1}{C\omega}$", "<b>Impédances idéales</b> — Ω. La bobine bloque davantage les hautes fréquences ; le condensateur bloque davantage les basses fréquences."),
                ]},
            ]},
            {"id": "2C", "title": "Diodes et transistors", "blocks": [
                {"t": "fbox", "title": "Diodes et transistors", "rows": [
                    (r"$I = I_S\left(e^{\frac{U}{nU_T}} - 1\right)$", "<b>Diode : modèle exponentiel</b> — A ; V. Décrit la conduction dans le sens passant ; le courant augmente très vite au-delà du seuil."),
                    (r"$U \approx U_D$", "<b>Diode : seuil simplifié</b> — V. Modèle utilisé pour un calcul rapide : la diode passante impose une chute presque constante."),
                    (r"$I_C = \beta I_B \quad ; \quad I_E = I_C + I_B$", "<b>Transistor bipolaire en régime actif</b> — A ; sans unité. Le courant de collecteur est piloté par le courant de base ; β dépend du composant et du point de fonctionnement."),
                    (r"$I_B > \frac{I_C}{\beta_{\min}}$", "<b>Transistor en commutation</b> — A. Condition de saturation : il faut garantir un courant de base suffisant, avec une marge de sécurité."),
                    (r"$P_C = U_{CE} I_C$", "<b>Dissipation du transistor</b> — W. Puissance dissipée dans le transistor ; à comparer aux limites thermiques du boîtier."),
                ]},
            ]},
        ],
    },
    {
        "num": "03", "title": "Associations et circuits mixtes",
        "subtitle": "Réduction d'un réseau et comportement dynamique",
        "intro": [
            "Les associations se traitent d'abord composant par composant, puis par réduction successive. Les "
            "formules de diviseur ne sont valables que dans les conditions indiquées.",
        ],
        "sections": [
            {"id": "3A", "title": "Associations de résistances", "blocks": [
                {"t": "fbox", "title": "Associations de résistances", "rows": [
                    (r"$R_{\mathrm{eq}} = \sum_{i} R_i$", "<b>Résistances en série</b> — Ω. Le même courant traverse chaque résistance ; les tensions s'additionnent."),
                    (r"$\frac{1}{R_{\mathrm{eq}}} = \sum_{i} \frac{1}{R_i} \quad ; \quad R_{\mathrm{eq}} = \frac{R_1 R_2}{R_1 + R_2}$",
                     "<b>Résistances en parallèle</b> — Ω. La même tension est appliquée à chaque branche ; la conductance totale s'additionne. La seconde écriture est le cas de deux résistances."),
                    (r"$U_i = U \frac{R_i}{\sum_j R_j}$", "<b>Diviseur de tension</b> — V. Valable pour des résistances en série, sans branche dérivée ; la tension est répartie proportionnellement aux résistances."),
                    (r"$I_1 = I \frac{R_2}{R_1 + R_2}$", "<b>Diviseur de courant</b> — A. Cas de deux résistances en parallèle : le courant passe davantage dans la branche de plus faible résistance."),
                ]},
            ]},
            {"id": "3B", "title": "Condensateurs et bobines", "blocks": [
                {"t": "fbox", "title": "Condensateurs et bobines", "rows": [
                    (r"$\frac{1}{C_{\mathrm{eq}}} = \sum_{i} \frac{1}{C_i}$", "<b>Condensateurs en série</b> — F. Les condensateurs en série se comportent comme des résistances en parallèle pour la capacité équivalente."),
                    (r"$C_{\mathrm{eq}} = \sum_{i} C_i$", "<b>Condensateurs en parallèle</b> — F. Les capacités s'additionnent ; la tension est commune."),
                    (r"$L_{\mathrm{eq}} = \sum_{i} L_i$", "<b>Bobines en série</b> — H. Les inductances s'additionnent lorsqu'elles sont parcourues par le même courant et sans couplage magnétique."),
                    (r"$\frac{1}{L_{\mathrm{eq}}} = \sum_{i} \frac{1}{L_i}$", "<b>Bobines en parallèle</b> — H. La conductance inductive s'additionne ; formule valable sans couplage magnétique."),
                ]},
            ]},
            {"id": "3C", "title": "Régimes transitoires et résonance", "blocks": [
                {"t": "fbox", "title": "Régimes transitoires et résonance", "rows": [
                    (r"$\tau = RC$", "<b>Constante de temps RC</b> — s. Temps caractéristique de charge ou de décharge d'un circuit RC ; au bout de τ, environ 63 % du régime final est atteint."),
                    (r"$u_C(t) = E\left(1 - e^{-t/\tau}\right)$", "<b>Charge d'un condensateur</b> — V. Réponse à un échelon de tension ; le condensateur tend vers la tension d'alimentation."),
                    (r"$u_C(t) = E e^{-t/\tau}$", "<b>Décharge d'un condensateur</b> — V. La tension diminue exponentiellement ; le temps de descente dépend de RC."),
                    (r"$\tau = \frac{L}{R} \quad ; \quad i(t) = \frac{E}{R}\left(1 - e^{-t/\tau}\right)$", "<b>Circuit RL</b> — s ; A. Le courant ne s'établit pas instantanément dans une bobine ; τ caractérise la montée du courant."),
                    (r"$f_0 = \frac{1}{2\pi\sqrt{LC}}$", "<b>Résonance LC</b> — Hz. Fréquence à laquelle les effets inductif et capacitif se compensent dans un circuit LC idéal."),
                    (r"$Z = \sqrt{R^2 + \left(L\omega - \frac{1}{C\omega}\right)^2}$", "<b>Impédance RLC série</b> — Ω. Module de l'impédance complexe ; à la résonance, la partie réactive s'annule."),
                ]},
                {"t": "note", "kind": "info", "title": "MÉTHODE DE RÉDUCTION",
                 "text": "Pour un circuit mixte, repérer d'abord les branches réellement en série ou en parallèle, réduire, "
                         "redessiner, puis recommencer. Ne pas appliquer un diviseur de tension avant d'avoir vérifié qu'aucun "
                         "courant ne part vers une autre branche."},
            ]},
        ],
    },
    {
        "num": "04", "title": "Mécanique",
        "subtitle": "Lois globales, écritures nommées, couplage avec l'électricité",
        "intro": [
            "La mécanique est regroupée par objets : force et mouvement, travail et énergie, rotation, puis couplage "
            "électromécanique. Les formules de cinématique pure sont traitées dans la partie géométrie et cinématique "
            "pour éviter une répétition inutile.",
        ],
        "sections": [
            {"id": "4A", "title": "Force, masse et mouvement", "blocks": [
                {"t": "fbox", "title": "Force, masse et mouvement", "rows": [
                    (r"$\sum \vec{F} = m\vec{a}$", "<b>Principe fondamental de la dynamique</b> — N ; kg ; m/s². La résultante des forces produit une accélération dans le référentiel galiléen choisi."),
                    (r"$P = mg$", "<b>Poids</b> — N ; kg ; m/s². Force d'attraction exercée par la Terre ; g dépend du lieu et de l'altitude."),
                    (r"$F_f = \mu N$", "<b>Frottement sec simplifié</b> — N. Modèle de Coulomb ; μ dépend des matériaux et de l'état des surfaces."),
                    (r"$F = kx$", "<b>Ressort linéaire</b> — N ; N/m ; m. Force de rappel proportionnelle à l'allongement, dans le domaine élastique."),
                    (r"$p = mv$", "<b>Quantité de mouvement</b> — kg·m/s. Grandeur vectorielle ; elle permet d'étudier les chocs et les interactions."),
                    (r"$\sum \vec{F} = \frac{d\vec{p}}{dt}$", "<b>Forme générale de la dynamique</b> — N. Forme valable lorsque la masse varie ou lorsque la quantité de mouvement est la variable pertinente."),
                ]},
            ]},
            {"id": "4B", "title": "Travail, puissance et énergie", "blocks": [
                {"t": "fbox", "title": "Travail, puissance et énergie", "rows": [
                    (r"$W = Fd\cos\alpha$", "<b>Travail d'une force constante</b> — J. Seule la composante de la force dans le déplacement travaille ; α est l'angle entre force et déplacement."),
                    (r"$P = \frac{W}{t}$", "<b>Puissance mécanique moyenne</b> — W. Énergie transférée par unité de temps."),
                    (r"$P = Fv\cos\alpha$", "<b>Puissance d'une force</b> — W. Puissance instantanée lorsque la force et la vitesse font un angle α ; seule la composante favorable travaille."),
                    (r"$E_m = E_c + E_{pp} + E_{pe}$", "<b>Énergie mécanique</b> — J. Somme des énergies cinétique et potentielles ; elle se conserve si seules les forces conservatives travaillent."),
                    (r"$E_c = \frac{1}{2}mv^2$", "<b>Énergie cinétique</b> — J. Énergie liée au mouvement ; dépend du carré de la vitesse."),
                    (r"$E_{pp} = mgh$", "<b>Énergie potentielle de pesanteur</b> — J. À une référence près ; h est la variation d'altitude."),
                    (r"$E_{pe} = \frac{1}{2}kx^2$", "<b>Énergie potentielle élastique</b> — J. Énergie stockée dans un ressort déformé dans son domaine élastique."),
                    (r"$W_{nc} = \Delta E_m$", "<b>Théorème de l'énergie mécanique</b> — J. Le travail des forces non conservatives modifie l'énergie mécanique totale."),
                ]},
            ]},
            {"id": "4C", "title": "Rotation et moments", "blocks": [
                {"t": "fbox", "title": "Rotation et moments", "rows": [
                    (r"$\Gamma = Fd \quad ; \quad \Gamma = Fr\sin\alpha$", "<b>Moment d'une force</b> — N·m. Le bras de levier est la distance perpendiculaire à la ligne d'action de la force."),
                    (r"$\sum \Gamma = J\alpha$", "<b>Rotation autour d'un axe fixe</b> — N·m ; kg·m² ; rad/s². Analogue rotationnel du principe fondamental ; J est le moment d'inertie autour de l'axe."),
                    (r"$L = J\omega$", "<b>Moment cinétique</b> — kg·m²/s. Grandeur de rotation ; elle se conserve si le moment extérieur est nul."),
                    (r"$E_{c,\text{rot}} = \frac{1}{2}J\omega^2$", "<b>Énergie cinétique de rotation</b> — J. Énergie associée à la rotation d'un solide autour d'un axe."),
                    (r"$v = R\omega \quad ; \quad a = R\alpha$", "<b>Relation rotation-translation</b> — m/s ; m/s². Pour un point à distance R de l'axe ; valable sans glissement lorsque le point appartient à la périphérie."),
                ]},
            ]},
            {"id": "4D", "title": "Passerelle électromécanique", "blocks": [
                {"t": "fbox", "title": "Passerelle électromécanique", "rows": [
                    (r"$\Gamma = K_T I$", "<b>Couple moteur</b> — N·m ; N·m/A ; A. Le couple est proportionnel au courant dans le modèle linéaire d'une machine à courant continu."),
                    (r"$E = K_E\omega$", "<b>Force électromotrice</b> — V ; V·s/rad ; rad/s. La fém est proportionnelle à la vitesse de rotation ; K_E et K_T sont liés par les unités du système."),
                    (r"$P_{\text{meca}} = P_{\text{elec}} - P_{\text{pertes}}$", "<b>Bilan électromécanique</b> — W. La puissance mécanique disponible est inférieure à la puissance électrique absorbée à cause des pertes."),
                    (r"$\eta = \frac{P_{\text{meca}}}{P_{\text{elec}}}$", "<b>Rendement électromécanique</b> — sans unité. Rapport entre puissance mécanique utile et puissance électrique absorbée."),
                ]},
            ]},
        ],
    },
    {
        "num": "05", "title": "Thermique, hydraulique et rendement",
        "subtitle": "Bases génériques puis modèles nommés",
        "intro": [
            "Les mêmes structures de bilan reviennent en thermique et en hydraulique : une grandeur est transférée, "
            "une partie est utile, une autre est perdue. Les rendements se composent lorsqu'ils sont en cascade.",
        ],
        "sections": [
            {"id": "5A", "title": "Thermique", "blocks": [
                {"t": "fbox", "title": "Thermique", "rows": [
                    (r"$Q = mc\,\Delta T$", "<b>Chaleur sensible</b> — J ; kg ; J/(kg·K) ; K. Énergie nécessaire pour changer la température d'une masse sans changement d'état."),
                    (r"$Q = C\,\Delta T$", "<b>Capacité thermique</b> — J ; J/K ; K. Forme globale lorsque la capacité thermique de l'ensemble est connue."),
                    (r"$Q = mL$", "<b>Chaleur latente</b> — J ; kg ; J/kg. Énergie échangée lors d'un changement d'état à température constante."),
                    (r"$P = \frac{Q}{t}$", "<b>Puissance thermique</b> — W. Débit d'énergie thermique transférée."),
                    (r"$\eta = \frac{P_{\text{utile}}}{P_{\text{absorbée}}}$", "<b>Rendement thermique</b> — sans unité. Compare l'effet utile à l'énergie ou à la puissance absorbée."),
                ]},
            ]},
            {"id": "5B", "title": "Hydraulique", "blocks": [
                {"t": "fbox", "title": "Hydraulique", "rows": [
                    (r"$p = \frac{F}{S}$", "<b>Pression</b> — Pa ; N ; m². Force normale répartie sur une surface ; 1 bar vaut 100 000 Pa."),
                    (r"$p = p_0 + \rho g h$", "<b>Pression dans un fluide</b> — Pa. Loi de l'hydrostatique ; h est la profondeur mesurée à partir de la surface libre."),
                    (r"$Q_v = Sv$", "<b>Débit volumique</b> — m³/s ; m³ ; m/s. Volume de fluide traversant une section par unité de temps."),
                    (r"$Q_m = \rho Q_v$", "<b>Débit massique</b> — kg/s. Masse de fluide traversant une section par unité de temps."),
                    (r"$P_h = \rho g Q_v H$", "<b>Puissance hydraulique</b> — W. Puissance théorique liée au débit et à la hauteur de chute ; H est la hauteur utile."),
                    (r"$P_{\text{abs}} = \frac{P_h}{\eta}$", "<b>Puissance absorbée</b> — W. Puissance à fournir pour obtenir une puissance hydraulique donnée avec un rendement donné."),
                ]},
            ]},
            {"id": "5C", "title": "Rendements en cascade", "blocks": [
                {"t": "fbox", "title": "Rendements en cascade", "rows": [
                    (r"$\eta_{\text{global}} = \prod_i \eta_i$", "<b>Rendement global</b> — sans unité. Les rendements se multiplient lorsque les conversions sont en série ; le résultat est toujours inférieur au plus faible rendement."),
                    (r"$P_{\text{utile}} = \eta_{\text{global}}\, P_{\text{absorbée}}$", "<b>Puissance utile globale</b> — W. Puissance effectivement disponible après toutes les conversions."),
                ]},
                {"t": "note", "kind": "warn", "title": "TEMPÉRATURES",
                 "text": "Dans les formules de thermodynamique, les écarts de température se calculent en kelvins ou en degrés "
                         "Celsius avec la même valeur numérique. En revanche, les lois des gaz utilisent la température absolue en kelvins."},
            ]},
        ],
    },
]
