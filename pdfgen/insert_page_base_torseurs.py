"""Insère la page « Base des torseurs, moments et calculs de P et F »
dans Recueil_vectoriel_et_mecanique.pdf, en fin du thème A (section A4).

La page est générée en A4 vertical avec la charte du recueil : police Inter,
formules en typographie vectorielle Computer Modern (matplotlib mathtext),
encadrés non sécables avec barre latérale, sommaire et pagination synchronisés.

Usage :
    python3 pdfgen/insert_page_base_torseurs.py                 # insertion dans le PDF du dossier
    python3 pdfgen/insert_page_base_torseurs.py --page-only /tmp/page.png.pdf

Variables d'environnement :
    RECUEIL_SRC   chemin du PDF source (défaut : pdfgen/Recueil_vectoriel_et_mecanique.pdf)
    RECUEIL_OUT   chemin de sortie (défaut : identique à RECUEIL_SRC)
    FORMULA_CACHE dossier de cache des formules vectorielles
"""

import hashlib
import io
import os
import re
import sys
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pymupdf
from pymupdf import Rect

plt.rcParams["mathtext.fontset"] = "cm"

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
SRC = os.environ.get("RECUEIL_SRC", os.path.join(HERE, "Recueil_vectoriel_et_mecanique.pdf"))
OUT = os.environ.get("RECUEIL_OUT", SRC)
FORMULA_CACHE = os.environ.get(
    "FORMULA_CACHE", os.path.join(tempfile.gettempdir(), "recueil_formules_vector")
)
os.makedirs(FORMULA_CACHE, exist_ok=True)

PAGE_W, PAGE_H = 595.276, 841.89
ML, RIGHT = 46.0, 549.0
CW = RIGHT - ML
INSERT_INDEX = 18  # insertion avant l'ancienne page 19 (index 0-based 18)
PAGE_TITLE = "Base des torseurs, moments et calculs de P et F"
HEADER_TEXT = (
    "Recueil technique — formulaire d’ingénierie — "
    "Calcul vectoriel, torseurs et mécanique du solide"
)


def rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))


TEAL = rgb("#1F6B67")
INK = rgb("#24221D")
GRAY = rgb("#6D6A61")
GRAY_LIGHT = rgb("#A8A59D")
LINE = rgb("#E5DFD4")
NOTE_BG = rgb("#EAF1F1")
CREAM = rgb("#FBF9F3")
WHITE = (1, 1, 1)

FONT_FILES = {
    "Inter": "Inter-Regular.ttf",
    "Inter-SemiBold": "Inter-SemiBold.ttf",
    "Inter-Bold": "Inter-Bold.ttf",
    "Inter-Italic": "Inter-Italic.ttf",
}
FF = {name: pymupdf.Font(fontfile=os.path.join(FONT_DIR, f)) for name, f in FONT_FILES.items()}

SUB_RE = re.compile(r"([A-Za-z])_([A-Za-z0-9]+)")


def word_segments(word):
    """Convertit 'F_x' en segments (texte, est_indice) pour une vraie typographie."""
    parts, pos = [], 0
    for m in SUB_RE.finditer(word):
        if m.start() > pos:
            parts.append((word[pos : m.start()], False))
        parts.append((m.group(1), False))
        parts.append((m.group(2), True))
        pos = m.end()
    if pos < len(word):
        parts.append((word[pos:], False))
    return parts or [(word, False)]


def word_width(word, size, font_name):
    return sum(
        FF[font_name].text_length(t, fontsize=size * (0.72 if sub else 1))
        for t, sub in word_segments(word)
    )


def wrap_words(text, size, width, font_name="Inter"):
    space = FF[font_name].text_length(" ", fontsize=size)
    lines, cur, cur_w = [], [], 0.0
    for word in text.split(" "):
        w = word_width(word, size, font_name)
        add = w if not cur else w + space
        if cur and cur_w + add > width:
            lines.append(cur)
            cur, cur_w = [word], w
        else:
            cur.append(word)
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_rich_line(page, x, baseline, words, size, color, font_name):
    space = FF[font_name].text_length(" ", fontsize=size)
    cursor = x
    for word in words:
        for text, sub in word_segments(word):
            s = size * (0.72 if sub else 1)
            y = baseline + (0.24 * size if sub else 0)
            page.insert_text((cursor, y), text, fontname=font_name, fontsize=s, color=color)
            cursor += FF[font_name].text_length(text, fontsize=s)
        cursor += space


def paragraph(page, x, y_top, text, size=9.1, leading=13, color=GRAY,
              font_name="Inter", width=CW):
    lines = wrap_words(text, size, width, font_name)
    y = y_top
    for line in lines:
        draw_rich_line(page, x, y + size, line, size, color, font_name)
        y += leading
    return y


def register_fonts(page):
    for name, filename in FONT_FILES.items():
        page.insert_font(fontname=name, fontfile=os.path.join(FONT_DIR, filename))


def formula_doc(tex, size=11):
    key = hashlib.md5(f"{tex}|{size}".encode()).hexdigest()[:12]
    path = os.path.join(FORMULA_CACHE, key + ".pdf")
    if not os.path.exists(path):
        fig = plt.figure(figsize=(1, 1))
        fig.text(0, 0, f"${tex}$", fontsize=size, color="#24221D")
        fig.savefig(path, format="pdf", bbox_inches="tight", pad_inches=0.02,
                    transparent=True)
        plt.close(fig)
    return pymupdf.open(path)


def formula_scale(fdoc, max_width):
    return min(1.0, max_width / fdoc[0].rect.width) if max_width else 1.0


def place_formula(page, fdoc, x, y_top, max_width=None):
    r = fdoc[0].rect
    scale = formula_scale(fdoc, max_width)
    target = Rect(x, y_top, x + r.width * scale, y_top + r.height * scale)
    page.show_pdf_page(target, fdoc, 0, keep_proportion=True)
    return r.height * scale


def header_footer(page, page_number):
    page.insert_text((ML, 29), HEADER_TEXT, fontname="Inter", fontsize=7.2, color=GRAY)
    page.draw_line((ML, 35), (RIGHT, 35), color=LINE, width=1)
    text = str(page_number)
    w = FF["Inter"].text_length(text, fontsize=7.5)
    page.insert_text((PAGE_W / 2 - w / 2, 820.9), text, fontname="Inter",
                     fontsize=7.5, color=GRAY_LIGHT)


def section_header(page, y, label, title):
    page.draw_rect(Rect(ML, y - 2, ML + 4, y + 29), color=None, fill=TEAL)
    page.insert_text((57, y + 9), label, fontname="Inter-Bold", fontsize=8, color=TEAL)
    page.insert_text((57, y + 25), title, fontname="Inter-Bold", fontsize=12, color=INK)
    return y + 34


def card(page, y, title, tex, units, desc):
    fdoc = formula_doc(tex)
    max_w = CW - 20
    fh = fdoc[0].rect.height * formula_scale(fdoc, max_w)
    title_baseline = y + 8 + 9.2
    formula_top = title_baseline + 6
    units_baseline = formula_top + fh + 6 + 7.7
    desc_top = units_baseline + 4
    desc_lines = wrap_words(desc, 8.2, CW - 15)
    last_baseline = desc_top + 8.2 + (len(desc_lines) - 1) * 11
    bottom = last_baseline + 11
    page.draw_rect(Rect(ML, y, RIGHT, bottom), color=None, fill=WHITE)
    page.draw_rect(Rect(ML, y, ML + 2.2, bottom), color=None, fill=TEAL)
    page.draw_line((ML, bottom), (RIGHT, bottom), color=LINE, width=0.55)
    page.insert_text((55, title_baseline), title, fontname="Inter-SemiBold",
                     fontsize=9.2, color=INK)
    place_formula(page, fdoc, 57, formula_top, max_width=max_w)
    page.insert_text((55, units_baseline), units, fontname="Inter", fontsize=7.7, color=GRAY)
    paragraph(page, 55, desc_top, desc, size=8.2, leading=11, color=INK, width=CW - 15)
    return bottom + 6


def subhead(page, y, text):
    page.insert_text((ML, y + 9.2), text, fontname="Inter-SemiBold", fontsize=9.2, color=INK)
    return y + 20


def data_table(page, y, head, rows, widths):
    hh = 18
    page.draw_rect(Rect(ML, y, RIGHT, y + hh), color=None, fill=TEAL)
    x = ML
    for text, w in zip(head, widths):
        page.insert_text((x + 6, y + 12.5), text, fontname="Inter-SemiBold",
                         fontsize=9, color=WHITE)
        x += w
    y += hh
    for i, row in enumerate(rows):
        cells, row_h = [], 0.0
        for j, cell in enumerate(row):
            if isinstance(cell, tuple) and cell[0] == "tex":
                fdoc = formula_doc(cell[1])
                cells.append((cell, fdoc, 1))
                row_h = max(row_h, fdoc[0].rect.height * formula_scale(fdoc, widths[j] - 12))
            else:
                lines = wrap_words(cell, 8.6, widths[j] - 12)
                cells.append((cell, None, lines))
                row_h = max(row_h, len(lines) * 11)
        row_h += 10
        page.draw_rect(Rect(ML, y, RIGHT, y + row_h), color=None,
                       fill=WHITE if i % 2 == 0 else CREAM)
        x = ML
        for j, (cell, fdoc, lines) in enumerate(cells):
            if fdoc is not None:
                fh = fdoc[0].rect.height * formula_scale(fdoc, widths[j] - 12)
                place_formula(page, fdoc, x + 6, y + (row_h - fh) / 2,
                              max_width=widths[j] - 12)
            else:
                paragraph(page, x + 6, y + 5, cell, size=8.6, leading=11,
                          color=INK, width=widths[j] - 12)
            x += widths[j]
        page.draw_rect(Rect(ML, y, RIGHT, y + row_h), color=LINE, width=0.4)
        y += row_h
    return y + 8


def note_card(page, y, title, text):
    lines = wrap_words(text, 9, CW - 18)
    height = 10 + 7.4 + 5 + len(lines) * 12.5 + 8
    page.draw_rect(Rect(ML, y, RIGHT, y + height), color=None, fill=NOTE_BG)
    page.insert_text((55, y + 10 + 7.4), title, fontname="Inter-Bold",
                     fontsize=7.4, color=TEAL)
    paragraph(page, 55, y + 10 + 7.4 + 5, text, size=9, leading=12.5, color=INK,
              width=CW - 18)
    return y + height + 8


def build_page(page_number=19):
    doc = pymupdf.open()
    page = doc.new_page(width=PAGE_W, height=PAGE_H)
    register_fonts(page)
    header_footer(page, page_number)

    y = section_header(page, 52, "A4", PAGE_TITLE) + 6

    y = card(
        page, y, "Norme et projections : cos et sin",
        r"\|\vec{F}\|=\sqrt{F_x^2+F_y^2}\quad;\quad F_x=F\cos\alpha\quad;\quad F_y=F\sin\alpha",
        "N ; α sans unité",
        "Norme positive de la force et projections d’une force inclinée d’un angle α mesuré sur "
        "l’horizontale. Horizontale : F_x = ±F, F_y = 0 ; verticale : F_x = 0, F_y = ±F.",
    )
    y = card(
        page, y, "Poids P : la règle du signe moins",
        r"\vec{P}=m\,\vec{g}\quad;\quad P=mg\quad;\quad P_y=-P",
        "N ; kg ; m/s²",
        "Le poids est vertical et descendant, appliqué au centre d’inertie G. Sur l’axe vertical "
        "orienté vers le haut, sa composante est -P (signe moins devant P) ; sur un axe orienté "
        "vers le bas, elle vaut +P. P = mg reste une norme positive.",
    )

    y = subhead(page, y, "Place de F dans les parenthèses du torseur")
    y = data_table(
        page, y,
        ["Cas", "Torseur : (point ; action ; moment)"],
        [
            ["F appliquée en A, moment en A",
             ("tex", r"\left(A\,;\,\vec{F}\,;\,\vec{M}_A=\vec{0}\right)")],
            ["F appliquée en B, moment en A",
             ("tex", r"\left(A\,;\,\vec{F}\,;\,\vec{M}_A=\vec{AB}\wedge\vec{F}\right)")],
            ["Poids P en G, moment en G",
             ("tex", r"\left(G\,;\,\vec{P}\,;\,\vec{M}_G=\vec{0}\right)")],
            ["Poids P transporté en A",
             ("tex", r"\left(A\,;\,\vec{P}\,;\,\vec{M}_A=\vec{GA}\wedge\vec{P}\right)")],
            ["F projetée : moment recalculé avec F_x et F_y",
             ("tex", r"\left(A\,;\,F_x\vec{i}+F_y\vec{j}\,;\,\vec{M}_A\right)")],
        ],
        [0.42 * CW, 0.58 * CW],
    )
    y = paragraph(
        page, ML, y,
        "Le point entre parenthèses est le point de réduction ; le moment est nul au point "
        "d’application de la force.",
        size=8.3, leading=11, color=GRAY, font_name="Inter-Italic",
    ) + 8

    y = card(
        page, y, "Moment en 2D : convention d’écriture",
        r"\vec{M}_A=\vec{AB}\wedge\vec{F}\quad;\quad M_z=x\,F_y-y\,F_x",
        "N·m",
        "Avec (x, y) les coordonnées de AB : x fois F_y moins y fois F_x. Si l’on écrit F "
        "produit vectoriel AB, on obtient l’opposé y·F_x - x·F_y ; le signe dépend de l’ordre "
        "du produit vectoriel et de l’orientation du repère (k sortant du plan).",
    )
    y = card(
        page, y, "Calcul en B à partir de AB",
        r"\vec{AB}=(x_B-x_A)\,\vec{i}+(y_B-y_A)\,\vec{j}\quad;\quad "
        r"\vec{M}_B=\vec{M}_A+\vec{BA}\wedge\vec{R}",
        "m ; N·m",
        "AB se calcule avec les coordonnées de B moins celles de A. Le transport en B utilise "
        "BA = -AB, de coordonnées (x_A - x_B ; y_A - y_B) ; la résultante R ne change pas.",
    )

    y = note_card(
        page, y, "POINT DE VIGILANCE",
        "Ne jamais additionner des moments calculés en des points différents avant de les avoir "
        "transportés au même point. Longueurs en mètres, forces en newtons, moment en N·m. "
        "Toujours nommer le point de réduction dans les parenthèses (G, A, B ou projection).",
    )
    if y > 800:
        raise RuntimeError(f"La page déborde : contenu jusqu'à y={y:.0f} (limite 800).")
    print(f"page générée, contenu jusqu'à y={y:.0f}")
    return doc


def find_span(page, predicate):
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if predicate(span):
                    return span
    raise RuntimeError("span introuvable")


def span_color(span):
    c = span["color"]
    return ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)


def replace_number(page, span, new_text, font_name, right_x=None, center_x=None):
    x0, y0, x1, y1 = span["bbox"]
    page.add_redact_annot(Rect(x0 - 3, y0 - 2, x1 + 3, y1 + 2), fill=(1, 1, 1))
    page.apply_redactions()
    page.insert_font(fontname=font_name, fontfile=os.path.join(FONT_DIR, FONT_FILES[font_name]))
    size = span["size"]
    baseline = span["origin"][1]
    width = FF[font_name].text_length(new_text, fontsize=size)
    if right_x is not None:
        x = right_x - width
    else:
        x = center_x - width / 2
    page.insert_text((x, baseline), new_text, fontname=font_name, fontsize=size,
                     color=span_color(span))


def insert_page(src=SRC, out=OUT):
    doc = pymupdf.open(src)
    for i in range(doc.page_count):
        if PAGE_TITLE in doc[i].get_text():
            raise SystemExit(f"La page « {PAGE_TITLE} » est déjà présente (page {i + 1}) : "
                             "ne pas insérer deux fois.")
    old_count = doc.page_count
    new_page_number = INSERT_INDEX + 1
    page_doc = build_page(page_number=new_page_number)
    doc.insert_pdf(page_doc, from_page=0, to_page=0, start_at=INSERT_INDEX)

    for old_n in range(INSERT_INDEX + 1, old_count + 1):
        page = doc[old_n]
        register_fonts(page)
        span = find_span(page, lambda s: s["bbox"][1] > 800 and s["text"].strip().isdigit())
        replace_number(page, span, str(old_n + 1), "Inter", center_x=PAGE_W / 2)

    sommaire = doc[1]
    register_fonts(sommaire)
    for old, new in [(19, 20), (21, 22), (24, 25), (26, 27)]:
        span = find_span(
            sommaire,
            lambda s, old=old: s["text"].strip() == str(old) and s["bbox"][0] > 500
            and s["font"].startswith("Inter-SemiBold"),
        )
        replace_number(sommaire, span, str(new), "Inter-SemiBold", right_x=RIGHT)

    tmp = out + ".tmp.pdf"
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, out)

    check = pymupdf.open(out)
    assert check.page_count == old_count + 1, check.page_count
    for i in range(1, check.page_count):
        spans = [sp for b in check[i].get_text("dict")["blocks"] for ln in b.get("lines", [])
                 for sp in ln["spans"] if sp["bbox"][1] > 800]
        assert [sp["text"] for sp in spans] == [str(i + 1)], \
            f"pagination incorrecte page {i + 1} : {[sp['text'] for sp in spans]}"
    assert PAGE_TITLE in check[INSERT_INDEX].get_text()
    print(f"OK : {old_count} -> {check.page_count} pages, page « {PAGE_TITLE} » insérée en page "
          f"{new_page_number}, sommaire et pagination synchronisés.")
    print("écrit :", out)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--page-only":
        page_doc = build_page(page_number=19)
        page_doc.save(sys.argv[2])
        print("page seule écrite :", sys.argv[2])
    else:
        insert_page()
