import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

NAVY = "#16324F"
BLUE = "#2E75B6"
LIGHT = "#EAF1F8"
ORANGE = "#C55A11"
GRAY = "#595959"
GREEN = "#4E7B3A"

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


# ---------------------------------------------------------------- MRU schema
def fig_mru_schema():
    fig, ax = plt.subplots(figsize=(9, 2.0))
    xs = [0.8, 2.9, 5.0, 7.1, 9.2]
    ax.annotate("", xy=(10.5, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4))
    ax.text(10.5, -0.3, "$x$", color=GRAY, fontsize=12, ha="center")
    ax.text(5.1, 1.45, "Intervalles de temps égaux $\\Delta t$  $\\Rightarrow$  distances égales $\\Delta x$",
            ha="center", color=NAVY, fontsize=11)
    for i, x in enumerate(xs):
        ax.plot(x, 0, "o", color=NAVY, ms=7, zorder=5)
        ax.text(x, -0.45, f"$M_{i}$", ha="center", color=NAVY, fontsize=11)
        ax.text(x, -0.85, f"$t_{i}$", ha="center", color=GRAY, fontsize=10)
        vec(ax, (x, 0.4), (1.05, 0), BLUE,
            label=r"$\vec{v}$" if i == 0 else None, lo=(0, 0.28))
    ax.set_xlim(-0.3, 10.9)
    ax.set_ylim(-1.15, 1.85)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mru_schema.png")


# ---------------------------------------------------------------- graphs helper
def plot_three(name, t, x, v, a, titles):
    fig, axes = plt.subplots(1, 3, figsize=(9, 2.45))
    ylabels = ("$x$ (m)", "$v$ (m·s$^{-1}$)", "$a$ (m·s$^{-2}$)")
    data = [(x, titles[0], ylabels[0]), (v, titles[1], ylabels[1]), (a, titles[2], ylabels[2])]
    for ax, (y, title, ylab), c in zip(axes, data, (NAVY, BLUE, ORANGE)):
        ax.plot(t, y, color=c, lw=2.2)
        ax.axhline(0, color=GRAY, lw=0.6, alpha=0.5)
        ax.set_title(title, color=NAVY, fontsize=10.5, fontweight="bold")
        ax.set_xlabel("$t$ (s)", fontsize=9, color=GRAY)
        ax.set_ylabel(ylab, fontsize=9, color=GRAY)
        ax.grid(alpha=0.25)
        ax.tick_params(labelsize=8, colors=GRAY)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.margins(y=0.3)
    fig.tight_layout(w_pad=2.6)
    save(fig, name)


def fig_mru_graphs():
    t = np.linspace(0, 10, 100)
    plot_three("mru_graphs.png", t, 1 + 1.2 * t, 1.2 * np.ones_like(t), 0 * t,
               ("$x(t)$ : droite", "$v(t)$ : constante", "$a(t)$ : nulle"))


def fig_mruv_graphs():
    t = np.linspace(0, 5, 100)
    plot_three("mruv_graphs.png", t, 0.5 + 6 * t - 0.6 * t ** 2, 6 - 1.2 * t, -1.2 * np.ones_like(t),
               ("$x(t)$ : parabole", "$v(t)$ : affine décroissante", "$a(t)$ : constante"))


def fig_mrua_graphs():
    t = np.linspace(0, 5, 100)
    plot_three("mrua_graphs.png", t, 0.5 + t + 0.5 * t ** 2, 1 + t, 1.0 * np.ones_like(t),
               ("$x(t)$ : parabole", "$v(t)$ : affine croissante", "$a(t)$ : constante"))


# ---------------------------------------------------------------- MRUV / MRUA schemas
def fig_mruv_schema():
    fig, ax = plt.subplots(figsize=(9, 2.0))
    xs = [0.8, 3.1, 4.7, 5.8, 6.5]
    vl = [1.7, 1.35, 1.0, 0.65, 0.35]
    ax.annotate("", xy=(8.2, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4))
    ax.text(8.2, -0.3, "$x$", color=GRAY, fontsize=12, ha="center")
    ax.text(4.1, 1.75, "Distances $\\Delta x$ de plus en plus courtes : le mobile ralentit",
            ha="center", color=NAVY, fontsize=11)
    vec(ax, (4.4, 1.05), (-1.25, 0), ORANGE, label=r"$\vec{a}$", lo=(0, 0.3))
    ax.text(4.95, 1.05, "$\\vec{a}$ constant, opposé à $\\vec{v}$",
            color=ORANGE, fontsize=10, va="center")
    for i, x in enumerate(xs):
        ax.plot(x, 0, "o", color=NAVY, ms=7, zorder=5)
        ax.text(x, -0.45, f"$M_{i}$", ha="center", color=NAVY, fontsize=11)
        ax.text(x, -0.85, f"$t_{i}$", ha="center", color=GRAY, fontsize=10)
        vec(ax, (x, 0.4), (vl[i], 0), BLUE,
            label=r"$\vec{v}$" if i == 0 else None, lo=(0, 0.28))
    ax.set_xlim(-0.3, 8.6)
    ax.set_ylim(-1.15, 2.15)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mruv_schema.png")


def fig_mrua_schema():
    fig, ax = plt.subplots(figsize=(9, 2.0))
    xs = [0.8, 2.3, 4.4, 7.2, 10.6]
    vl = [0.6, 0.95, 1.35, 1.85, 2.4]
    ax.annotate("", xy=(13.6, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4))
    ax.text(13.6, -0.3, "$x$", color=GRAY, fontsize=12, ha="center")
    ax.text(6.6, 1.75, "Distances $\\Delta x$ de plus en plus grandes : le mobile accélère",
            ha="center", color=NAVY, fontsize=11)
    vec(ax, (0.8, 1.05), (1.3, 0), ORANGE, label=r"$\vec{a}$", lo=(0, 0.3))
    ax.text(2.75, 1.05, "$\\vec{a}$ constant, dans le sens du mouvement",
            color=ORANGE, fontsize=10, va="center")
    for i, x in enumerate(xs):
        ax.plot(x, 0, "o", color=NAVY, ms=7, zorder=5)
        ax.text(x, -0.45, f"$M_{i}$", ha="center", color=NAVY, fontsize=11)
        ax.text(x, -0.85, f"$t_{i}$", ha="center", color=GRAY, fontsize=10)
        vec(ax, (x, 0.4), (vl[i], 0), BLUE,
            label=r"$\vec{v}$" if i == 0 else None, lo=(0, 0.28))
    ax.set_xlim(-0.3, 14.0)
    ax.set_ylim(-1.15, 2.15)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "mrua_schema.png")


# ---------------------------------------------------------------- position
def fig_position():
    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    M = np.array([3.1, 2.0])
    ax.annotate("", xy=(4.3, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.3))
    ax.annotate("", xy=(0, 3.1), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.3))
    ax.text(4.35, -0.05, "$x$", color=GRAY, fontsize=12)
    ax.text(-0.28, 3.15, "$y$", color=GRAY, fontsize=12)
    ax.plot([M[0], M[0]], [0, M[1]], ls="--", color=GRAY, lw=1.0)
    ax.plot([0, M[0]], [M[1], M[1]], ls="--", color=GRAY, lw=1.0)
    ax.text(M[0] / 2, -0.32, "$x$", color=NAVY, fontsize=11, ha="center")
    ax.text(-0.42, M[1] / 2, "$y$", color=NAVY, fontsize=11, ha="center")
    vec(ax, (0, 0), (M[0], M[1]), NAVY, lw=2.4, ms=16)
    ax.text(M[0] / 2 - 0.42, M[1] / 2 + 0.22, r"$\overrightarrow{OM}$",
            color=NAVY, fontsize=12, ha="center")
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(M[0] + 0.14, M[1] + 0.12, "$M$", color=NAVY, fontsize=12)
    ax.text(-0.3, -0.3, "$O$", color=NAVY, fontsize=12)
    ax.set_xlim(-0.8, 4.7)
    ax.set_ylim(-0.7, 3.5)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "position.png")


# ---------------------------------------------------------------- vitesse
def trajectory():
    t = np.linspace(0.05, 1.3, 200)
    x = 0.6 + 8 * t
    y = 0.7 + 2.4 * t - 1.1 * t ** 2
    return t, x, y


def tangent(t0):
    dx = 8.0
    dy = 2.4 - 2.2 * t0
    n = np.hypot(dx, dy)
    return np.array([dx / n, dy / n]), n


def fig_vitesse():
    fig, ax = plt.subplots(figsize=(9, 3.4))
    t, x, y = trajectory()
    ax.plot(x, y, color=NAVY, lw=2.2)
    pts = {}
    for i, t0 in enumerate((0.2, 0.65, 1.1)):
        p = np.array([0.6 + 8 * t0, 0.7 + 2.4 * t0 - 1.1 * t0 ** 2])
        u, speed = tangent(t0)
        pts[i] = (p, u, speed)
        ax.plot(*p, "o", color=NAVY, ms=7, zorder=5)
        ax.text(p[0] - 0.1, p[1] - 0.42, f"$M_{i+1}$", color=NAVY, fontsize=11, ha="center")
        vec(ax, p, 0.21 * speed * u, BLUE,
            label=rf"$\vec{{v}}_{i+1}$", lo=(0.1, 0.3))
    p1 = pts[0][0]
    p2 = pts[1][0]
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.2, linestyle="--"))
    ax.text((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 - 0.5,
            r"$\Delta\overrightarrow{OM}$", color=GRAY, fontsize=11, ha="center")
    ax.text(5.4, 3.35, "$\\vec{v}$ est tangent à la trajectoire, dans le sens du mouvement",
            color=BLUE, fontsize=11, ha="center")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.8)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "vitesse.png")


# ---------------------------------------------------------------- acceleration
def fig_acceleration():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
    ax = axes[0]
    t, x, y = trajectory()
    ax.plot(x, y, color=NAVY, lw=2.2)
    ps = {}
    for i, t0 in enumerate((0.25, 0.95)):
        p = np.array([0.6 + 8 * t0, 0.7 + 2.4 * t0 - 1.1 * t0 ** 2])
        u, speed = tangent(t0)
        ps[i] = (p, u, speed)
        ax.plot(*p, "o", color=NAVY, ms=7, zorder=5)
        ax.text(p[0], p[1] - 0.45, f"$M_{i+1}$", color=NAVY, fontsize=11, ha="center")
        vec(ax, p, 0.2 * speed * u, BLUE, label=rf"$\vec{{v}}_{i+1}$", lo=(0.05, 0.3))
    ax.set_title("Sur la trajectoire", color=NAVY, fontsize=11, fontweight="bold")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.6)
    ax.set_aspect("equal")
    clean_ax(ax)

    ax = axes[1]
    v1 = ps[0][1] * ps[0][2]
    v2 = ps[1][1] * ps[1][2]
    scale = 2.6 / max(np.linalg.norm(v1), np.linalg.norm(v2))
    v1s, v2s = v1 * scale, v2 * scale
    O = np.array([0.6, 2.6])
    vec(ax, O, v1s, BLUE, label=r"$\vec{v}_1$", lo=(-0.35, 0.28))
    vec(ax, O, v2s, BLUE, label=r"$\vec{v}_2$", lo=(0.1, -0.38))
    dv = v2s - v1s
    vec(ax, O + v1s, dv, ORANGE, label=r"$\Delta\vec{v}$", lo=(0.42, 0.12))
    avec = dv / np.linalg.norm(dv) * 1.9
    vec(ax, O, avec, ORANGE, lw=1.6, label=r"$\vec{a}$", lo=(-0.35, 0.1))
    ax.text(2.7, 0.15, "$\\vec{a}$ a la direction de $\\Delta\\vec{v}$",
            color=ORANGE, fontsize=10.5, ha="center")
    ax.set_title("Construction de $\\Delta\\vec{v}$", color=NAVY, fontsize=11, fontweight="bold")
    ax.set_xlim(-0.6, 5.4)
    ax.set_ylim(-0.4, 3.9)
    ax.set_aspect("equal")
    clean_ax(ax)
    fig.tight_layout(w_pad=2)
    save(fig, "acceleration.png")


# ---------------------------------------------------------------- Frenet
def fig_frenet():
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.4))
    C = np.array([0.0, 0.0])
    R = 3.1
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
    ax.text(*(M - 0.32 * u_t + 0.05 * u_n), "$M$", color=NAVY, fontsize=12)
    vec(ax, M, 1.45 * u_t, BLUE, label=r"$\vec{u}_t$", lo=(0.1, 0.25))
    vec(ax, M, 1.45 * u_n, ORANGE, label=r"$\vec{u}_n$", lo=(-0.25, 0.0))
    ax.set_title("Repère de Frenet en $M$", color=NAVY, fontsize=11, fontweight="bold")
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-1.3, 3.9)
    ax.set_aspect("equal")
    clean_ax(ax)

    ax = axes[1]
    ax.plot(C[0] + R * np.cos(angs), C[1] + R * np.sin(angs), color=NAVY, lw=2.2, alpha=0.45)
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M - 0.32 * u_t + 0.05 * u_n), "$M$", color=NAVY, fontsize=12)
    vec(ax, M, 2.1 * u_t, BLUE, label=r"$\vec{v} = v\,\vec{u}_t$", lo=(0.15, 0.32))
    vec(ax, M + 0.34 * u_n, 1.35 * u_t, ORANGE, label=r"$a_t\,\vec{u}_t$", lo=(-0.05, -0.32))
    vec(ax, M, 1.75 * u_n, ORANGE, label=r"$a_n\,\vec{u}_n$", lo=(-0.55, 0.0))
    ax.set_title("Décomposition de $\\vec{v}$ et $\\vec{a}$", color=NAVY,
                 fontsize=11, fontweight="bold")
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-1.3, 3.9)
    ax.set_aspect("equal")
    clean_ax(ax)
    fig.tight_layout(w_pad=2)
    save(fig, "frenet.png")


# ---------------------------------------------------------------- derivation / primitives
def fig_derivation():
    fig, ax = plt.subplots(figsize=(9, 2.7))
    labels = [r"Position  $\overrightarrow{OM}$", r"Vitesse  $\vec{v}$", r"Accélération  $\vec{a}$"]
    xs = [1.7, 5.2, 8.7]
    w, h, y0 = 2.9, 0.95, 1.55
    for x, lab in zip(xs, labels):
        box = FancyBboxPatch((x - w / 2, y0 - h / 2), w, h,
                             boxstyle="round,pad=0.02,rounding_size=0.09",
                             fc=LIGHT, ec=NAVY, lw=1.4)
        ax.add_patch(box)
        ax.text(x, y0, lab, ha="center", va="center", fontsize=12, color=NAVY)
    for x1, x2 in ((xs[0] + w / 2, xs[1] - w / 2), (xs[1] + w / 2, xs[2] - w / 2)):
        ax.annotate("", xy=(x2, y0 + 0.28), xytext=(x1, y0 + 0.28),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8))
        ax.text((x1 + x2) / 2, y0 + 0.62, r"dérivation  $\frac{d}{dt}$",
                ha="center", color=BLUE, fontsize=10.5)
        ax.annotate("", xy=(x1, y0 - 0.28), xytext=(x2, y0 - 0.28),
                    arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.8))
        ax.text((x1 + x2) / 2, y0 - 0.62, "intégration", ha="center", color=ORANGE, fontsize=10.5)
    ax.text(5.2, 0.28, "Constantes fixées par les conditions initiales :  $x(0) = x_0$,  $\\vec{v}(0) = \\vec{v}_0$.",
            ha="center", color=GRAY, fontsize=10)
    ax.set_xlim(0, 10.4)
    ax.set_ylim(0, 3.0)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "derivation.png")


# ---------------------------------------------------------------- circulaire
def fig_circulaire():
    fig, ax = plt.subplots(figsize=(5.6, 5.0))
    O = np.array([0.0, 0.0])
    R = 2.5
    th = np.deg2rad(55)
    M = R * np.array([np.cos(th), np.sin(th)])
    u_t = np.array([-np.sin(th), np.cos(th)])
    u_n = -np.array([np.cos(th), np.sin(th)])
    circle = plt.Circle(O, R, fill=False, ec=GRAY, lw=1.1, ls="--", alpha=0.7)
    ax.add_patch(circle)
    arc = np.deg2rad(np.linspace(0, 55, 60))
    ax.plot(R * np.cos(arc), R * np.sin(arc), color=NAVY, lw=3.0)
    ax.annotate("", xy=(3.5, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.3))
    ax.text(3.55, -0.05, "$x$", color=GRAY, fontsize=12)
    ax.plot(*O, "o", color=NAVY, ms=7)
    ax.text(-0.28, -0.3, "$O$", color=NAVY, fontsize=12)
    vec(ax, O, M, NAVY, lw=1.8, ms=12)
    ax.text(*(M / 2 + np.array([-0.28, 0.05])), "$R$", color=NAVY, fontsize=12)
    ax.plot(*M, "o", color=NAVY, ms=7, zorder=5)
    ax.text(*(M + 0.3 * u_n + 0.1 * u_t), "$M$", color=NAVY, fontsize=12)
    aa = np.deg2rad(np.linspace(0, 55, 40))
    ax.plot(0.85 * np.cos(aa), 0.85 * np.sin(aa), color=GRAY, lw=1.1)
    ax.text(1.05 * np.cos(np.deg2rad(27.5)), 1.05 * np.sin(np.deg2rad(27.5)),
            "$\\theta$", color=GRAY, fontsize=12, ha="center")
    ax.text((R + 0.42) * np.cos(np.deg2rad(27.5)), (R + 0.42) * np.sin(np.deg2rad(27.5)),
            "$s = R\\theta$", color=NAVY, fontsize=10.5, ha="center")
    vec(ax, M, 1.9 * u_t, BLUE, label=r"$\vec{v}$", lo=(0.15, 0.28))
    vec(ax, M, 1.55 * u_n, ORANGE, label=r"$\vec{a}_n$", lo=(0.55, 0.0))
    ax.text(0.15, -2.95, "$\\vec{v}$ tangent,  $\\vec{a}_n$ centripète (vers $O$)",
            color=GRAY, fontsize=10, ha="center")
    ax.set_xlim(-3.2, 3.8)
    ax.set_ylim(-3.3, 3.3)
    ax.set_aspect("equal")
    clean_ax(ax)
    save(fig, "circulaire.png")


if __name__ == "__main__":
    fig_mru_schema()
    fig_mru_graphs()
    fig_mruv_schema()
    fig_mruv_graphs()
    fig_mrua_schema()
    fig_mrua_graphs()
    fig_position()
    fig_vitesse()
    fig_acceleration()
    fig_frenet()
    fig_derivation()
    fig_circulaire()
    print("done")
