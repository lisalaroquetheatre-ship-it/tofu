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
- **`pdfgen/Recueil_vectoriel_et_mecanique.pdf`** — recueil de 28 pages au format A4 (en français),
  dans la **charte exacte de l'original** (même format, même style, même design) : la page de garde
  (page 1), l'introduction (page 4) et les pages 4 à 27 du formulaire (pages 5-28) sont reprises
  telles quelles du PDF source, avec leur numéro de page renuméroté (+1). Seuls le **sommaire
  (page 3, mis à jour)** et le **thème F « Mémo méthode » (page 2, placé au début)** sont nouveaux :
  toutes les formules du cours condensées **sur une page** (vecteur AB, produit vectoriel, angles,
  quatre cadrans avec les parenthèses des F et du P selon leur place, poids, centre de gravité,
  moments 2D/3D, torseurs entre parenthèses, PFS et exemple résolu complet), générées dans la même
  charte (bandeau teal, formules Computer Modern).
- **`pdfgen/recueil_technique_complet.pdf`** — recueil de 6 pages au format A4 (en français),
  reconstruction du document `recueil_technique_complet.html` avec son style : bandeaux bleus
  `#1E3A5F`, cartouches `#EEF3F8` avec liseré gauche, formules serif centrées, vecteurs et torseurs
  en vraies matrices entre parenthèses verticales, tableaux à en-tête bleu. Chapitres 1 (repères,
  vecteurs, produits), 2 (moments, poids, 4 cadrans), 3 (torseurs et PFS), 8 (réseaux), 20
  (fonctions binaires) et 21 (chaîne d'information, CAN).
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

## Recueil technique final (version assemblée)

`pdfgen/Recueil_technique.pdf` (57 pages) est assemblé **directement à partir des PDF sources
d'origine** : pages du recueil inchangées (style/couleurs/mise en page garantis identiques),
nouvelle page sommaire couvrant tous les chapitres, et chapitre 22 (lois de Newton, pages 52-57)
en fin de document.

```bash
RECUEIL_SRC=Recueil_technique_complet.pdf CHAPTER22_SRC=Chapitre_22_Lois_de_Newton.pdf \
  python3 pdfgen/assemble_recueil.py
```

Les PDF sources ne sont pas versionnés : fournir leurs chemins via `RECUEIL_SRC` / `CHAPTER22_SRC`.

Pour le **recueil technique** (formulaire d'ingénierie, chapitres 01 à 22) :

```bash
python3 pdfgen/figs.py             # schémas cinématique (ch. 19)
python3 pdfgen/figs_19b20.py       # schémas repères/Frenet/demi-tour (ch. 19)
python3 pdfgen/figs_recueil.py     # schémas du recueil (ch. 7, 17, 20, 21, 22)
python3 pdfgen/build_pdf_recueil.py  # écrit pdfgen/Recueil_technique.pdf
```

Sortie personnalisable avec `RECUEIL_OUT=/chemin/Recueil_technique.pdf`.

Le générateur couvre **26 chapitres** : circuits, puis **un chapitre par composant** (conducteur et
résistance, condensateur, bobine, diode, transistor bipolaire — chacun avec les formules de base et
un exemple chiffré de calcul complet), associations, mécanique, thermique, géométrie, signaux,
outils, innovation, conversions, mesures/incertitudes, carte heuristique, Agile, 6-3-5, storyboard,
conception universelle, ergonomie IHM, SysML, cinématique, binaire, fonctions linéaires et lois de
Newton. La numérotation des chapitres et des pages est continue (01→26) et le sommaire est généré
automatiquement à partir de l'ordre des chapitres. La structure est **pilotée par les données** : les chapitres 01 à 22 sont
définis dans `pdfgen/recueil_data_a.py` à `recueil_data_e.py` (blocs `fbox`, `note`, `table`, `fig`,
`ol`, `ul`, `h3`) et rendus par `build_pdf_recueil.py`.

Le générateur reprend la **charte graphique du document source** : police Inter (fournies dans
`pdfgen/fonts/`), palette vert `#1F6B67` / foncé `#12383D` / or `#D9A33A`, bandeau de chapitre avec
numéro géant, page de titre sombre à liserés, et **une carte blanche par formule** (titre, formule,
unités, description).

## Recueil technique complet (depuis recueil_technique_complet.html)

`pdfgen/recueil_technique_complet.pdf` (7 pages) est généré par `pdfgen/build_recueil_complet.py`,
qui reconstruct le contenu du document `recueil_technique_complet.html` avec le même style :
bandeaux bleus `#1E3A5F`, cartouches `#EEF3F8` avec liseré gauche `#1E3A5F`, formules serif
centrées, vecteurs et torseurs en vraies matrices entre parenthèses verticales dessinées,
tableaux à en-tête bleu avec lignes alternées. Le chapitre 20 comprend **une page dédiée aux
conversions** entre bases (décimal, binaire, hexadécimal, octal, avec méthodes et exemples, tableau
 complet des bases) et à leur lien avec les tables de vérité (**2ⁿ lignes pour n entrées**, nombre de
colonnes = n entrées + sorties, avec exemple pour n = 3). Les polices DejaVu (Sans et Serif) sont
fournies dans `pdfgen/fonts/` pour couvrir tous les symboles mathématiques.

```bash
python3 pdfgen/build_recueil_complet.py
```

Sortie personnalisable avec `RECUEIL_COMPLET_OUT=/chemin/sortie.pdf`.

## Recueil vectoriel et mécanique (thème F sur une page, au début, charte d'origine)

`pdfgen/Recueil_vectoriel_et_mecanique.pdf` (28 pages) reproduit le PDF source d'origine de 27 pages
**avec le même format, le même style et le même design** : la page de garde (page 1), l'introduction
(page 4) et les pages 4 à 27 du source (pages 5-28) sont reprises telles quelles — seul le numéro de
page imprimé en pied de page est recouvert puis renuméroté (+1). Seuls le **sommaire (page 3)** et le
**thème F (page 2, au début)** sont nouveaux : le chapitre F condense **toutes les formules du cours
sur une seule page** (deux colonnes, parenthèses des torseurs et des forces P et F selon leur place,
toutes les indications), généré dans la charte exacte de l'original par
`pdfgen/build_recueil_vectoriel.py` (couleurs TEAL/INK, formules LaTeX en Computer Modern 300 dpi,
en-têtes et pieds de page aux positions de l'original). Le thème F n'est plus ajouté en fin de document.

Le PDF source n'est pas versionné : fournir son chemin via `RECUEIL_VECT_SRC`.

```bash
RECUEIL_VECT_SRC=/chemin/source.pdf python3 pdfgen/build_recueil_vectoriel.py
```

Sortie personnalisable avec `RECUEIL_VECT_OUT=/chemin/sortie.pdf`
(valeur par défaut : `pdfgen/Recueil_vectoriel_et_mecanique.pdf`, qui remplace la version
de 26 pages tidligere, conservée dans l'historique git).

## Formulaire de physique (source LaTeX)

`pdfgen/formulaire_physique.tex` — formulaire de physique de 3 pages au format A4 (corps 9 pt,
classe `extarticle`) : cinématique du point (bases cartésienne, polaire, de Frenet), statique et
torseurs (moment, transport, PFS), électrocinétique / rail de Laplace (loi des mailles, force de
Laplace, PFD), mouvement dans un champ central (moment cinétique, énergies) et logique binaire
(algèbre de Boole, conversions, ASCII/parité, NAND). Les formules sont présentées dans des tableaux
encadrés à trois colonnes (formule, grandeur-unité, explication), avec `amsmath`, `siunitx`,
`tabularx`, `booktabs` et `tcolorbox`. Le PDF compilé est versionné dans
`pdfgen/formulaire_physique.pdf`.

```bash
cd pdfgen && pdflatex -interaction=nonstopmode formulaire_physique.tex
```

Prérequis : une distribution LaTeX avec `extsizes` (classe `extarticle`, option 9 pt), `tcolorbox`
et `siunitx`. Sortie personnalisable avec `pdflatex -output-directory=/chemin formulaire_physique.tex`.

## Recueil d'exercices (source LaTeX)

`pdfgen/recueil_exercices.tex` — recueil de 12 exercices de physique avec leurs corrigés détaillés,
sur 8 pages au format A4 (corps 9 pt, classe `extarticle`) : graphe vitesse-temps, cinématique
cartésienne/polaire, poutres (appuis et encastrement), torseurs, rail de Laplace, mouvement spiral,
trajectoire parabolique, logique binaire (table de vérité, Karnaugh, ASCII, parité, NAND), champ
central et circuit linéaire. Chaque exercice est présenté en deux blocs : **Énoncé** puis
**Corrigé** encadré. Le PDF compilé est versionné dans `pdfgen/recueil_exercices.pdf`.

```bash
cd pdfgen && pdflatex -interaction=nonstopmode recueil_exercices.tex
```

Même prérequis LaTeX que pour `formulaire_physique.tex` (`extsizes`, `tcolorbox`, `siunitx`).
Notes de relecture : la force de Laplace du rail est écrite dans la configuration transversale
`overrightarrow(MN) = L e_y` (cohérente avec le PFD suivant x), et deux erreurs de calcul du
corrigé source de l'exercice sur le champ central (rayon minimal et accessibilité de r = 2 m) sont
recalculées et signalées dans le document.

## Recueil texte de la démarche d'ingénierie

`pdfgen/Recueil_texte_ingenierie.pdf` — recueil de 27 pages au format A4, en version texte sans
formules. Il reprend l'introduction, les six parties, les vingt-trois méthodes et les trente-neuf
schémas avec leurs consignes et leurs utilités. La charte utilise les polices Inter et la palette
teal du recueil vectoriel. Le sommaire contient les numéros de pages, chaque méthode commence sur
une nouvelle page et les cartes de schémas sont maintenues ensemble lorsqu'elles tiennent sur une
page. Les expressions mathématiques, les notations de code et l'annexe de formules sont exclues.

Source éditable : `pdfgen/texte_ingenierie.txt`.
Générateur : `pdfgen/build_texte_ingenierie.py`.

```bash
python3 pdfgen/build_texte_ingenierie.py
```

Sortie personnalisable avec `TEXTES_OUT=/chemin/Recueil_texte_ingenierie.pdf`.
