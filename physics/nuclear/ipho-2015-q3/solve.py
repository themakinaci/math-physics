"""IPhO 2015, Teori 3: nükleer reaktör tasarımı.

Şıkların sayısal sonuçları, resmi çözümde olmayan ek sonuçların denetimi ve görseller.
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from common import style as st  # noqa: E402

OUT = HERE / "output"

J0 = 2.405                       # soruda verilen değer
K1, K2 = 1.021e-2, 8.787e-3
B = np.sqrt(K2 / K1)
NA, MEV, U = 6.022e23, 1.602e-13, 931.502
RHO, MW, TM, TS, LAM = 1.060e4, 0.270, 3138.0, 577.0, 3.280
E0, E1 = 2.0e6, 0.025            # eV


def fuel_pin():
    dE = (235.044 - 93.9063 - 139.905 - 1.00867) * U
    n = 0.00720 * RHO * NA / MW
    q = n * 5.400e-26 * 2.000e18 * 0.8 * dE * MEV
    return dE, n, q, np.sqrt(4 * LAM * (TM - TS) / q)


def cylinder(ratio):
    """2R/H oranı verilen durağan silindir: R, H, V."""
    p = 1 / (1 + (ratio * np.pi / (2 * J0)) ** 2)
    r, h = J0 / (B * np.sqrt(p)), np.pi / (B * np.sqrt(1 - p))
    return r, h, np.pi * r * r * h


BEST = 2 * J0 / (np.pi * np.sqrt(2))
VMIN = cylinder(BEST)[2]


def xi_and_mean(a):
    """Bir çarpışmada ln E'nin ortalama azalması ve ortalama çarpışma sayısı."""
    ln = np.log(E0 / E1)
    al = ((a - 1) / (a + 1)) ** 2
    if al == 0:
        return 1.0, ln + 1
    m = -np.log(al)
    xi = 1 - al * m / (1 - al)
    u2 = (2 - al * (m * m + 2 * m + 2)) / (1 - al)
    return xi, ln / xi + u2 / (2 * xi**2)


def histories(a, n, rng):
    """n nötronun her çarpışmadan sonraki enerjisi (eV)."""
    al = ((a - 1) / (a + 1)) ** 2
    out = []
    for _ in range(n):
        e = [E0]
        while e[-1] > E1:
            e.append(e[-1] * (al + (1 - al) * rng.random()))
        out.append(np.array(e))
    return out


def counts(a, n, rng):
    """n nötronun 2 MeV'den 0.025 eV'ye inene kadar yaptığı çarpışma sayıları."""
    al = ((a - 1) / (a + 1)) ** 2
    loss, c, live = np.zeros(n), np.zeros(n, int), np.arange(n)
    while len(live):
        loss[live] -= np.log(al + (1 - al) * rng.random(len(live)))
        c[live] += 1
        live = live[loss[live] < np.log(E0 / E1)]
    return c


def report():
    dE, n, q, au = fuel_pin()
    r, h, v = cylinder(BEST)
    fn = int(np.pi * r * r / 0.286**2)
    m = fn * np.pi * 3.617e-2**2 * h * RHO
    print(f"dE = {dE:.3f} MeV, N = {n:.4g} 1/m3, Q = {q:.4g} W/m3, a_u = {au:.4g} m")
    print(f"f_l = {1 - (19 / 21)**2:.4f}")
    print(f"R = {r:.4f} m, H = {h:.4f} m, V = {v:.2f} m3, Fn = {fn}, M = {m:.4g} kg")
    print(f"birim uzunlukta en büyük güç = {4 * np.pi * LAM * (TM - TS) / 1e3:.1f} kW/m")
    for got, ref in ((dE, 208.684), (n, 1.7022e26), (q, 4.9168e8), (au, 8.2667e-3),
                     (r, 3.17507), (h, 5.86547), (m, 9.8893e4)):
        assert abs(got / ref - 1) < 2e-5, (got, ref)
    assert fn == 387
    x = np.geomspace(0.05, 20, 20001)
    rx, hx, vx = cylinder(x)
    assert np.allclose(K1 * ((J0 / rx) ** 2 + (np.pi / hx) ** 2), K2, rtol=1e-12)
    assert vx.min() >= VMIN * (1 - 1e-12)
    rng = np.random.default_rng(20)
    for a in (1, 2, 12, 20):
        c = counts(a, 400_000, rng)
        mean, se = c.mean(), c.std() / np.sqrt(len(c))
        print(f"A = {a}: formül {xi_and_mean(a)[1]:.2f}, benzetim {mean:.2f} ± {se:.3f}")
        assert abs(mean - xi_and_mean(a)[1]) < 4 * se


def tall_math(col, s):
    """Kesirli formül: üstte ve altta fazladan boşluk bırakır."""
    col.y += st.SIZE_MATH + 28
    st.text(col.fig, col.x0 + 30, col.y, s, st.SIZE_MATH)
    col.y += 16


def draw_cylinder(ax, xc, base, r, h, color, lw):
    t = np.linspace(0, 2 * np.pi, 200)
    k = 0.22
    up, down = t[t <= np.pi], t[t >= np.pi]
    ax.fill(np.r_[xc + r * np.cos(up), xc + r * np.cos(down)],
            np.r_[base + h + k * r * np.sin(up), base + k * r * np.sin(down)], color=st.FAINT, alpha=0.22, lw=0)
    ax.plot(xc + r * np.cos(t), base + h + k * r * np.sin(t), color=color, lw=lw)
    lo = t >= np.pi
    ax.plot(xc + r * np.cos(t[lo]), base + k * r * np.sin(t[lo]), color=color, lw=lw)
    ax.plot(xc + r * np.cos(t[~lo]), base + k * r * np.sin(t[~lo]), color=st.FAINT, lw=0.8, ls=(0, (3, 3)))
    for s in (-1, 1):
        ax.plot([xc + s * r] * 2, [base, base + h], color=color, lw=lw)


SHAPES = (0.5, BEST, 2.5)


def curve_panel(fig):
    """Hacmin en küçük hacme oranı, 2R/H'ye göre."""
    fs = st.pt(16)
    bx = st.panel(fig, (130, 530, 800, 770))
    s = np.geomspace(0.35, 3.5, 600)
    bx.set_xscale("log")
    bx.set_xlim(0.35, 3.5)
    bx.set_ylim(0.96, 1.72)
    bx.minorticks_off()
    bx.set_xticks([])
    bx.plot(s, cylinder(s)[2] / VMIN, color=st.INK, lw=1.6)
    for y in (1.0, 1.2, 1.4, 1.6):
        bx.axhline(y, color=st.FAINT, lw=0.6, ls=(0, (2, 3)))
        bx.text(0.342, y, f"{y:.1f}", color=st.MUTED, fontsize=fs * 1.0, ha="right", va="center")
    for v in (0.5, 1, 2, 3):
        bx.text(v, 0.935, f"{v:g}", color=st.MUTED, fontsize=fs * 1.0, ha="center", va="top")
    bx.text(BEST, 1.045, "2R/H = 1.083", color=st.INK, fontsize=fs * 1.02, ha="center", va="bottom")
    st.text(fig, 130, 522, r"$V/V_{\min}$", st.SIZE_BODY, st.MUTED)
    st.text(fig, 465, 818, "çap / yükseklik, 2R/H (logaritmik)", st.SIZE_BODY, st.MUTED, ha="center")
    return bx


def shape_column(fig):
    col = st.Column(fig)
    col.title("Nükleer reaktör tasarımı", "IPhO 2015, Teori 3")
    col.step(1, "Soru", ["Durağan durumdaki silindirik reaktörde, sabit hacimde", "nötron kaçağı en az olacak biçimde R ve H nedir?"])
    col.step(2, "Durağan durum: kaçak = fazla üretim", ["k₁ = 1.021 × 10⁻² m, k₂ = 8.787 × 10⁻³ m⁻¹"],
             [r"$k_1\left[(2.405/R)^2+(\pi/H)^2\right]=k_2$"])
    col.step(3, "En az kaçak", ["Sabit hacimde türev sıfırlanır:"],
             [r"$(2.405/R)^2=2\,(\pi/H)^2$", r"$R=3.175\ \mathrm{m},\quad H=5.865\ \mathrm{m}$"])
    col.step(4, "Sorunun ötesi", ["p = (2.405/R)² k₁/k₂: yarıçap yönündeki kaçak payı, 0 < p < 1"])
    tall_math(col, r"$V/V_{\min}=\dfrac{2}{3\sqrt{3}\,p\,\sqrt{1-p}}\ \geq\ 1$")
    col.step(5, "Sonuç", ["Eğri k₁ ve k₂'den bağımsız. 2R/H oranı 0.82 ile 1.41", "arasındayken fazla hacim %5'i aşmaz."])
    col.note("Model: çıplak, homojen silindir. p'yi 2R/H oranı belirler.")


def figure_shape():
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "aynı k₁ ve k₂ ile durağan durumda çalışabilen üç silindir, aynı ölçekte", st.SIZE_BODY, st.MUTED)
    box = (80, 100, 800, 470)
    ax = st.panel(fig, box)
    px = 24.0
    ax.set_xlim(0, 720 / px)
    ax.set_ylim(-3.3, 370 / px - 3.3)
    x = 0.8
    for s in SHAPES:
        r, h, v = cylinder(s)
        best = s == BEST
        draw_cylinder(ax, x + r, 0, r, h, st.INK if best else st.MUTED, 1.8 if best else 1.1)
        ax.text(x + r, -1.8, (f"R = {r:.3f}, H = {h:.3f} m" if best else f"R = {r:.2f}, H = {h:.2f} m"), color=st.INK if best else st.MUTED,
                fontsize=fs * 1.02, ha="center", va="center")
        ax.text(x + r, -2.7, f"V = {v:.0f} m³", color=st.INK if best else st.MUTED,
                fontsize=fs * 1.02, ha="center", va="center")
        x += 2 * r + 2.6
    bx = curve_panel(fig)
    for v in SHAPES:
        bx.plot([v], [cylinder(v)[2] / VMIN], "o", color=st.INK, ms=6)
    shape_column(fig)
    st.save_png(fig, OUT / "ipho-2015-q3.png")


def path(q):
    """0 ile 1 arasında ilerleyen q için 2R/H: 0.5'ten 2.5'e, sonra en iyi orana."""
    ease = lambda u: u * u * (3 - 2 * u)  # noqa: E731
    if q < 0.65:
        return 0.5 * 5 ** ease(q / 0.65)
    return 2.5 * (BEST / 2.5) ** ease((q - 0.65) / 0.35)


def gif():
    fig = st.canvas()
    fs = st.pt(18)
    st.text(fig, 80, 74, "k₁ ve k₂ sabit; her anda durağan durum koşulu sağlanır", st.SIZE_BODY, st.MUTED)
    ax = st.panel(fig, (80, 100, 800, 490))
    bx = curve_panel(fig)
    dot, = bx.plot([], [], "o", color=st.INK, ms=9)
    shape_column(fig)
    moving, hold = 80, 25

    def update(i):
        s = path(min(i / (moving - 1), 1.0))
        r, h, v = cylinder(s)
        ax.clear()
        ax.axis("off")
        ax.set_xlim(-13.85, 13.85)
        ax.set_ylim(-3.2, 11.8)
        draw_cylinder(ax, -4, 0, r, h, st.INK, 1.8)
        for k, t in enumerate((f"2R/H = {s:.2f}", f"R = {r:.2f} m", f"H = {h:.2f} m", f"V = {v:.0f} m³")):
            ax.text(4.5, 7.4 - 1.5 * k, t, color=st.INK if k in (0, 3) else st.MUTED, fontsize=fs, va="center")
        dot.set_data([s], [v / VMIN])

    st.save_gif(fig, update, moving + hold, OUT / "ipho-2015-q3.gif", fps=12)


TARGETS = ((1, "hidrojen, A = 1"), (2, "döteryum, A = 2"), (12, "karbon, A = 12"), (20, "sorudaki D₂O, A = 20"))


def figure_slowing():
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "nötron enerjisi (logaritmik), her hedef için 12 nötron", st.SIZE_BODY, st.MUTED)
    rng = np.random.default_rng(7)
    for i, (a, name) in enumerate(TARGETS):
        y0 = 100 + i * 170
        ax = st.panel(fig, (165, y0, 800, y0 + 138))
        ax.set_xlim(0, 215)
        ax.set_ylim(np.log10(E1) - 0.5, np.log10(E0) + 0.4)
        for e in histories(a, 12, rng):
            ax.step(np.arange(len(e)), np.log10(e), where="post", color=st.INK, lw=0.7, alpha=0.65)
        ax.axhline(np.log10(E1), color=st.MUTED, lw=0.9, ls=(0, (4, 3)))
        m = xi_and_mean(a)[1]
        ax.axvline(m, color=st.MUTED, lw=0.9, ls=(0, (1, 2)))
        right = m > 150
        ax.text(m + (-4 if right else 4), np.log10(E0), f"ortalama {m:.1f}", color=st.INK, fontsize=fs * 1.02,
                ha="right" if right else "left", va="center")
        ax.text(m - 4 if right else 212, np.log10(E0) - (1.5 if right else 0), name, color=st.MUTED, fontsize=fs * 1.02, ha="right", va="center")
        ax.text(-3, np.log10(E0), "2 MeV", color=st.MUTED, fontsize=fs * 1.0, ha="right", va="center")
        ax.text(-3, np.log10(E1), "0.025 eV", color=st.MUTED, fontsize=fs * 1.0, ha="right", va="center")
        if i == 3:
            for v in (0, 50, 100, 150, 200):
                ax.text(v, np.log10(E1) - 0.75, f"{v}", color=st.MUTED, fontsize=fs * 1.0, ha="center", va="top")
    st.text(fig, 482, 808, "çarpışma sayısı (geçen süre değil)", st.SIZE_BODY, st.MUTED, ha="center")
    col = st.Column(fig)
    col.title("Nötronun yavaşlatılması", "IPhO 2015, Teori 3: sorunun ötesi")
    col.step(1, "Tek çarpışma", ["θ kütle merkezi çerçevesinde, α = [(A − 1)/(A + 1)]²:"],
             [r"$E_a/E_b=\frac{1}{2}\,[(1+\alpha)+(1-\alpha)\cos\theta]$"])
    col.step(2, "Ortalama logaritmik azalma", ["u, çarpışma başına ln E azalması (A = 1 için ξ = 1):"])
    tall_math(col, r"$\xi=\langle u\rangle=1+\dfrac{\alpha\,\ln\alpha}{1-\alpha}$")
    col.step(3, "Ortalama çarpışma sayısı", ["L = ln(2 MeV / 0.025 eV) = 18.2 için:"])
    tall_math(col, r"$\langle n\rangle\approx\dfrac{L}{\xi}+\dfrac{\langle u^2\rangle}{2\,\xi^2}$")
    col.step(4, "Sonuç", ["Soru D₂O'yu 20 u'luk tek parça sayar: 189 çarpışma.", "Hızlı nötron tek tek çekirdeklerle çarpışır;",
                          "yalnızca döteryum olsaydı ortalama 26 yeterdi."])
    col.y += 8
    col.note("Model: kütle merkezi çerçevesinde izotrop saçılma; soğurulma,")
    col.note("ısıl hareket ve kimyasal bağ yok.")
    st.save_png(fig, OUT / "slowing-down.png")


def main():
    report()
    figure_shape()
    figure_slowing()
    if "--no-gif" not in sys.argv:
        gif()


if __name__ == "__main__":
    main()
