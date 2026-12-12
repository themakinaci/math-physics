"""Torricelli borazani (Cebrail'in borazani): y = 1/x egrisinin x >= 1 icin
x ekseni etrafinda dondurulmesiyle olusan cismin hacmi sonlu, yuzey alani sonsuzdur.

Calistirma:  python solve.py          (PNG + GIF)
             python solve.py --no-gif (yalnizca PNG)
"""

import sys
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

OUT = Path(__file__).resolve().parent / "output"

X_SHOW = 8.0          # cizimde gorunen uzunluk
L_MAX = 1e6           # sayaclarin ulastigi ust sinir
TILT = 0.3            # kesit elipslerinin yatay/dikey orani (egik bakis)
MERIDIANS = 24
SECTIONS = (1, 1.5, 2, 3, 4, 6)


# ------------------------------------------------------------ hesap
def volume(L):
    """V(L) = pi * integral_1^L x^-2 dx = pi (1 - 1/L)"""
    return np.pi * (1 - 1 / L)


def surface(L, n=20001):
    """S(L) = 2 pi integral_1^L (1/x) sqrt(1 + x^-4) dx.
    u = ln x ile: 2 pi integral_0^ln L sqrt(1 + e^-4u) du (trapez)."""
    if L <= 1:
        return 0.0
    u = np.linspace(0, np.log(L), n)
    f = np.sqrt(1 + np.exp(-4 * u))
    return 2 * np.pi * float(np.sum((f[1:] + f[:-1]) / 2) * (u[1] - u[0]))


def lower_bound(L):
    return 2 * np.pi * np.log(L)


# ------------------------------------------------------------ zaman cizelgesi
FORM = (0.0, 3.6)     # borazan donerek olusur
GROW = (4.0, 16.0)    # L, 1'den 10^6'ya buyur
END = 20.0


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def state(t):
    turn = ease((t - FORM[0]) / (FORM[1] - FORM[0]))
    g = ease((t - GROW[0]) / (GROW[1] - GROW[0]))
    L = L_MAX ** g
    return turn, L


# ------------------------------------------------------------ cizim
def fmt(v, digits, comma=False):
    s = f"{v:,.{digits}f}".replace(",", " ")
    return s.replace(".", ",") if comma else s


def blank(ax):
    ax.clear()
    ax.set_facecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def draw_horn(ax, turn, L, lw=1.0):
    blank(ax)
    ax.set_aspect("equal")
    ax.set_xlim(0.55, X_SHOW + 0.25)
    ax.set_ylim(-1.2, 1.2)
    x = np.linspace(1, X_SHOW, 400)
    r = 1 / x
    fade = np.clip((X_SHOW - x) / 1.5, 0, 1)   # uca dogru silinir: sonsuza gider

    # meridyenler: egri x ekseni etrafinda donerken
    for k in range(MERIDIANS):
        th = 2 * np.pi * k / MERIDIANS
        if th > 2 * np.pi * turn + 1e-9:
            break
        X = x + TILT * r * np.sin(th)
        Y = r * np.cos(th)
        ax.plot(X, Y, color=st.FAINT, lw=0.8 * lw, alpha=0.9)

    # kesitler
    for xs in SECTIONS:
        th = np.linspace(0, 2 * np.pi * turn, 200)
        rs = 1 / xs
        ax.plot(xs + TILT * rs * np.sin(th), rs * np.cos(th), color=st.MUTED,
                lw=1.1 * lw)

    # dis hat (ust ve alt)
    a = turn ** 0.5
    for sgn in (1, -1):
        pts = np.column_stack([x, sgn * r])
        for i in range(0, len(x) - 1, 8):
            seg = pts[i:i + 9]
            ax.plot(seg[:, 0], seg[:, 1], color=st.INK, lw=2.0 * lw,
                    alpha=a * fade[i], solid_capstyle="butt")

    # boya: ic hacim x = 1 .. min(L, X_SHOW)
    xe = min(L, X_SHOW)
    if xe > 1:
        xf = np.linspace(1, xe, 300)
        ax.fill_between(xf, -1 / xf, 1 / xf, color=st.INK, alpha=0.22, lw=0)


def draw_graph(ax, L, lw=1.0, label_px=20):
    blank(ax)
    ax.set_xlim(0.55, X_SHOW + 0.25)
    ax.set_ylim(-0.4, 6.9)
    x = np.linspace(1, X_SHOW, 400)
    ax.plot([1, X_SHOW], [0, 0], color=st.MUTED, lw=1.0 * lw)
    ax.plot([1, 1], [0, 6.6], color=st.MUTED, lw=1.0 * lw)
    ax.plot(x, 2 * np.pi / x, color=st.MUTED, lw=1.8 * lw)
    ax.plot(x, np.pi / x**2, color=st.INK, lw=2.2 * lw)
    xe = min(L, X_SHOW)
    if xe > 1:
        xf = np.linspace(1, xe, 300)
        ax.fill_between(xf, 0, 2 * np.pi / xf, color=st.MUTED, alpha=0.18, lw=0)
        ax.fill_between(xf, 0, np.pi / xf**2, color=st.INK, alpha=0.30, lw=0)
    fs = st.pt(label_px)
    ax.text(2.35, 2 * np.pi / 2.35 + 0.35, r"$2\pi/x$", color=st.MUTED, fontsize=fs)
    ax.text(1.55, np.pi / 1.55**2 + 0.25, r"$\pi/x^2$", color=st.INK, fontsize=fs)
    ax.text(X_SHOW + 0.05, -0.35, r"$x$", color=st.MUTED, fontsize=fs * 0.9)


def readout_text(L, comma=False):
    return (f"$L$ = {fmt(L, 0, comma)}      $V$ = {fmt(volume(L), 4, comma)}"
            f"      $S$ = {fmt(surface(L), 2, comma)}")


def right_column(fig):
    col = st.Column(fig)
    col.title("Torricelli borazanı", "Sonlu hacim, sonsuz yüzey alanı")
    col.step(1, "Cisim",
             ["y = 1/x eğrisi, x ≥ 1 için x ekseni etrafında döndürülür.",
              "Kesitler 1/x yarıçaplı dairelerdir."],
             [r"$r(x) = 1/x, \quad x \geq 1$"])
    col.step(2, "Hacim",
             ["Kesit alanları π/x² toplanır: V = π ∫ x⁻² dx.",
              "1'den L'ye integral sonlu bir değere yakınsar."],
             [r"$V(L) = \pi\,(1 - 1/L) \;\to\; \pi$"])
    col.step(3, "Yüzey alanı",
             ["S = 2π ∫ (1/x) √(1 + 1/x⁴) dx. Kök 1'den büyük olduğundan",
              "alan, 2π ∫ dx/x integraliyle alttan sınırlanır."],
             [r"$S(L) > 2\pi\,\ln L \;\to\; \infty$"])
    col.step(4, "Neden",
             ["Hacim r² ile, alan r ile küçülür. ∫ dx/xᵖ yalnızca",
              "p > 1 için yakınsar: hacimde p = 2, alanda p = 1."])
    return col


# ------------------------------------------------------------ duzen
HORN_BOX = (80, 120, 800, 420)
GRAPH_BOX = (80, 470, 800, 790)


def layout(fig):
    ah = st.panel(fig, HORN_BOX)
    ag = st.panel(fig, GRAPH_BOX)
    x0, _, x1, y1 = st.LEFT
    ro = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    return ah, ag, ro


def render_factory(ah, ag, ro, comma=False):
    def render(t):
        turn, L = state(t)
        draw_horn(ah, turn, L)
        draw_graph(ag, L)
        ro.set_text(readout_text(L, comma))
        ro.set_alpha(ease((t - GROW[0] + 0.3) / 0.8))
    return render


def main():
    for L in (10, 1e3, 1e6):
        print(f"L = {L:>9.0f}   V = {volume(L):.6f}   S = {surface(L):.4f}"
              f"   2pi ln L = {lower_bound(L):.4f}")

    fig = st.canvas()
    ah, ag, ro = layout(fig)
    col = right_column(fig)
    col.y += 16
    col.note(f"L = 10⁶ için V = {volume(L_MAX):.5f}, S = {surface(L_MAX):.2f}")
    render = render_factory(ah, ag, ro)
    render(END)
    st.save_png(fig, OUT / "gabriels-horn.png")

    if "--no-gif" in sys.argv:
        return
    fps = 10
    frames = int(END * fps)
    st.save_gif(fig, lambda i: render(i / fps), frames, OUT / "gabriels-horn.gif",
                fps=fps, dpi=60)


if __name__ == "__main__":
    main()
