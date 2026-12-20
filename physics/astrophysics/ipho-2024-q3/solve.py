"""IPhO 2024 Teori 3: kara dul pulsari.

A bolumu: donen cercevede iki noktasal kutlenin etkin potansiyeli (Roche
potansiyeli), Lagrange noktalari, L1'den kutle aktarimi, yigilma diskinin
sicakligi ve patlamadan sonra baglilik. B bolumu: politropik yildizin
Lane-Emden denklemi ve merkez yakinindaki homolog salinimin kararliligi.

Birimler: G = 1, a = 1, M1 = 1 (M2 = M1/3); potansiyel GM1/a biriminde.
Yalnizca numpy ve matplotlib kullanir (kok bulma ikiye bolme, ODE RK4).

Calistirma:  python solve.py          (PNG'ler + GIF)
             python solve.py --no-gif (yalnizca PNG'ler)
"""

import sys
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle
from matplotlib import patheffects as pe

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
DATA = HERE / "data"

M1, M2 = 1.0, 1.0 / 3.0
M = M1 + M2
X1, X2 = -M2 / M, M1 / M          # -a/4 ve 3a/4
W2 = M                            # omega^2 = G M / a^3


# ------------------------------------------------------------ A: hesap
def phi(x, y):
    """Birim test kutlesinin etkin potansiyeli (A-1)."""
    return (-M1 / np.hypot(x - X1, y) - M2 / np.hypot(x - X2, y)
            - 0.5 * W2 * (x * x + y * y))


def grad_phi(x, y):
    r1 = np.hypot(x - X1, y) ** 3
    r2 = np.hypot(x - X2, y) ** 3
    gx = M1 * (x - X1) / r1 + M2 * (x - X2) / r2 - W2 * x
    gy = M1 * y / r1 + M2 * y / r2 - W2 * y
    return gx, gy


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def lagrange():
    dx = lambda x: grad_phi(x, 0.0)[0]
    L1 = bisect(dx, X1 + 1e-9, X2 - 1e-9)
    L2 = bisect(dx, X2 + 1e-9, 3.0)
    L3 = bisect(dx, -3.0, X1 - 1e-9)
    L45 = (0.5 * (X1 + X2), np.sqrt(3) / 2)       # eskenar ucgenin tepeleri
    return {"L1": (L1, 0.0), "L2": (L2, 0.0), "L3": (L3, 0.0),
            "L4": L45, "L5": (L45[0], -L45[1])}


def psr_j2215():
    """A-6 ve A-7: PSR J2215+5135 (soruda verilen degerler)."""
    G, Ms, sigma = 6.67e-11, 1.98e30, 5.67e-8
    m_ns, m_s = 2.27 * Ms, 0.33 * Ms
    P = 4.14 * 3600
    beta = 9e-10 * Ms / (365.25 * 86400)
    a = (G * (m_ns + m_s) * P ** 2 / (4 * np.pi ** 2)) ** (1 / 3)
    r = a / 10
    T = (G * m_ns * beta / (8 * np.pi * sigma * r ** 3)) ** 0.25
    v = np.sqrt(G * (m_ns + m_s) / a)
    return dict(a=a, beta=beta, T=T, T3=3 ** 0.25 * T, v=v, m1_min=(2.27 - 0.33) / 2)


# ------------------------------------------------------------ B: hesap
def lane_emden(gamma, x_max=2.5, n=5000):
    """theta = u^(gamma-1), xi = lam x, n = 1/(gamma-1) ile standart Lane-Emden
    (RK4). Ilk sifirda durur. Dondurur: x, u, du/dx."""
    nn = 1.0 / (gamma - 1.0)
    lam = np.sqrt(4 * np.pi * (gamma - 1.0) / gamma)
    xi0 = 1e-4
    h = lam * x_max / n

    def f(xi, y):
        th, dth = y
        return np.array([dth, -max(th, 0.0) ** nn - 2.0 * dth / xi])

    xi, y = xi0, np.array([1 - xi0 ** 2 / 6, -xi0 / 3])
    XS, TH, DTH = [xi], [y[0]], [y[1]]
    while xi < lam * x_max and y[0] > 0:
        k1 = f(xi, y)
        k2 = f(xi + h / 2, y + h / 2 * k1)
        k3 = f(xi + h / 2, y + h / 2 * k2)
        k4 = f(xi + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        xi += h
        XS.append(xi)
        TH.append(y[0])
        DTH.append(y[1])
    XS, TH, DTH = map(np.array, (XS, TH, DTH))
    if TH[-1] < 0:                                   # ilk sifira dogrusal ara degerle tam kes
        w = TH[-2] / (TH[-2] - TH[-1])
        XS[-1] = XS[-2] + w * (XS[-1] - XS[-2])
        DTH[-1] = DTH[-2] + w * (DTH[-1] - DTH[-2])
        TH[-1] = 0.0
    th = np.clip(TH, 0.0, None)
    u = th ** nn
    du = nn * np.clip(th, 1e-15, None) ** (nn - 1) * DTH * lam
    return XS / lam, u, du


def gamma_from_figure():
    """B-6: Sekil 2'nin sayisallastirilmis egrisi (data/sekil2_egri.txt,
    tools/sekil2.py ile uretildi). x = 0 civari a0 + a1 x + a3 x^3 uyumu."""
    X, Y = np.loadtxt(DATA / "sekil2_egri.txt").T
    m = (X > 0.005) & (X < 0.15)
    A = np.c_[np.ones(m.sum()), X[m], X[m] ** 3]
    (a0, a1, a3), *_ = np.linalg.lstsq(A, Y[m], rcond=None)
    return X, Y, a0, a1, -4 * np.pi / (3 * a1)


def report():
    L = lagrange()
    x0 = L["L1"][0]
    ph = [phi(L[k][0], 0.0) for k in ("L1", "L2", "L3")]
    p = psr_j2215()
    X, Y, a0, a1, g6 = gamma_from_figure()
    print("A-3  x0/a = %.4f (iki anlamli basamak: %.2f)" % (x0, x0))
    print("A-2  phi(L1), phi(L2), phi(L3) = %.3f, %.3f, %.3f GM1/a" % tuple(ph))
    print("A-6  a = %.3e m, beta = %.3e kg/s, T(a/10) = %.0f K (3 katsayili disk: %.0f K)"
          % (p["a"], p["beta"], p["T"], p["T3"]))
    print("A-7  v = %.0f km/s, M1' min = %.2f Msun" % (p["v"] / 1e3, p["m1_min"]))
    xb, ub, _ = lane_emden(2.0)
    exact = np.sin(np.sqrt(2 * np.pi) * xb) / (np.sqrt(2 * np.pi) * xb)
    d_ic = np.abs(ub[:-1] - exact[:-1]).max()          # ic noktalar: yalniz RK4 hatasi
    d_yz = abs(xb[-1] - np.sqrt(np.pi / 2))            # yuzey: son adimda dogrusal ara deger
    print("B-5  gamma = 2: ic noktalarda |u_RK4 - sinc| en buyuk %.1e; yuzey x = %.7f (tam %.7f, fark %.1e)"
          % (d_ic, xb[-1], np.sqrt(np.pi / 2), d_yz))
    print("B-6  Sekil 2: a0 = %+.4f, a1 = %.4f -> gamma = %.3f" % (a0, a1, g6))
    print("B-9  gamma > 4/3; omega^2 = (4 pi G rho_c / 3)(3 gamma - 4)")
    assert abs(x0 - 0.3607) < 5e-4
    assert ph[0] < ph[1] < ph[2]
    assert abs(p["T"] - 8855) < 5
    assert d_ic < 1e-10 and d_yz < 1e-6
    assert abs(g6 - 5 / 3) < 0.01
    return L, p, (X, Y, g6)


# ------------------------------------------------------------ cizim
MAP_BOX = (80, 90, 800, 570)
CUT_BOX = (80, 610, 800, 810)
XR, YR = (-1.5, 1.5), (-1.0, 1.0)
LEVELS = [-3.2, -2.9, -2.7, -2.58045, -2.45, -2.3741, -2.25, -2.1633, -2.05, -1.95, -1.85]


def grid(n=420):
    gx = np.linspace(*XR, n)
    gy = np.linspace(*YR, int(n * 2 / 3))
    Xg, Yg = np.meshgrid(gx, gy)
    return Xg, Yg, phi(Xg, Yg)


def map_axes(fig):
    ax = st.panel(fig, MAP_BOX)
    ax.set_xlim(*XR)
    ax.set_ylim(*YR)
    ax.set_aspect("equal")
    return ax


def draw_map(ax, G3, L, lw=1.0, px=16):
    Xg, Yg, P = G3
    fs = st.pt(px)
    phiL1 = phi(L["L1"][0], 0.0)
    ax.contour(Xg, Yg, P, levels=[v for v in LEVELS if abs(v - phiL1) > 1e-3],
               colors=st.FAINT, linewidths=0.8 * lw, linestyles="solid")
    ic = np.where(np.hypot(Xg, Yg) < 1.2, P, np.nan)   # yalniz ic (Roche lobu) bileseni
    ax.contour(Xg, Yg, ic, levels=[phiL1], colors=st.INK, linewidths=1.8 * lw, linestyles="solid")
    for x, name in ((X1, "M₁"), (X2, "M₂")):
        ax.plot([x], [0], "o", color=st.INK, ms=(9 if name == "M₁" else 6) * lw)
        ax.text(x, -0.09, name, color=st.INK, fontsize=fs, ha="center", va="top", zorder=6,
                path_effects=[pe.withStroke(linewidth=4 * lw, foreground=st.BG)])
    ax.plot([0], [0], "+", color=st.MUTED, ms=8 * lw, mew=1.2 * lw)
    ax.text(0, -0.07, "KM", color=st.MUTED, fontsize=fs * 0.75, ha="center", va="top", zorder=6,
            path_effects=[pe.withStroke(linewidth=4 * lw, foreground=st.BG)])
    for k, (x, y) in L.items():
        ax.plot([x], [y], "x", color=st.MUTED, ms=7 * lw, mew=1.4 * lw)
        dy = 0.07 if y >= 0 else -0.07
        ax.text(x, y + dy, k, color=st.MUTED, fontsize=fs * 0.9, ha="center",
                va="bottom" if y >= 0 else "top")
    # aciklama: tek dolgulu dikdortgen (arkasindaki eş potansiyel parcalari tamamen ortulur)
    ax.add_patch(Rectangle((XR[0], YR[1] - 0.27), 1.32, 0.27, facecolor=st.BG, edgecolor="none", zorder=4))
    for k_, s_ in enumerate(("eş potansiyel eğrileri, M₂ = M₁/3", "kalın: L₁'den geçen eğri (Roche lobları)")):
        ax.text(XR[0] + 0.03, YR[1] - 0.04 - 0.11 * k_, s_, color=st.MUTED, fontsize=fs * 0.85, va="top",
                zorder=5)


def cut_axes(fig):
    ax = st.panel(fig, CUT_BOX)
    ax.set_xlim(*XR)
    ax.set_ylim(-4.0, -1.7)
    return ax


def draw_cut(ax, L, lw=1.0, px=16):
    fs = st.pt(px)
    x = np.linspace(*XR, 3001)
    y = phi(x, 0.0)
    y[(np.abs(x - X1) < 0.02) | (np.abs(x - X2) < 0.02)] = np.nan
    ax.plot(x, y, color=st.INK, lw=1.4 * lw)
    for xx in (X1, X2):
        ax.axvline(xx, color=st.FAINT, lw=0.8 * lw, ls=(0, (3, 3)))
    for k in ("L1", "L2", "L3"):
        xx = L[k][0]
        ax.plot([xx], [phi(xx, 0.0)], "o", color=st.INK, ms=4.5 * lw)
        ax.text(xx, phi(xx, 0.0) + 0.12, k, color=st.MUTED, fontsize=fs * 0.9, ha="center", va="bottom")
    ax.text(XR[0] + 0.03, -3.92, "φ(x, 0)", color=st.MUTED, fontsize=fs * 0.9, va="bottom")


def column_a(fig, p):
    col = st.Column(fig)
    col.title("Kara dul pulsarı", "IPhO 2024 · Teori 3 · A: çift yıldız")
    col.step(1, "Etkin potansiyel (dönen çerçeve)", ["iki kütlenin çekimi + merkezkaç; ω² = G(M₁+M₂)/a³"],
             [r"$\varphi=-\frac{GM_1}{r_1}-\frac{GM_2}{r_2}-\frac{1}{2}\omega^2(x^2+y^2)$"])
    col.step(2, "Taşma noktası L₁ (M₂ = M₁/3)", ["∂φ/∂x = 0, kütle merkezinden"],
             [r"$x_0 = 0.36\,a$"])
    col.step(3, "Kütle aktarımı (J sabit)", ["β = dM₁/dt: M₂'den M₁'e akış hızı"],
             [r"$\dot a = \frac{2a\beta\,(M_1-M_2)}{M_1M_2}$"])
    col.step(4, "Diskin sıcaklığı", ["halka başına yerel enerji dengesi"],
             [r"$T = \left(\frac{GM_1\beta}{8\pi\sigma r^3}\right)^{1/4}$"])
    col.step(5, "İzotrop patlama: bağlı kalma", [],
             [r"$M_1' > \frac{M_1 - M_2}{2}$"])
    col.y += 12
    col.note(r"PSR J2215+5135 (kütle oranı ≈ 0.15):  r = a/10'da T ≈ %.1f × 10³ K,  M₁′ > %.2f $M_\odot$"
             % (p["T"] / 1e3, p["m1_min"]))


def figure_a(L, p, G3):
    fig = st.canvas()
    draw_map(map_axes(fig), G3, L)
    draw_cut(cut_axes(fig), L)
    column_a(fig, p)
    st.save_png(fig, OUT / "ipho-2024-q3.png")


B_TOP = (80, 90, 800, 430)
B_BOT = (80, 480, 800, 810)


def figure_b(fig_data):
    X, Y, g6 = fig_data
    fig = st.canvas()
    fs = st.pt(16)
    ax = st.panel(fig, B_TOP)
    ax.set_xlim(0, 2.25)
    ax.set_ylim(-0.16, 1.08)
    for g, ls, lab in ((1.5, (0, (2, 2)), "γ = 1.5"), (5 / 3, "-", "γ = 5/3"), (2.0, (0, (6, 3)), "γ = 2")):
        x, u, _ = lane_emden(g)
        ax.plot(x, u, color=st.INK if g == 5 / 3 else st.MUTED, lw=1.6, ls=ls)
        ax.plot([x[-1]], [0], "o", color=st.INK if g == 5 / 3 else st.MUTED, ms=4)
        ax.text(x[-1], -0.05, lab, color=st.MUTED, fontsize=fs * 0.9, ha="center", va="top")
    ax.axhline(0, color=st.FAINT, lw=0.8)
    ax.text(2.23, 1.05, "yoğunluk u = ρ/ρc, x = r/r₀ (ilk sıfırda yüzey)", color=st.MUTED, fontsize=fs * 0.9, va="top", ha="right")
    bx = st.panel(fig, B_BOT)
    bx.set_xlim(0, 2.25)                              # ust panelle ortak x ekseni
    bx.set_ylim(-1.12, 0.05)
    xm, _, dm = lane_emden(5 / 3, x_max=1.5)       # veri araligiyla ayni yerde biter
    bx.plot(X[::12], Y[::12], "o", color=st.MUTED, ms=3.2)
    bx.plot(xm, dm, color=st.INK, lw=1.4)
    xs = np.linspace(0, 0.32, 10)
    bx.plot(xs, -4 * np.pi / (3 * g6) * xs, color=st.INK, lw=1.0, ls=(0, (3, 2)))
    bx.axhline(0, color=st.FAINT, lw=0.8)
    for k_, s_ in enumerate(("du/dx", "noktalar: Şekil 2 (sayısallaştırıldı)", "çizgi: γ = 5/3 modeli",
                             "kesikli: merkez eğimi")):
        bx.text(2.23, -0.45 - 0.09 * k_, s_, color=st.INK if k_ == 0 else st.MUTED,
                fontsize=fs * (0.9 if k_ == 0 else 0.85), ha="right", va="top")
    # ortak x ekseni etiketleri ve dusey referanslar
    for xv in (0, 0.5, 1.0, 1.5, 2.0):
        bx.text(xv, -1.08, ("x = %g" if xv == 0 else "%g") % xv, color=st.MUTED, fontsize=fs * 0.8,
                ha="center", va="top")
        for a_ in (ax, bx):
            a_.axvline(xv, color=st.FAINT, lw=0.5, ls=(0, (1, 3)))
    ax.text(-0.02, 1.0, "1", color=st.MUTED, fontsize=fs * 0.8, ha="right", va="center")
    ax.text(-0.02, 0.0, "0", color=st.MUTED, fontsize=fs * 0.8, ha="right", va="center")
    bx.text(-0.02, 0.0, "0", color=st.MUTED, fontsize=fs * 0.8, ha="right", va="center")
    bx.text(-0.02, -1.0, "−1", color=st.MUTED, fontsize=fs * 0.8, ha="right", va="center")
    col = st.Column(fig)
    col.title("Yıldızın kararlılığı", r"IPhO 2024 · Teori 3 · B: politrop $p = K\rho^{\gamma}$")
    col.step(1, "Hidrostatik denge (Lane–Emden)", [],
             [r"$\frac{d}{dx}\!\left[x^2u^{\gamma-2}\frac{du}{dx}\right]+\frac{4\pi}{\gamma}x^2u=0$"])
    col.step(2, "γ = 2 için kapalı çözüm", ["u = f(x)/x"],
             [r"$f(x)=\frac{\sin(\sqrt{2\pi}\,x)}{\sqrt{2\pi}}$"])
    col.step(3, "Şekil 2'den γ", ["merkezde du/dx ≈ −(4π/(3γ)) x"],
             [r"$\gamma = %.3f \approx 5/3$" % g6])
    col.step(4, "Küçük salınım ε (merkez yakını)", ["γ < 4/3: sapma üstel büyür"],
             [r"$\ddot\varepsilon=-\frac{4\pi G\rho_c}{3}(3\gamma-4)\,\varepsilon$"])
    col.y += 12
    col.note("Kararlılık için γ > 4/3; ω² = (4πGρc/3)(3γ − 4).")
    st.save_png(fig, OUT / "stability.png")


# ------------------------------------------------------------ GIF
FPS, T_FILL, T_FLOW, T_HOLD = 10, 5.0, 7.0, 1.5


def particles(L, n=24, t_end=7.0, dt=2e-3, seed=0):
    """L1 civarindan M1'e dogru kucuk hizla birakilan carpismasiz test
    parcaciklari; donen cercevede r'' = -grad(phi) - 2 omega x r' (omega z yonunde).
    Parcaciklar art arda birakilir; M1'e cok yaklasan (r < 0.03 a) dondurulur."""
    rng = np.random.default_rng(seed)
    w = np.sqrt(W2)
    x0 = L["L1"][0]
    start = np.linspace(0, t_end * 0.75, n)
    pos = np.c_[np.full(n, x0 - 0.005), rng.normal(0, 0.004, n)]
    vel = np.c_[-np.abs(rng.normal(0.03, 0.01, n)), rng.normal(0, 0.01, n)]
    steps = int(t_end / dt)
    hist = np.full((steps + 1, n, 2), np.nan)
    alive = np.ones(n, bool)
    for s in range(steps + 1):
        t = s * dt
        act = (start <= t) & alive
        hist[s, act] = pos[act]
        if s == steps:
            break
        # yari kapali Euler: once hiz, sonra yeni hizla konum
        gx, gy = grad_phi(pos[act, 0], pos[act, 1])
        ax_, ay_ = -gx + 2 * w * vel[act, 1], -gy - 2 * w * vel[act, 0]
        vel[act, 0] += ax_ * dt
        vel[act, 1] += ay_ * dt
        pos[act] += vel[act] * dt
        alive &= np.hypot(pos[:, 0] - X1, pos[:, 1]) > 0.03
    return hist, dt


def gif(L, p, G3):
    fig = st.canvas()
    am = map_axes(fig)
    ac = cut_axes(fig)
    column_a(fig, p)
    Xg, Yg, P = G3
    phiL1 = phi(L["L1"][0], 0.0)
    phi0 = -3.0
    # zarf icin M2 lobu cevresinde ince izgara (puruzsuz kenar)
    fx, fy = np.meshgrid(np.linspace(L["L1"][0], L["L2"][0], 700), np.linspace(-0.6, 0.6, 700))
    fP = phi(fx, fy)
    hist, dt = particles(L, t_end=T_FLOW)
    frames = int((T_FILL + T_FLOW + T_HOLD) * FPS)
    oku = st.text(fig, 80, 596, "", st.SIZE_SMALL, st.INK)

    def update(i):
        t = i / FPS
        am.clear()
        ac.clear()
        for a_, xr, yr in ((am, XR, YR), (ac, XR, (-4.0, -1.7))):
            a_.set_xlim(*xr)
            a_.set_ylim(*yr)
            a_.set_xticks([])
            a_.set_yticks([])
            for s in a_.spines.values():
                s.set_visible(False)
        am.set_aspect("equal")
        draw_map(am, G3, L)
        draw_cut(ac, L)
        if t < T_FILL:
            q = t / T_FILL
            q = q * q * (3 - 2 * q)
            lev = phi0 + (phiL1 - phi0) * q
        else:
            lev = phiL1
        am.contourf(fx, fy, fP, levels=[fP.min(), lev], colors=[st.FAINT], alpha=0.65, antialiased=True)
        xs = np.linspace(L["L1"][0], L["L2"][0], 800)
        ys = phi(xs, 0.0)
        inner = xs[(ys <= lev)].min() if np.any(ys <= lev) else X2
        ac.fill_between(xs, np.maximum(ys, -4.0), lev, where=ys <= lev, color=st.FAINT, alpha=0.65, lw=0)
        ac.axhline(lev, color=st.INK, lw=0.8, ls=(0, (2, 2)))
        if t < T_FILL:
            oku.set_text("durağan zarf · iç uç x = %.3f a (eş potansiyeller durağan gaz için)" % inner)
        else:
            k = min(int((t - T_FILL) / dt), hist.shape[0] - 1)
            tr = hist[max(0, k - 450):k + 1:10]
            for j in range(hist.shape[1]):
                am.plot(tr[:, j, 0], tr[:, j, 1], color=st.INK, lw=0.6, alpha=0.6)
                if not np.isnan(hist[k, j, 0]):
                    am.plot([hist[k, j, 0]], [hist[k, j, 1]], "o", color=st.INK, ms=2.2)
            oku.set_text("L₁'de taşma (x₀ = 0.36 a) · akış Coriolis ile sapar · çarpışmasız: diskten önceki balistik akış")
        return []

    path = OUT / "ipho-2024-q3.gif"
    st.save_gif(fig, update, frames, path, fps=FPS)
    kucult(path)


def kucult(path):
    """Varsa ffmpeg ile 48 renkli ortak paletle yeniden kodlar (boyut ~1/4)."""
    import shutil
    import subprocess
    if not shutil.which("ffmpeg"):
        return
    tmp = path.with_suffix(".tmp.gif")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-filter_complex",
                    "[0:v]split[a][b];[a]palettegen=max_colors=48:stats_mode=full[p];"
                    "[b][p]paletteuse=dither=none", str(tmp)], check=True)
    tmp.replace(path)


def main():
    L, p, fdata = report()
    G3 = grid()
    figure_a(L, p, G3)
    figure_b(fdata)
    if "--no-gif" not in sys.argv:
        gif(L, p, G3)


if __name__ == "__main__":
    main()
