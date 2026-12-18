# tofu

Support de cours de **physique — mécanique du point matériel**.

## Contenu

- **`Cinematique_du_point.pdf`** — support de cours de 10 pages au format A4 (en français) :
  introduction générale, chapitre 19 (mouvements rectilignes : MRU, MRUV, MRUA, avec schémas
  vectoriels, graphiques x(t), v(t), a(t) et formulaires encadrés), chapitre 20 (cinématique du
  point : vecteurs position, vitesse, accélération, repère de Frenet, dérivées et primitives,
  mouvement circulaire) et tableau récapitulatif.
- **`pdfgen/`** — scripts Python qui génèrent ce document (figures et graphiques matplotlib,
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
