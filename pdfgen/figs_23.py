import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Arc

HERE = os.path.dirname(os.path.abspath(__file__))

OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)
DARK = "#24221d"
GRAY = "#6d6a61"
RULE = "#e5e0d5"
OLIVE = "#6b6a34"
TEAL = "#1f6b67"
RUST = "#8a5b38"
BLUE = "#336b8c"
LIGHT = "#fbf9f3"
WHITE = "#ffffff"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "mathtext.fontset": "dejavuserif",
    "axes.unicode_minus": False,
    "savefig.facecolor": "white",
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=220, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print("written", name)


def clean(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)


def arrow(ax, start, end, color=DARK, lw=1.7, label=None, label_pos=None, fontsize=10, rad=0.0):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=14,
                                connectionstyle=f"arc3,rad={rad}"), zorder=6)
    if label:
        x, y = label_pos if label_pos is not None else ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + 0.18)
        ax.text(x, y, label, color=color, fontsize=fontsize, ha="center", va="center", zorder=7)


def double_arrow(ax, start, end, color=TEAL, label=None, label_pos=None):
    arrow(ax, start, end, color=color, lw=1.5)
    arrow(ax, end, start, color=color, lw=1.5)
    if label:
        x, y = label_pos if label_pos is not None else ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + 0.22)
        ax.text(x, y, label, color=color, fontsize=9, ha="center", va="center")


def panel_title(ax, text):
    ax.set_title(text, color=DARK, fontsize=10, fontweight="bold", pad=8)


def liaisons():
    fig, axes = plt.subplots(1, 4, figsize=(12, 3.0))
    ax = axes[0]
    ax.add_patch(Rectangle((0.45, 0.35), 0.35, 2.1, facecolor=LIGHT, edgecolor=DARK, lw=1.4))
    for y in np.linspace(0.45, 2.35, 7):
        ax.plot([0.45, 0.15], [y, y - 0.18], color=GRAY, lw=0.8)
    ax.add_patch(Rectangle((0.8, 0.85), 1.25, 1.0, facecolor=WHITE, edgecolor=RUST, lw=1.8))
    ax.text(1.42, 1.35, "solide", ha="center", va="center", color=DARK, fontsize=9)
    ax.text(0.62, 2.65, "support fixe", ha="center", color=GRAY, fontsize=8)
    panel_title(ax, "Encastrement")
    ax.text(1.4, 0.25, "0 DDL", ha="center", color=RUST, fontsize=11, fontweight="bold")
    clean(ax, (0, 2.5), (0, 2.9))

    ax = axes[1]
    ax.add_patch(Circle((1.35, 1.35), 0.82, facecolor=LIGHT, edgecolor=DARK, lw=1.5))
    ax.add_patch(Circle((1.35, 1.35), 0.28, facecolor=WHITE, edgecolor=RUST, lw=1.8))
    arrow(ax, (0.75, 1.95), (1.95, 2.0), color=TEAL, rad=0.35)
    ax.text(1.35, 1.35, "axe", ha="center", va="center", color=DARK, fontsize=9)
    ax.text(2.05, 2.15, "rotation", color=TEAL, fontsize=9, ha="center")
    panel_title(ax, "Pivot")
    ax.text(1.35, 0.25, "1 DDL · rotation", ha="center", color=TEAL, fontsize=10, fontweight="bold")
    clean(ax, (0, 2.7), (0, 2.9))

    ax = axes[2]
    ax.add_patch(Rectangle((0.35, 1.0), 2.25, 0.65, facecolor=LIGHT, edgecolor=DARK, lw=1.4))
    ax.add_patch(Rectangle((1.0, 0.82), 0.85, 1.0, facecolor=WHITE, edgecolor=RUST, lw=1.8))
    double_arrow(ax, (0.65, 2.05), (2.35, 2.05), color=TEAL, label="translation", label_pos=(1.5, 2.35))
    panel_title(ax, "Glissière")
    ax.text(1.45, 0.25, "1 DDL · translation", ha="center", color=TEAL, fontsize=10, fontweight="bold")
    clean(ax, (0, 2.8), (0, 2.9))

    ax = axes[3]
    ax.add_patch(Circle((1.35, 1.25), 0.72, facecolor=LIGHT, edgecolor=DARK, lw=1.5))
    ax.add_patch(Circle((1.35, 1.25), 0.23, facecolor=WHITE, edgecolor=RUST, lw=1.8))
    arrow(ax, (0.75, 1.8), (1.95, 1.85), color=TEAL, rad=0.35)
    double_arrow(ax, (1.35, 0.25), (1.35, 2.35), color=BLUE, label="translation couplée", label_pos=(2.05, 2.45))
    panel_title(ax, "Pivot-glissant")
    ax.text(1.35, 0.05, "2 DDL · hélicoïdal", ha="center", color=RUST, fontsize=10, fontweight="bold")
    clean(ax, (0, 3.0), (0, 2.9))
    fig.tight_layout(w_pad=2.0)
    save(fig, "ch23_liaisons.png")


def roulement():
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    R = 1.35
    O = np.array([2.2, 1.35])
    C = np.array([2.2, 0.0])
    A = np.array([2.2, 2.7])
    ax.plot([0.3, 6.8], [0, 0], color=DARK, lw=2.0)
    for x in np.linspace(0.4, 6.7, 18):
        ax.plot([x, x - 0.18], [0, -0.18], color=GRAY, lw=0.8)
    ax.add_patch(Circle(O, R, facecolor=LIGHT, edgecolor=RUST, lw=2.0))
    ax.plot(*O, "o", color=DARK, ms=6)
    ax.plot(*C, "o", color=RUST, ms=7)
    ax.plot(*A, "o", color=TEAL, ms=6)
    ax.plot([O[0], C[0]], [O[1], C[1]], ls="--", color=GRAY, lw=1.1)
    ax.text(2.42, 0.68, "R (m)", color=GRAY, fontsize=10)
    ax.text(O[0] - 0.28, O[1] + 0.18, "O", color=DARK, fontsize=11)
    ax.text(C[0] + 0.18, C[1] - 0.28, "C", color=RUST, fontsize=11)
    ax.text(A[0] - 0.28, A[1] + 0.18, "A", color=TEAL, fontsize=11)
    arrow(ax, O, (3.75, 1.35), color=TEAL, label=r"$v_O$", label_pos=(3.0, 1.62))
    arrow(ax, A, (3.75, 2.7), color=TEAL, label=r"$v_A$ tangent", label_pos=(3.55, 3.02), fontsize=9)
    arrow(ax, (1.25, 2.15), (2.95, 2.25), color=BLUE, rad=0.42)
    ax.text(1.0, 2.55, "ω · axe hors plan", color=BLUE, fontsize=10, ha="center")
    ax.text(2.2, -0.55, r"$v_C=0$ · contact sans glissement", color=RUST, fontsize=10, ha="center", fontweight="bold")
    ax.text(5.25, 1.35, r"$v_O=R\,\omega$", color=OLIVE, fontsize=11, ha="center", fontweight="bold")
    clean(ax, (0, 7), (-0.9, 3.5))
    save(fig, "ch23_roulement.png")


def bielle_manivelle():
    fig, ax = plt.subplots(figsize=(9, 4.0))
    O = np.array([0.9, 1.0])
    A = np.array([1.85, 2.15])
    B = np.array([5.25, 1.0])
    theta = np.linspace(0, 2 * np.pi, 100)
    ax.plot(O[0] + 1.25 * np.cos(theta), O[1] + 1.25 * np.sin(theta), ls="--", color=RULE, lw=1.0)
    ax.plot([O[0], A[0]], [O[1], A[1]], color=RUST, lw=5.0, solid_capstyle="round")
    ax.plot([A[0], B[0]], [A[1], B[1]], color=OLIVE, lw=4.0, solid_capstyle="round")
    ax.add_patch(Rectangle((4.55, 0.65), 1.45, 0.7, facecolor=LIGHT, edgecolor=DARK, lw=1.5))
    ax.plot([4.1, 6.35], [1.0, 1.0], color=GRAY, lw=1.0, ls="--")
    for P, color in [(O, RUST), (A, OLIVE), (B, DARK)]:
        ax.add_patch(Circle(P, 0.13, facecolor=WHITE, edgecolor=color, lw=1.8))
    ax.text(O[0] - 0.25, O[1] - 0.35, "O", color=DARK, fontsize=11)
    ax.text(A[0] - 0.15, A[1] + 0.25, "A", color=DARK, fontsize=11)
    ax.text(B[0], B[1] + 0.55, "B · piston", color=DARK, fontsize=10, ha="center")
    ax.text(0.85, 0.35, "manivelle OA", color=RUST, fontsize=9, ha="center")
    ax.text(3.55, 1.85, "bielle AB", color=OLIVE, fontsize=10, ha="center")
    arrow(ax, (0.25, 1.65), (1.25, 2.25), color=BLUE, rad=0.35)
    ax.text(0.35, 2.45, "rotation", color=BLUE, fontsize=9, ha="center")
    double_arrow(ax, (4.45, 2.0), (6.0, 2.0), color=TEAL, label="translation", label_pos=(5.2, 2.3))
    ax.text(3.3, 0.15, "Le piston est guidé ; la bielle a un mouvement plan complexe.", color=GRAY, fontsize=9, ha="center")
    clean(ax, (0, 6.6), (-0.35, 2.9))
    save(fig, "ch23_bielle_manivelle.png")


def engrenages():
    fig, ax = plt.subplots(figsize=(8.5, 4.0))
    centers = [np.array([1.65, 1.65]), np.array([4.15, 1.65])]
    radii = [1.35, 1.15]
    for index, (center, radius) in enumerate(zip(centers, radii), start=1):
        ax.add_patch(Circle(center, radius, facecolor=LIGHT, edgecolor=RUST if index == 1 else TEAL, lw=2.0))
        ax.add_patch(Circle(center, 0.22, facecolor=WHITE, edgecolor=DARK, lw=1.4))
        for angle in np.linspace(0, 2 * np.pi, 14, endpoint=False):
            p1 = center + radius * np.array([np.cos(angle), np.sin(angle)])
            p2 = center + (radius + 0.13) * np.array([np.cos(angle), np.sin(angle)])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=DARK, lw=1.0)
        ax.text(center[0], center[1], rf"$Z_{index}$", ha="center", va="center", color=DARK, fontsize=11, fontweight="bold")
    arrow(ax, (0.75, 2.45), (2.25, 2.75), color=RUST, rad=0.35)
    arrow(ax, (4.95, 2.35), (3.45, 2.75), color=TEAL, rad=-0.35)
    ax.text(1.65, 3.25, r"$\omega_1$", color=RUST, fontsize=12, ha="center")
    ax.text(4.15, 3.25, r"$\omega_2$", color=TEAL, fontsize=12, ha="center")
    ax.text(1.65, 0.05, "entrée", color=RUST, fontsize=10, ha="center")
    ax.text(4.15, 0.05, "sortie · sens inversé", color=TEAL, fontsize=10, ha="center")
    ax.plot([3.0], [1.65], "o", color=DARK, ms=5)
    ax.text(3.0, 0.55, "contact", color=GRAY, fontsize=9, ha="center")
    clean(ax, (0, 5.8), (-0.35, 3.6))
    save(fig, "ch23_engrenages.png")


def main():
    liaisons()
    roulement()
    bielle_manivelle()
    engrenages()


if __name__ == "__main__":
    main()
