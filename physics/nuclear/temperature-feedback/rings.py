"""Tek sıcaklık yaklaşımının sınanması: pelet eşit hacimli halkalara bölünür.

Isı denklemi (k(T), c(T)) nokta kinetiğiyle birlikte çözülür; halka sayısı ve
çözücü toleransı ayrı ayrı değiştirilir. Çalıştırma: python rings.py
"""

import numpy as np
from scipy.integrate import solve_ivp

import solve as s

TIMES = np.array([0.1, 1, 2, 5, 30, 120])
_QF = np.linspace(0, 60e3, 1201)
_IF = np.interp([s.surface(q) for q in _QF], s._T, s._I)     # yüzeydeki iletkenlik integrali


def rings(n_ring, rtol=1e-8, rho0=s.RHO0, times=TIMES, power=None):
    """(n, hacim ortalama T) değerleri; σ = (r/R)² ekseninde sonlu hacim.

    power verilirse kinetik kapatılır ve güç bu değerde sabit tutulur."""
    ds = 1 / n_ring
    faces = np.arange(1, n_ring) * ds
    out = _IF + _QF * ds / (8 * np.pi)                        # dış halka → su
    drop = s.Q0 * ds / (4 * np.pi)
    I0 = np.interp(s.Q0, _QF, out) + drop * np.arange(n_ring - 1, -1, -1)
    T_init = np.interp(I0, s._I, s._T)
    mean0 = T_init.mean()

    def f(t, y):
        n, c, T = y[0], y[1], y[2:]
        I = np.interp(T, s._T, s._I)
        flux = np.r_[0, 4 * np.pi * faces * -np.diff(I) / ds, np.interp(I[-1], out, _QF)]
        rho = rho0 - s.ALPHA * (T.mean() - mean0)
        dn, dc = ((rho - s.BETA) * n + s.BETA * c) / s.LIFE, s.LAM * (n - c)
        return np.r_[(dn, dc) if power is None else (0, 0),
                     (s.Q0 * n * ds - np.diff(flux)) / (s.MASS * ds * s.c_uo2(T))]

    y = solve_ivp(f, (0, times[-1]), np.r_[power or 1, 1, T_init], method="BDF", t_eval=times, rtol=rtol,
                  atol=rtol * 1e-2).y
    return y[0], y[2:].mean(0) - s.C


def delay(n_ring, step=0.01):
    """Güç basamağına sıcaklık yanıtının ortalama gecikmesi: ∫(1 − ΔT/ΔT∞)dt."""
    t = np.r_[np.linspace(0, 10, 4001), np.linspace(10, 100, 3000)[1:]]
    T = rings(n_ring, 1e-9, times=t, power=1 + step)[1]
    return np.trapezoid(1 - (T - T[0]) / (T[-1] - T[0]), t)


def main():
    lump = s.run(s.RHO0, TIMES[-1])(TIMES)
    n60, T60 = rings(60)
    print("t (s)    n, 60 halka  n, tek sıcaklık  T, 60 halka  T, tek sıcaklık")
    for row in zip(TIMES, n60, lump[0], T60, lump[2] - s.C):
        print("{:<8g} {:<12.4f} {:<16.4f} {:<12.1f} {:.1f}".format(*row))
    t = np.r_[np.linspace(0.01, 1, 100), np.linspace(1.1, 120, 1190)]
    d = np.abs(rings(60, times=t)[0] - s.run(s.RHO0, 120)(t)[0])
    print(f"n'deki en büyük fark: {d.max():.4f} (t = {t[d.argmax()]:.2f} s)")
    assert abs(d.max() - 0.0051) < 5e-4
    print(f"%1 güç basamağına ortalama gecikme: {delay(60):.3f} s (tek sıcaklık: tau = {s.linear()[2]:.3f} s)")
    print("\nyakınsama, n(t):  " + "  ".join(f"{v:g} s".ljust(9) for v in TIMES))
    for name, r in [(f"{k} halka, 1e-8", rings(k)) for k in (15, 30, 60, 120)] + [
            (f"60 halka, {tol:g}", rings(60, tol)) for tol in (1e-5, 1e-6, 1e-10)]:
        print(name.ljust(18) + "  ".join(f"{v:.6f}" .ljust(9) for v in r[0]))


if __name__ == "__main__":
    main()
