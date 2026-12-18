import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

NAVY = "#173f52"
TITLE = "#17384a"
BLUE = "#4b7fa2"
MID = "#456b7a"
ORANGE = "#b98247"
GREEN = "#3c7a62"
RED = "#a35a4b"
GRAY = "#5a6e78"
LIGHT = "#e7f0f3"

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


def axes2d(ax, L=4.4, labels=("$\\vec{\\imath}$", "$\\vec{\\jmath}$")):
    vec(ax, (0, 0), (L, 0), GRAY, lw=1.3, ms=12)
    vec(ax, (0, 0), (0, L * 0.75), GRAY, lw=1.3, ms=12)
    ax.text(L + 0.08, -0.12, labels[0], color=GRAY, fontsize=12)
    ax.text(-0.32, L * 0.75 + 0.05, labels[1], color=GRAY, fontsize=12)
    ax.plot(0, 0, "o", color=NAVY, ms=5)
    ax.text(-0.3, -0.35, "$O$", color=NAVY, fontsize=12)


def p3(x, y, z):
    return (x - 0.55 * z, y + 0.42 * z)


# ---------------------------------------------------------------- repère
def fig_repere():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    ax = axes[0]
    O = p3(0, 0, 0)
    vec(ax, O, p3(1.6, 0, 0), NAVY, label=r"$\vec{\imath}$", lo=(0.1, -0.28), lw=2.2)
    vec(ax, O, p3(0, 1.5, 0), NAVY, label=r"$\vec{\jmath}$", lo=(-0.28, 0.1), lw=2.2)
    vec(ax, O, p3(0, 0, 1.5), ORANGE, label=r"$\vec{k}$", lo=(-0.35, 0.15), lw=2.2)
    for (a, b) in [((1.6, 0, 0), (1.6, 1.5, 0)), ((0, 1.5, 0), (1.6, 1.5, 0)),
                   ((1.6, 0, 0), (1.6, 0, 1.5)), ((0, 0, 1.5), (1.6, 0, 1.5)),
                   ((0, 1.5, 0), (0, 1.5, 1.5)), ((0, 0, 1.5), (0, 1.5, 1.5)),
                   ((1.6, 1.5, 0), (1.6, 1.5, 1.5)), ((1.6, 0, 1.5), (1.6, 1.5, 1.5)),
                   ((0, 1.5, 1.5), (1.6, 1.5, 1.5)), ((1.6, 1.5, 1.5), (1.6, 1.5, 0))]:
        pa, pb = p3(*a), p3(*b)
        ax.plot([pa[0], pb[0]], [pa[1], pb[1]], ls="--", color=GRAY, lw=0.8, alpha=0.6)
    ax.plot(*O, "o", color=NAVY, ms=6)
    ax.text(O[0] - 0.32, O[1] - 0.32, "$O$", color=NAVY, fontsize=12)
    ax.text(0.4, -1.15, "Base orthonormée : $\\|\\vec{\\imath}\\| = \\|\\vec{\\jmath}\\| = \\|\\vec{k}\\| = 1$,\n"
            "axes orthogonaux et $\\vec{\\imath} \\wedge \\vec{\\jmath} = \\vec{k}$ (repère direct).",
            ha="center", color=GRAY, fontsize=9.5)
    ax.set_xlim(-1.9, 2.4)
    ax.set_ylim(-1.75, 2.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Repère orthonormé direct $(O, \\vec{\\imath}, \\vec{\\jmath}, \\vec{k})$",
                 color=NAVY, fontsize=11, fontweight="bold")

    ax = axes[1]
    axes2d(ax, L=3.4)
    th = np.deg2rad(np.linspace(8, 82, 40))
    ax.plot(1.05 * np.cos(th), 1.05 * np.sin(th), color=ORANGE, lw=1.6)
    ax.annotate("", xy=(1.05 * np.cos(th[-1]), 1.05 * np.sin(th[-1])),
                xytext=(1.05 * np.cos(th[-3]), 1.05 * np.sin(th[-3])),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6))
    ax.text(0.0, 1.28, "sens direct $\\rightarrow$ $\\vec{\\imath} \\wedge \\vec{\\jmath} = \\vec{k}$",
            color=ORANGE, fontsize=10, ha="center")
    ax.text(0.35, 0.35, "$\\odot$  $\\vec{k}$ sort du plan", color=ORANGE, fontsize=10, ha="center")
    ax.set_xlim(-0.9, 3.9)
    ax.set_ylim(-0.8, 2.9)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Plan $(O, \\vec{\\imath}, \\vec{\\jmath})$", color=NAVY,
                 fontsize=11, fontweight="bold")
    fig.tight_layout(w_pad=2)
    save(fig, "repere.png")


# ---------------------------------------------------------------- produit scalaire
def fig_produit_scalaire():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    O = np.array([0.0, 0.0])
    u = np.array([3.4, 0.0])
    ang = np.deg2rad(48)
    v = 2.9 * np.array([np.cos(ang), np.sin(ang)])
    vec(ax, O, u, NAVY, label=r"$\vec{u}$", lo=(0, -0.35), lw=2.4)
    vec(ax, O, v, BLUE, label=r"$\vec{v}$", lo=(-0.35, 0.2), lw=2.4)
    th = np.deg2rad(np.linspace(0, 48, 40))
    ax.plot(1.0 * np.cos(th), 1.0 * np.sin(th), color=ORANGE, lw=1.6)
    ax.text(1.25 * np.cos(np.deg2rad(24)), 1.25 * np.sin(np.deg2rad(24)),
            "$\\theta$", color=ORANGE, fontsize=13, ha="center")
    proj = np.array([v[0], 0.0])
    ax.plot([v[0], v[0]], [0, v[1]], ls="--", color=GRAY, lw=1.1)
    vec(ax, O, proj, GREEN, lw=1.6, ms=11)
    ax.text(proj[0] / 2, -0.35, "projection\nde $\\vec{v}$ sur $\\vec{u}$",
            color=GREEN, fontsize=9.5, ha="center")
    ax.plot(*O, "o", color=NAVY, ms=6)
    ax.text(-0.32, -0.32, "$O$", color=NAVY, fontsize=12)
    ax.text(1.7, 2.35, "$\\vec{u} \\cdot \\vec{v} = \\|\\vec{u}\\| \\|\\vec{v}\\| \\cos\\theta$\n"
            "$= \\|\\vec{u}\\| \\times$ (projection de $\\vec{v}$ sur $\\vec{u}$)",
            color=NAVY, fontsize=10.5, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc=LIGHT, ec=MID, lw=0.8))
    ax.set_xlim(-0.8, 4.1)
    ax.set_ylim(-0.9, 3.1)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "produit_scalaire.png")


# ---------------------------------------------------------------- produit vectoriel
def fig_produit_vectoriel():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    ax = axes[0]
    axes2d(ax, L=3.2)
    O = np.array([0.0, 0.0])
    u = np.array([2.6, 0.0])
    ang = np.deg2rad(52)
    v = 2.3 * np.array([np.cos(ang), np.sin(ang)])
    vec(ax, O, u, NAVY, label=r"$\vec{u}$", lo=(0, -0.32), lw=2.2)
    vec(ax, O, v, BLUE, label=r"$\vec{v}$", lo=(-0.35, 0.18), lw=2.2)
    th = np.deg2rad(np.linspace(0, 52, 40))
    ax.plot(0.9 * np.cos(th), 0.9 * np.sin(th), color=ORANGE, lw=1.5)
    ax.annotate("", xy=(0.9 * np.cos(th[-1]), 0.9 * np.sin(th[-1])),
                xytext=(0.9 * np.cos(th[-3]), 0.9 * np.sin(th[-3])),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.5))
    ax.text(1.2 * np.cos(np.deg2rad(26)), 1.2 * np.sin(np.deg2rad(26)),
            "$\\theta$", color=ORANGE, fontsize=12, ha="center")
    vec(ax, (0.15, 0.15), p3(0, 0, 1.15), ORANGE, lw=2.2, ms=14,
        label=r"$\vec{u} \wedge \vec{v}$", lo=(-0.75, 0.25))
    ax.text(1.6, -0.75, "$\\vec{u} \\wedge \\vec{v}$ est orthogonal au plan,\nsens : règle de la main droite",
            color=ORANGE, fontsize=9.5, ha="center")
    ax.set_xlim(-0.9, 3.7)
    ax.set_ylim(-1.25, 2.6)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Produit vectoriel : sens direct", color=NAVY,
                 fontsize=11, fontweight="bold")

    ax = axes[1]
    axes2d(ax, L=3.2)
    vec(ax, (0.3, 0.4), (2.3, 0.0), NAVY, label=r"$\vec{u}$", lo=(0, 0.25), lw=2.2)
    vec(ax, (0.3, 0.4), (1.15, 0.0), BLUE, label=r"$\vec{v}$ colinéaire", lo=(0, -0.35), lw=2.2)
    ax.text(1.6, 1.35, "$\\vec{u} \\wedge \\vec{v} = \\vec{0}$\nquand $\\vec{u}$ et $\\vec{v}$ sont colinéaires",
            color=GREEN, fontsize=10.5, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc="#f3f8f5", ec=GREEN, lw=0.8))
    ax.set_xlim(-0.9, 3.7)
    ax.set_ylim(-0.9, 2.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Condition de colinéarité", color=NAVY, fontsize=11, fontweight="bold")
    fig.tight_layout(w_pad=2)
    save(fig, "produit_vectoriel.png")


# ---------------------------------------------------------------- produit mixte
def fig_produit_mixte():
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    O3 = (0.0, 0.0, 0.0)
    u3, v3, w3 = (1.7, 0, 0), (0.35, 1.35, 0), (0.25, 0.2, 1.25)
    O = p3(*O3)
    U, V, W = p3(*u3), p3(*v3), p3(*w3)
    corners = {}
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1):
                corners[(i, j, k)] = p3(i * u3[0] + j * v3[0] + k * w3[0],
                                        i * u3[1] + j * v3[1] + k * w3[1],
                                        i * u3[2] + j * v3[2] + k * w3[2])
    edges = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)),
             ((1, 0, 0), (1, 1, 0)), ((0, 1, 0), (1, 1, 0)),
             ((1, 0, 0), (1, 0, 1)), ((0, 0, 1), (1, 0, 1)),
             ((0, 1, 0), (0, 1, 1)), ((0, 0, 1), (0, 1, 1)),
             ((1, 1, 0), (1, 1, 1)), ((1, 0, 1), (1, 1, 1)),
             ((0, 1, 1), (1, 1, 1))]
    for a, b in edges:
        pa, pb = corners[a], corners[b]
        ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=MID, lw=1.0, alpha=0.85)
    base = [corners[(0, 0, 0)], corners[(1, 0, 0)], corners[(1, 1, 0)], corners[(0, 1, 0)]]
    ax.fill([p[0] for p in base], [p[1] for p in base], color=LIGHT, alpha=0.5, zorder=0)
    vec(ax, O, U, NAVY, label=r"$\vec{u}$", lo=(0.1, -0.3), lw=2.2)
    vec(ax, O, V, BLUE, label=r"$\vec{v}$", lo=(-0.35, 0.1), lw=2.2)
    vec(ax, O, W, ORANGE, label=r"$\vec{w}$", lo=(-0.4, 0.15), lw=2.2)
    ax.plot(*O, "o", color=NAVY, ms=6)
    ax.text(O[0] - 0.32, O[1] - 0.32, "$O$", color=NAVY, fontsize=12)
    c = corners[(1, 1, 1)]
    ax.text(c[0] + 0.15, c[1] + 0.1, "volume $V = |(\\vec{u}, \\vec{v}, \\vec{w})|$",
            color=GREEN, fontsize=10.5, ha="left",
            bbox=dict(boxstyle="round,pad=0.3", fc="#f3f8f5", ec=GREEN, lw=0.8))
    ax.set_xlim(-1.6, 3.4)
    ax.set_ylim(-1.0, 2.9)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "produit_mixte.png")


# ---------------------------------------------------------------- poids
def fig_poids():
    fig, ax = plt.subplots(figsize=(5.6, 3.8))
    ax.add_patch(plt.Rectangle((0.6, 1.2), 2.6, 1.5, fc=LIGHT, ec=NAVY, lw=1.4))
    ax.plot([0.3, 3.5], [1.2, 1.2], color=GRAY, lw=2.0)
    for x in np.linspace(0.4, 3.4, 8):
        ax.plot([x, x - 0.18], [1.2, 1.0], color=GRAY, lw=0.9)
    G = np.array([1.9, 1.95])
    ax.plot(*G, "o", color=ORANGE, ms=8, zorder=5)
    ax.text(G[0] + 0.12, G[1] + 0.12, "$G$ centre de gravité", color=ORANGE, fontsize=11)
    vec(ax, G, (0, -2.5), ORANGE, lw=2.4, ms=15, label=r"$\vec{P} = m\,\vec{g}$", lo=(0.85, 0))
    ax.text(1.9, 3.05, "Solide (ou système) de masse totale $m$ (kg)", color=NAVY,
            fontsize=10.5, ha="center")
    ax.text(3.15, 0.15, "$\\vec{g}$ : champ de pesanteur\n($g = 9,81$ m·s$^{-2}$), $\\|\\vec{P}\\|$ en N",
            color=GRAY, fontsize=9.5, ha="center")
    ax.set_xlim(0, 4.4)
    ax.set_ylim(-0.6, 3.4)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "poids.png")


# ---------------------------------------------------------------- projection d'une force
def fig_force_projection():
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    axes2d(ax, L=4.0)
    A = np.array([0.9, 0.7])
    ang = np.deg2rad(35)
    F = 2.9 * np.array([np.cos(ang), np.sin(ang)])
    P = A + F
    ax.plot(*A, "o", color=NAVY, ms=7, zorder=5)
    ax.text(A[0] - 0.05, A[1] - 0.42, "$A$ point d'application", color=NAVY, fontsize=10)
    vec(ax, A, F, ORANGE, lw=2.6, ms=16, label=r"$\vec{F}$", lo=(-0.4, 0.25))
    Fx = np.array([F[0], 0.0])
    Fy = np.array([0.0, F[1]])
    vec(ax, A, Fx, BLUE, lw=1.8, ms=12, label=r"$F\cos\theta\,\vec{\imath}$", lo=(0, -0.35))
    vec(ax, A + Fx, Fy, GREEN, lw=1.8, ms=12, label=r"$F\sin\theta\,\vec{\jmath}$", lo=(0.75, 0))
    ax.plot([P[0], P[0]], [A[1], P[1]], ls="--", color=GRAY, lw=1.0)
    ax.plot([A[0], P[0]], [P[1], P[1]], ls="--", color=GRAY, lw=1.0)
    th = np.deg2rad(np.linspace(0, 35, 30))
    ax.plot(A[0] + 1.0 * np.cos(th), A[1] + 1.0 * np.sin(th), color=ORANGE, lw=1.5)
    ax.text(A[0] + 1.3 * np.cos(np.deg2rad(17)), A[1] + 1.3 * np.sin(np.deg2rad(17)),
            "$\\theta$ (en degrés)", color=ORANGE, fontsize=11, ha="center")
    ax.text(2.4, 3.35, "$\\vec{F} = F\\cos\\theta\\,\\vec{\\imath} + F\\sin\\theta\\,\\vec{\\jmath}$",
            color=NAVY, fontsize=11, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc=LIGHT, ec=MID, lw=0.8))
    ax.set_xlim(-0.9, 4.6)
    ax.set_ylim(-0.9, 3.8)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "force_projection.png")


# ---------------------------------------------------------------- quadrants
def fig_force_quadrants():
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.4))
    cases = [
        ("Droite / haut", "+", "+", (1, 1)),
        ("Gauche / haut", "-", "+", (-1, 1)),
        ("Gauche / bas", "-", "-", (-1, -1)),
        ("Droite / bas", "+", "-", (1, -1)),
    ]
    for ax, (title, fx, fy, (sx_dir, sy_dir)) in zip(axes.flat, cases):
        L = 1.9
        vec(ax, (0, 0), (L * sx_dir if sx_dir > 0 else -L, 0), GRAY, lw=1.1, ms=10)
        vec(ax, (0, 0), (0, L if sy_dir > 0 else -L), GRAY, lw=1.1, ms=10)
        ax.text(L + 0.12 * sx_dir, -0.16, "$x$", color=GRAY, fontsize=10)
        ax.text(0.16 * sx_dir, L + 0.12 * sy_dir, "$y$", color=GRAY, fontsize=10)
        ang = np.deg2rad(32)
        F = 1.55 * np.array([sx_dir * np.cos(ang), sy_dir * np.sin(ang)])
        vec(ax, (0, 0), F, ORANGE, lw=2.2, ms=13, label=r"$\vec{F}$", lo=(0.25 * sx_dir, 0.2 * sy_dir))
        th = np.deg2rad(np.linspace(0, 32, 24))
        ax.plot(0.62 * sx_dir * np.cos(th), 0.62 * sy_dir * np.sin(th), color=MID, lw=1.3)
        ax.text(0.85 * sx_dir * np.cos(np.deg2rad(16)), 0.85 * sy_dir * np.sin(np.deg2rad(16)),
                "$\\theta$", color=MID, fontsize=11, ha="center")
        ax.set_title(f"{title}", color=NAVY, fontsize=11, fontweight="bold")
        ax.text(0, -2.15 if sy_dir > 0 else 2.15,
                f"$F_x = {fx}F\\cos\\theta$   $F_y = {fy}F\\sin\\theta$",
                color=NAVY, fontsize=10, ha="center")
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-2.6, 2.6)
        ax.set_aspect("equal")
        clean_ax(ax)
    fig.tight_layout(h_pad=2.4, w_pad=1.6)
    save(fig, "force_quadrants.png")


# ---------------------------------------------------------------- moment bras de levier
def fig_moment_bras_levier():
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    A = np.array([0.8, 0.8])
    P = np.array([3.3, 2.9])
    F = np.array([1.5, 0.9])
    ax.plot(*A, "o", color=NAVY, ms=7, zorder=5)
    ax.text(A[0] - 0.35, A[1] - 0.35, "$A$", color=NAVY, fontsize=13)
    ax.plot(*P, "o", color=NAVY, ms=7, zorder=5)
    ax.text(P[0] + 0.1, P[1] + 0.12, "$P$ point d'application", color=NAVY, fontsize=10)
    line_dir = F / np.linalg.norm(F)
    p1 = P - 1.3 * line_dir
    p2 = P + 1.5 * line_dir
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], ls="--", color=GRAY, lw=1.1)
    ax.text(p2[0] + 0.05, p2[1] + 0.1, "ligne d'action de $\\vec{F}$", color=GRAY, fontsize=9.5)
    vec(ax, P, F, ORANGE, lw=2.4, ms=15, label=r"$\vec{F}$", lo=(0.45, 0.2))
    t = np.dot(A - P, line_dir)
    H = P + t * line_dir
    ax.plot([A[0], H[0]], [A[1], H[1]], color=GREEN, lw=2.0)
    ax.plot(*H, "o", color=GREEN, ms=5)
    ax.text((A[0] + H[0]) / 2 - 0.35, (A[1] + H[1]) / 2 + 0.18, "$d$ bras de levier",
            color=GREEN, fontsize=10.5, ha="center")
    th = np.deg2rad(np.linspace(200, 320, 40))
    ax.plot(A[0] + 0.75 * np.cos(th), A[1] + 0.75 * np.sin(th), color=ORANGE, lw=1.5)
    ax.annotate("", xy=(A[0] + 0.75 * np.cos(th[-1]), A[1] + 0.75 * np.sin(th[-1])),
                xytext=(A[0] + 0.75 * np.cos(th[-3]), A[1] + 0.75 * np.sin(th[-3])),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.5))
    ax.text(A[0] + 0.1, A[1] - 1.15, "sens $+$ trigonométrique",
            color=ORANGE, fontsize=9.5, ha="center")
    ax.text(2.2, 0.15, "$M_A(\\vec{F}) = + F \\times d$  (en N·m)",
            color=NAVY, fontsize=11, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc=LIGHT, ec=MID, lw=0.8))
    ax.set_xlim(-0.2, 5.6)
    ax.set_ylim(-0.9, 4.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "moment_bras_levier.png")


# ---------------------------------------------------------------- varignon
def fig_moment_varignon():
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    A = np.array([0.9, 0.7])
    B = np.array([3.6, 0.7])
    P = np.array([2.2, 2.9])
    F = np.array([1.3, 0.8])
    for pt, name in ((A, "$A$"), (B, "$B$")):
        ax.plot(*pt, "o", color=NAVY, ms=7, zorder=5)
        ax.text(pt[0], pt[1] - 0.42, name, color=NAVY, fontsize=13, ha="center")
    ax.plot(*P, "o", color=NAVY, ms=7, zorder=5)
    ax.text(P[0] - 0.1, P[1] + 0.2, "$P$ point d'application", color=NAVY, fontsize=10, ha="center")
    vec(ax, P, F, ORANGE, lw=2.4, ms=15, label=r"$\vec{F}$", lo=(0.5, 0.2))
    vec(ax, B, A - B, MID, lw=1.6, ms=12, label=r"$\overrightarrow{BA}$", lo=(0, -0.35))
    for pt, name in ((A, "$M_A$"), (B, "$M_B$")):
        th = np.deg2rad(np.linspace(30, 300, 50))
        ax.plot(pt[0] + 0.55 * np.cos(th), pt[1] + 0.55 * np.sin(th), color=ORANGE, lw=1.4)
        ax.text(pt[0] + 0.85, pt[1] + 0.75, name, color=ORANGE, fontsize=11, ha="center")
    ax.plot([A[0], P[0]], [A[1], P[1]], ls="--", color=GRAY, lw=0.9)
    ax.plot([B[0], P[0]], [B[1], P[1]], ls="--", color=GRAY, lw=0.9)
    ax.text(2.25, 3.85, "$\\vec{M}_B(\\vec{F}) = \\vec{M}_A(\\vec{F}) + \\overrightarrow{BA} \\wedge \\vec{F}$",
            color=NAVY, fontsize=10.5, ha="center",
            bbox=dict(boxstyle="round,pad=0.35", fc=LIGHT, ec=MID, lw=0.8))
    ax.set_xlim(0, 5.4)
    ax.set_ylim(-0.3, 4.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "moment_varignon.png")


# ---------------------------------------------------------------- torseur
def fig_torseur():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    for ax, passe in zip(axes, (True, False)):
        P = np.array([1.5, 0.8])
        A = np.array([1.5, 2.6]) if passe else np.array([2.9, 2.6])
        F = np.array([0.0, -1.5]) if passe else np.array([-1.1, -1.0])
        ax.plot(*P, "o", color=NAVY, ms=7, zorder=5)
        ax.text(P[0] - 0.35, P[1] - 0.35, "$P$", color=NAVY, fontsize=13)
        ax.plot(*A, "o", color=NAVY, ms=6, zorder=5)
        ax.text(A[0] + 0.12, A[1] + 0.1, "$A$ application", color=NAVY, fontsize=9.5)
        vec(ax, A, F, ORANGE, lw=2.3, ms=14, label=r"$\vec{F}$", lo=(0.45, 0))
        d = F / np.linalg.norm(F)
        p1, p2 = A - 0.6 * d, A + 1.9 * d
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], ls="--", color=GRAY, lw=1.0)
        if passe:
            ax.text(1.5, 0.05, "la ligne d'action passe par $P$\\n$\\Rightarrow$ $\\vec{M}_P = \\vec{0}$",
                    color=GREEN, fontsize=10, ha="center",
                    bbox=dict(boxstyle="round,pad=0.3", fc="#f3f8f5", ec=GREEN, lw=0.8))
            ax.set_title("Torseur glisseur : moment nul en $P$", color=NAVY,
                         fontsize=10.5, fontweight="bold")
        else:
            ax.plot([P[0], A[0]], [P[1], A[1]], color=GREEN, lw=1.8)
            ax.text(2.35, 1.75, "$\\overrightarrow{PA}$", color=GREEN, fontsize=10)
            ax.text(1.5, 0.05, "$\\vec{M}_P = \\overrightarrow{PA} \\wedge \\vec{F} \\neq \\vec{0}$",
                    color=ORANGE, fontsize=10, ha="center",
                    bbox=dict(boxstyle="round,pad=0.3", fc="#fff5e7", ec=ORANGE, lw=0.8))
            ax.set_title("Moment non nul au point $P$", color=NAVY,
                         fontsize=10.5, fontweight="bold")
        ax.set_xlim(-0.2, 4.6)
        ax.set_ylim(-0.6, 3.6)
        ax.set_aspect("equal")
        clean_ax(ax)
    fig.tight_layout(w_pad=2)
    save(fig, "torseur.png")


# ---------------------------------------------------------------- coordonnées cartésiennes
def fig_coord_cart():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.9))
    ax = axes[0]
    axes2d(ax, L=3.6)
    M = np.array([2.6, 1.8])
    ax.plot([M[0], M[0]], [0, M[1]], ls="--", color=GRAY, lw=1.0)
    ax.plot([0, M[0]], [M[1], M[1]], ls="--", color=GRAY, lw=1.0)
    vec(ax, (0, 0), M, NAVY, lw=2.3, ms=14, label=r"$\overrightarrow{OM}$", lo=(-0.55, 0.15))
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(M[0] + 0.12, M[1] + 0.12, "$M(x, y)$", color=NAVY, fontsize=12)
    ax.text(M[0] / 2, -0.35, "$x$", color=NAVY, fontsize=11, ha="center")
    ax.text(-0.42, M[1] / 2, "$y$", color=NAVY, fontsize=11, ha="center")
    ax.set_xlim(-0.9, 4.1)
    ax.set_ylim(-0.8, 3.0)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Position : $\\overrightarrow{OM} = x\\,\\vec{\\imath} + y\\,\\vec{\\jmath}$",
                 color=NAVY, fontsize=10, fontweight="bold")

    ax = axes[1]
    axes2d(ax, L=3.6)
    M = np.array([1.1, 1.5])
    v = np.array([1.9, 0.9])
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(M[0] - 0.4, M[1] + 0.15, "$M$", color=NAVY, fontsize=12)
    vec(ax, M, v, BLUE, lw=2.3, ms=14, label=r"$\vec{v}$", lo=(0.1, 0.3))
    vec(ax, M, (v[0], 0), GREEN, lw=1.5, ms=11, label=r"$v_x\,\vec{\imath}$", lo=(0, -0.32))
    vec(ax, M + (v[0], 0), (0, v[1]), ORANGE, lw=1.5, ms=11, label=r"$v_y\,\vec{\jmath}$", lo=(0.55, 0))
    ax.plot([M[0] + v[0], M[0] + v[0]], [M[1], M[1] + v[1]], ls="--", color=GRAY, lw=0.9)
    ax.plot([M[0], M[0] + v[0]], [M[1] + v[1], M[1] + v[1]], ls="--", color=GRAY, lw=0.9)
    ax.set_xlim(-0.9, 4.3)
    ax.set_ylim(-0.8, 3.2)
    ax.set_aspect("equal")
    clean_ax(ax)
    ax.set_title("Vitesse : $\\vec{v} = v_x\\,\\vec{\\imath} + v_y\\,\\vec{\\jmath}$",
                 color=NAVY, fontsize=10, fontweight="bold")
    fig.tight_layout(w_pad=2)
    save(fig, "coord_cart.png")


# ---------------------------------------------------------------- coordonnées polaires
def fig_coord_polaires():
    fig, ax = plt.subplots(figsize=(6.2, 4.8))
    axes2d(ax, L=3.9)
    O = np.array([0.0, 0.0])
    th = np.deg2rad(42)
    r = 2.9
    M = r * np.array([np.cos(th), np.sin(th)])
    u_r = np.array([np.cos(th), np.sin(th)])
    u_t = np.array([-np.sin(th), np.cos(th)])
    arc = np.deg2rad(np.linspace(0, 42, 40))
    ax.plot(3.35 * np.cos(arc), 3.35 * np.sin(arc), color=GRAY, lw=1.0, ls="--", alpha=0.7)
    th_arc = np.deg2rad(np.linspace(0, 42, 40))
    ax.plot(1.0 * np.cos(th_arc), 1.0 * np.sin(th_arc), color=ORANGE, lw=1.5)
    ax.text(1.25 * np.cos(np.deg2rad(21)), 1.25 * np.sin(np.deg2rad(21)),
            "$\\theta$ (en rad)", color=ORANGE, fontsize=11, ha="center")
    vec(ax, O, M, NAVY, lw=2.3, ms=14, label=r"$\overrightarrow{OM} = r\,\vec{u}_r$", lo=(-0.75, 0.25))
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(M[0] + 0.15, M[1] + 0.05, "$M(r, \\theta)$", color=NAVY, fontsize=12)
    vec(ax, M, 1.25 * u_r, BLUE, lw=2.0, ms=13, label=r"$\vec{u}_r$", lo=(0.25, 0.2))
    vec(ax, M, 1.25 * u_t, GREEN, lw=2.0, ms=13, label=r"$\vec{u}_\theta$", lo=(-0.35, 0.25))
    ax.text(1.7, -0.55, "Base locale : $\\vec{u}_r$ (radial, vers $M$) et\n"
            "$\\vec{u}_\\theta$ (orthogonal, sens des $\\theta$ croissants)",
            color=GRAY, fontsize=9.5, ha="center")
    ax.set_xlim(-1.0, 4.4)
    ax.set_ylim(-1.1, 3.4)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "coord_polaires.png")


# ---------------------------------------------------------------- demi-tour
def fig_demi_tour():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    t = np.linspace(0, 5, 100)
    t1 = 2.5
    x = 1 + 3 * t - 0.6 * t ** 2
    v = 3 - 1.2 * t
    ax = axes[0]
    ax.plot(t, x, color=NAVY, lw=2.2)
    ax.axvline(t1, color=ORANGE, lw=1.1, ls="--")
    x1 = 1 + 3 * t1 - 0.6 * t1 ** 2
    ax.plot([t1], [x1], "o", color=ORANGE, ms=8, zorder=5)
    ax.annotate("demi-tour en $x_1$", xy=(t1, x1), xytext=(t1 + 0.7, x1 + 1.2),
                color=ORANGE, fontsize=10,
                arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.2))
    ax.set_title("$x(t)$ : parabole, maximum en $t_1$", color=NAVY, fontsize=10.5, fontweight="bold")
    ax = axes[1]
    ax.plot(t, v, color=BLUE, lw=2.2)
    ax.axhline(0, color=GRAY, lw=0.7)
    ax.axvline(t1, color=ORANGE, lw=1.1, ls="--")
    ax.plot([t1], [0], "o", color=ORANGE, ms=8, zorder=5)
    ax.text(1.0, 1.6, "$v > 0$", color=GREEN, fontsize=11, ha="center")
    ax.text(4.0, -1.6, "$v < 0$", color=RED, fontsize=11, ha="center")
    ax.text(t1, 2.2, "$v(t_1) = 0$", color=ORANGE, fontsize=10, ha="center")
    ax.set_title("$v(t)$ : s'annule et change de signe en $t_1$",
                 color=NAVY, fontsize=10.5, fontweight="bold")
    for ax in axes:
        ax.set_xlabel("$t$ (s)", fontsize=9, color=GRAY)
        ax.grid(alpha=0.25)
        ax.tick_params(labelsize=8, colors=GRAY)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.margins(y=0.25)
    fig.tight_layout(w_pad=2.6)
    save(fig, "demi_tour.png")


# ---------------------------------------------------------------- MRUA
def fig_mrua_positions():
    fig, ax = plt.subplots(figsize=(9, 2.1))
    xs = [0.8, 2.3, 4.4, 7.2, 10.6]
    vl = [0.6, 0.95, 1.35, 1.85, 2.4]
    vec(ax, (0, 0), (13.6, 0), GRAY, lw=1.4, ms=12)
    ax.text(13.6, -0.35, "$x$ (m)", color=GRAY, fontsize=11, ha="center")
    ax.text(6.6, 1.85, "Intervalles de temps égaux $\\Delta t$ : distances $\\Delta x$ de plus en plus grandes",
            ha="center", color=NAVY, fontsize=11)
    vec(ax, (0.8, 1.1), (1.3, 0), ORANGE, label=r"$\vec{a}$ constant", lo=(0, 0.3))
    ax.text(2.75, 1.1, "dans le sens du mouvement", color=ORANGE, fontsize=10, va="center")
    for i, x in enumerate(xs):
        ax.plot(x, 0, "o", color=NAVY, ms=7, zorder=5)
        ax.text(x, -0.5, f"$M_{i}$", ha="center", color=NAVY, fontsize=11)
        ax.text(x, -0.9, f"$t_{i}$", ha="center", color=GRAY, fontsize=10)
        vec(ax, (x, 0.45), (vl[i], 0), BLUE, label=r"$\vec{v}$" if i == 0 else None, lo=(0, 0.28))
    ax.set_xlim(-0.3, 14.0)
    ax.set_ylim(-1.2, 2.2)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mrua_positions.png")


def fig_mrua_graphs():
    t = np.linspace(0, 5, 100)
    data = [(0.5 + t + 0.5 * t ** 2, "$x(t)$ : parabole", "$x$ (m)", NAVY),
            (1 + t, "$v(t)$ : affine croissante", "$v$ (m·s$^{-1}$)", BLUE),
            (1.0 * np.ones_like(t), "$a(t)$ : constante positive", "$a$ (m·s$^{-2}$)", ORANGE)]
    fig, axes = plt.subplots(1, 3, figsize=(9, 2.5))
    for ax, (y, title, ylab, c) in zip(axes, data):
        ax.plot(t, y, color=c, lw=2.2)
        ax.axhline(0, color=GRAY, lw=0.6, alpha=0.5)
        ax.set_title(title, color=NAVY, fontsize=10, fontweight="bold")
        ax.set_xlabel("$t$ (s)", fontsize=9, color=GRAY)
        ax.set_ylabel(ylab, fontsize=9, color=GRAY)
        ax.grid(alpha=0.25)
        ax.tick_params(labelsize=8, colors=GRAY)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.margins(y=0.3)
    fig.tight_layout(w_pad=2.6)
    save(fig, "mrua_graphs.png")


# ---------------------------------------------------------------- Frenet
def fig_frenet():
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.2))
    C = np.array([0.0, 0.0])
    R = 3.0
    angM = np.deg2rad(68)
    angs = np.deg2rad(np.linspace(12, 128, 100))
    M = C + R * np.array([np.cos(angM), np.sin(angM)])
    u_n = -np.array([np.cos(angM), np.sin(angM)])
    u_t = np.array([-np.sin(angM), np.cos(angM)])

    ax = axes[0]
    ax.plot(C[0] + R * np.cos(angs), C[1] + R * np.sin(angs), color=NAVY, lw=2.2)
    ax.annotate("", xy=C + R * np.array([np.cos(angs[-1]), np.sin(angs[-1])]),
                xytext=C + R * np.array([np.cos(angs[-3]), np.sin(angs[-3])]),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.2))
    ax.plot(*C, "o", color=GRAY, ms=6)
    ax.text(C[0] - 0.1, C[1] - 0.35, "$C$", color=GRAY, fontsize=12, ha="center")
    ax.text(C[0], C[1] - 0.85, "centre de courbure", color=GRAY, fontsize=9.5, ha="center")
    ax.plot([C[0], M[0]], [C[1], M[1]], ls="--", color=GRAY, lw=1.1)
    ax.text(*(C + M) / 2 + np.array([0.25, 0.05]), "$R$", color=GRAY, fontsize=11)
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M - 0.35 * u_t + 0.05 * u_n), "$M$", color=NAVY, fontsize=12)
    vec(ax, M, 1.5 * u_t, BLUE, label=r"$\vec{T}$ tangent", lo=(0.15, 0.28))
    vec(ax, M, 1.5 * u_n, ORANGE, label=r"$\vec{N}$ normal", lo=(-0.55, 0.0))
    ax.set_title("Repère de Frenet $(\\vec{T}, \\vec{N})$ en $M$", color=NAVY,
                 fontsize=11, fontweight="bold")
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-1.3, 3.9)
    ax.set_aspect("equal")
    clean_ax(ax)

    ax = axes[1]
    ax.plot(C[0] + R * np.cos(angs), C[1] + R * np.sin(angs), color=NAVY, lw=2.2, alpha=0.45)
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M - 0.35 * u_t + 0.05 * u_n), "$M$", color=NAVY, fontsize=12)
    vec(ax, M, 2.1 * u_t, BLUE, label=r"$\vec{v} = v\,\vec{T}$", lo=(0.15, 0.32))
    vec(ax, M + 0.34 * u_n, 1.35 * u_t, ORANGE, label=r"$a_t\,\vec{T}$", lo=(-0.05, -0.35))
    vec(ax, M, 1.75 * u_n, GREEN, label=r"$a_n\,\vec{N}$", lo=(-0.6, 0.0))
    ax.set_title("Décomposition de $\\vec{v}$ et $\\vec{a}$", color=NAVY,
                 fontsize=11, fontweight="bold")
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-1.3, 3.9)
    ax.set_aspect("equal")
    clean_ax(ax)
    fig.tight_layout(w_pad=2)
    save(fig, "frenet.png")


# ---------------------------------------------------------------- MCU
def fig_mcu():
    fig, ax = plt.subplots(figsize=(5.8, 5.0))
    O = np.array([0.0, 0.0])
    R = 2.4
    th = np.deg2rad(55)
    M = R * np.array([np.cos(th), np.sin(th)])
    u_t = np.array([-np.sin(th), np.cos(th)])
    u_n = -np.array([np.cos(th), np.sin(th)])
    ax.add_patch(plt.Circle(O, R, fill=False, ec=GRAY, lw=1.1, ls="--", alpha=0.7))
    arc = np.deg2rad(np.linspace(0, 55, 60))
    ax.plot(R * np.cos(arc), R * np.sin(arc), color=NAVY, lw=3.0)
    ax.plot(*O, "o", color=NAVY, ms=7)
    ax.text(-0.3, -0.32, "$O$", color=NAVY, fontsize=12)
    vec(ax, O, M, NAVY, lw=1.8, ms=12, label=r"$R$", lo=(-0.3, 0.05))
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M + 0.32 * u_n + 0.1 * u_t), "$M$", color=NAVY, fontsize=12)
    aa = np.deg2rad(np.linspace(0, 55, 40))
    ax.plot(0.85 * np.cos(aa), 0.85 * np.sin(aa), color=ORANGE, lw=1.4)
    ax.text(1.08 * np.cos(np.deg2rad(27.5)), 1.08 * np.sin(np.deg2rad(27.5)),
            "$\\theta$", color=ORANGE, fontsize=12, ha="center")
    ax.text((R + 0.5) * np.cos(np.deg2rad(27.5)), (R + 0.5) * np.sin(np.deg2rad(27.5)),
            "$s = R\\theta$", color=NAVY, fontsize=10.5, ha="center")
    vec(ax, M, 1.7 * u_t, BLUE, label=r"$\vec{v} = v\,\vec{T}$", lo=(0.2, 0.3))
    vec(ax, M, 1.5 * u_n, GREEN, label=r"$\vec{a}_n = a_n\,\vec{N}$", lo=(0.75, 0.0))
    ax.text(0.1, -2.85, "$\\vec{v}$ tangent ($\\vec{T}$),  $\\vec{a}_n$ centripète vers $O$ ($\\vec{N}$)",
            color=GRAY, fontsize=9.5, ha="center")
    ax.set_xlim(-3.2, 3.9)
    ax.set_ylim(-3.2, 3.2)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mcu.png")


# ---------------------------------------------------------------- MCUV
def fig_mcuv():
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    O = np.array([0.0, 0.0])
    R = 2.4
    th = np.deg2rad(50)
    M = R * np.array([np.cos(th), np.sin(th)])
    u_t = np.array([-np.sin(th), np.cos(th)])
    u_n = -np.array([np.cos(th), np.sin(th)])
    ax.add_patch(plt.Circle(O, R, fill=False, ec=GRAY, lw=1.1, ls="--", alpha=0.7))
    ax.plot(*O, "o", color=NAVY, ms=7)
    ax.text(-0.3, -0.32, "$O$", color=NAVY, fontsize=12)
    vec(ax, O, M, NAVY, lw=1.6, ms=11, label=r"$R$", lo=(-0.3, 0.05))
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M + 0.32 * u_n + 0.1 * u_t), "$M$", color=NAVY, fontsize=12)
    vec(ax, M, 1.8 * u_t, BLUE, label=r"$\vec{v}$", lo=(0.2, 0.3))
    vec(ax, M + 0.3 * u_n, 1.15 * u_t, ORANGE, lw=2.0, ms=13,
        label=r"$\vec{a}_t = R\alpha\,\vec{T}$", lo=(0.1, -0.4))
    vec(ax, M, 1.5 * u_n, GREEN, lw=2.0, ms=13, label=r"$\vec{a}_n = R\omega^2\,\vec{N}$", lo=(0.85, 0.0))
    a_res = 1.15 * u_t + 1.5 * u_n
    vec(ax, M + 0.3 * u_n, a_res, RED, lw=2.2, ms=14, label=r"$\vec{a}$", lo=(0.35, 0.3))
    ax.text(0.1, -2.9, "$a_t \\neq 0$ et $a_n \\neq 0$ : $\\vec{a}$ n'est plus dirigé vers $O$",
            color=GRAY, fontsize=9.5, ha="center")
    ax.set_xlim(-3.4, 4.1)
    ax.set_ylim(-3.3, 3.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mcuv.png")


if __name__ == "__main__":
    fig_repere()
    fig_produit_scalaire()
    fig_produit_vectoriel()
    fig_produit_mixte()
    fig_poids()
    fig_force_projection()
    fig_force_quadrants()
    fig_moment_bras_levier()
    fig_moment_varignon()
    fig_torseur()
    fig_coord_cart()
    fig_coord_polaires()
    fig_demi_tour()
    fig_mrua_positions()
    fig_mrua_graphs()
    fig_frenet()
    fig_mcu()
    fig_mcuv()
    print("done")
