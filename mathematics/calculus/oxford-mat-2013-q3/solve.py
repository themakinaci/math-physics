"""Oxford MAT 2013, Soru 3: y = x(x - k)(x - 2) egrisi altindaki alan A(k).

A(k), egri ile x ekseni arasinda 0 <= x <= 2 araliginda kalan toplam alandir.
Formul: A(k) = -(k - 1)^4/6 + (k - 1)^2 + 1/2. Egriyi (1, 0) etrafinda 180
derece dondurmek f_k'yi f_(2-k)'ya goturur, bu yuzden A(k) = A(2 - k).
Animasyon k'yi 0.15'ten 1.85'e kaydirir: Ustte egri ve taranan alan, altta
A(k) grafigi ve 2 - k'deki es nokta.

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


# ------------------------------------------------------------ hesap
def f(x, k):
    return x * (x - k) * (x - 2)


def area_formula(k):
    u = k - 1
    return -u ** 4 / 6 + u ** 2 + 0.5


def area_numeric(k, n=200_001):
    """Sayisal integral: |f_k| fonksiyonunun [0, 2] uzerindeki integrali."""
    xs = np.linspace(0, 2, n)
    return float(np.trapezoid(np.abs(f(xs, k)), xs))


def local_max(k):
    """f_k'nin yerel maksimum noktasi: f'(x) = 3x^2 - 2(k+2)x + 2k = 0'in kucuk koku."""
    b = k + 2
    return (b - np.sqrt(b * b - 6 * k)) / 3


# ------------------------------------------------------------ zaman cizelgesi
K0, K1 = 0.15, 1.85
T_IN, T_MID0, T_MID1, T_OUT = 4.0, 9.6, 10.4, 16.0
END = 20.0


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def k_of(t):
    if t < T_MID0:
        return K0 + (1 - K0) * ease((t - T_IN) / (T_MID0 - T_IN))
    if t < T_MID1:
        return 1.0
    return 1 + (K1 - 1) * ease((t - T_MID1) / (T_OUT - T_MID1))


def blank(ax):
    ax.clear()
    ax.set_facecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


# ------------------------------------------------------------ egri
def draw_curve(ax, t, lw=1.0, px=16):
    blank(ax)
    ax.set_xlim(-0.18, 2.18)
    ax.set_ylim(-1.3, 1.3)
    fs = st.pt(px)
    a0 = ease(t / 0.8)
    k = k_of(t)
    xs = np.linspace(-0.18, 2.18, 600)
    ax.plot([-0.18, 2.18], [0, 0], color=st.MUTED, lw=0.9 * lw, alpha=a0)
    # taranan alan: ustteki parca ve alttaki parca iki tonla
    xp = np.linspace(0, k, 200)
    xn = np.linspace(k, 2, 200)
    fa = ease((t - 0.6) / 1.0)
    ax.fill_between(xp, 0, f(xp, k), color=st.INK, alpha=0.30 * fa, lw=0, zorder=1)
    ax.fill_between(xn, 0, f(xn, k), color=st.INK, alpha=0.14 * fa, lw=0, zorder=1)
    # 180 derece dondurulmus egri f_(2-k), soluk kesik
    ga = ease((t - 2.0) / 1.0)
    ax.plot(xs, f(xs, 2 - k), color=st.MUTED, lw=1.0 * lw, ls=(0, (4, 3)), alpha=ga, zorder=2)
    ax.plot(xs, f(xs, k), color=st.INK, lw=1.6 * lw, alpha=a0, zorder=3)
    # donme cizgisi: f_k'nin tepe noktasi ile f_(2-k) uzerindeki karsiligi (1, 0)'dan gecer
    xm = local_max(k)
    ym = f(xm, k)
    ax.plot([xm, 2 - xm], [ym, -ym], color=st.MUTED, lw=0.8 * lw, ls=(0, (1.5, 2)),
            alpha=ga, zorder=2)
    ax.plot([xm], [ym], "o", ms=4.2 * lw, color=st.INK, alpha=ga, zorder=4)
    ax.plot([2 - xm], [-ym], "o", ms=4.2 * lw, mfc=st.BG, mec=st.MUTED, mew=1.0 * lw,
            alpha=ga, zorder=4)
    ax.plot([1], [0], "o", ms=6.5 * lw, mfc=st.BG, mec=st.INK, mew=1.1 * lw, alpha=ga, zorder=5)
    ax.text(1, -0.09, "(1, 0)", color=st.MUTED, fontsize=fs * 0.75, ha="center", va="top",
            alpha=ga * ease((abs(k - 1) - 0.14) / 0.10))
    # kokler
    for v, lab in ((0, "0"), (k, "$k$"), (2, "2")):
        ax.plot([v], [0], "o", ms=3.6 * lw, color=st.INK, alpha=a0, zorder=5)
        below = f(v + 0.05, k) > 0 if lab == "$k$" else True
        ax.text(v, -0.08 if below else 0.08, lab, color=st.INK, fontsize=fs,
                ha="center", va="top" if below else "bottom", alpha=a0)
    ax.text(2.18, 1.28, rf"$y = f_k(x)$", color=st.INK, fontsize=fs, ha="right", va="top",
            alpha=a0)
    ax.text(2.18, 1.28 - 0.0115 * px, rf"$y = f_{{2-k}}(x)$", color=st.MUTED, fontsize=fs * 0.9, ha="right",
            va="top", alpha=ga)


# ------------------------------------------------------------ A(k) grafigi
def draw_area(ax, t, lw=1.0, px=16):
    blank(ax)
    ax.set_xlim(-0.12, 2.12)
    ax.set_ylim(-0.32, 1.55)
    fs = st.pt(px)
    a0 = ease((t - 1.5) / 1.0)
    if a0 <= 0:
        return
    k = k_of(t)
    ks = np.linspace(0, 2, 400)
    ax.plot([0, 2.05], [0, 0], color=st.MUTED, lw=0.9 * lw, alpha=a0)
    ax.plot([0, 0], [0, 1.5], color=st.MUTED, lw=0.9 * lw, alpha=a0)
    for v in (0, 0.5, 1, 1.5, 2):
        ax.plot([v, v], [0, -0.04], color=st.MUTED, lw=0.8 * lw, alpha=a0)
        ax.text(v, -0.07, f"{v:g}", color=st.MUTED, fontsize=fs * 0.75, ha="center", va="top",
                alpha=a0)
    ax.text(2.1, -0.07, "$k$", color=st.MUTED, fontsize=fs * 0.9, ha="right", va="top", alpha=a0)
    ax.text(0.04, 1.52, "$A(k)$", color=st.MUTED, fontsize=fs * 0.9, ha="left", va="top",
            alpha=a0)
    # 4/3 ve 1/2 seviyeleri
    for yv, lab in ((4 / 3, r"$4/3$"), (0.5, r"$1/2$")):
        ax.plot([0, 2], [yv, yv], color=st.FAINT, lw=0.8 * lw, ls=(0, (2, 3)), alpha=a0)
        ax.text(-0.03, yv, lab, color=st.MUTED, fontsize=fs * 0.8, ha="right", va="center",
                alpha=a0)
    ax.plot([1, 1], [0, 1.45], color=st.FAINT, lw=0.8 * lw, ls=(0, (2, 3)), alpha=a0)
    # rehber egri ve gecilen kisim
    ax.plot(ks, area_formula(ks), color=st.FAINT, lw=1.2 * lw, alpha=a0, zorder=2)
    # iki noktanin o ana kadar taradigi kisim: once iki uctan ortaya, k = 1'den sonra tamami
    segs = ([np.linspace(K0, k, 200), np.linspace(2 - k, K1, 200)] if k <= 1
            else [np.linspace(K0, K1, 400)])
    for seg in segs:
        ax.plot(seg, area_formula(seg), color=st.INK, lw=1.8 * lw, alpha=a0, zorder=3)
    y = area_formula(k)
    ax.plot([k, 2 - k], [y, y], color=st.MUTED, lw=0.9 * lw, ls=(0, (3, 2)), alpha=a0, zorder=3)
    ax.plot([k], [y], "o", ms=7 * lw, color=st.INK, alpha=a0, zorder=5)
    ax.plot([2 - k], [y], "o", ms=7 * lw, mfc=st.BG, mec=st.INK, mew=1.3 * lw, alpha=a0, zorder=5)
    if t >= T_MID0 - 0.1:
        ma = ease((t - T_MID0 + 0.1) / 0.4)
        ax.text(1, 0.43, "en küçük", color=st.INK, fontsize=fs * 0.8, ha="center", va="top",
                alpha=a0 * ma)


def readout_text(t):
    k = k_of(t)
    if t < 1.5:
        return ""
    kr = round(float(k), 2)                # ekrandaki k ile hesaplanan k ayni olsun
    a, b = area_formula(kr), area_formula(2 - kr)
    return (f"$k = {kr:.2f}$  ·  $A({kr:.2f}) = {a:.4f}$  ·  "
            f"$A({2 - kr:.2f}) = {b:.4f}$")


def right_column(fig):
    col = st.Column(fig)
    col.title("Kübik eğrinin altındaki alan", "Oxford MAT 2013 · Soru 3")
    col.step(1, "Soru",
             ["0 < k < 2 için y = $f_k(x)$ = x(x − k)(x − 2) eğrisi ile x ekseni",
              "arasında, 0 ≤ x ≤ 2 aralığında kalan alan A(k) olsun.",
              "İntegrali hesaplamadan A(k) hakkında ne söylenebilir?"])
    col.step(2, "Alan",
             ["Eğri 0 ile k arasında eksenin üstünde, k ile 2 arasında altında."])
    col.y += st.SIZE_MATH + 26                 # integral sinirlari icin ek bosluk
    st.text(fig, col.x0 + 30, col.y,
            r"$A(k) = \int_0^k f_k(x)\,dx \;-\; \int_k^2 f_k(x)\,dx$", st.SIZE_MATH)
    col.y += 14
    col.step(3, "Simetri",
             ["(1, 0) etrafında 180° dönme $f_k$'yi $f_{2-k}$'ye götürür."],
             [r"$f_k(1+t) = -f_{2-k}(1-t), \quad A(k) = A(2-k)$"])
    col.step(4, "Polinom",
             ["(k − 1)'in tek kuvvetleri simetri yüzünden sıfırlanır."],
             [r"$A(k) = -\frac{(k-1)^4}{6} + (k-1)^2 + \frac{1}{2}$",
              r"$\min A = A(1) = 1/2$"])
    col.y += 8
    col.note("Kaynak: University of Oxford, Mathematics Admissions Test, 6 Kasım 2013")
    return col


# ------------------------------------------------------------ duzen
CURVE_BOX = (80, 95, 800, 455)
AREA_BOX = (80, 480, 800, 790)


def layout(fig):
    ac = st.panel(fig, CURVE_BOX)
    aa = st.panel(fig, AREA_BOX)
    x0, _, x1, y1 = st.LEFT
    ro = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    return ac, aa, ro


def render_factory(ac, aa, ro, lw=1.0, px=16):
    def render(t):
        draw_curve(ac, t, lw, px)
        draw_area(aa, t, lw, px)
        ro.set_text(readout_text(t))
    return render


def main():
    rng = np.random.default_rng(0)
    for k, t in rng.uniform(-3, 3, size=(200, 2)):
        assert abs(f(1 + t, k) + f(1 - t, 2 - k)) < 1e-9            # (iii)
    print("    k    sayisal      formul      A(2-k)")
    for k in (0.0, 0.15, 0.3, 0.5, 0.73, 1.0, 1.27, 1.5, 1.7, 1.85, 2.0):
        num, frm = area_numeric(k), area_formula(k)
        assert abs(num - frm) < 1e-6, k
        assert abs(frm - area_formula(2 - k)) < 1e-12
        assert abs(num - area_numeric(2 - k)) < 1e-6         # simetri formulden bagimsiz
        expanded = -k ** 4 / 6 + 2 * k ** 3 / 3 - 4 * k / 3 + 4 / 3
        assert abs(frm - expanded) < 1e-12
        print(f"{k:5.2f}  {num:.6f}  {frm:.6f}  {area_formula(2 - k):.6f}")
    ks = np.linspace(0, 2, 2001)
    assert np.all(area_formula(ks) >= 0.5 - 1e-12) and np.all(area_formula(ks) <= 4 / 3 + 1e-12)

    fig = st.canvas()
    ac, aa, ro = layout(fig)
    right_column(fig)
    render = render_factory(ac, aa, ro)
    render(T_MID1 + 0.5 * (T_OUT - T_MID1))
    st.save_png(fig, OUT / "oxford-mat-2013-q3.png")

    if "--no-gif" in sys.argv:
        return
    fps = 10
    st.save_gif(fig, lambda i: render(i / fps), int(END * fps),
                OUT / "oxford-mat-2013-q3.gif", fps=fps, dpi=60)


if __name__ == "__main__":
    main()
