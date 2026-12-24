"""Sıcaklık geri beslemesi: reaktör gücünü kendisi nasıl sınırlar?

Nokta kinetiği, yakıt sıcaklığı ve Doppler geri beslemesi; denge, kararlılık,
salınım koşulu ve Nordheim–Fuchs darbesinin denetimi; görseller.
"""

import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from common import style as st  # noqa: E402

OUT = HERE / "output"

BETA, LIFE, LAM = 0.0065, 1.0e-4, 0.08     # β, Λ (s), λ (1/s)
ALPHA, RHO0 = 3.0e-5, 1.0e-3               # Doppler katsayısının büyüklüğü (1/K), verilen reaktivite
Q0, T_W, C = 20e3, 573.15, 273.15          # doğrusal güç (W/m), su sıcaklığı (K), °C farkı

# Yakıt çubuğu (fuel-rod-thermal-stress-fea ile aynı veri)
RF, RCI, RCO = 4.0e-3, 4.084e-3, 4.694e-3  # pelet, kılıf içi, kılıf dışı yarıçapı (m)
H_GAP, H_W, RHO_F = 5700.0, 34000.0, 0.95 * 10963


def k_uo2(T):
    t = T / 1000
    return 100 / (7.5408 + 17.692 * t + 3.6142 * t**2) + 6400 / t**2.5 * np.exp(-16.35 / t)


def c_uo2(T):
    """Fink (2000), J/(kg K)."""
    t = T / 1000
    return (52.1743 + 87.951 * t - 84.2411 * t**2 + 31.542 * t**3 - 2.6334 * t**4 - 0.71391 / t**2) / 0.27003


def surface(q):
    """Sudan pelet yüzeyine durağan sıcaklık."""
    t_co = T_W + q / (2 * np.pi * RCO * H_W)

    def kz_int(T):
        return 7.511 * T + 1.044e-2 * T**2 - 1.45e-5 / 3 * T**3 + 7.668e-9 / 4 * T**4

    need = kz_int(t_co) + q * np.log(RCO / RCI) / (2 * np.pi)
    t_ci = brentq(lambda T: kz_int(T) - need, t_co - 1, t_co + 500)
    return t_ci + q / (2 * np.pi * RF * H_GAP)


_T = np.linspace(500, 3000, 50001)
_I = cumulative_trapezoid(k_uo2(_T), _T, initial=0)
_S = np.linspace(0, 1, 2001)               # (r/R)²: hacim ortalaması düz ortalamadır


def pellet(q):
    """Durağan pelet: hacim ortalaması ve merkez sıcaklığı (K)."""
    T = np.interp(np.interp(surface(q), _T, _I) + q / (4 * np.pi) * (1 - _S), _I, _T)
    return np.trapezoid(T, _S), T[0]


QS = np.linspace(0, 48e3, 385)
TS = np.array([pellet(q)[0] for q in QS])
T0 = pellet(Q0)[0]
MASS = RHO_F * np.pi * RF**2               # kg/m


def heat_out(T):
    return np.interp(T, TS, QS)


def linear(n=1.0):
    """Dengedeki R, K, τ ve a = αK."""
    q = n * Q0
    R = (pellet(1.001 * q)[0] - pellet(0.999 * q)[0]) / (0.002 * q)
    return R, q * R, MASS * c_uo2(pellet(q)[0]) * R, ALPHA * q * R


def poles(tau, a, life=LIFE):
    """Λτs³ + [Λ + (β + Λλ)τ]s² + (β + Λλ + a)s + aλ = 0."""
    b = BETA + life * LAM
    return np.roots([life * tau, life + b * tau, b + a, a * LAM])


def run(rho0, t_end, y0=None, t_ref=T0, feedback=True, life=LIFE, step=None):
    """n, c = λΛC/β ve T için doğrusal olmayan denklemler."""
    def f(t, y):
        n, c, T = y
        rho = rho0 - (ALPHA * (T - t_ref) if feedback else 0)
        return [((rho - BETA) * n + BETA * c) / life, LAM * (n - c),
                (Q0 * n - heat_out(T)) / (MASS * c_uo2(T))]
    return solve_ivp(f, (0, t_end), y0 or [1, 1, t_ref], method="Radau", rtol=1e-9, atol=1e-12,
                     dense_output=True, max_step=step or t_end / 300).sol


def settle(rho0):
    T = T0 + rho0 / ALPHA
    q = brentq(lambda q: pellet(q)[0] - T, 1, 48e3)
    return T, q / Q0, pellet(q)[1]


def pulse(ratio, life, widths=3):
    """Sıfır güçten ρ₀ = ratio·β: formül ve sayısal tepe, ısınma."""
    rho_p = (ratio - 1) * BETA
    kappa = Q0 / (MASS * c_uo2(T_W))
    width = 3.53 * life / rho_p
    t_end = 40 * life / rho_p
    sol = run(ratio * BETA, t_end, [1e-6, 1e-6, T_W], T_W, life=life, step=width / 20)
    t = np.linspace(0, t_end, 200001)
    n, _, T = sol(t)
    k = n.argmax()
    half = t[n > n[k] / 2]
    after = sol(t[k] + widths * (half[-1] - half[0]))[2] - T_W
    return (rho_p**2 / (2 * life * ALPHA * kappa), 2 * rho_p / ALPHA, n[k], after, t, n, T, t[k])


def step_modes(tau, a, life=LIFE):
    """Küçük ρ₀ basamağına yanıt (n − 1)/(n∞ − 1) = 1 + Σ wᵢ exp(sᵢt): kökler ve ağırlıklar."""
    s = np.sort_complex(poles(tau, a, life))
    b = BETA + life * LAM
    dp = np.polyval(np.polyder([life * tau, life + b * tau, b + a, a * LAM]), s)
    return s, a * (s + LAM) * (1 + s * tau) / (s * dp)


def details():
    """README'deki öteki sayılar."""
    print("q' (kW/m): ortalama / merkez T (C)")
    for q in range(0, 31, 5):
        m, c = pellet(q * 1e3)
        print(f"  {q:<3d} {m - C:.1f} / {c - C:.1f}")
    for life in (LIFE, 2e-5):
        sol = run(RHO0, 20, life=life, step=0.02)
        t1, t2 = np.linspace(0, 0.5, 50001), np.linspace(2, 20, 18001)
        n1, n2 = sol(t1)[0], sol(t2)[0]
        s = np.sort(poles(*linear()[2:], life).real)
        print(f"Lambda = {life:g} s: tepe {n1.max():.4f} (t = {t1[n1.argmax()]:.3f} s), yerel en kucuk {n2.min():.4f}"
              f" (t = {t2[n2.argmin()]:.1f} s), s1 = {s[0]:.1f}")
    sol = run(RHO0, 60)
    print("t (s)   n        oncul denk gucu  T (C)    rho")
    for t in (0, 0.08, 0.1, 1, 6, 30, 60):
        n, c, T = sol(t)
        print(f"{t:<7g} {n:<8.4f} {c:<16.4f} {T - C:<8.1f} {RHO0 - ALPHA * (T - T0):.6f}")
    _, _, tau, a0 = linear()
    t = np.linspace(0, 60, 600001)
    print("a/beta   1/|s3| (s)  agirlik  %5'e varis (s)  %2'ye varis (s)")
    for u in (a0 / BETA, 10, 50):
        s, w = step_modes(tau, u * BETA)
        d = np.abs((w[:, None] * np.exp(s[:, None] * t)).sum(0).real)
        print(f"{u:<8.3g} {-1 / s[-1].real:<11.2f} {abs(w[-1]):<8.4f} {t[d > 0.05][-1]:<15.2f} {t[d > 0.02][-1]:.2f}")
    for life in (LIFE, 2e-5):
        us = np.linspace(5, 400, 39501)
        osc = np.array([abs(poles(tau, u * BETA, life).imag).max() > 1e-9 for u in us])
        print(f"Lambda = {life:g} s: ikinci salinim esigi u = {us[osc.argmax()]:.1f}, beta tau/(4 Lambda) = {BETA * tau / (4 * life):.1f}")
    for al in (2.34e-5, 3.78e-5):
        dT = RHO0 / al
        n = brentq(lambda n: pellet(n * Q0)[0] - T0 - dT, 0.5, 2)
        s = poles(tau, al * linear()[1])
        print(f"alpha = {al:g}: dT = {dT:.1f} K, n_son = {n:.3f}, kokler gercek: {bool(abs(s.imag).max() == 0)}")
    print(f"power defect: {ALPHA * (T0 - T_W):.4f} = {ALPHA * (T0 - T_W) / BETA:.2f} beta")
    for ratio in (1.2, 1.5):
        T = T_W + ratio * BETA / ALPHA
        print(f"darbe sonrasi denge, {ratio} beta: {T - C:.0f} C; 5 genislik sonra isinma {pulse(ratio, 1e-4, 5)[3]:.1f} K")


def report():
    print(f"T0 = {T0 - C:.2f} C, m'c = {MASS * c_uo2(T0):.1f} J/(m K)")
    assert abs(T0 - C - 695.52) < 0.02
    for n in (1.0, settle(RHO0)[1]):
        R, K, tau, a = linear(n)
        s = np.sort(poles(tau, a).real)
        print(f"n = {n:.4f}: R = {R:.5f}, K = {K:.1f} K, tau = {tau:.3f} s, a/beta = {a / BETA:.3f}, kokler {np.round(s, 4)}")
    print("rho0      dT (K)   n_son    merkez (C)")
    for r, n_ in ((-0.001, 0.9274), (0.0005, 1.0356), (0.001, 1.0708), (0.003, 1.2073)):
        T, n, tc = settle(r)
        assert abs(n - n_) < 1e-4
        print(f"{r:<9g} {T - T0:<8.1f} {n:<8.4f} {tc - C:.1f}")
    sol = run(RHO0, 400)
    assert abs(sol(400)[0] - settle(RHO0)[1]) < 1e-5 and abs(sol(400)[2] - T0 - RHO0 / ALPHA) < 1e-3
    print(f"geri beslemesiz n(60 s) = {run(RHO0, 60, feedback=False)(60)[0]:.3f}, geri beslemeyle {sol(60)[0]:.4f}")

    rng = np.random.default_rng(5)
    for _ in range(5000):                  # Bölüm 9.1: her grup sayısında kararlı
        m = rng.integers(1, 9)
        lam, beta = 10 ** rng.uniform(-2.5, 1, m), 10 ** rng.uniform(-4.5, -2, m)
        life, tau, a = 10 ** rng.uniform(-7, -2), 10 ** rng.uniform(-2, 3), 10 ** rng.uniform(-6, 2)
        A = np.zeros((m + 2, m + 2))
        A[0, 0], A[0, 1:-1], A[0, -1] = -beta.sum() / life, beta / life, -a / life
        A[1:-1, 0], A[-1, 0], A[-1, -1] = lam, 1 / tau, -1 / tau
        A[range(1, m + 1), range(1, m + 1)] = -lam
        assert np.linalg.eigvals(A).real.max() < 0
        A[0, -1] *= -1                     # pozitif geri besleme: her zaman kararsız
        assert np.linalg.eigvals(A).real.max() > 0
    print("5000 rastgele grup takımı: negatif geri beslemede hepsi kararlı, pozitifte hepsi kararsız")
    for _ in range(20000):                 # Bölüm 9.3: salınım koşulu
        th, u = 10 ** rng.uniform(-2, 2), 10 ** rng.uniform(-3, 3)
        osc = abs(np.roots([th, 1 + u, u]).imag).max() > 0
        assert osc == (th > 1 and abs(np.sqrt(u) - np.sqrt(th)) < np.sqrt(max(th - 1, 0)))
    print("salınım koşulu 20000 noktada doğrulandı")
    for life, ratio, n_, d_ in ((1e-4, 1.2, 2.42, 91.7), (1e-4, 1.5, 13.92, 206.4), (2e-5, 1.2, 11.02, 87.2), (2e-5, 1.5, 68.05, 213.1)):
        p = pulse(ratio, life)
        assert abs(p[2] / n_ - 1) < 5e-3 and abs(p[3] - d_) < 0.3
        print(f"darbe Lambda = {life:g} s, {ratio} beta: n_max {p[0]:.2f} / {p[2]:.2f}, isinma {p[1]:.1f} / {p[3]:.1f} K")


def ticks(ax, xs=(), ys=(), x0=0.0, y0=0.0, fs=15.0, fx="{:g}".format, fy="{:g}".format):
    for v in xs:
        ax.text(v, y0, fx(v), color=st.MUTED, fontsize=fs, ha="center", va="top")
    for v in ys:
        ax.text(x0, v, fy(v), color=st.MUTED, fontsize=fs, ha="right", va="center")
        ax.axhline(v, color=st.FAINT, lw=0.6, ls=(0, (2, 3)))


TA, TB = -4.0, 60.0


def series(n=6000):
    t = np.unique(np.r_[np.linspace(TA, TB, n), np.linspace(0, 1, 800)])
    p = np.clip(t, 0, None)
    on, off = run(RHO0, TB)(p), run(RHO0, TB, feedback=False)(p)
    return t, on, off


def time_axes(ax, bx, fs):
    for a in (ax, bx):
        a.set_xlim(TA, TB)
        a.axvline(0, color=st.FAINT, lw=0.8, ls=(0, (1, 2)))
    ax.set_ylim(0.96, 1.42)
    ticks(ax, (), (1, 1.1, 1.2, 1.3, 1.4), TA - 0.8, 0, fs)
    bx.set_ylim(690, 733)
    ticks(bx, (0, 15, 30, 45, 60), (700, 710, 720, 730), TA - 0.8, 688, fs)


def labels(fig):
    st.text(fig, 80, 74, "güç n (başlangıç değerine oranla)", st.SIZE_BODY, st.MUTED)
    st.text(fig, 80, 470, "yakıtın ortalama sıcaklığı (°C)", st.SIZE_BODY, st.MUTED)
    st.text(fig, 475, 812, "zaman (s)", st.SIZE_BODY, st.MUTED, ha="center")


def figure_feedback():
    fig = st.canvas()
    fs = st.pt(16)
    labels(fig)
    ax, bx = st.panel(fig, (150, 100, 800, 410)), st.panel(fig, (150, 490, 800, 760))
    time_axes(ax, bx, fs)
    t, on, off = series()
    m = off[0] < 1.415
    ax.plot(t[m], off[0][m], color=st.MUTED, lw=1.6, ls=(0, (5, 3)))
    ax.plot(t, on[0], color=st.INK, lw=1.9)
    ax.text(13.5, 1.335, "geri besleme yok: 60 s'de 2.82", color=st.MUTED, fontsize=fs)
    k = on[0].argmax()
    ax.plot([t[k]], [on[0][k]], "o", color=st.INK, ms=6)
    ax.text(1.6, on[0][k], "en büyük: 1.174", color=st.INK, fontsize=fs, va="center")
    ax.text(TB, 1.083, "geri beslemeyle, denge: 1.071", color=st.INK, fontsize=fs, ha="right")
    bx.axhline(T0 + RHO0 / ALPHA - C, color=st.MUTED, lw=1.1, ls=(0, (4, 3)))
    bx.plot(t, on[2] - C, color=st.INK, lw=1.9)
    bx.text(TB, 724.2, "denge: 728.9 °C (+33.3 K)", color=st.INK, fontsize=fs, ha="right", va="top")
    col = st.Column(fig)
    col.title("Sıcaklık geri beslemesi", "Reaktör gücünü kendisi nasıl sınırlar?")
    col.step(1, "Soru", ["20 kW/m'de kritik reaktöre ρ₀ = 0.001 verilirse güç", "nerede durur?"])
    col.step(2, "Geri besleme", ["Isınan yakıtta U-238 daha çok nötron yutar (Doppler):"],
             [r"$\rho=\rho_0-\alpha\,(T-T_0)$"])
    col.step(3, "Yakıtın ısınması", ["Q(T): yakıttan suya geçen ısı, yakıt çubuğu çözümünden"],
             [r"$m'c\,\dot T=q'_0\,n-Q(T)$"])
    col.step(4, "Denge", ["Sabit güç için ρ = 0 gerekir:"], [r"$T_\infty-T_0=\rho_0/\alpha=33.3\ \mathrm{K}$"])
    col.step(5, "Sonuç", ["Güç %17 sıçrar, yakıt ısınınca geri çekilir ve %7", "artışta durur. Denge kararlıdır, salınım yoktur."])
    col.y += 6
    col.note("β = 0.0065, Λ = 10⁻⁴ s, λ = 0.08 s⁻¹, α = 3×10⁻⁵ K⁻¹; su 300 °C'de sabit,")
    col.note("tek öncül grubu, taze yakıt; moderatör geri beslemesi yok.")
    st.save_png(fig, OUT / "temperature-feedback.png")


def figure_stability():
    """θ = λτ, u = a/β düzleminde salınım bölgesi ve üç örnek yanıt."""
    fig = st.canvas()
    fs = st.pt(16)
    st.text(fig, 80, 74, "geri besleme gücü u = αK/β (logaritmik), Λ → 0 sınırı", st.SIZE_BODY, st.MUTED)
    ax = st.panel(fig, (140, 100, 800, 440))
    ax.set_xlim(-1, 1.5)
    ax.set_ylim(-1.5, 2.2)
    th = np.logspace(0, 1.5, 1500)
    lo, hi = 2 * np.log10(np.sqrt(th) - np.sqrt(th - 1)), 2 * np.log10(np.sqrt(th) + np.sqrt(th - 1))
    x = np.log10(th)
    ax.fill_between(x, np.maximum(lo, -1.5), hi, color=st.INK, alpha=0.16, lw=0)
    ax.plot(x[lo > -1.5], lo[lo > -1.5], color=st.INK, lw=1.8)
    ax.plot(x, hi, color=st.INK, lw=1.8)
    ax.axvline(0, color=st.MUTED, lw=1.0, ls=(0, (4, 3)))
    ticks(ax, (-1, 0, 1), (-1, 0, 1, 2), -1.03, -1.62, fs, lambda v: f"{10.0 ** v:g}", lambda v: f"{10.0 ** v:g}")
    _, _, tau, a = linear()
    u = a / BETA
    pts = [(LAM * tau, "A"), (2.0, "B"), (6.0, "C")]
    for t_, name in pts:
        ax.plot([np.log10(t_)], [np.log10(u)], "o", color=st.INK, ms=7)
        ax.text(np.log10(t_), np.log10(u) + 0.16, name, color=st.INK, fontsize=fs, ha="center")
    ax.text(-0.95, 1.72, "salınımsız", color=st.MUTED, fontsize=fs)
    ax.text(1.46, -0.55, "sönen salınım", color=st.INK, fontsize=fs, ha="right")
    st.text(fig, 470, 486, "θ = λτ : yakıtın ısıl zaman sabiti / öncüllerin ömrü (logaritmik)", st.SIZE_BODY, st.MUTED, ha="center")
    st.text(fig, 80, 530, "küçük ρ₀ basamağına yanıt: (n − 1)/(n∞ − 1)", st.SIZE_BODY, st.MUTED)
    bx = st.panel(fig, (140, 550, 800, 770))
    bx.set_xlim(0, 200)
    bx.set_ylim(0, 3.7)
    ticks(bx, (0, 50, 100, 150, 200), (0, 1, 2, 3), -2.5, -0.13, fs)
    t = np.linspace(0, 200, 4000)
    for (t_, name), ls, c in zip(pts, ("-", (0, (5, 3)), (0, (1, 1.6))), (st.INK, st.MUTED, st.INK)):
        s, w = step_modes(t_ / LAM, a)
        bx.plot(t, 1 + (w[:, None] * np.exp(s[:, None] * t)).sum(0).real, color=c, lw=1.8, ls=ls)
    bx.text(6, 0.42, "A", color=st.INK, fontsize=fs)
    bx.text(22, 1.62, "B", color=st.MUTED, fontsize=fs)
    bx.text(47, 2.35, "C", color=st.INK, fontsize=fs)
    st.text(fig, 470, 822, "zaman (s)", st.SIZE_BODY, st.MUTED, ha="center")
    col = st.Column(fig)
    col.title("Kararlılık ve salınım", "Sıcaklık geri beslemesi: sorunun ötesi")
    col.step(1, "Küçük sapmalar", ["K = q′₀R, R = dT/dq′, τ = m′cR, a = αK:"],
             [r"$s\left(\Lambda+\frac{\beta}{s+\lambda}\right)(1+\tau s)=-a$"])
    col.step(2, "Kararlılık", ["Re s ≥ 0 iken sol yan, s gerçekse negatif olamaz;", "değilse sanal kısmı sıfırdan farklıdır. −a olamaz:",
                               "a > 0 iken denge her zaman kararlıdır. Sonuç her", "öncül grubu sayısı için geçerlidir."])
    col.step(3, "Salınım", ["Λ → 0, u = a/β, θ = λτ ile kökler ancak"], [r"$(1+u)^2<4\,\theta\,u$"])
    col.y += 27
    st.text(fig, col.x0 + 30, col.y, "iken karmaşıktır. (1 + u)² ≥ 4u olduğundan θ > 1 gerekir.", st.SIZE_BODY, st.MUTED)
    col.step(4, "Sonuç", ["Bu yaklaşımda salınım için τ > 1/λ = 12.5 s gerekir.", "İncelenen yakıt çubuğunda (A) τ = 3.8 s'dir."])
    col.y += 6
    col.note("B ve C'de yalnız τ değiştirildi (25 s ve 75 s), u = 2.15 aynı kaldı.")
    col.note("Yanıt eğrileri Λ = 10⁻⁴ s ile. Sonlu Λ'da u ≈ βτ/(4Λ) üstünde hızlı")
    col.note("sönen ikinci bir salınım bölgesi vardır; haritada gösterilmez.")
    st.save_png(fig, OUT / "stability-map.png")


def figure_pulse():
    fig = st.canvas()
    fs = st.pt(16)
    ratio, life = 1.5, 2e-5
    nf, dT, n_max, after, t, n, T, tp = pulse(ratio, life)
    ms = (t - tp) * 1e3
    rho_p = (ratio - 1) * BETA
    y = np.linspace(-60, 100, 3000)
    ideal = nf / np.cosh(rho_p * y / 1e3 / (2 * life)) ** 2
    ideal_T = rho_p / ALPHA * (1 + np.tanh(rho_p * y / 1e3 / (2 * life)))
    st.text(fig, 80, 74, "güç n (20 kW/m'ye oranla)", st.SIZE_BODY, st.MUTED)
    st.text(fig, 80, 470, "yakıtın ısınması T − 300 °C (K)", st.SIZE_BODY, st.MUTED)
    st.text(fig, 475, 812, "tepeden itibaren zaman (ms)", st.SIZE_BODY, st.MUTED, ha="center")
    ax, bx = st.panel(fig, (150, 100, 800, 410)), st.panel(fig, (150, 490, 800, 760))
    for a in (ax, bx):
        a.set_xlim(-60, 100)
        a.axvline(0, color=st.FAINT, lw=0.8, ls=(0, (1, 2)))
    ax.set_ylim(-3, 76)
    ticks(ax, (), (0, 20, 40, 60), -62, 0, fs)
    bx.set_ylim(-8, 245)
    ticks(bx, (-50, 0, 50, 100), (0, 50, 100, 150, 200), -62, -20, fs)
    m = (ms > -60) & (ms < 100)
    for a, z, w in ((ax, n, ideal), (bx, T - T_W, ideal_T)):
        a.plot(ms[m], z[m], color=st.INK, lw=1.9)
        a.plot(y, w, color=st.MUTED, lw=1.5, ls=(0, (5, 3)))
    ax.text(14, 60, f"tepe {n_max:.0f}, formül {nf:.0f}", color=st.INK, fontsize=fs)
    bx.text(98, 226, "formül: 2(ρ₀ − β)/α = 217 K", color=st.MUTED, fontsize=fs, ha="right")
    bx.text(98, 184, "sayısal", color=st.INK, fontsize=fs, ha="right")
    col = st.Column(fig)
    col.title("Kendini söndüren darbe", "Ani kritikliğin üstü: Nordheim–Fuchs modeli")
    col.step(1, "Soru", ["Sıfır güçte, 300 °C'deki reaktöre ρ₀ = 1.5β verilirse", "ne olur?"])
    col.step(2, "Hızlı süreç", ["Öncüller ve ısı kaybı atılır; z = T − 300 °C, ρₚ = ρ₀ − β:"],
             [r"$\dot n=\frac{\rho_p-\alpha z}{\Lambda}\,n,\quad \dot z=\kappa\,n$"])
    col.step(3, "Zamanı yok et", ["Birinci denklem ikinciye bölünüp integral alınır:"],
             [r"$\Lambda\kappa\,n=\rho_p z-\alpha z^2/2$"])
    col.step(4, "Tepe ve son", ["Güç z = ρₚ/α'da tepe yapar, z = 2ρₚ/α'da söner:"],
             [r"$n_{max}=\frac{\rho_p^2}{2\Lambda\alpha\kappa},\quad \Delta T=\frac{2\rho_p}{\alpha}$"])
    col.step(5, "Sonuç", ["Darbenin ısınması Λ'ya bağlı değildir; Λ yalnız", "yüksekliği ve süreyi belirler."])
    col.y += 6
    col.note("Λ = 2×10⁻⁵ s, α = 3×10⁻⁵ K⁻¹, κ = q′₀/(m′c) = 132 K/s. Düz çizgi: öncüller, ısı")
    col.note("kaybı ve c(T) ile sayısal çözüm. Kesikli: formül. Mertebe gösterir.")
    st.save_png(fig, OUT / "prompt-pulse.png")


def gif():
    fig = st.canvas()
    fs = st.pt(16)
    labels(fig)
    ax, bx = st.panel(fig, (150, 100, 800, 410)), st.panel(fig, (150, 490, 800, 760))
    time_axes(ax, bx, fs)
    t, on, off = series()
    m0 = off[0] < 1.415
    bx.axhline(T0 + RHO0 / ALPHA - C, color=st.MUTED, lw=1.1, ls=(0, (4, 3)))
    l1, = ax.plot([], [], color=st.INK, lw=1.9)
    l2, = ax.plot([], [], color=st.MUTED, lw=1.6, ls=(0, (5, 3)))
    l3, = bx.plot([], [], color=st.INK, lw=1.9)
    d1, = ax.plot([], [], "o", color=st.INK, ms=7)
    d3, = bx.plot([], [], "o", color=st.INK, ms=7)
    ax.text(13.5, 1.335, "geri besleme yok", color=st.MUTED, fontsize=fs)
    ax.text(TB, 1.083, "geri beslemeyle", color=st.INK, fontsize=fs, ha="right")
    col = st.Column(fig)
    col.title("Sıcaklık geri beslemesi", "ρ₀ = 0.001, başlangıç 20 kW/m")
    col.y += 20
    read = [st.text(fig, col.x0, col.y + 60 * (k + 1), "", 30, st.INK if k != 2 else st.MUTED) for k in range(5)]
    st.text(fig, col.x0, col.y + 390, "Yakıt ısındıkça reaktivite düşer; ρ sıfıra inince", st.SIZE_BODY, st.MUTED)
    st.text(fig, col.x0, col.y + 418, "güç ve sıcaklık sabit kalır.", st.SIZE_BODY, st.MUTED)

    def update(i):
        now = TA + (TB - TA) * min(i / 119, 1)
        m = t <= now
        l1.set_data(t[m], on[0][m])
        l2.set_data(t[m & m0], off[0][m & m0])
        l3.set_data(t[m], on[2][m] - C)
        n, T, f = (float(np.interp(now, t, v)) for v in (on[0], on[2], off[0]))
        d1.set_data([now], [n])
        d3.set_data([now], [T - C])
        rho = (RHO0 if now >= 0 else 0) - ALPHA * (T - T0)
        for tx, s in zip(read, (f"t = {now:.0f} s", f"n = {n:.3f}", f"geri beslemesiz n = {f:.2f}",
                                f"T = {T - C:.1f} °C", f"ρ = {max(rho, 0):.6f}")):
            tx.set_text(s)

    st.save_gif(fig, update, 140, OUT / "temperature-feedback.gif", fps=12)


def main():
    report()
    details()
    figure_feedback()
    figure_stability()
    figure_pulse()
    if "--no-gif" not in sys.argv:
        gif()


if __name__ == "__main__":
    main()
