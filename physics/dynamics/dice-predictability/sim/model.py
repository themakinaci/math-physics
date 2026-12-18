"""Bardakta zar modeli: MJCF üretir.

Birimler SI. Bardak iç geometrisi: taban z = 0, silindir duvar 0 < z < HC,
yarıçap R; üstte merkezi z = HC olan R yarıçaplı yarım küre kubbe.
Bardak parçaları dışa doğru KAL kalınlığında bloklar, komşular üst üste biner.
"""
import math
import sys

A = 0.016          # zar kenarı
RR = 0.0015        # kenar yuvarlatma yarıçapı
RHO = 1180.0       # akrilik yoğunluğu
R = 0.040          # bardak iç yarıçapı
HC = 0.050         # silindir kısmının yüksekliği
KAL = 0.015        # parça kalınlığı (dışa doğru)
N_DUVAR = 64
N_HALKA = 8
ORT = 1.15         # üst üste binme çarpanı
PIVOT_Z = (HC + R) / 2  # bardak geometrik merkezi (iç hacmin ortası)


def zar_kose_noktalari(n=5):
    """Yuvarlatılmış küp = (A - 2RR) kenarlı küp + RR küresi (Minkowski toplamı)."""
    h = A / 2 - RR
    pts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for i in range(n + 1):
                    for j in range(n + 1 - i):
                        k = n - i - j
                        v = (i / n, j / n, k / n)
                        L = math.sqrt(sum(c * c for c in v))
                        u = [c / L for c in v]
                        pts.append((sx * (h + RR * u[0]),
                                    sy * (h + RR * u[1]),
                                    sz * (h + RR * u[2])))
    # tekrarları at
    uniq = sorted(set((round(p[0], 9), round(p[1], 9), round(p[2], 9)) for p in pts))
    return uniq


def bardak_geomlari():
    g = []
    # taban: iç yüzü z = 0
    g.append('<geom name="taban" class="bardak" type="box" pos="0 0 %.6f" '
             'size="%.6f %.6f %.6f"/>' % (-KAL / 2, R + KAL, R + KAL, KAL / 2))
    # duvar: iç yüzü r = R, z ∈ [-KAL, HC + KAL] (tabana ve kubbeye biner)
    hw = R * math.tan(math.pi / N_DUVAR) * ORT
    z0, z1 = -KAL, HC + KAL
    for i in range(N_DUVAR):
        f = 2 * math.pi * i / N_DUVAR
        n = (math.cos(f), math.sin(f), 0.0)
        c = ((R + KAL / 2) * n[0], (R + KAL / 2) * n[1], (z0 + z1) / 2)
        t = (-math.sin(f), math.cos(f), 0.0)  # yerel x teğet, y düşey, z = n
        g.append('<geom name="duvar%02d" class="bardak" type="box" pos="%.6f %.6f %.6f" '
                 'xyaxes="%.6f %.6f %.6f 0 0 1" size="%.6f %.6f %.6f"/>'
                 % (i, *c, *t, hw, (z1 - z0) / 2, KAL / 2))
    # kubbe: N_HALKA enlem halkası + tepe kapağı
    d_el = (math.pi / 2) / N_HALKA
    for k in range(N_HALKA):
        el = (k + 0.5) * d_el
        el_alt = k * d_el
        nk = max(6, round(N_DUVAR * math.cos(el)))
        hw_az = R * math.cos(el_alt) * math.tan(math.pi / nk) * ORT
        hw_el = R * math.tan(d_el / 2) * ORT
        for i in range(nk):
            f = 2 * math.pi * (i + 0.5 * (k % 2)) / nk
            n = (math.cos(el) * math.cos(f), math.cos(el) * math.sin(f), math.sin(el))
            c = ((R + KAL / 2) * n[0], (R + KAL / 2) * n[1], HC + (R + KAL / 2) * n[2])
            # yerel x,y eksenleri MuJoCo'nun zaxis'ten türettiği çerçevede;
            # kare olmayan karo yönü için ayrı eksen veriyoruz:
            g.append(kubbe_karo("kubbe%d_%02d" % (k, i), c, n, f, hw_az, hw_el))
    c = (0.0, 0.0, HC + R + KAL / 2)
    g.append('<geom name="tepe" class="bardak" type="box" pos="%.6f %.6f %.6f" '
             'size="%.6f %.6f %.6f"/>' % (*c, R * math.tan(d_el / 2) * ORT * 1.5,
                                          R * math.tan(d_el / 2) * ORT * 1.5, KAL / 2))
    return g


def kubbe_karo(ad, c, n, f, hw_az, hw_el):
    # yerel x: azimut yönü (teğet), yerel z: normal, yerel y = z × x
    ex = (-math.sin(f), math.cos(f), 0.0)
    ez = n
    ey = (ez[1] * ex[2] - ez[2] * ex[1], ez[2] * ex[0] - ez[0] * ex[2],
          ez[0] * ex[1] - ez[1] * ex[0])
    return ('<geom name="%s" class="bardak" type="box" pos="%.6f %.6f %.6f" '
            'xyaxes="%.6f %.6f %.6f %.6f %.6f %.6f" size="%.6f %.6f %.6f"/>'
            % (ad, *c, *ex, *ey, hw_az, hw_el, KAL / 2))


def mjcf(dt=0.000125, timeconst=0.001, dampratio=0.25, mu=0.3, tol=1e-10, n_ag=5, n_duvar=64, iters=100, ccd=1e-6, ccdit=35):
    global N_DUVAR
    N_DUVAR = int(n_duvar)
    pts = zar_kose_noktalari(int(n_ag))
    verts = " ".join("%.7f %.7f %.7f" % p for p in pts)
    geoms = "\n      ".join(bardak_geomlari())
    sol = 'solref="%.6g %.6g" solimp="0.99 0.99 0.0001 0.5 2"' % (timeconst, dampratio)
    return f"""<mujoco model="bardakta-zar">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{dt:.8g}" integrator="Euler" cone="elliptic" impratio="1" tolerance="{tol:.3g}" iterations="{int(iters)}" ccd_tolerance="{ccd:.3g}" ccd_iterations="{int(ccdit)}"/>
  <asset>
    <mesh name="zar" vertex="{verts}" inertia="convex"/>
  </asset>
  <default>
    <geom condim="3" friction="{mu:.4g} 0 0" {sol} margin="0" gap="0"/>
    <default class="bardak"><geom density="0"/></default>
  </default>
  <worldbody>
    <body name="bardak" pos="0 0 0" gravcomp="1">
      <inertial pos="0 0 {PIVOT_Z:.6f}" mass="1e6" diaginertia="1e4 1e4 1e4"/>
      <joint name="bx" type="slide" axis="1 0 0" armature="0" damping="0"/>
      <joint name="bz" type="slide" axis="0 0 1"/>
      <joint name="by" type="hinge" axis="0 1 0" pos="0 0 {PIVOT_Z:.6f}"/>
      {geoms}
    </body>
    <body name="zar" pos="0 0 {A/2:.6f}">
      <freejoint name="zar"/>
      <geom name="zar" type="mesh" mesh="zar" density="{RHO}"/>
    </body>
  </worldbody>
</mujoco>
"""


if __name__ == "__main__":
    kw = {}
    for a in sys.argv[2:]:
        k, v = a.split("=")
        kw[k] = float(v)
    open(sys.argv[1], "w", encoding="utf-8").write(mjcf(**kw))
