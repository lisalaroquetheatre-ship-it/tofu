# tofu

Support de cours de **physique — mécanique du point matériel**.

## Contenu

- **`Cinematique_du_point.pdf`** — support de cours de 10 pages au format A4 (en français) :
  introduction générale, chapitre 19 (mouvements rectilignes : MRU, MRUV, MRUA, avec schémas
  vectoriels, graphiques x(t), v(t), a(t) et formulaires encadrés), chapitre 20 (cinématique du
  point : vecteurs position, vitesse, accélération, repère de Frenet, dérivées et primitives,
  mouvement circulaire) et tableau récapitulatif.
- **`Calcul_vectoriel_actions_mouvement.pdf`** — support de cours de 16 pages au format A4 (en français),
  chapitres 19b et 20, dans le style des fiches de révision (cartes, encadrés de formules titrés avec leur
  utilité, schémas vectoriels) :
  produits scalaire, vectoriel, mixte et double produit vectoriel ; repère orthonormé direct ; poids et
  projection d'une force dans le plan ; moment d'une force et torseurs d'actions mécaniques ; coordonnées
  cartésiennes et polaires ; demi-tour ; MRUA ; repère de Frenet ; MCU et MCUV.
- **`Chapitre_23_Synthese_des_mouvements.odt`** — version source éditable du chapitre 23, avec texte,
  tableaux et schémas intégrés.
- **`Chapitre_23_Synthese_des_mouvements.pdf`** — chapitre 23 de 4 pages (pages 58 à 61) sur les liaisons,
  les degrés de liberté, le roulement sans glissement, les mouvements composés et les transmissions.
- **`Recueil_technique_pages_52_a_61.pdf`** — assemblage des pages 52 à 57 du chapitre 22 avec le chapitre 23.
- **`pdfgen/`** — scripts Python qui génèrent ces documents (figures et graphiques matplotlib,
  formules de notation mathématique rendues en images, assemblage reportlab).

## Régénérer le PDF

Prérequis : Python 3.10 ou plus.

```bash
pip install -r pdfgen/requirements.txt
python3 pdfgen/figs.py       # génère les schémas et graphiques dans pdfgen/assets/
python3 pdfgen/build_pdf.py  # écrit pdfgen/Cinematique_du_point.pdf
```

Pour choisir un autre emplacement de sortie :

```bash
CINEMATIQUE_OUT=/chemin/Cinematique_du_point.pdf python3 pdfgen/build_pdf.py
```

Pour le support des chapitres 19b et 20 :

```bash
python3 pdfgen/figs_19b20.py       # génère les schémas vectoriels dans pdfgen/assets/
python3 pdfgen/build_pdf_19b20.py  # écrit Calcul_vectoriel_actions_mouvement.pdf à la racine
```

Sortie personnalisable avec `PDF_19B20_OUT=/chemin/Calcul_vectoriel_actions_mouvement.pdf`.

Pour le chapitre 23 :

La source éditable est `Chapitre_23_Synthese_des_mouvements.odt` (LibreOffice Writer).

```bash
python3 pdfgen/build_pdf_23.py  # écrit Chapitre_23_Synthese_des_mouvements.pdf à la racine
```

Pour aussi assembler les pages 52 à 61 avec une source du chapitre 22 :

```bash
PDF_22_SOURCE=/chemin/Chapitre_22_Lois_de_Newton.pdf python3 pdfgen/build_pdf_23.py
# écrit Recueil_technique_pages_52_a_61.pdf à la racine
```

Sorties personnalisables avec `PDF_23_OUT` et `PDF_23_MERGED_OUT`.
