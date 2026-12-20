# -*- coding: utf-8 -*-
"""Construction du formulaire complet, une formule par carte.

Les cartes de base viennent de formulaire_data.py. Les formes isolées de
formulaire_isolations.py sont éclatées une par une, puis dédupliquées par
écriture exacte (espaces ignorés), sans fusion sémantique.
"""
import re

from formulaire_data import CHAPTERS
from formulaire_isolations import ISOLATIONS

SEPARATOR = re.compile(r"\\quad\s*;\s*\\quad")


def normalize(tex):
    return "".join(tex.split())


def split_formulas(lines):
    for line in lines:
        for formula in SEPARATOR.split(line):
            formula = formula.strip()
            if formula:
                yield formula


def plain_lhs(formula):
    lhs = re.split(r"\\approx|=", formula, maxsplit=1)[0].strip()
    special = {
        r"\frac{du(t)}{dt}": "Dérivée de u(t)",
        r"\frac{di(t)}{dt}": "Dérivée de i(t)",
        r"\frac{d\Phi}{dt}": "Dérivée du flux Φ",
    }
    if lhs in special:
        return special[lhs]
    lhs = lhs.replace(r"\underline{Z}", "Z")
    lhs = re.sub(
        r"\\(?:mathrm|text)\{([^{}]*)\}",
        lambda match: match.group(1).replace("éq", "eq"),
        lhs,
    )
    for command, symbol in [
        (r"\beta", "β"),
        (r"\alpha", "α"),
        (r"\rho", "ρ"),
        (r"\varepsilon", "ε"),
        (r"\mu", "μ"),
        (r"\tau", "τ"),
        (r"\omega", "ω"),
        (r"\Phi", "Φ"),
        (r"\pi", "π"),
    ]:
        lhs = lhs.replace(command, symbol)
    lhs = re.sub(r"_\{([^{}]*)\}", r"_\1", lhs)
    lhs = re.sub(r"\s+", " ", lhs)
    if any(token in lhs for token in ("\\", "/", "{", "}", "^")):
        return None
    return lhs


def isolation_card(base_card, formula):
    base_title, _, _, units, note = base_card
    label = plain_lhs(formula)
    title = f"Isolation — {label}" if label else f"Isolation — {base_title}"
    desc = f"Forme isolée de « {base_title} »."
    return title, formula, desc, units, note


def build_chapters():
    all_base = {
        normalize(card[1]) for chapter in CHAPTERS for card in chapter["cards"]
    }
    seen = set(all_base)
    base_seen = set()
    removed_base = 0
    removed_isolations = 0
    total_input = sum(len(chapter["cards"]) for chapter in CHAPTERS)
    total_input += sum(
        len(list(split_formulas(lines))) for lines in ISOLATIONS.values()
    )
    output = []
    for chapter in CHAPTERS:
        cards = []
        for card in chapter["cards"]:
            key = normalize(card[1])
            if key in base_seen:
                removed_base += 1
            else:
                base_seen.add(key)
                cards.append(card)
            isolation_key = f"{chapter['num']}::{card[0]}"
            for formula in split_formulas(ISOLATIONS.get(isolation_key, [])):
                normalized = normalize(formula)
                if normalized in seen:
                    removed_isolations += 1
                    continue
                seen.add(normalized)
                cards.append(isolation_card(card, formula))
        new_chapter = dict(chapter)
        new_chapter["cards"] = cards
        output.append(new_chapter)
    stats = {
        "input": total_input,
        "output": sum(len(chapter["cards"]) for chapter in output),
        "removed_base": removed_base,
        "removed_isolations": removed_isolations,
    }
    return output, stats
