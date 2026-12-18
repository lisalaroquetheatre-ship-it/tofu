import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import figs_19b20 as base


def fig_intro():
    fig, ax = plt.subplots(figsize=(9, 2.6))
    boxes = [
        (1.6, "Référentiel + repère", r"$(O,\vec{\imath},\vec{\jmath})$", base.NAVY),
        (5.0, "Horloge", r"$t$ (s)", base.ORANGE),
        (8.4, "Équations horaires", r"$x(t),\ y(t)$", base.GREEN),
    ]
    w, h, y0 = 2.6, 1.15, 1.45
    for x, title, symbol, color in boxes:
        patch = FancyBboxPatch((x - w / 2, y0 - h / 2), w, h,
                               boxstyle="round,pad=0.02,rounding_size=0.09",
                               fc=base.LIGHT, ec=color, lw=1.5)
        ax.add_patch(patch)
        ax.text(x, y0 + 0.25, title, ha="center", va="center", fontsize=11,
                color=base.NAVY, fontweight="bold")
        ax.text(x, y0 - 0.25, symbol, ha="center", va="center", fontsize=12, color=color)
    ax.text(3.5, y0, "+", ha="center", va="center", fontsize=22, color=base.GRAY)
    ax.text(6.9, y0, "=", ha="center", va="center", fontsize=22, color=base.GRAY)
    ax.text(5.0, 0.35, "Le couple (repère, date) localise le point $M$ à chaque instant.",
            ha="center", va="center", fontsize=10.5, color=base.GRAY)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.0)
    ax.set_aspect("equal")
    base.clean_ax(ax)
    base.save(fig, "cinematique_intro.png")


if __name__ == "__main__":
    fig_intro()
    base.fig_coord_cart()
    base.fig_coord_polaires()
    base.fig_frenet()
    base.fig_demi_tour()
    print("done")
