"""IPhO 2024 T3, Sekil 2: du/dx egrisini sayisallastirma ve gamma kestirimi.

Kullanim: python sekil2.py img_61.png
img_61.png, sorunun PDF'inin 15. sayfasindaki gomulu raster sekildir
(PyMuPDF ile cikarilir: README, Calistirma).

Adimlar
1. Mavi egri pikselleri maskelenir (izgara aramasini bozmasin).
2. x = 0 ve du/dx = 0 eksenleri dogrudan en koyu sutun ve satirdan bulunur.
3. Olcek, etiketli ana izgara cizgilerinden (0.1 aralik) en kucuk kareler ile kurulur;
   ana cizgiler ~106 px aralikli oldugundan indeks atlamasi olmaz.
4. Egri: her sutunda mavi piksellerin agirlikli ortasi; onceki sutundaki
   degerin +-15 px komsulugunda izlenir (eksen sayilari ve etiketler disarida kalir).
5. x = 0 civari: du/dx = a0 + a1 x + a3 x^3 uyumu (|a0| kalibrasyon denetimi), gamma = -4 pi / (3 a1).
6. Bagimsiz denetim: tum egriye Lane-Emden cozumu (theta = u^(gamma-1)) uydurma.
"""
import sys

import numpy as np
from PIL import Image
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

YOL = sys.argv[1] if len(sys.argv) > 1 else "img_61.png"


def oku(yol):
    """Saydam PNG beyaz zemine bindirilir (saydam alan siyah okunmasin)."""
    im = Image.open(yol).convert("RGBA")
    zemin = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return np.asarray(Image.alpha_composite(zemin, im).convert("RGB")).astype(float)


def agirlik_merkezi(prof, i, w=3):
    j = np.arange(max(i - w, 0), min(i + w + 1, len(prof)))
    p = prof[j] - prof[j].min()
    return float((p * j).sum() / p.sum()) if p.sum() > 0 else float(i)


def kalibrasyon(a, mavi):
    H, W = a.shape[:2]
    L = a.mean(-1)
    L = np.where(mavi, 255.0, L)                      # egriyi izgara aramasindan cikar
    koyu = 255.0 - L
    # eksenler: en koyu sutun (sol ceyrek) ve satir (ust ceyrek), alt piksel agirlik merkezi
    # sekil cercevesi disindaki opak siyah kenarlik: %90'dan fazlasi siyah olan sutun/satirlar atlanir
    siyah = L < 15
    c0 = int(np.argmax(siyah.mean(0) < 0.9))
    r0 = int(np.argmax(siyah.mean(1) < 0.9))
    sut0 = koyu[H // 4:3 * H // 4, c0 + 5:W // 4].mean(0)
    sat0 = koyu[r0 + 5:H // 4, W // 4:3 * W // 4].mean(1)
    x_eks = c0 + 5 + agirlik_merkezi(sut0, int(np.argmax(sut0)))
    y_eks = r0 + 5 + agirlik_merkezi(sat0, int(np.argmax(sat0)))
    sut = koyu[int(y_eks) + 20:H - 5, :].mean(0)
    sat = koyu[:, int(x_eks) + 20:W - 5].mean(1)

    def ana(prof, eks, son, adim):
        # adim: yaklasik bir ana izgara araligi (px); eksenden itibaren her ana cizgi
        # civarinda (+-25 px) en koyu sutun/satir aranir; komsu cizgiler 100 px'ten uzak
        k, p = [0], [eks]                                 # eksen (k = 0) regresyona dahil
        j = 1
        while eks + j * adim + 25 < son:
            m = int(round(eks + j * adim))
            pen = prof[m - 25:m + 26]
            p.append(agirlik_merkezi(prof, m - 25 + int(np.argmax(pen))))
            k.append(j)
            j += 1
        k, p = np.array(k, float), np.array(p, float)
        for _ in range(3):                                # yineleme: adim guncellenir
            A = np.c_[k, np.ones_like(k)]
            (s, o), *_ = np.linalg.lstsq(A, p, rcond=None)
            k = np.round((p - o) / s)
        art = p - (k * s + o)
        return s, o, art

    sx, ox, ax = ana(sut, x_eks, W - 5, 0.0598 * W)
    sy, oy, ay = ana(sat, y_eks, H - 5, 0.0931 * H)
    return dict(x_eks=x_eks, y_eks=y_eks, sx=sx, ox=ox, sy=sy, oy=oy,
                artik_x=float(np.abs(ax).max()), artik_y=float(np.abs(ay).max()))


def egri(a, mavi, k):
    """Egri izlenir: her sutunda bir onceki egri noktasinin +-15 px komsulugundaki mavi pikseller
    (eksen altindaki mavimsi sayi etiketleri boylece disarida kalir)."""
    w = np.clip(a[..., 2] - a[..., 0], 0, None) * mavi
    X, Y = [], []
    y_once = k["oy"]                                   # egri (0, 0)'dan baslar
    satir = np.arange(a.shape[0])
    for j in range(int(k["x_eks"]) + 3, a.shape[1]):
        m = (np.abs(satir - y_once) <= 15)
        s = (w[:, j] * m).sum()
        if s > 0:
            yp = (w[:, j] * m * satir).sum() / s
            y_once = yp
            X.append((j - k["ox"]) / k["sx"] * 0.1)
            Y.append(-(yp - k["oy"]) / k["sy"] * 0.1)
    return np.array(X), np.array(Y)


def lane_emden(g, x):
    """du/dx(x) icin cozum; theta = u^(g-1), xi = lam x, n = 1/(g-1)."""
    n = 1.0 / (g - 1.0)
    lam = np.sqrt(4 * np.pi * (g - 1.0) / g)

    def f(xi, y):
        th, dth = y
        return [dth, -max(th, 0.0) ** n - 2.0 * dth / xi]

    def yuzey(xi, y):
        return y[0]
    yuzey.terminal = True
    xi0 = 1e-6
    s = solve_ivp(f, [xi0, lam * 2.0], [1 - xi0**2 / 6, -xi0 / 3], events=yuzey, rtol=1e-11, atol=1e-13,
                  dense_output=True)
    xi = np.clip(lam * x, xi0, s.t[-1])
    th, dth = s.sol(xi)
    th = np.clip(th, 1e-15, None)
    return n * th ** (n - 1) * dth * lam                  # du/dx


def main():
    a = oku(YOL)
    mavi = ((a[..., 2] - a[..., 0]) > 40) & (a[..., 2] > 150)
    k = kalibrasyon(a, mavi)
    print("eksenler: x=0 px %.2f, y=0 px %.2f" % (k["x_eks"], k["y_eks"]))
    print("olcek: x %.3f px/0.1 (kesisim %.2f), y %.3f px/0.1 (kesisim %.2f); en buyuk artik %.2f / %.2f px"
          % (k["sx"], k["ox"], k["sy"], k["oy"], k["artik_x"], k["artik_y"]))
    X, Y = egri(a, mavi, k)
    plato = Y <= Y.min() + 1e-4
    print("egri: %d nokta, x %.3f..%.3f; minimum du/dx %.4f (plato x = %.3f..%.3f, orta %.3f)"
          % (len(X), X.min(), X.max(), Y.min(), X[plato].min(), X[plato].max(), X[plato].mean()))
    print("\nx = 0 civari, du/dx = a0 + a1 x + a3 x^3 (|a0| kalibrasyon denetimi):")
    for xm in (0.10, 0.15, 0.20):
        m = (X > 0.005) & (X < xm)
        A = np.c_[np.ones(m.sum()), X[m], X[m] ** 3]
        (a0, a1, a3), *_ = np.linalg.lstsq(A, Y[m], rcond=None)
        g = -4 * np.pi / (3 * a1)
        a3_beklenen = (26 - 10 * g) / 5 * (2 * np.pi / (3 * g)) ** 2
        print("  x < %.2f: a0 = %+.4f, a1 = %.4f, a3 = %.3f (gamma icin beklenen %.3f) -> gamma = %.4f"
              % (xm, a0, a1, a3, a3_beklenen, g))
    m = (X > 0.02) & (X < 1.48)
    r = least_squares(lambda q: lane_emden(q[0], X[m]) - Y[m], [1.67], bounds=([1.5], [1.75]),
                      loss="soft_l1", f_scale=0.005)
    print("\ntum egri (olcek sabit): gamma = %.4f, medyan |artik| = %.4f" % (r.x[0], np.median(np.abs(r.fun))))
    r2 = least_squares(lambda q: q[1] * lane_emden(q[0], X[m]) - Y[m], [1.67, 1.0], bounds=([1.5, 0.9], [1.75, 1.1]),
                       loss="soft_l1", f_scale=0.005)
    print("tum egri (dusey olcek serbest): gamma = %.4f, olcek = %.4f, medyan |artik| = %.4f"
          % (r2.x[0], r2.x[1], np.median(np.abs(r2.fun))))
    md = lane_emden(5 / 3, X[m])
    print("gamma = 5/3 modeli: minimum %.4f (x = %.3f); en buyuk |veri - model| = %.4f"
          % (md.min(), X[m][md.argmin()], np.abs(md - Y[m]).max()))
    np.savetxt("sekil2_egri.txt", np.c_[X, Y], fmt="%.5f", header="x du/dx (Sekil 2, sayisallastirilmis)")


if __name__ == "__main__":
    main()
