import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

NAVY = "#16324F"
BLUE = "#2E75B6"
ORANGE = "#C55A11"
GRAY = "#595959"
GREEN = "#4E7B3A"
OLIVE = "#6B7A3A"
RED = "#B23A3A"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "mathtext.fontset": "dejavusans",
    "savefig.facecolor": "white",
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=220, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print("written", name)


def vec(ax, p, d, color, label=None, lo=(0, 0.18), lw=2.0, ms=14, fs=11, zorder=6):
    ax.annotate("", xy=(p[0] + d[0], p[1] + d[1]), xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=ms),
                zorder=zorder)
    if label:
        ax.text(p[0] + d[0] / 2 + lo[0], p[1] + d[1] / 2 + lo[1], label,
                color=color, fontsize=fs, ha="center", va="center", zorder=7)


def clean_ax(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def solid(ax, x, y, r=0.28, color=NAVY):
    ax.add_patch(plt.Circle((x, y), r, facecolor=color, edgecolor="none", zorder=5))
    ax.text(x, y, "G", color="white", fontsize=10, ha="center", va="center", zorder=6, fontweight="bold")


def hatch_ground(ax, x0, x1, y, color=GRAY):
    ax.plot([x0, x1], [y, y], color=color, lw=1.6)
    import numpy as np
    for x in np.arange(x0, x1, 0.22):
        ax.plot([x, x - 0.12], [y, y - 0.12], color=color, lw=0.8)


# ---------------------------------------------------------------- 22.1 solide isole
def fig_solide_isole():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    clean_ax(ax)
    ax.set_xlim(-3.4, 3.4)
    ax.set_ylim(-3.0, 3.0)
    solid(ax, 0, 0)
    vec(ax, (0, 0), (0, -2.2), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    vec(ax, (0, 0), (0, 2.2), BLUE, label="$\\vec{R}_n$", lo=(0.45, 0))
    vec(ax, (0, 0), (2.2, 0), GREEN, label="$\\vec{F}$", lo=(0, 0.35))
    vec(ax, (0, 0), (-2.2, 0), ORANGE, label="$\\vec{f}$", lo=(0, 0.35))
    vec(ax, (0, 0), (1.5, 1.5), OLIVE, label="$\\vec{a}$", lo=(0.35, 0.1))
    ax.text(0, -2.7, "Solide isole : bilan des forces exterieures appliquees en G",
            ha="center", color=GRAY, fontsize=9)
    save(fig, "recueil_solide_isole.png")


# ---------------------------------------------------------------- 22.2 forces usuelles (4 panneaux)
def fig_forces_usuelles():
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.2))
    titles = ["Poids", "Reaction normale", "Frottements", "Tension d'un fil"]
    for ax, t in zip(axes, titles):
        clean_ax(ax)
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-2.4, 2.4)
        ax.set_title(t, color=NAVY, fontsize=10, fontweight="bold")
    # Poids
    ax = axes[0]
    solid(ax, 0, 0.6)
    vec(ax, (0, 0.6), (0, -2.2), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    # Reaction normale
    ax = axes[1]
    hatch_ground(ax, -2.2, 2.2, -1.4)
    solid(ax, 0, -0.9)
    vec(ax, (0, -0.9), (0, 1.9), BLUE, label="$\\vec{R}_n$", lo=(0.5, 0))
    # Frottements
    ax = axes[2]
    hatch_ground(ax, -2.2, 2.2, -1.4)
    solid(ax, 0, -0.9)
    vec(ax, (0, -0.9), (1.8, 0), GRAY, label="$\\vec{v}$", lo=(0, 0.35))
    vec(ax, (0, -0.9), (-1.8, 0), ORANGE, label="$\\vec{f}$", lo=(0, 0.35))
    # Tension
    ax = axes[3]
    solid(ax, 0, 0)
    vec(ax, (0, 0), (0, 2.0), GREEN, label="$\\vec{T}$", lo=(0.4, 0))
    vec(ax, (0, 0), (0, -2.0), GREEN, label="$\\vec{T}$", lo=(0.4, 0))
    fig.suptitle("")
    save(fig, "recueil_forces_usuelles.png")


# ---------------------------------------------------------------- 22.3 chute libre
def fig_chute_libre():
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2))
    for ax, t in zip(axes, ["Chute libre sans frottement", "Chute libre avec frottement"]):
        clean_ax(ax)
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-3.0, 3.0)
        ax.set_title(t, color=NAVY, fontsize=10, fontweight="bold")
    ax = axes[0]
    solid(ax, 0, 1.6)
    vec(ax, (0, 1.6), (0, -2.4), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    vec(ax, (0, 1.6), (0, -2.4), OLIVE, label="$\\vec{a}$", lo=(-0.5, 0))
    ax = axes[1]
    solid(ax, 0, 1.6)
    vec(ax, (0, 1.6), (0, -2.4), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    vec(ax, (0, 1.6), (0, 1.6), ORANGE, label="$\\vec{f}$", lo=(0.4, 0))
    vec(ax, (0, 1.6), (0, -1.4), GRAY, label="$\\vec{v}$", lo=(-0.5, 0))
    save(fig, "recueil_chute_libre.png")


# ---------------------------------------------------------------- 22.4 plan incline
def fig_plan_incline():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    alpha = 0.42
    for ax in axes:
        clean_ax(ax)
        ax.set_xlim(-3.2, 3.6)
        ax.set_ylim(-2.6, 3.0)
    # Plan incline
    ax = axes[0]
    ax.set_title("Solide sur un plan incline", color=NAVY, fontsize=10, fontweight="bold")
    import numpy as np
    x = np.array([-2.6, 2.6])
    y = np.tan(alpha) * (x + 2.6) - 1.6
    ax.plot(x, y, color=GRAY, lw=2)
    for xi in np.arange(-2.6, 2.6, 0.3):
        yi = np.tan(alpha) * (xi + 2.6) - 1.6
        ax.plot([xi, xi - 0.12], [yi, yi - 0.12], color=GRAY, lw=0.8)
    cx, cy = 0.2, np.tan(alpha) * (0.2 + 2.6) - 1.6 + 0.25
    solid(ax, cx, cy)
    vec(ax, (cx, cy), (0, -2.0), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    vec(ax, (cx, cy), (np.sin(alpha) * 1.6, np.cos(alpha) * 1.6), BLUE, label="$\\vec{R}_n$", lo=(0.4, 0))
    vec(ax, (cx, cy), (-np.cos(alpha) * 1.4, -np.sin(alpha) * 1.4), ORANGE, label="$\\vec{f}$", lo=(0, 0.35))
    vec(ax, (cx, cy), (np.cos(alpha) * 1.3, np.sin(alpha) * 1.3), OLIVE, label="$\\vec{a}$", lo=(0, -0.35))
    ax.text(-2.4, 2.4, "$\\alpha$", color=GRAY, fontsize=12)
    # Decomposition du poids
    ax = axes[1]
    ax.set_title("Decomposition du poids", color=NAVY, fontsize=10, fontweight="bold")
    solid(ax, 0, 0)
    vec(ax, (0, 0), (0, -2.4), NAVY, label="$\\vec{P}$", lo=(0.35, 0))
    vec(ax, (0, 0), (1.7, -0.9), GREEN, label="$P_x$", lo=(0, 0.35))
    vec(ax, (0, 0), (-0.6, -1.9), BLUE, label="$P_y$", lo=(0.4, 0))
    ax.plot([1.7, 1.7], [-0.9, -2.4], ls=":", color=GRAY, lw=1)
    ax.plot([-0.6, 0], [-1.9, -2.4], ls=":", color=GRAY, lw=1)
    ax.plot([1.7, -0.6], [-0.9, -1.9], ls=":", color=GRAY, lw=1)
    save(fig, "recueil_plan_incline.png")


# ---------------------------------------------------------------- 22.5 Atwood
def fig_atwood():
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    clean_ax(ax)
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-3.4, 3.4)
    # Poulie
    ax.add_patch(plt.Circle((0, 2.6), 0.35, facecolor="none", edgecolor=NAVY, lw=2))
    ax.plot(0, 2.6, "o", color=NAVY, ms=4)
    # Fil
    ax.plot([-0.35, -0.35], [2.6, -1.2], color=GRAY, lw=1.6)
    ax.plot([0.35, 0.35], [2.6, -0.4], color=GRAY, lw=1.6)
    # Masses
    ax.add_patch(plt.Rectangle((-0.75, -2.0), 0.8, 0.8, facecolor=NAVY, edgecolor="none"))
    ax.text(-0.35, -1.6, "$m_1$", color="white", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.add_patch(plt.Rectangle((0.0, -1.2), 0.8, 0.8, facecolor=BLUE, edgecolor="none"))
    ax.text(0.4, -0.8, "$m_2$", color="white", ha="center", va="center", fontsize=11, fontweight="bold")
    # Forces
    vec(ax, (-0.35, -2.0), (0, -1.0), NAVY, label="$\\vec{P}_1$", lo=(0.45, 0))
    vec(ax, (-0.35, -1.2), (0, 1.0), GREEN, label="$\\vec{T}$", lo=(0.45, 0))
    vec(ax, (0.4, -1.2), (0, -1.0), NAVY, label="$\\vec{P}_2$", lo=(0.45, 0))
    vec(ax, (0.4, -0.4), (0, 1.0), GREEN, label="$\\vec{T}$", lo=(0.45, 0))
    vec(ax, (-1.2, -1.6), (0, -1.0), OLIVE, label="$\\vec{a}_1$", lo=(0.4, 0))
    vec(ax, (1.4, -0.8), (0, 1.0), OLIVE, label="$\\vec{a}_2$", lo=(0.4, 0))
    save(fig, "recueil_atwood.png")


# ---------------------------------------------------------------- 22.6 equilibre horizontal
def fig_equilibre_horizontal():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    clean_ax(ax)
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-2.4, 2.4)
    hatch_ground(ax, -2.6, 2.6, -1.2)
    solid(ax, 0, -0.7)
    vec(ax, (0, -0.7), (0, -1.0), NAVY, label="$\\vec{P}$", lo=(0.4, 0))
    vec(ax, (0, -0.7), (0, 1.4), BLUE, label="$\\vec{R}_n$", lo=(0.5, 0))
    ax.text(0, 1.9, "$\\sum \\vec{F} = \\vec{0}$", ha="center", color=GREEN, fontsize=13)
    save(fig, "recueil_equilibre_horizontal.png")


# ---------------------------------------------------------------- portes logiques
def fig_portes():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.0))
    specs = [("Porte ET", "$S = A \\cdot B$", "&"), ("Porte OU", "$S = A + B$", ">="), ("Porte NON", "$S = \\bar{A}$", "not")]
    for ax, (title, eq, kind) in zip(axes, specs):
        clean_ax(ax)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.set_title(title, color=NAVY, fontsize=11, fontweight="bold")
        # entries
        ax.plot([0.6, 2.2], [4.2, 4.2], color=GRAY, lw=1.4)
        ax.plot([0.6, 2.2], [1.8, 1.8], color=GRAY, lw=1.4)
        ax.text(0.3, 4.2, "$A$", fontsize=12, ha="center", va="center", color=NAVY)
        ax.text(0.3, 1.8, "$B$", fontsize=12, ha="center", va="center", color=NAVY)
        if kind == "not":
            ax.plot([2.2, 2.2], [4.2, 1.8], color=GRAY, lw=1.4)
            ax.add_patch(plt.Circle((2.6, 3.0), 0.18, facecolor="none", edgecolor=GRAY, lw=1.4))
            ax.plot([2.78, 4.6], [3.0, 3.0], color=GRAY, lw=1.4)
            ax.add_patch(plt.Rectangle((4.6, 1.6), 3.4, 2.8, facecolor="#EAF1F8", edgecolor=NAVY, lw=1.6))
            ax.text(6.3, 3.0, "1", fontsize=16, ha="center", va="center", color=NAVY, fontweight="bold")
            ax.plot([8.0, 9.4], [3.0, 3.0], color=GRAY, lw=1.4)
            ax.text(9.6, 3.0, "$S$", fontsize=12, ha="center", va="center", color=NAVY)
        else:
            ax.add_patch(plt.Rectangle((2.2, 1.2), 3.6, 3.6, facecolor="#EAF1F8", edgecolor=NAVY, lw=1.6))
            ax.text(4.0, 3.0, kind, fontsize=16, ha="center", va="center", color=NAVY, fontweight="bold")
            ax.plot([5.8, 7.4], [3.0, 3.0], color=GRAY, lw=1.4)
            ax.text(7.7, 3.0, "$S$", fontsize=12, ha="center", va="center", color=NAVY)
        ax.text(5.0, 0.4, eq, fontsize=13, ha="center", color=BLUE)
    save(fig, "recueil_portes.png")


# ---------------------------------------------------------------- loi de Fitts
def fig_fitts():
    import numpy as np
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ID = np.linspace(0, 5, 100)
    a, b = 0.20, 0.10
    T = a + b * ID
    ax.plot(ID, T, color=NAVY, lw=2.2)
    ax.plot(ID, T, "o", color=BLUE, ms=4)
    ax.set_xlabel("ID = log$_2$(D/W + 1)  (bits)", color=GRAY, fontsize=11)
    ax.set_ylabel("T = a + b·ID  (s)", color=GRAY, fontsize=11)
    ax.set_title("Loi de Fitts — T croît linéairement avec ID", color=NAVY, fontsize=11, fontweight="bold")
    ax.grid(True, ls=":", color="#D6E4F0")
    ax.annotate("pente b, ordonnée à l'origine a", xy=(2.5, a + b * 2.5), xytext=(2.8, 0.32),
                color=ORANGE, fontsize=10,
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.2))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "recueil_fitts.png")


# ---------------------------------------------------------------- niveaux electriques
def fig_niveaux():
    fig, ax = plt.subplots(figsize=(8, 3.6))
    clean_ax(ax)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    # zones
    ax.axhspan(0, 1.2, color="#FBECEC")
    ax.axhspan(1.2, 2.6, color="#FDF6E7")
    ax.axhspan(2.6, 4.2, color="#EDF3E8")
    ax.text(0.2, 0.6, "Zone basse\n(V_s ≤ V_OL)", fontsize=9, color=RED, va="center")
    ax.text(0.2, 1.9, "Zone indéterminée", fontsize=9, color=ORANGE, va="center")
    ax.text(0.2, 3.4, "Zone haute\n(V_s ≥ V_OH)", fontsize=9, color=GREEN, va="center")
    for y, lab in [(1.2, "$V_{IL}$ / $V_{OL}$"), (2.6, "$V_{IH}$ / $V_{OH}$")]:
        ax.plot([0, 10], [y, y], ls="--", color=GRAY, lw=1.2)
        ax.text(9.9, y + 0.12, lab, fontsize=10, color=NAVY, ha="right")
    ax.annotate("", xy=(5, 3.4), xytext=(5, 0.6),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.6))
    ax.text(5.2, 2.0, "marges de bruit\net zone indéterminée", fontsize=9, color=BLUE, va="center")
    ax.set_title("Niveaux logiques : plages basse / haute et seuils", color=NAVY, fontsize=11, fontweight="bold")
    save(fig, "recueil_niveaux.png")


# ---------------------------------------------------------------- fonction lineaire f(x)=2x
def fig_fonction_2x():
    import numpy as np
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    x = np.linspace(-3, 3.4, 100)
    ax.plot(x, 2 * x, color=NAVY, lw=2.2)
    for xi, yi in [(-2, -4), (0, 0), (3, 6)]:
        ax.plot(xi, yi, "o", color=BLUE, ms=7)
        ax.annotate(f"({xi}, {yi})", xy=(xi, yi), xytext=(xi + 0.15, yi + 0.5), fontsize=10, color=GRAY)
    ax.axhline(0, color=GRAY, lw=1)
    ax.axvline(0, color=GRAY, lw=1)
    ax.set_xlabel("x (m)", color=GRAY, fontsize=11)
    ax.set_ylabel("f(x) = 2x (m)", color=GRAY, fontsize=11)
    ax.set_title("f(x) = 2x — droite passant par l'origine", color=NAVY, fontsize=11, fontweight="bold")
    ax.grid(True, ls=":", color="#D6E4F0")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "recueil_fonction_2x.png")


if __name__ == "__main__":
    fig_solide_isole()
    fig_forces_usuelles()
    fig_chute_libre()
    fig_plan_incline()
    fig_atwood()
    fig_equilibre_horizontal()
    fig_portes()
    fig_fitts()
    fig_niveaux()
    fig_fonction_2x()
