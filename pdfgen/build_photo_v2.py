#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère photo_v2.pdf sur une page A4 et photo_v2.png."""
import os

import pymupdf

import build_photo as base
from photo_v2_data import CHAPTERS

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    mode = os.environ.get("PHOTO_MODE", "full")
    fs = float(os.environ.get("PHOTO_FS", "13"))
    total = sum(len(chapter["cards"]) for chapter in CHAPTERS)
    items = base.build_items(CHAPTERS, mode, fs)
    layout = base.best_layout(items)
    print(f"mode={mode} fs={fs} formules={total}")
    print(f"colonnes={layout['count']} page_large={layout['page_width']:.1f}x{layout['page_height']:.1f} "
          f"echelle={layout['scale']:.5f} formule_effective={fs * layout['scale']:.3f}pt")
    if os.environ.get("PHOTO_ANALYZE"):
        return
    large_pdf = os.environ.get("PHOTO_LARGE", "/tmp/photo_v2_large.pdf")
    output_pdf = os.environ.get("PHOTO_OUT", os.path.join(HERE, "photo_v2.pdf"))
    output_png = os.environ.get("PHOTO_PNG", os.path.join(HERE, "photo_v2.png"))
    base.render_large(layout, large_pdf)
    source = pymupdf.open(large_pdf)
    result = pymupdf.open()
    page = result.new_page(width=base.A4[0], height=base.A4[1])
    page.show_pdf_page(page.rect, source, 0, keep_proportion=True)
    result.set_metadata({"title": "Formulaire photo v2 — électricité et électronique",
                         "author": "Recueil technique"})
    result.save(output_pdf, garbage=4, deflate=True)
    page.get_pixmap(dpi=250).save(output_png)
    check = pymupdf.open(output_pdf)
    assert len(check) == 1
    text = check[0].get_text()
    for token in ["_", "^", "*", "/", ";", "->", "<=", ">=", "!="]:
        assert token not in text, token
    images = len(check[0].get_images(full=True))
    assert images == total, (images, total)
    print(f"written {output_pdf} et {output_png} — 1 page A4, {images} formules")


if __name__ == "__main__":
    main()
