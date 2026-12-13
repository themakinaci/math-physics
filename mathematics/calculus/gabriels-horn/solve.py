"""Cebrail'in Borusu: y = 1/x egrisinin x >= 1 icin
x ekseni etrafinda dondurulmesiyle olusan cismin hacmi sonlu, yuzey alani sonsuzdur.

Animasyonda kamera boru boyunca x = 1'den x = 10^6'ya ilerler. x ekseni
logaritmiktir; dikey olcek kameranin bulundugu yerde yaricap hep ayni gorunecek
sekilde buyur (olcek etiketi sol ustte). Boylece boru her on katta ayni gorunur
ve hic bitmez. Alttaki grafik her on katin katkisini gosterir: alan her on katta
ayni miktar (2 pi ln 10) artar, hacmin katkisi her on katta 10 kat kuculur.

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

U_MAX = 6.0           # kamera x = 10^6'ya kadar gider
LEAD, SPAN = 0.8, 2.0  # pencere 2 on kat genisliginde; kamera soldan 0.8 on kat iceride
TILT_U = 0.066        # kesit elipsinin yatay yari ekseni (u birimi / gorunen yaricap)
MERIDIANS = 24
LN10 = np.log(10)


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


def per_decade(u):
    """u = log10 x basina katkilar: dV/du = pi ln10 / x, dS/du = 2 pi ln10 sqrt(1 + x^-4)."""
    x = 10.0 ** u
    return np.pi * LN10 / x, 2 * np.pi * LN10 * np.sqrt(1 + x ** -4.0)


# ------------------------------------------------------------ zaman cizelgesi
FORM = (0.0, 3.6)     # boru donerek olusur
TRAVEL = (4.0, 16.0)  # kamera x = 1'den 10^6'ya ilerler
END = 20.0


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def state(t):
    """(donme orani, kameranin log10 konumu)"""
    turn = ease((t - FORM[0]) / (FORM[1] - FORM[0]))
    uc = U_MAX * ease((t - TRAVEL[0]) / (TRAVEL[1] - TRAVEL[0]))
    return turn, uc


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


def tick_label(k):
    return {0: "$1$", 1: "$10$"}.get(k, f"$10^{{{k}}}$")


def window(uc):
    """Kamera once pencere icinde ilerler, sonra pencere onu izler."""
    lo = max(0.0, uc - LEAD)
    return lo, lo + SPAN


def draw_horn(ax, turn, uc, lw=1.0, label_px=18, comma=False):
    blank(ax)
    lo, hi = window(uc)
    ax.set_xlim(lo - 0.08, hi)
    ax.set_ylim(-1.75, 1.45)
    u = np.linspace(lo, hi, 500)
    rd = 10.0 ** (lo - u)                    # gorunen yaricap (dikey olcek x 10^lo)
    fade = np.clip((hi - u) / 0.45, 0, 1)    # sag kenarda silinir: devam ediyor
    fs = st.pt(label_px)

    # meridyenler (egri eksen etrafinda donerken)
    for k in range(MERIDIANS):
        th = 2 * np.pi * k / MERIDIANS
        if th > 2 * np.pi * turn + 1e-9:
            break
        X = u + TILT_U * rd * np.sin(th)
        if lo > 0:                       # pencerenin sol kesiminden tasan uclar
            X = np.where(X < lo, np.nan, X)
        ax.plot(X, rd * np.cos(th), color=st.FAINT,
                lw=0.8 * lw, alpha=0.9)

    # kesitler: x = 1, 10^0.5, 10, ...
    th = np.linspace(0, 2 * np.pi * turn, 160)
    for us in np.arange(0, U_MAX + SPAN + 1, 0.5):
        if lo <= us <= hi - 0.2:
            r = 10.0 ** (lo - us)
            a = float(np.clip((hi - us) / 0.45, 0, 1))
            X = us + TILT_U * r * np.sin(th)
            if lo > 0:
                X = np.where(X < lo, np.nan, X)
            ax.plot(X, r * np.cos(th), color=st.MUTED,
                    lw=(1.2 if us == int(us) else 0.8) * lw, alpha=a)

    # dis hat
    a = turn ** 0.5
    for sgn in (1, -1):
        for i in range(0, len(u) - 1, 10):
            ax.plot(u[i:i + 11], sgn * rd[i:i + 11], color=st.INK, lw=2.0 * lw,
                    alpha=a * fade[i], solid_capstyle="butt")

    # boya: x = 1'den kameraya kadar ic hacim
    if uc > 0:
        uf = np.linspace(lo, uc, 200)
        rf = 10.0 ** (lo - uf)
        ax.fill_between(uf, -rf, rf, color=st.INK, alpha=0.22, lw=0)

    # logaritmik x ekseni
    ya = -1.3
    ax.plot([lo, hi - 0.05], [ya, ya], color=st.MUTED, lw=1.0 * lw)
    if uc > 0:
        ax.plot([uc], [ya], marker="^", ms=7 * lw, color=st.INK, zorder=5)
    ax.annotate("", xy=(hi, ya), xytext=(hi - 0.12, ya),
                arrowprops=dict(arrowstyle="-|>", color=st.MUTED, lw=1.0 * lw))
    for k in range(0, int(U_MAX + SPAN) + 2):
        if lo - 0.01 <= k <= hi - 0.15:
            ax.plot([k, k], [ya, ya - 0.07], color=st.MUTED, lw=1.0 * lw)
            ax.text(k, ya - 0.14, tick_label(k), color=st.MUTED, fontsize=fs,
                    ha="center", va="top")

    # dikey olcek etiketi
    ax.text(0.0, 1.0, f"dikey ölçek ×{fmt(10 ** lo, 0, comma)}", transform=ax.transAxes,
            color=st.MUTED, fontsize=fs * 0.9, ha="left", va="top")


def draw_graph(ax, uc, lw=1.0, label_px=18, comma=False):
    """Her on katin katkisi: alan sabit 2 pi ln10, hacim 10 kat azalir."""
    blank(ax)
    lo, hi = window(uc)
    ax.set_xlim(lo - 0.08, hi)
    ax.set_ylim(-1.5, 23.5)
    u = np.linspace(lo, hi, 400)
    dv, ds = per_decade(u)
    fade = np.clip((hi - u) / 0.45, 0, 1)
    ax.plot([lo, hi], [0, 0], color=st.MUTED, lw=1.0 * lw)
    for i in range(0, len(u) - 1, 10):
        ax.plot(u[i:i + 11], ds[i:i + 11], color=st.MUTED, lw=1.8 * lw, alpha=fade[i])
        ax.plot(u[i:i + 11], dv[i:i + 11], color=st.INK, lw=2.2 * lw, alpha=fade[i])
    if uc > 0:
        uf = np.linspace(lo, uc, 200)
        dvf, dsf = per_decade(uf)
        ax.fill_between(uf, 0, dsf, color=st.MUTED, alpha=0.18, lw=0)
        ax.fill_between(uf, 0, dvf, color=st.INK, alpha=0.32, lw=0)
    fs = st.pt(label_px)
    ax.text(hi - 0.05, 15.6, "alan: her on katta 2π ln 10 değerinden fazla", color=st.MUTED,
            fontsize=fs, va="bottom", ha="right")
    ax.text(hi - 0.05, 1.4, "hacim: her on katta 10 kat azalır", color=st.INK,
            fontsize=fs, va="bottom", ha="right")


def readout_text(L, comma=False):
    digits = 2 if L < 10 else (1 if L < 100 else 0)
    L = round(L, digits)     # V ve S ekranda gorunen L ile hesaplanir
    return (f"$L$ = {fmt(L, digits, comma)}      $V$ = {fmt(volume(L), 4, comma)}"
            f"      $S$ = {fmt(surface(L), 2, comma)}")


def right_column(fig, comma=False):
    col = st.Column(fig)
    col.title("Cebrail'in Borusu", "Sonlu hacim, sonsuz yüzey alanı")
    col.step(1, "Cisim",
             ["y = 1/x eğrisi, x ≥ 1 için x ekseni etrafında döndürülür.",
              "Kesitler 1/x yarıçaplı dairelerdir."],
             [r"$r(x) = 1/x, \quad x \geq 1$"])
    col.step(2, "Hacim",
             ["Kesit alanları π/x², x = 1'den x = L'ye toplanır.",
              "L → ∞ iken integral sonlu bir değere yakınsar."],
             [r"$V(L) = \pi\,(1 - 1/L) \;\to\; \pi$"])
    col.step(3, "Yüzey alanı",
             ["S(L) = 2π ∫ (1/x) √(1 + 1/x⁴) dx, sınırlar 1 ve L. Kök 1'den",
              "büyük olduğundan alan 2π ∫ dx/x ile alttan sınırlanır."],
             [r"$S(L) > 2\pi\,\ln L \;\to\; \infty \qquad (L > 1)$"])
    col.step(4, "Her on katta",
             [f"Alan her on katta 2π ln 10 değerinden (≈ {fmt(2 * np.pi * LN10, 2, comma)}) fazla artar.",
              "Hacmin katkısı ise her on katta 10 kat küçülür."],
             [r"$V = " + fmt(0.9, 1, comma).replace(",", "{,}") + r"\pi\,(1 + 10^{-1} + 10^{-2} + \cdots) = \pi$",
              r"$S(10^n) > n \cdot 2\pi\,\ln 10 \;\to\; \infty \qquad (n \geq 1)$"])
    return col


# ------------------------------------------------------------ duzen
HORN_BOX = (80, 110, 800, 470)
GRAPH_BOX = (80, 500, 800, 790)


def layout(fig):
    ah = st.panel(fig, HORN_BOX)
    ag = st.panel(fig, GRAPH_BOX)
    x0, _, x1, y1 = st.LEFT
    ro = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    return ah, ag, ro


def render_factory(ah, ag, ro, comma=False, lw=1.0, label_px=18):
    def render(t):
        turn, uc = state(t)
        draw_horn(ah, turn, uc, lw, label_px, comma)
        draw_graph(ag, uc, lw, label_px, comma)
        ro.set_text(readout_text(10 ** uc, comma))
        ro.set_alpha(ease((t - TRAVEL[0] + 0.3) / 0.8))
    return render


def main():
    for L in (10, 1e3, 1e6):
        print(f"L = {L:>9.0f}   V = {volume(L):.6f}   S = {surface(L):.4f}"
              f"   2pi ln L = {lower_bound(L):.4f}")
    print(f"alan / on kat = 2 pi ln 10 = {2 * np.pi * LN10:.4f}")

    fig = st.canvas()
    ah, ag, ro = layout(fig)
    right_column(fig)
    render = render_factory(ah, ag, ro)
    render(9.0)   # kamera yolun ortasinda
    st.save_png(fig, OUT / "gabriels-horn.png")

    if "--no-gif" in sys.argv:
        return
    fps = 10
    st.save_gif(fig, lambda i: render(i / fps), int(END * fps),
                OUT / "gabriels-horn.gif", fps=fps, dpi=60)


if __name__ == "__main__":
    main()
