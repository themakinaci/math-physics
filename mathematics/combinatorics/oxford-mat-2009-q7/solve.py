"""Oxford MAT 2009, Soru 7: M ile W'nin yan yana gelmedigi M, X, W dizileri.

g(n): n uzunluklu gecerli dizi sayisi; m(n), x(n): M ile, X ile baslayanlar.
Sayilar tam sayimla ve yineleme bagintilariyla hesaplanir. Animasyon sayma
agacini n = 4'e kadar buyutur, ardindan x(n)/m(n) kesirlerini sayi dogrusunda
gosterir: Kesirler sqrt(2)'ye bir sagdan bir soldan yaklasir.

Calistirma:  python solve.py          (PNG + GIF)
             python solve.py --no-gif (yalnizca PNG)
"""

import sys
from itertools import product
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

OUT = Path(__file__).resolve().parent / "output"
RED = "#D03B3B"
LETTERS = "MXW"
DEPTH = 4
R2 = np.sqrt(2)


# ------------------------------------------------------------ hesap
def valid(s):
    return all({a, b} != {"M", "W"} for a, b in zip(s, s[1:]))


def count_all(n):
    """Tam sayim: 3^n dizinin hepsini tek tek sayar: (g, m, x, w)."""
    v = ["".join(p) for p in product(LETTERS, repeat=n) if valid("".join(p))]
    return len(v), *(sum(s[0] == c for s in v) for c in LETTERS)


def recurrence(N):
    """m(n) = m(n-1) + x(n-1), x(n) = 2m(n-1) + x(n-1), g(n) = 2m(n) + x(n)."""
    m, x = [1], [1]
    for _ in range(N - 1):
        m.append(m[-1] + x[-1])
        x.append(2 * m[-2] + x[-1])
    return [2 * a + b for a, b in zip(m, x)], m, x


G, M, X = recurrence(12)
FRACS = [(X[k], M[k]) for k in range(6)]        # n = 1..6: 1/1, 3/2, 7/5, ...


# ------------------------------------------------------------ zaman cizelgesi
LEVEL_T = {1: 0.4, 2: 4.0, 3: 6.0, 4: 8.0}       # seviyenin buyumeye basladigi an
GROW = 0.9
FRAC_T = [10.0, 10.7, 11.4, 12.3, 13.6, 14.6]     # kesirlerin dusme anlari
ZOOM = (12.1, 15.8)
HW0, CENTER0, ZOOM_MAX = 0.30, 1.25, 500.0
END = 20.0


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def fmt(v, digits, comma=False):
    s = f"{v:.{digits}f}"
    return s.replace(".", ",") if comma else s


def sig(v, n=3, comma=False):
    """Uc anlamli rakam."""
    d = max(0, n - 1 - int(np.floor(np.log10(abs(v)))))
    return fmt(v, d, comma)


# ------------------------------------------------------------ agac
def build_tree():
    nodes = {"": (0.5, 0)}
    leaves = [s for s in ("".join(p) for p in product(LETTERS, repeat=DEPTH)) if valid(s)]
    xs = np.linspace(0.02, 0.98, len(leaves))
    pos = {s: x for s, x in zip(leaves, xs)}
    for k in range(DEPTH, 0, -1):
        for s in {s[:k] for s in leaves}:
            under = [pos[l] for l in leaves if l.startswith(s)]
            nodes[s] = (float(np.mean(under)), -k)
    span = {c: (min(pos[l] for l in leaves if l[0] == c), max(pos[l] for l in leaves if l[0] == c))
            for c in "MX"}
    return nodes, span


NODES, SPAN = build_tree()
STEP = 0.96 / (G[DEPTH - 1] - 1)


def blank(ax):
    ax.clear()
    ax.set_facecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def draw_tree(ax, t, lw=1.0, px=16, comma=False):
    blank(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-4.75, 0.25)
    fs = st.pt(px)
    shown = done = 0
    for k in range(1, DEPTH + 1):
        p = ease((t - LEVEL_T[k]) / GROW)
        if p <= 0:
            break
        shown = k
        done = k if p >= 0.98 else done
        for s, (x, y) in NODES.items():
            if len(s) != k:
                continue
            px0, py0 = NODES[s[:-1]]
            ax.plot([px0, px0 + p * (x - px0)], [py0, py0 + p * (y - py0)],
                    color=st.INK, lw=1.0 * lw, alpha=0.85, zorder=2)
            if p >= 0.98:
                if k < DEPTH:
                    ax.text(x, y, s[-1], color=st.INK, fontsize=fs, ha="center", va="center",
                            zorder=4, bbox=dict(boxstyle="circle,pad=0.18", fc=st.BG, ec="none"))
                else:
                    ax.plot([x], [y], "o", ms=3.2 * lw, color=st.INK, zorder=4)
        # yasak dallar: M'den W'ye ve W'den M'ye
        a = ease((t - LEVEL_T[k] - 0.15) / 0.4) * (1 - ease((t - LEVEL_T[k] - 1.25) / 0.45))
        if k >= 2 and a > 0.01:
            for s, (x, y) in NODES.items():
                if len(s) != k - 1 or s[-1] == "X":
                    continue
                d = 1 if s[-1] == "M" else -1
                ex = x + d * max(0.035, 2.2 * STEP)
                ax.plot([x, ex], [y, y - 0.62], color=RED, lw=1.3 * lw, ls=(0, (3, 2)),
                        alpha=a, zorder=3)
                if k > 3:
                    continue
                lab = s[-1] + ("W" if s[-1] == "M" else "M")
                ax.text(ex + d * 0.004, y - 0.66, lab, color=RED, fontsize=fs * 0.62,
                        ha="left" if d > 0 else "right", va="top", alpha=a, zorder=3)
    if done == 0:
        return
    # M ve X alt agaclari: hafif ton; sayilan yapraklar: alttaki koseli parantez
    fa = ease((t - LEVEL_T[1] - GROW) / 0.5)
    nxt = LEVEL_T.get(done + 1)
    if nxt is not None:                      # yeni seviye inerken eski parantez soner
        fa *= 1 - ease((t - nxt) / 0.25)
    for c, name, vals in (("M", "m", M), ("X", "x", X)):
        lo, hi = SPAN[c]
        # ton dallarla birlikte asagi iner: son seviyenin ilerlemesiyle aradegerlenir
        if shown >= 2:
            pk = ease((t - LEVEL_T[shown]) / GROW)
            rows = [[NODES[k][0] for k in NODES if len(k) == j and k[0] == c]
                    for j in (shown - 1, shown)]
            left = min(rows[0]) + (min(rows[1]) - min(rows[0])) * pk - 0.012
            right = max(rows[0]) + (max(rows[1]) - max(rows[0])) * pk + 0.012
            bottom = -(shown - 1) - pk - 0.12
            nx = NODES[c][0]
            ax.fill([nx - 0.022, nx + 0.022, right, left],
                    [-0.82, -0.82, bottom, bottom], color=st.INK,
                    alpha=0.06 * ease((t - LEVEL_T[2]) / 1.6), lw=0, zorder=0)
        lvl = [NODES[k][0] for k in NODES if len(k) == done and k[0] == c]
        lo, hi = min(lvl), max(lvl)          # tamamlanan seviyedeki dugumlerin araligi
        lo, hi = (lo, hi) if hi - lo > 0.03 else ((lo + hi) / 2 - 0.022, (lo + hi) / 2 + 0.022)
        yb = -done - 0.2
        ax.plot([lo - 0.004, lo - 0.004, hi + 0.004, hi + 0.004],
                [yb + 0.09, yb, yb, yb + 0.09], color=st.INK, lw=1.1 * lw,
                alpha=fa, zorder=3, solid_joinstyle="miter")
        ax.text((lo + hi) / 2, yb - 0.08, f"${name}({done}) = {vals[done - 1]}$",
                color=st.INK, fontsize=fs * 1.05, ha="center", va="top", alpha=fa)
    ax.text(1.0, 0.2, f"$n = {done}$ harf     $g({done}) = {G[done - 1]}$", color=st.INK,
            fontsize=fs * 1.1, ha="right", va="top")


# ------------------------------------------------------------ sayi dogrusu
def view(t):
    z = ease((t - ZOOM[0]) / (ZOOM[1] - ZOOM[0]))
    hw = HW0 * ZOOM_MAX ** (-z)
    c = CENTER0 + (R2 - CENTER0) * ease(z * 4)
    return c, hw, HW0 / hw


def nice_ticks(lo, hi):
    span = hi - lo
    step = 10 ** np.floor(np.log10(span / 4))
    for m in (1, 2, 5, 10):
        if span / (step * m) <= 6:
            step *= m
            break
    first = np.ceil(lo / step) * step
    ticks = np.arange(first, hi, step)
    dec = max(0, int(-np.floor(np.log10(step) + 1e-9)))
    return ticks, dec


def draw_line(ax, t, lw=1.0, px=16, comma=False):
    blank(ax)
    a0 = ease((t - FRAC_T[0] + 0.6) / 0.5)
    if a0 <= 0:
        return
    c, hw, zf = view(t)
    lo, hi = c - hw, c + hw
    ax.set_xlim(lo, hi)
    ax.set_ylim(-1.25, 1.25)
    fs = st.pt(px)
    ax.plot([lo, hi], [0, 0], color=st.MUTED, lw=1.0 * lw, alpha=a0)
    ticks, dec = nice_ticks(lo, hi)
    for v in ticks:
        ax.plot([v, v], [0, -0.07], color=st.MUTED, lw=0.9 * lw, alpha=a0)
        ax.text(v, -0.13, fmt(v, dec, comma), color=st.MUTED, fontsize=fs * 0.75,
                ha="center", va="top", alpha=a0)
    ax.plot([R2, R2], [-0.04, 1.02], color=st.INK, lw=0.9 * lw, ls=(0, (2, 2)), alpha=a0)
    ax.text(R2, 1.06, rf"$\sqrt{{2}}$ ≈ {fmt(R2, 5, comma)}", color=st.INK,
            fontsize=fs * 0.9, ha="center", va="bottom", alpha=a0)
    if zf > 1.5:
        ax.text(lo, 1.06, f"yakınlaştırma ×{int(round(zf))}", color=st.MUTED,
                fontsize=fs * 0.8, ha="left", va="bottom", alpha=a0)

    pts = []
    for k, ((p, q), t0) in enumerate(zip(FRACS, FRAC_T)):
        a = ease((t - t0) / 0.45)
        if a > 0:
            pts.append((k, p / q, a))
    newest = len(pts) - 1
    xpx = lambda v: (v - lo) / (hi - lo) * 720  # noqa: E731
    for i, (k, v, a) in enumerate(pts):
        if not lo <= v <= hi:
            continue
        up = (k + 1) % 2 == 0          # x(n)^2 - 2m(n)^2 = (-1)^n: n cift -> sagda, ustte
        y = (0.2 if up else 0.42) + 0.5 * (1 - a)
        ax.plot([v], [0], "o", ms=6 * lw, color=st.INK, alpha=a, zorder=5)
        hide = any(j > i and pts[j][0] % 2 == k % 2 and abs(xpx(pts[j][1]) - xpx(v)) < 130
                   for j in range(len(pts)))
        if hide and i != newest:
            continue
        p, q = FRACS[k]
        lab = rf"$\frac{{{p}}}{{{q}}}$" if q > 1 else r"$\frac{1}{1}$"
        d = abs(v - R2)
        sy = 1 if up else -1
        side = "left" if v > R2 else "right"     # sqrt(2) cizgisinden uzaga yaslanir
        ax.text(v, sy * y, lab, color=st.INK, fontsize=fs * 1.3, ha=side,
                va="bottom" if up else "top", alpha=a)
        ax.text(v, sy * (y + 0.5), f"≈ {sig(d, 3, comma)}", color=st.MUTED,
                fontsize=fs * 0.7, ha=side, va="bottom" if up else "top", alpha=a)


def readout_text(t, comma=False):
    shown = [k for k in range(1, DEPTH + 1) if ease((t - LEVEL_T[k]) / GROW) >= 0.98]
    done = [k for k, t0 in enumerate(FRAC_T) if t >= t0]
    if done:
        k = done[-1]
        p, q = FRACS[k]
        exact = q in (1, 2, 5)              # sonlu ondalik: tam esitlik
        rel = "=" if exact else "≈"
        note = " (yinelemeden)" if k >= DEPTH else ""
        return (f"$n = {k + 1}${note}  ·  $x = {p}$  ·  $m = {q}$  ·  "
                f"${p}/{q}$ {rel} {fmt(p / q, 5, comma)}")
    if shown:
        n = shown[-1]
        return (f"$n = {n}$  ·  $g = {G[n - 1]}$  ·  $m = {M[n - 1]}$  ·  "
                f"$x = {X[n - 1]}$")
    return ""


def right_column(fig, comma=False):
    col = st.Column(fig)
    col.title("M, X, W dizileri", "Oxford MAT 2009 · Soru 7")
    col.step(1, "Soru",
             ["M, X, W harfleriyle yazılan n harfli dizilerde M ile W yan",
              "yana gelemez. Kaç geçerli dizi vardır?",
              "Örnek: XMMXW geçerli, XWMX geçersiz.",
              "g(n): geçerli dizi sayısı; m(n), x(n): M ile, X ile başlayanlar."])
    col.step(2, "Bağıntılar",
             ["M'den sonra M veya X gelir, X'ten sonra her harf gelebilir."],
             [r"$m(n) = m(n-1) + x(n-1), \quad x(n) = g(n-1)$",
              r"$g(n) = 2m(n) + x(n) = 2g(n-1) + g(n-2)$"])
    col.step(3, "Sayılar",
             ["g = 3, 7, 17, 41, 99, 239, …",
              "m = 1, 2, 5, 12, 29, 70, …     x = 1, 3, 7, 17, 41, 99, …"])
    col.step(4, "Kesirler",
             ["Aynı uzunlukta X ile başlayanlar bölü M ile başlayanlar."],
             [r"$x(n)^2 - 2\,m(n)^2 = (-1)^n$",
              r"$x(n)\,/\,m(n) \;\to\; \sqrt{2} \qquad (n \to \infty)$"])
    col.note("Kaynak: University of Oxford, Mathematics Admissions Test, 4 Kasım 2009")
    return col


# ------------------------------------------------------------ duzen
TREE_BOX = (80, 95, 800, 500)
LINE_BOX = (80, 525, 800, 790)


def layout(fig):
    at = st.panel(fig, TREE_BOX)
    al = st.panel(fig, LINE_BOX)
    x0, _, x1, y1 = st.LEFT
    ro = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    return at, al, ro


def render_factory(at, al, ro, comma=False, lw=1.0, px=16):
    def render(t):
        draw_tree(at, t, lw, px, comma)
        draw_line(al, t, lw, px, comma)
        ro.set_text(readout_text(t, comma))
    return render


def main():
    print(" n      g      m      x   tam sayim (g,m,x,w)")
    for n in range(1, 9):
        b = count_all(n)
        assert b == (G[n - 1], M[n - 1], X[n - 1], M[n - 1]), n
        print(f"{n:2d} {G[n-1]:6d} {M[n-1]:6d} {X[n-1]:6d}   {b}")
    for n in range(1, 12):
        assert X[n - 1] ** 2 - 2 * M[n - 1] ** 2 == (-1) ** n
    for (p, q) in FRACS:
        print(f"{p}/{q} = {p / q:.6f}   |fark| = {abs(p / q - R2):.3g}")

    fig = st.canvas()
    at, al, ro = layout(fig)
    right_column(fig)
    render = render_factory(at, al, ro)
    render(18.0)
    st.save_png(fig, OUT / "oxford-mat-2009-q7.png")

    if "--no-gif" in sys.argv:
        return
    fps = 10
    st.save_gif(fig, lambda i: render(i / fps), int(END * fps),
                OUT / "oxford-mat-2009-q7.gif", fps=fps, dpi=60)


if __name__ == "__main__":
    main()
