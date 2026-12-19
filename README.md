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
- **`Chapitre_23_Synthese_des_mouvements.pdf`** — chapitre 23 « Synthèse des mouvements » (4 pages A4),
  généré par `pdfgen/figs_23.py` et `pdfgen/build_pdf_23.py` : liaisons, roulement, mouvements composés,
  CIR et transmissions.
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

```bash
python3 pdfgen/figs_23.py
python3 pdfgen/build_pdf_23.py
```

Sortie personnalisable avec `PDF_23_OUT=/chemin/Chapitre_23_Synthese_des_mouvements.pdf`.
