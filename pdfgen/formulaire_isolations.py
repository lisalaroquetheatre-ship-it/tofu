# -*- coding: utf-8 -*-
r"""Formes isolees des formules du formulaire composants (petite police).

Une entree par carte de formulaire_data.py, cle = "<numero de chapitre>::<titre de carte>".
Chaque valeur est une liste de lignes LaTeX : chaque ligne est rendue sur sa
propre ligne, en petite police (fs=9 au lieu de 13), juste sous la formule
principale de la carte. Les formes se separent par \quad ; \quad .

Convention : pour une formule donnee, on isolate chaque grandeur que l'on
peut isoler algébriquement (tension, courant, resistance, gain, temps, ...).
"""

ISOLATIONS = {
    # ============================ 1. RESISTANCE ============================
    "1::Loi d'Ohm — Tension": [
        r"I = \frac{U}{R} \quad ; \quad R = \frac{U}{I}",
    ],
    "1::Loi d'Ohm — Courant": [
        r"U = R \cdot I \quad ; \quad R = \frac{U}{I}",
    ],
    "1::Loi d'Ohm — Résistance": [
        r"U = R \cdot I \quad ; \quad I = \frac{U}{R}",
    ],
    "1::Puissance (avec U et I)": [
        r"U = \frac{P}{I} \quad ; \quad I = \frac{P}{U}",
    ],
    "1::Puissance (avec R et I)": [
        r"R = \frac{P}{I^{2}} \quad ; \quad I = \sqrt{\frac{P}{R}}",
    ],
    "1::Puissance (avec U et R)": [
        r"U = \sqrt{P \cdot R} \quad ; \quad R = \frac{U^{2}}{P}",
    ],
    "1::Énergie dissipée": [
        r"P = \frac{W}{t} \quad ; \quad t = \frac{W}{P}",
    ],
    "1::Résistance d'un conducteur": [
        r"\rho = \frac{R \cdot S}{L} \quad ; \quad L = \frac{R \cdot S}{\rho} \quad ; \quad S = \frac{R \cdot \rho}{L}",
    ],
    "1::Conductance": [
        r"R = \frac{1}{G}",
    ],
    "1::Température": [
        r"R_{0} = \frac{R(T)}{1 + \alpha (T - T_{0})} \quad ; \quad \alpha = \frac{R(T) - R_{0}}{R_{0} (T - T_{0})}",
        r"T = T_{0} + \frac{1}{\alpha}\left(\frac{R(T)}{R_{0}} - 1\right)",
    ],
    "1::Série (général)": [
        r"R_{k} = R_{\mathrm{éq}} - \sum_{j \neq k} R_{j}",
    ],
    "1::Parallèle (général)": [
        r"R_{\mathrm{éq}} = \left(\sum_{k=1}^{n} \frac{1}{R_{k}}\right)^{-1}",
        r"\frac{1}{R_{k}} = \frac{1}{R_{\mathrm{éq}}} - \sum_{j \neq k} \frac{1}{R_{j}}",
    ],
    "1::Parallèle (2 résistances)": [
        r"R_{1} = \frac{R_{\mathrm{éq}} \cdot R_{2}}{R_{2} - R_{\mathrm{éq}}} \quad ; \quad R_{2} = \frac{R_{\mathrm{éq}} \cdot R_{1}}{R_{1} - R_{\mathrm{éq}}}",
    ],
    "1::Pont diviseur de tension": [
        r"U_{\mathrm{tot}} = U_{R_{2}} \cdot \frac{R_{1} + R_{2}}{R_{2}}",
        r"R_{2} = \frac{R_{1} \cdot U_{R_{2}}}{U_{\mathrm{tot}} - U_{R_{2}}} \quad ; \quad R_{1} = \frac{R_{2} \cdot (U_{\mathrm{tot}} - U_{R_{2}})}{U_{R_{2}}}",
    ],
    "1::Pont diviseur de courant": [
        r"I_{\mathrm{tot}} = I_{1} \cdot \frac{R_{1} + R_{2}}{R_{2}}",
        r"R_{2} = \frac{R_{1} \cdot I_{1}}{I_{\mathrm{tot}} - I_{1}} \quad ; \quad R_{1} = \frac{R_{2} \cdot (I_{\mathrm{tot}} - I_{1})}{I_{1}}",
    ],

    # ============================ 2. CONDENSATEUR ============================
    "2::Charge électrique": [
        r"C = \frac{Q}{U} \quad ; \quad U = \frac{Q}{C}",
    ],
    "2::Capacité": [
        r"Q = C \cdot U \quad ; \quad U = \frac{Q}{C}",
    ],
    "2::Tension": [
        r"Q = C \cdot U \quad ; \quad C = \frac{Q}{U}",
    ],
    "2::Courant instantané": [
        r"\frac{du(t)}{dt} = \frac{i(t)}{C} \quad ; \quad C = \frac{i(t)}{\frac{du(t)}{dt}}",
    ],
    "2::Tension instantanée": [
        r"C = \frac{\int i(t)\,dt}{u(t) - U_{0}} \quad ; \quad U_{0} = u(t) - \frac{1}{C} \int i(t)\,dt",
    ],
    "2::Condensateur plan": [
        r"\varepsilon_{r} = \frac{C \cdot d}{\varepsilon_{0} \cdot S} \quad ; \quad S = \frac{C \cdot d}{\varepsilon_{0} \varepsilon_{r}} \quad ; \quad d = \frac{\varepsilon_{0} \varepsilon_{r} \cdot S}{C}",
    ],
    "2::Énergie (avec C et U)": [
        r"C = \frac{2E}{U^{2}} \quad ; \quad U = \sqrt{\frac{2E}{C}}",
    ],
    "2::Énergie (avec Q et U)": [
        r"Q = \frac{2E}{U} \quad ; \quad U = \frac{2E}{Q}",
    ],
    "2::Énergie (avec Q et C)": [
        r"Q = \sqrt{2 \cdot E \cdot C} \quad ; \quad C = \frac{Q^{2}}{2E}",
    ],
    "2::Parallèle (général)": [
        r"C_{k} = C_{\mathrm{éq}} - \sum_{j \neq k} C_{j}",
    ],
    "2::Série (général)": [
        r"C_{\mathrm{éq}} = \left(\sum_{k=1}^{n} \frac{1}{C_{k}}\right)^{-1}",
        r"\frac{1}{C_{k}} = \frac{1}{C_{\mathrm{éq}}} - \sum_{j \neq k} \frac{1}{C_{j}}",
    ],
    "2::Série (2 condensateurs)": [
        r"C_{1} = \frac{C_{\mathrm{éq}} \cdot C_{2}}{C_{2} - C_{\mathrm{éq}}} \quad ; \quad C_{2} = \frac{C_{\mathrm{éq}} \cdot C_{1}}{C_{1} - C_{\mathrm{éq}}}",
    ],
    "2::Constante de temps RC": [
        r"R = \frac{\tau}{C} \quad ; \quad C = \frac{\tau}{R}",
    ],
    "2::Charge RC": [
        r"E = \frac{u_{C}(t)}{1 - e^{-\frac{t}{\tau}}} \quad ; \quad t = -\tau \ln\left(1 - \frac{u_{C}(t)}{E}\right)",
        r"\tau = \frac{-t}{\ln\left(1 - \frac{u_{C}(t)}{E}\right)}",
    ],
    "2::Décharge RC": [
        r"U_{0} = u_{C}(t) \cdot e^{\frac{t}{\tau}} \quad ; \quad t = -\tau \ln\left(\frac{u_{C}(t)}{U_{0}}\right)",
        r"\tau = \frac{-t}{\ln\left(\frac{u_{C}(t)}{U_{0}}\right)}",
    ],
    "2::Réactance capacitive": [
        r"f = \frac{1}{2\pi \cdot X_{C} \cdot C} \quad ; \quad C = \frac{1}{2\pi \cdot f \cdot X_{C}}",
    ],
    "2::Impédance complexe capacitive": [
        r"C = \frac{1}{j \cdot \omega \cdot \underline{Z}_{C}} \quad ; \quad \omega = \frac{1}{j \cdot C \cdot \underline{Z}_{C}}",
    ],

    # ============================ 3. BOBINE ============================
    "3::Tension instantanée": [
        r"\frac{di(t)}{dt} = \frac{u(t)}{L} \quad ; \quad L = \frac{u(t)}{\frac{di(t)}{dt}}",
    ],
    "3::Courant instantané": [
        r"L = \frac{\int u(t)\,dt}{i(t) - I_{0}} \quad ; \quad I_{0} = i(t) - \frac{1}{L} \int u(t)\,dt",
    ],
    "3::Bobine réelle": [
        r"r = \frac{u(t) - L \cdot \frac{di(t)}{dt}}{i(t)} \quad ; \quad L = \frac{u(t) - r \cdot i(t)}{\frac{di(t)}{dt}}",
    ],
    "3::Flux magnétique": [
        r"L = \frac{\Phi}{I} \quad ; \quad I = \frac{\Phi}{L}",
    ],
    "3::Loi de Faraday": [
        r"N = -\frac{e}{\frac{d\Phi}{dt}} \quad ; \quad \frac{d\Phi}{dt} = -\frac{e}{N}",
    ],
    "3::Inductance d'un solénoïde": [
        r"\mu_{r} = \frac{L \cdot l}{\mu_{0} \cdot N^{2} \cdot S} \quad ; \quad N = \sqrt{\frac{L \cdot l}{\mu_{0} \mu_{r} S}}",
        r"S = \frac{L \cdot l}{\mu_{0} \mu_{r} N^{2}} \quad ; \quad l = \frac{\mu_{0} \mu_{r} N^{2} \cdot S}{L}",
    ],
    "3::Énergie stockée": [
        r"L = \frac{2E}{I^{2}} \quad ; \quad I = \sqrt{\frac{2E}{L}}",
    ],
    "3::Série (sans couplage)": [
        r"L_{k} = L_{\mathrm{éq}} - \sum_{j \neq k} L_{j}",
    ],
    "3::Parallèle (sans couplage)": [
        r"L_{\mathrm{éq}} = \left(\sum_{k=1}^{n} \frac{1}{L_{k}}\right)^{-1}",
        r"\frac{1}{L_{k}} = \frac{1}{L_{\mathrm{éq}}} - \sum_{j \neq k} \frac{1}{L_{j}}",
    ],
    "3::Constante de temps RL": [
        r"L = \tau \cdot R \quad ; \quad R = \frac{L}{\tau}",
    ],
    "3::Établissement du courant RL": [
        r"E = \frac{R \cdot i(t)}{1 - e^{-\frac{t}{\tau}}} \quad ; \quad R = \frac{E \left(1 - e^{-\frac{t}{\tau}}\right)}{i(t)}",
        r"t = -\tau \ln\left(1 - \frac{R \cdot i(t)}{E}\right)",
    ],
    "3::Rupture du courant RL": [
        r"I_{0} = i(t) \cdot e^{\frac{t}{\tau}} \quad ; \quad t = -\tau \ln\left(\frac{i(t)}{I_{0}}\right)",
        r"\tau = \frac{-t}{\ln\left(\frac{i(t)}{I_{0}}\right)}",
    ],
    "3::Réactance inductive": [
        r"f = \frac{X_{L}}{2\pi \cdot L} \quad ; \quad L = \frac{X_{L}}{2\pi \cdot f}",
    ],
    "3::Impédance complexe inductive": [
        r"L = \frac{\underline{Z}_{L}}{j \cdot \omega} \quad ; \quad \omega = \frac{\underline{Z}_{L}}{j \cdot L}",
    ],
    "3::Fréquence de résonance RLC": [
        r"L = \frac{1}{(2\pi f_{0})^{2} \cdot C} \quad ; \quad C = \frac{1}{(2\pi f_{0})^{2} \cdot L}",
    ],

    # ============================ 4. DIODE ============================
    "4::Équation de Shockley": [
        r"V_{D} = n V_{T} \ln\left(\frac{I_{D}}{I_{S}} + 1\right) \quad ; \quad I_{S} = \frac{I_{D}}{e^{\frac{V_{D}}{n V_{T}}} - 1}",
    ],
    "4::Tension thermique": [
        r"T = \frac{q \cdot V_{T}}{k} \quad ; \quad q = \frac{k \cdot T}{V_{T}}",
    ],
    "4::Modèle linéarisé (passante)": [
        r"V_{d} = V_{AK} - r_{d} \cdot I_{D} \quad ; \quad I_{D} = \frac{V_{AK} - V_{d}}{r_{d}}",
        r"r_{d} = \frac{V_{AK} - V_{d}}{I_{D}}",
    ],
    "4::Résistance dynamique": [
        r"I_{D} = \frac{n \cdot V_{T}}{r_{d}} \quad ; \quad V_{T} = \frac{r_{d} \cdot I_{D}}{n} \quad ; \quad n = \frac{r_{d} \cdot I_{D}}{V_{T}}",
    ],
    "4::Puissance dissipée": [
        r"V_{D} = \frac{P_{D}}{I_{D}} \quad ; \quad I_{D} = \frac{P_{D}}{V_{D}}",
    ],
    "4::Résistance de LED": [
        r"I_{\mathrm{LED}} = \frac{V_{CC} - V_{\mathrm{LED}}}{R} \quad ; \quad V_{CC} = R \cdot I_{\mathrm{LED}} + V_{\mathrm{LED}} \quad ; \quad V_{\mathrm{LED}} = V_{CC} - R \cdot I_{\mathrm{LED}}",
    ],
    "4::Courant Zener": [
        r"R_{S} = \frac{V_{CC} - V_{Z}}{I_{Z} + \frac{V_{Z}}{R_{\mathrm{charge}}}}",
        r"V_{CC} = V_{Z} + R_{S}\left(I_{Z} + \frac{V_{Z}}{R_{\mathrm{charge}}}\right)",
    ],
    "4::Puissance Zener": [
        r"V_{Z} = \frac{P_{Z}}{I_{Z}} \quad ; \quad I_{Z} = \frac{P_{Z}}{V_{Z}}",
    ],

    # ============================ 5. TRANSISTOR ============================
    "5::Loi des nœuds": [
        r"I_{B} = I_{E} - I_{C} \quad ; \quad I_{C} = I_{E} - I_{B}",
    ],
    "5::Gain en courant β": [
        r"I_{C} = \beta \cdot I_{B} \quad ; \quad I_{B} = \frac{I_{C}}{\beta}",
    ],
    "5::Courant de collecteur": [
        r"\beta = \frac{I_{C}}{I_{B}} \quad ; \quad I_{B} = \frac{I_{C}}{\beta}",
    ],
    "5::Courant de base": [
        r"I_{C} = \beta \cdot I_{B} \quad ; \quad \beta = \frac{I_{C}}{I_{B}}",
    ],
    "5::Courant d'émetteur (depuis I_B)": [
        r"I_{B} = \frac{I_{E}}{\beta + 1} \quad ; \quad \beta = \frac{I_{E}}{I_{B}} - 1",
    ],
    "5::Coefficient α": [
        r"I_{C} = \alpha \cdot I_{E} \quad ; \quad I_{E} = \frac{I_{C}}{\alpha}",
    ],
    "5::Lien β vers α": [
        r"\beta = \frac{\alpha}{1 - \alpha}",
    ],
    "5::Lien α vers β": [
        r"\alpha = \frac{\beta}{\beta + 1}",
    ],
    "5::Maille de base avec V_CC (sans R_E)": [
        r"I_{B} = \frac{V_{CC} - V_{BE}}{R_{B}} \quad ; \quad R_{B} = \frac{V_{CC} - V_{BE}}{I_{B}} \quad ; \quad V_{BE} = V_{CC} - R_{B} \cdot I_{B}",
    ],
    "5::Résistance de base (depuis V_CC)": [
        r"I_{B} = \frac{V_{CC} - V_{BE}}{R_{B}} \quad ; \quad V_{CC} = R_{B} \cdot I_{B} + V_{BE} \quad ; \quad V_{BE} = V_{CC} - R_{B} \cdot I_{B}",
    ],
    "5::Courant de base (avec R_E)": [
        r"R_{B} = \frac{V_{CC} - V_{BE}}{I_{B}} - (\beta + 1) \cdot R_{E}",
        r"R_{E} = \frac{1}{\beta + 1}\left(\frac{V_{CC} - V_{BE}}{I_{B}} - R_{B}\right)",
    ],
    "5::Maille de sortie avec V_CC (NPN, sans R_E)": [
        r"I_{C} = \frac{V_{CC} - V_{CE}}{R_{C}} \quad ; \quad R_{C} = \frac{V_{CC} - V_{CE}}{I_{C}} \quad ; \quad V_{CE} = V_{CC} - R_{C} \cdot I_{C}",
    ],
    "5::Tension V_CE (NPN, sans R_E)": [
        r"V_{CC} = V_{CE} + R_{C} \cdot I_{C} \quad ; \quad R_{C} = \frac{V_{CC} - V_{CE}}{I_{C}} \quad ; \quad I_{C} = \frac{V_{CC} - V_{CE}}{R_{C}}",
    ],
    "5::Maille de sortie avec V_CC et R_E (NPN)": [
        r"V_{CE} = V_{CC} - R_{C} \cdot I_{C} - R_{E} \cdot I_{E}",
        r"R_{C} = \frac{V_{CC} - V_{CE} - R_{E} \cdot I_{E}}{I_{C}} \quad ; \quad R_{E} = \frac{V_{CC} - V_{CE} - R_{C} \cdot I_{C}}{I_{E}}",
    ],
    "5::Courant de saturation": [
        r"R_{C} + R_{E} = \frac{V_{CC} - V_{CE\mathrm{sat}}}{I_{C\mathrm{sat}}} \quad ; \quad V_{CC} = I_{C\mathrm{sat}} \cdot (R_{C} + R_{E}) + V_{CE\mathrm{sat}}",
    ],
    "5::Potentiel d'émetteur (NPN)": [
        r"R_{E} = \frac{V_{E}}{I_{E}} \quad ; \quad I_{E} = \frac{V_{E}}{R_{E}}",
    ],
    "5::Potentiel de base (NPN)": [
        r"V_{E} = V_{B} - V_{BE} \quad ; \quad V_{BE} = V_{B} - V_{E}",
    ],
    "5::Potentiel de collecteur (NPN)": [
        r"V_{CC} = V_{C} + R_{C} \cdot I_{C} \quad ; \quad R_{C} = \frac{V_{CC} - V_{C}}{I_{C}} \quad ; \quad I_{C} = \frac{V_{CC} - V_{C}}{R_{C}}",
    ],
    "5::Tension V_CE (depuis potentiels)": [
        r"V_{C} = V_{CE} + V_{E} \quad ; \quad V_{E} = V_{C} - V_{CE}",
    ],
    "5::Maille de sortie PNP": [
        r"V_{EC} = V_{CC} - R_{E} \cdot I_{E} - R_{C} \cdot I_{C}",
        r"R_{E} = \frac{V_{CC} - V_{EC} - R_{C} \cdot I_{C}}{I_{E}} \quad ; \quad R_{C} = \frac{V_{CC} - V_{EC} - R_{E} \cdot I_{E}}{I_{C}}",
    ],
    "5::Tension V_EC (PNP)": [
        r"V_{E} = V_{EC} + V_{C} \quad ; \quad V_{C} = V_{E} - V_{EC}",
    ],
    "5::Tension V_EB (PNP)": [
        r"V_{E} = V_{EB} + V_{B} \quad ; \quad V_{B} = V_{E} - V_{EB}",
    ],
    "5::Tension de Thévenin (pont de base)": [
        r"V_{CC} = V_{TH} \cdot \frac{R_{1} + R_{2}}{R_{2}}",
        r"R_{2} = \frac{R_{1} \cdot V_{TH}}{V_{CC} - V_{TH}} \quad ; \quad R_{1} = \frac{R_{2} \cdot (V_{CC} - V_{TH})}{V_{TH}}",
    ],
    "5::Résistance de Thévenin (pont de base)": [
        r"R_{1} = \frac{R_{TH} \cdot R_{2}}{R_{2} - R_{TH}} \quad ; \quad R_{2} = \frac{R_{TH} \cdot R_{1}}{R_{1} - R_{TH}}",
    ],
    "5::Puissance dissipée totale": [
        r"V_{CE} = \frac{P_{T} - V_{BE} \cdot I_{B}}{I_{C}} \quad ; \quad I_{C} = \frac{P_{T} - V_{BE} \cdot I_{B}}{V_{CE}}",
        r"V_{BE} = \frac{P_{T} - V_{CE} \cdot I_{C}}{I_{B}} \quad ; \quad I_{B} = \frac{P_{T} - V_{CE} \cdot I_{C}}{V_{BE}}",
    ],
    "5::Transconductance": [
        r"I_{C} = g_{m} \cdot V_{T} \quad ; \quad V_{T} = \frac{I_{C}}{g_{m}}",
    ],
    "5::Résistance d'entrée dynamique": [
        r"I_{C} = \frac{\beta \cdot V_{T}}{h_{11}} \quad ; \quad V_{T} = \frac{h_{11} \cdot I_{C}}{\beta} \quad ; \quad \beta = \frac{h_{11} \cdot I_{C}}{V_{T}}",
    ],
    "5::Gain en tension (émetteur commun non découplé)": [
        r"R_{C} \approx -A_{v} \cdot R_{E} \quad ; \quad R_{E} \approx -\frac{R_{C}}{A_{v}}",
    ],
}
