"""IPhO 2024 T3 cozum kontrolu: sembolik ve sayisal."""
import numpy as np, sympy as sp
from scipy.optimize import brentq
# A-3
M1, M2 = 3.0, 1.0; M = M1 + M2; x1, x2 = -M2 / M, M1 / M
dphi = lambda x: M1 * (x - x1) / abs(x - x1)**3 + M2 * (x - x2) / abs(x - x2)**3 - M * x
phi = lambda x: -M1 / abs(x - x1) - M2 / abs(x - x2) - 0.5 * M * x * x
L1 = brentq(dphi, x1 + 1e-9, x2 - 1e-9); L2 = brentq(dphi, x2 + 1e-9, 3); L3 = brentq(dphi, -3, x1 - 1e-9)
print(f"A-3 x0/a = {L1:.4f} (M2'den uzaklik {x2-L1:.4f} a); L2 {L2:.4f}, L3 {L3:.4f}; phi(L1,L2,L3) G M1/a biriminde",
      [round(phi(v) / M1, 4) for v in (L1, L2, L3)])
# A-4 sembolik: J sabit, M sabit
G, a, m1, m2, b = sp.symbols('G a M1 M2 beta', positive=True)
J = m1 * m2 * sp.sqrt(G * a / (m1 + m2))
adot = sp.solve(sp.diff(J, m1) * b + sp.diff(J, m2) * (-b) + sp.diff(J, a) * sp.Symbol('ad'), sp.Symbol('ad'))[0]
print("A-4 da/dt =", sp.simplify(adot), "| beklenen 2 a beta (M1-M2)/(M1 M2):", sp.simplify(adot - 2 * a * b * (m1 - m2) / (m1 * m2)) == 0)
P = 2 * sp.pi * sp.sqrt(a**3 / (G * (m1 + m2)))
Pd = sp.diff(P, a) * adot
print("A-4 dP/dt =", sp.simplify(Pd), "| beklenen 6 pi beta (M1-M2)/(M1 M2) sqrt(a^3/(G(M1+M2))):",
      sp.simplify(Pd - 6 * sp.pi * b * (m1 - m2) / (m1 * m2) * sp.sqrt(a**3 / (G * (m1 + m2)))) == 0)
# A-6
Gn = 6.67e-11; Ms = 1.98e30; MNS = 2.27 * Ms; MS = 0.33 * Ms; Pn = 4.14 * 3600; yr = 365.25 * 86400
beta = 9e-10 * Ms / yr; an = (Gn * (MNS + MS) * Pn**2 / (4 * np.pi**2))**(1 / 3); r = an / 10
T = (Gn * MNS * beta / (8 * np.pi * 5.67e-8 * r**3))**0.25
print(f"A-6 a = {an:.3e} m, r = {r:.3e} m, beta = {beta:.3e} kg/s, T = {T:.0f} K")
# A-7 sembolik: bagli <=> v^2 < 2G(M1'+M2)/a; v^2 = G(M1+M2)/a
m1p = sp.symbols("M1p", positive=True)
kosul = sp.simplify(2 * G * (m1p + m2) / a - G * (m1 + m2) / a)
print("A-7 2G(M1'+M2)/a - v^2 =", sp.factor(kosul), "> 0  <=>  M1' > (M1-M2)/2:",
      sp.simplify(sp.solve(sp.Eq(kosul, 0), m1p)[0] - (m1 - m2) / 2) == 0)
v = np.sqrt(Gn * (MNS + MS) / an); print(f"A-7 v = {v/1e3:.0f} km/s; M1' min = (M1-M2)/2 = {(2.27-0.33)/2:.2f} Msun")
# B-5: f = x u, f'' + 2 pi f = 0, f(0) = 0, f'(0) = 1
x = sp.symbols("x", positive=True); k = sp.sqrt(2 * sp.pi)
f = sp.sin(k * x) / k; u = f / x
print("B-5 f'' + 2 pi f =", sp.simplify(sp.diff(f, x, 2) + 2 * sp.pi * f), "| f(0) =", f.subs(x, 0),
      "| f'(0) =", sp.diff(f, x).subs(x, 0), "| (x^2 u')' + 2 pi x^2 u =",
      sp.simplify(sp.diff(x**2 * sp.diff(u, x), x) + 2 * sp.pi * x**2 * u), "| lim u =", sp.limit(u, x, 0))
# B-9: kapali bicim (1/rho~) dp~/dr~ = g (1+e)^(2-3gamma), g~ = g (1+e)^(-2)
gam, e = sp.symbols("gamma epsilon")
fark = (1 + e)**(-2) - (1 + e)**(2 - 3 * gam)
print("B-9 d/de[(1+e)^-2 - (1+e)^(2-3gamma)] (e=0) =", sp.simplify(sp.diff(fark, e).subs(e, 0)))
print("B-9 (1+e)^(2-3gamma) ile (1-3e)^(gamma-2)(1-4e) birinci mertebede ayni:",
      sp.simplify(sp.series((1 + e)**(2 - 3 * gam) - (1 - 3 * e)**(gam - 2) * (1 - 4 * e), e, 0, 2).removeO()) == 0)
