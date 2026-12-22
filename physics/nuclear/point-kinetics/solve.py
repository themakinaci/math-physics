"""Nokta reaktör kinetiği: gecikmiş nötronlar ve kararlılık.

Kapalı çözümün, çok gruplu kararlılığın ve ters problemin denetimi; görseller.
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from common import style as st  # noqa: E402

OUT = HERE / "output"

BETA, LIFE, LAM = 0.0065, 1.0e-4, 0.08            # β, Λ (s), λ (1/s)
LAM6 = np.array([0.0124, 0.0305, 0.111, 0.301, 1.14, 3.01])
BETA6 = np.array([0.000215, 0.001424, 0.001274, 0.002568, 0.000748, 0.000273])
TAU = 60.0


def roots(rho):
    """Λω² + (β − ρ + λΛ)ω − λρ = 0 denkleminin kökleri, büyükten küçüğe."""
    b = BETA - rho + LAM * LIFE
    s = np.sqrt(b * b + 4 * LIFE * LAM * rho)
    big = np.where(b > 0, 2 * LAM * rho / (b + s), (s - b) / (2 * LIFE))
    return big, -b / LIFE - big


def population(t, rho):
    w1, w2 = roots(rho)
    a1 = (rho / LIFE - w2) / (w1 - w2)
    return a1 * np.exp(w1 * t) + (1 - a1) * np.exp(w2 * t)


def ramp(t, tau=TAU):
    """Güç tau sürede doğrusal olarak 1'den 2'ye çıkıp sabit kalırken n, c = λΛC/β ve ρ."""
    t = np.asarray(t, float)
    s = 1 / tau
    on = (t >= 0) & (t < tau)
    n = 1 + s * np.clip(t, 0, tau)
    lag = np.where(t < tau, 1 - np.exp(-LAM * np.clip(t, 0, tau)),
                   (1 - np.exp(-LAM * tau)) * np.exp(-LAM * np.clip(t - tau, 0, None))) * s / LAM
    return n, n - lag, (BETA * lag + LIFE * s * on) / n


def system(rho, lam, beta):
    m = np.zeros((len(lam) + 1,) * 2)
    m[0, 0] = (rho - beta.sum()) / LIFE
    m[0, 1:], m[1:, 0] = lam, beta / LIFE
    m[1:, 1:] -= np.diag(lam)
    return m


def expm_state(m, t, z0):
    """Özdeğerleri gerçek ve farklı olan m için exp(m t) z0."""
    w, v = np.linalg.eig(m)
    return ((v * np.exp(w * t)) @ np.linalg.solve(v, z0)).real


def report():
    print("rho      omega1      T (s)     n(1 s)")
    for rho in (-0.005, -0.001, 0.0005, 0.001, 0.003, 0.0065, 0.008):
        w1 = float(roots(rho)[0])
        z = expm_state(system(rho, np.array([LAM]), np.array([BETA])), 1.0, np.array([1, BETA / (LAM * LIFE)]))
        n1 = float(population(1.0, rho))
        assert abs(z[0] / n1 - 1) < 1e-9
        print(f"{rho:<8g} {w1:<11.5g} {1 / w1:<9.4g} {n1:.5g}")
    rng = np.random.default_rng(3)
    for _ in range(3000):
        m = rng.integers(1, 9)
        lam, beta = 10 ** rng.uniform(-2.5, 1, m), 10 ** rng.uniform(-5, -2, m)
        rho = rng.uniform(-3, 1.5) * beta.sum()
        w = np.sort(np.linalg.eigvals(system(rho, lam, beta)))
        assert np.all(np.diff(w.real) > 0)
        z = np.sort(np.linalg.eigvals(system(0.0, lam, beta)).real)
        assert abs(z[-1]) < 1e-9 * abs(z[0]) and z[-2] < 0
        assert np.all(np.abs(w.imag) < 1e-9 * (1 + np.abs(w))) and np.sign(w.real.max()) == np.sign(rho)
        assert w.real.max() > -lam.min()
    print("3000 rastgele grup takımı: kökler gerçek, en büyüğünün işareti rho'nunki")
    h = 1e-3
    for tau in (10.0, 30.0, TAU, 300.0):
        t = np.r_[np.linspace(0.01, tau - 0.01, 2001), np.linspace(tau + 0.01, tau + 60, 2001)]
        n, c, rho = ramp(t, tau)
        (n2, c2, _), (n0, c0, _) = ramp(t + h, tau), ramp(t - h, tau)
        assert np.allclose((n2 - n0) / (2 * h), ((rho - BETA) * n + BETA * c) / LIFE, atol=1e-6)
        assert np.allclose((c2 - c0) / (2 * h), LAM * (n - c), atol=1e-6)
        tt = np.linspace(0, tau, 200001)[:-1]
        rr = ramp(tt, tau)[2]
        print(f"tau = {tau:g} s: en büyük rho = {rr.max():.6f} ({rr.max() / BETA:.3f} beta), t = {tt[rr.argmax()]:.1f} s")
    z0 = np.r_[1, BETA6 / (LAM6 * LIFE)]
    m = system(0.001, LAM6, BETA6)
    t6, n6 = 1 / np.linalg.eigvals(m).real.max(), expm_state(m, 1.0, z0)[0]
    print(f"altı grup, rho = 0.001: T = {t6:.2f} s, n(1 s) = {n6:.4f}")
    assert abs(t6 - 55.04) < 0.01 and abs(n6 - 1.2445) < 1e-4
    r = np.linspace(0.9, 1.1, 20001)
    slope = np.gradient(np.log(roots(r * BETA)[0]), r)
    assert abs(r[slope.argmax()] - 0.996) < 1e-3 and abs(slope.max() - 14.78) < 0.01
    for rho, n60, t01, per in ((-0.01, 0.03950, 128.17, -82.62), (-0.05, 0.006929, 45.64, -81.00),
                              (-0.1, 0.003394, 22.35, -80.82)):
        m = system(rho, LAM6, BETA6)
        lo, hi = 0.01, 500.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if expm_state(m, mid, z0)[0] > 0.01 else (lo, mid)
        got = expm_state(m, 60, z0)[0], lo, 1 / np.linalg.eigvals(m).real.max()
        assert np.allclose(got, (n60, t01, per), rtol=5e-4)
        print(f"durdurma rho = {rho}: n(60 s) = {got[0]:.3g}, n = 0.01: {got[1]:.1f} s, son periyot = {got[2]:.1f} s")


def ticks(ax, xs=(), ys=(), x0=0.0, y0=0.0, fs=15.0, fx=str, fy=str):
    """Eksen değerleri; x0 ve y0 yazıların veri koordinatındaki yeridir."""
    for v in xs:
        ax.text(v, y0, fx(v), color=st.MUTED, fontsize=fs, ha="center", va="top")
    for v in ys:
        ax.text(x0, v, fy(v), color=st.MUTED, fontsize=fs, ha="right", va="center")
        ax.axhline(v, color=st.FAINT, lw=0.6, ls=(0, (2, 3)))


def power10(k):
    return "1" if k == 0 else "10" + str(k).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def growth_axes(ax, fs, lw=1.0):
    """Nötron nüfusu, ρ = 0.001: bütün nötronlar ani ve gecikmişlerle."""
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.15, 4.6)
    ticks(ax, (0, 0.25, 0.5, 0.75, 1), (0, 1, 2, 3, 4), -0.012, -0.32, fs, lambda v: f"{v:g}", power10)


def period_axes(ax, fs, lw=1.0):
    """Büyüme periyodu T = 1/ω₁, ρ/β'ye göre; kesikli: iki sınır bağıntısı."""
    r = np.linspace(0.04, 1.6, 900)
    ax.set_xlim(0, 1.6)
    ax.set_ylim(-1.75, 2.7)
    ax.plot(r, -np.log10(roots(r * BETA)[0]), color=st.INK, lw=1.8 * lw)
    a, b = np.linspace(0.04, 0.9995, 900), np.linspace(1.004, 1.6, 900)
    ax.plot(a, np.log10((1 - a) / (LAM * a)), color=st.MUTED, lw=1.1 * lw, ls=(0, (4, 3)))
    ax.plot(b, np.log10(LIFE / (BETA * (b - 1))), color=st.MUTED, lw=1.1 * lw, ls=(0, (4, 3)))
    ax.axvline(1, color=st.MUTED, lw=0.9 * lw, ls=(0, (1, 2)))
    ticks(ax, (0, 0.5, 1, 1.5), (-1, 0, 1, 2), -0.02, -1.9, fs, lambda v: f"{v:g}", power10)


def figure_growth():
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "nötron nüfusu n(t), ρ = 0.001 (logaritmik)", st.SIZE_BODY, st.MUTED)
    ax = st.panel(fig, (140, 100, 800, 390))
    growth_axes(ax, fs)
    t = np.linspace(0, 1, 800)
    ax.plot(t, 10 * t / np.log(10), color=st.MUTED, lw=1.6, ls=(0, (5, 3)))
    ax.plot(t, np.log10(population(t, 0.001)), color=st.INK, lw=1.9)
    ax.text(0.60, 3.35, "bütün nötronlar ani", color=st.MUTED, fontsize=fs, ha="right")
    ax.text(0.98, 0.30, "gecikmiş nötronlarla: 1 s'de 1.198 kat", color=st.INK, fontsize=fs, ha="right")
    st.text(fig, 470, 440, "zaman (s)", st.SIZE_BODY, st.MUTED, ha="center")
    st.text(fig, 80, 488, "büyüme periyodu T (s, logaritmik)", st.SIZE_BODY, st.MUTED)
    bx = st.panel(fig, (140, 505, 800, 760))
    period_axes(bx, fs)
    for r_, dx, dy, ha in ((0.001 / BETA, 0.03, 0.22, "left"), (1.0, 0.03, 0.12, "left"), (0.008 / BETA, 0.03, 0.2, "left")):
        T = float(1 / roots(r_ * BETA)[0])
        bx.plot([r_], [np.log10(T)], "o", color=st.INK, ms=6)
        bx.text(r_ + dx, np.log10(T) + dy, f"{T:.3g} s (ρ = {r_ * BETA:.4g})", color=st.INK, fontsize=fs, ha=ha)
    st.text(fig, 470, 812, "ρ / β", st.SIZE_BODY, st.MUTED, ha="center")
    col = st.Column(fig)
    col.title("Nokta reaktör kinetiği", "Gecikmiş nötronlar ve kararlılık")
    col.step(1, "Soru", ["Kritik reaktöre sabit ρ reaktivitesi verilirse nötron", "nüfusu ne hızla değişir?"])
    col.step(2, "Model", ["β = 0.0065, Λ = 10⁻⁴ s, λ = 0.08 s⁻¹, tek öncül grubu"],
             [r"$\dot n=\frac{\rho-\beta}{\Lambda}\,n+\lambda C,\quad \dot C=\frac{\beta}{\Lambda}\,n-\lambda C$"])
    col.step(3, "Karakteristik denklem", ["C: öncüller; n, C ~ exp(ωt); T = 1/ω₁, ω₁ büyük kök:"],
             [r"$\Lambda\omega^2+(\beta-\rho+\lambda\Lambda)\,\omega-\lambda\rho=0$"])
    col.step(4, "Kararlılık", ["ρ < 0: iki kök de negatif, nüfus söner.", "ρ > 0: bir kök pozitif, nüfus büyür. Sınır ρ = 0'dır;",
                               "ρ = β'da sınır değil, hız geçişi vardır."])
    col.step(5, "Sonuç", ["ρ = 0.001'de T = 68.9 s; bütün nötronlar ani olsaydı", "0.1 s olurdu."])
    col.y += 6
    col.note("Kesikli eğriler: 0 < ρ < β için (β − ρ)/(λρ), ρ > β için Λ/(ρ − β).")
    col.note("n(0) = 1, C(0) = β/(λΛ). Akı biçimi sabit; geri besleme ve dış kaynak yok.")
    st.save_png(fig, OUT / "point-kinetics.png")


T0, T1 = -8.0, 130.0


def ramp_axes(ax, bx, fs):
    for a in (ax, bx):
        a.set_xlim(T0, T1)
        for v in (0, TAU):
            a.axvline(v, color=st.FAINT, lw=0.8, ls=(0, (1, 2)))
    ax.set_ylim(0.9, 2.12)
    ticks(ax, (), (1, 1.5, 2), T0 - 1.5, 0, fs, fy=lambda v: f"{v:g}")
    bx.set_ylim(-0.012, 0.145)
    ticks(bx, (0, 30, 60, 90, 120), (0, 0.05, 0.1), T0 - 1.5, -0.018, fs, lambda v: f"{v:g}", lambda v: f"{v:g}")


def ramp_series(n=3000):
    t = np.unique(np.r_[np.linspace(T0, T1, n), -1e-6, 0, TAU - 1e-6, TAU])
    return t, *ramp(t)


def figure_inverse():
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "güç n ve öncüllerin denge payı c = λΛC/β", st.SIZE_BODY, st.MUTED)
    ax, bx = st.panel(fig, (150, 100, 800, 410)), st.panel(fig, (150, 490, 800, 760))
    ramp_axes(ax, bx, fs)
    t, n, c, rho = ramp_series()
    ax.plot(t, n, color=st.INK, lw=1.9)
    ax.plot(t, c, color=st.MUTED, lw=1.6, ls=(0, (5, 3)))
    ax.text(36, 1.72, "n", color=st.INK, fontsize=fs * 1.1, ha="right")
    ax.text(47, 1.44, "c geriden gelir", color=st.MUTED, fontsize=fs)
    st.text(fig, 80, 470, "gereken reaktivite ρ/β", st.SIZE_BODY, st.MUTED)
    bx.plot(t, rho / BETA, color=st.INK, lw=1.9)
    k = rho.argmax()
    bx.plot([t[k]], [rho[k] / BETA], "o", color=st.INK, ms=6)
    bx.text(t[k], rho[k] / BETA + 0.005, "0.127, t = 25.8 s", color=st.INK, fontsize=fs, ha="center")
    st.text(fig, 475, 812, "zaman (s)", st.SIZE_BODY, st.MUTED, ha="center")
    col = st.Column(fig)
    col.title("Ters problem", "Nokta reaktör kinetiği: sorunun ötesi")
    col.step(1, "Soru", ["Güç 60 s'de doğrusal olarak iki katına çıkıp sabit", "kalacak. ρ(t) ne olmalı?"])
    col.step(2, "Kinetik denklemden", ["n(t) biliniyorsa ρ doğrudan bulunur:"], [r"$\rho=\beta+\Lambda\,\dot n/n-\beta\,c/n$"])
    col.step(3, "Öncüller", ["c, n'yi 1/λ = 12.5 s gecikmeyle izler:"], [r"$\dot c=\lambda\,(n-c),\quad c(0)=1$"])
    col.step(4, "Artış sırasında", ["s = 1/τ, 0 < t < τ:"])
    col.y += st.SIZE_MATH + 24
    st.text(fig, col.x0 + 30, col.y, r"$\rho=\dfrac{\beta\,(s/\lambda)(1-e^{-\lambda t})+\Lambda s}{1+st}$", st.SIZE_MATH)
    col.y += 18
    col.step(5, "Sonuç", ["ρ en büyük değerine güç hedefe varmadan ulaşır.", "Hedeften sonra öncüller dengeye gelene dek ρ,", "exp(−λt) ile söner; sonunda ρ = 0 kalır."])
    col.y += 6
    col.note("τ = 60 s, β = 0.0065, Λ = 10⁻⁴ s, λ = 0.08 s⁻¹, tek öncül grubu;")
    col.note("akı biçimi sabit, sıcaklık geri beslemesi ve dış kaynak yok.")
    st.save_png(fig, OUT / "inverse-kinetics.png")


def gif():
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "güç n ve öncüllerin denge payı c", st.SIZE_BODY, st.MUTED)
    ax, bx = st.panel(fig, (150, 100, 800, 410)), st.panel(fig, (150, 490, 800, 760))
    ramp_axes(ax, bx, fs)
    st.text(fig, 80, 470, "gereken reaktivite ρ/β", st.SIZE_BODY, st.MUTED)
    st.text(fig, 475, 812, "zaman (s)", st.SIZE_BODY, st.MUTED, ha="center")
    t, n, c, rho = ramp_series()
    l1, = ax.plot([], [], color=st.INK, lw=1.9)
    l2, = ax.plot([], [], color=st.MUTED, lw=1.6, ls=(0, (5, 3)))
    l3, = bx.plot([], [], color=st.INK, lw=1.9)
    dots = [a.plot([], [], "o", color=col_, ms=7)[0] for a, col_ in ((ax, st.INK), (ax, st.MUTED), (bx, st.INK))]
    col = st.Column(fig)
    col.title("Ters problem", "Nokta reaktör kinetiği")
    col.y += 20
    read = [st.text(fig, col.x0, col.y + 60 * (k + 1), "", 30, st.INK if k != 2 else st.MUTED) for k in range(4)]
    st.text(fig, col.x0, col.y + 330, "Güç hedefe varmadan ρ azaltılmaya başlanır;", st.SIZE_BODY, st.MUTED)
    st.text(fig, col.x0, col.y + 358, "öncüller güce geriden yetişir.", st.SIZE_BODY, st.MUTED)

    def update(i):
        now = T0 + (T1 - T0) * min(i / 109, 1)
        m = t <= now
        for ln, y in ((l1, n), (l2, c), (l3, rho / BETA)):
            ln.set_data(t[m], y[m])
        nn, cc, rr = (float(v) for v in ramp(now))
        for d, y in zip(dots, (nn, cc, rr / BETA)):
            d.set_data([now], [y])
        for tx, s in zip(read, (f"t = {now:.0f} s", f"n = {nn:.2f}", f"c = {cc:.2f}", f"ρ/β = {rr / BETA:.3f}")):
            tx.set_text(s)

    st.save_gif(fig, update, 130, OUT / "inverse-kinetics.gif", fps=12)


def main():
    report()
    figure_growth()
    figure_inverse()
    if "--no-gif" not in sys.argv:
        gif()


if __name__ == "__main__":
    main()
