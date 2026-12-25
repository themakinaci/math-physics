"""Bardakta sallanan zar: sonuc ne kadar onceden hesaplanabilir?

Benzetim sim/ altindadir (MuJoCo + C kosucu); bu betik yalnizca kaydedilmis
ciktilari okur, ozet sayilari yeniden hesaplar ve gorselleri cizer.

  data/iz_a.txt, data/iz_b.txt    A ve B benzetimlerinin izi (1 ms)
  sim/sonuc/ana.txt               karisma egrisi (400 BK / hucre)
  sim/sonuc/kopru_v3_*.json       kopya testleri (30 BK x 10 kopya)
  sim/sonuc/ayrisma_*.txt         ayrisma sureleri (30 BK x 7 d0)

Calistirma:  python solve.py          (PNG + GIF)
             python solve.py --no-gif (yalnizca PNG)
"""

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
SON = HERE / "sim" / "sonuc"

# geometri (sim/model.py ile ayni)
A_ZAR, RR, R_B, HC = 0.016, 0.0015, 0.040, 0.050
PIVOT = (HC + R_B) / 2
KARSI = {1: 6, 6: 1, 2: 5, 5: 2, 3: 4, 4: 3}


# ------------------------------------------------------------ bardak hareketi (sim/kosucu2.c ile ayni)
def s5(u):
    u = min(max(u, 0.0), 1.0)
    return u ** 3 * (10 - 15 * u + 6 * u * u)


def bardak(t, Ts=1.0, B=0.02):
    w = 2 * math.pi * 4
    r = 0.15
    if t < 0.3:
        return 0.0, 0.05 * s5(t / 0.3), 0.0
    tau = t - 0.3
    if tau < Ts:
        e = s5(tau / r) if tau < r else (s5((Ts - tau) / r) if tau > Ts - r else 1.0)
        return (0.02 * e * math.sin(w * tau), 0.05 + B * e * math.sin(w * tau + math.pi / 3),
                math.radians(10) * e * math.sin(w * tau + math.pi / 2))
    return 0.0, 0.05 * (1 - s5((tau - Ts) / 0.3)), 0.0


def bardaga_gore(t, p):
    x, z, th = bardak(t)
    qx, qy, qz = p[0] - x, p[1], p[2] - z - PIVOT
    c, s = math.cos(th), math.sin(th)
    return c * qx - s * qz, s * qx + c * qz + PIVOT


# ------------------------------------------------------------ zar geometrisi
def zar_noktalari(n=5):
    h = A_ZAR / 2 - RR
    pts = set()
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for i in range(n + 1):
                    for j in range(n + 1 - i):
                        v = np.array([i, j, n - i - j], float)
                        v /= np.linalg.norm(v)
                        pts.add((round(sx * (h + RR * v[0]), 9), round(sy * (h + RR * v[1]), 9),
                                 round(sz * (h + RR * v[2]), 9)))
    return np.array(sorted(pts))


def quat_mat(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def hull2(p):
    p = sorted(map(tuple, p))

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in p:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], q) <= 0:
            hi.pop()
        hi.append(q)
    return np.array(lo[:-1] + hi[:-1])


def durum_farki(a, b):
    """sim/ortak.py ile ayni boyutsuz uzaklik."""
    L, V = A_ZAR / 2, 0.5
    W = V / L
    dp = np.linalg.norm(a[:, 1:4] - b[:, 1:4], axis=1) / L
    wa, va, wb, vb = a[:, 4], a[:, 5:8], b[:, 4], b[:, 5:8]
    w = wa * wb + np.sum(va * vb, axis=1)
    v = wa[:, None] * vb - wb[:, None] * va - np.cross(va, vb)
    da = 2 * np.arctan2(np.linalg.norm(v, axis=1), np.abs(w))
    dv = np.linalg.norm(a[:, 8:11] - b[:, 8:11], axis=1) / V
    dw = np.linalg.norm(a[:, 11:14] - b[:, 11:14], axis=1) / W
    return np.sqrt(dp ** 2 + da ** 2 + dv ** 2 + dw ** 2)


# ------------------------------------------------------------ istatistik
def wilson(k, n, z=1.96):
    p = k / n
    m = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return p, m - h, m + h


def karisma():
    """ana.txt: (B, T_s) -> (n, ayni, karsi, yan)"""
    g = {}
    for line in open(SON / "ana.txt"):
        a = line.split()
        if len(a) != 14:
            continue
        key = a[0].rsplit("_", 1)[0]
        y0, y = int(a[1]), int(a[2])
        if y <= 0:
            continue
        B, T = key.split("_")
        c = g.setdefault((int(B[1:]), float(T[1:])), [0, 0, 0, 0])
        c[0] += 1
        c[1 if y == y0 else 2 if y == KARSI[y0] else 3] += 1
    return g


def kopya_testleri():
    out = []
    rng = np.random.default_rng(0)
    for f in sorted(SON.glob("kopru_v3_*.json")):
        d = json.load(open(f))
        oran = []
        for r, kop in zip(d["ref"], d["kop"]):
            if r <= 0:
                continue
            v = [c[0] == r for c in kop if c[1] == 0 and c[0] > 0]
            if v:
                oran.append((sum(v), len(v)))
        k = sum(a for a, _ in oran)
        n = sum(b for _, b in oran)
        bs = []
        for _ in range(4000):
            s = rng.integers(0, len(oran), len(oran))
            bs.append(sum(oran[i][0] for i in s) / sum(oran[i][1] for i in s))
        lo, hi = np.percentile(bs, [2.5, 97.5])
        out.append(dict(t=1.3 + d["ofs"], d0=d["d0"], p=k / n, lo=lo, hi=hi, n=n,
                        tam=sum(1 for a, b in oran if a == 10), bk=len(oran)))
    return sorted(out, key=lambda r: r["t"])


def ayrisma():
    out = {}
    for f in sorted(SON.glob("ayrisma_*.txt")):
        T = np.loadtxt(f)
        out[f.stem.replace("ayrisma_", "")] = np.nanmedian(T, 0)
    return out


# ------------------------------------------------------------ rapor
def report():
    g = karisma()
    print("karisma: ayni yuz orani (Wilson %95)")
    for key in sorted(g):
        n, a, k, y = g[key]
        p, lo, hi = wilson(a, n)
        print(f"  B {key[0]} mm T_s {key[1]:4.2f} s  n {n}  ayni {p:.3f} [{lo:.3f}, {hi:.3f}]  karsi {k / n:.3f}  yan {y / n:.3f}")
    kt = kopya_testleri()
    print("kopya testleri: kopya = referans (BK onyukleme)")
    for r in kt:
        print(f"  t {r['t']:.2f} s d0 {r['d0']:.0e}: {r['p']:.3f} [{r['lo']:.3f}, {r['hi']:.3f}]  hepsi ayni BK {r['tam']}/{r['bk']}")
    ay = ayrisma()
    print("ayrisma: d > 0.1 medyan suresi (ms), d0 = 1e-2 1e-3 1e-4 1e-5 1e-6 1e-7 1e-9")
    for k_, v in ay.items():
        print(f"  {k_:12s}", " ".join(f"{1e3 * x:6.2f}" for x in v))
    # SONUC.md ile tutarlilik
    assert abs(g[(20, 1.0)][1] / g[(20, 1.0)][0] - 0.170) < 0.001
    assert abs(g[(10, 2.5)][1] / g[(10, 2.5)][0] - 0.693) < 0.001
    assert [round(r["p"], 3) for r in kt] == [0.137, 0.170, 0.473, 0.657, 0.980, 1.0]
    assert abs(ay["temel_B20"][4] - 0.152) < 0.001
    return g, kt, ay


# ------------------------------------------------------------ cizim
IZ_A = HERE / "data" / "iz_a.txt"
IZ_B = HERE / "data" / "iz_b.txt"
T_BOZ = 0.5
GOSTER = 0.85
SONUC_YUZ = (4, 3)


def bardak_ciz(ax, ox, lw):
    xs = [-R_B, -R_B, R_B, R_B] + [R_B * math.cos(f) for f in np.linspace(0, math.pi, 80)]
    zs = [HC, 0, 0, HC] + [HC + R_B * math.sin(f) for f in np.linspace(0, math.pi, 80)]
    ax.plot(np.array(xs) * 1e3 + ox, np.array(zs) * 1e3, color=st.INK, lw=1.4 * lw, solid_joinstyle="round")


def zar_ciz(ax, iz, t, ox, renk, lw, nokt):
    i = min(int(round(t * 1000)), len(iz) - 1)
    j0 = max(int(T_BOZ * 1000), i - 200)
    yol = np.array([bardaga_gore(iz[j, 0], iz[j, 1:4]) for j in range(j0, i + 1)])
    if len(yol) > 1:
        ax.plot(yol[:, 0] * 1e3 + ox, yol[:, 1] * 1e3, color=renk, lw=0.9 * lw, ls=(0, (3, 2.5)), alpha=0.8)
    P = nokt @ quat_mat(iz[i, 4:8]).T + iz[i, 1:4]
    h = hull2([bardaga_gore(iz[i, 0], p) for p in P])
    ax.fill(h[:, 0] * 1e3 + ox, h[:, 1] * 1e3, color=renk, lw=0)


def sahne(ax, a, b, d, t, lw=1.0, px=16):
    ax.clear()
    ax.set_xlim(-98, 98)
    ax.set_ylim(-32, 160)
    ax.set_aspect("equal")
    ax.axis("off")
    nokt = zar_noktalari()
    fs = st.pt(px)
    for ox, iz, renk, ad in ((-50, a, st.INK, "A"), (50, b, st.MUTED, "B")):
        bardak_ciz(ax, ox, lw)
        zar_ciz(ax, iz, t, ox, renk, lw, nokt)
        ax.text(ox, 140, ad, color=renk, fontsize=fs * 1.4, ha="center", va="bottom", fontweight="semibold")
        if t >= a[-1, 0] - 1e-9:
            ax.text(ox, -8, "üst yüz: %d" % SONUC_YUZ[0 if ad == "A" else 1], color=renk, fontsize=fs * 1.1,
                    ha="center", va="top")
    i = min(int(round(t * 1000)), len(d) - 1)
    dd = d[i] if t >= T_BOZ else 0.0
    ax.text(0, -22, f"t = {t:.3f} s     d = {bicim(dd)}", color=st.INK, fontsize=fs, ha="center", va="top")
    ax.plot([-95, -85], [-28, -28], color=st.MUTED, lw=1.2 * lw)
    ax.text(-90, -26, "10 mm", color=st.MUTED, fontsize=fs * 0.7, ha="center", va="bottom")


def bicim(d):
    if d <= 0:
        return "0"
    e = math.floor(math.log10(d))
    if -1 <= e <= 0:
        return f"{d:.2f}"
    return rf"{d / 10 ** e:.1f}$\times 10^{{{e}}}$"


def sag_ana(fig):
    col = st.Column(fig)
    col.title("Bardakta zar", "Milyonda birlik fark ve tahmin sınırı")
    col.step(1, "Soru", ["Kapalı bardakta sallanan zarın son yüzü, sallama",
                         "sırasındaki durumdan hesaplanabilir mi?"])
    col.step(2, "Model", ["MuJoCo, rijit zar ve kubbeli bardak; e = 0.5, μ = 0.3;",
                          "bardak 4 Hz'de 20 mm genlikle sallanır (örnek: $T_s$ = 1 s)."])
    col.step(3, "Deney", ["A ve B aynı başlangıçtan çıkar; t = 0.50 s'de B'nin",
                          "durumu boyutsuz 10⁻⁶ kadar bozulur:"],
             [r"$d = \sqrt{(\Delta x/L)^2+\Delta\varphi^2+(\Delta v/V)^2+(\Delta\omega/\Omega)^2}$"])
    col.step(4, "Ayrışma", ["Düzlem içi 10⁻⁶ bozmada d ilk çarpmalarda büyür:",
                            "d > 0.1 süresi medyan 0.10–0.15 s (30 başlangıç, 3 çözücü ayarı)."])
    col.step(5, "Sonuç", ["t = 0.5 s'de 12 boyutlu durumu 10⁻⁶ bozulan kopyaların",
                          "referansla aynı yüzü verme oranı 0.137 [0.097, 0.180];",
                          "iki bağımsız çekimde 0.167."])
    col.note("Bardak çerçevesinde yan görünüş; kesikli: kütle merkezinin bozmadan sonraki yolu.")


def ana_sekil(a, b, d):
    fig = st.canvas()
    ax = st.panel(fig)
    sag_ana(fig)
    render = lambda t: sahne(ax, a, b, d, t)  # noqa: E731
    return fig, render


def grafik_ekseni(ax, xlab, ylab, xt, yt, px=16):
    fs = st.pt(px)
    ax.set_xticks(xt)
    ax.set_yticks(yt)
    for s in ("left", "bottom"):
        ax.spines[s].set_visible(True)
        ax.spines[s].set_color(st.INK)
    ax.tick_params(colors=st.MUTED, labelsize=fs * 0.8)
    ax.set_xlabel(xlab, color=st.INK, fontsize=fs)
    ax.set_ylabel(ylab, color=st.INK, fontsize=fs)


def karisma_sekil(g):
    fig = st.canvas()
    ax = st.panel(fig, (150, 110, 780, 740))
    for B, renk, mk in ((10, st.MUTED, "s"), (20, st.INK, "o")):
        Ts = sorted(t for (b_, t) in g if b_ == B)
        P = [wilson(g[(B, t)][1], g[(B, t)][0]) for t in Ts]
        p = [q[0] for q in P]
        ax.errorbar(Ts, p, yerr=[[q[0] - q[1] for q in P], [q[2] - q[0] for q in P]], color=renk, marker=mk,
                    ms=6, lw=1.4, capsize=3, label=f"B = {B} mm")
    ax.axhline(1 / 6, color=st.FAINT, lw=1.2, ls=(0, (4, 3)))
    ax.text(0.22, 1 / 6 - 0.02, "1/6", color=st.MUTED, fontsize=st.pt(15), ha="left", va="top")
    ax.set_xlim(0.2, 2.6)
    ax.set_ylim(0, 1.05)
    grafik_ekseni(ax, "sallama süresi $T_s$ (s)", "başlangıç yüzünün gelme oranı", [0.3, 0.5, 0.75, 1.0, 1.5, 2.5], [0, 0.25, 0.5, 0.75, 1.0])
    leg = ax.legend(frameon=False, fontsize=st.pt(15), loc="upper right")
    for t in leg.get_texts():
        t.set_color(st.INK)
    col = st.Column(fig)
    col.title("Karışma eğrisi", "Sallama süresiyle başlangıca bağımlılığın azalması")
    col.step(1, "Ölçüt", ["Son üst yüzün başlangıçtaki üst yüzle aynı olma oranı.",
                          "Tam karışmış zarda 1/6; 400 başlangıç koşulu / nokta."])
    col.step(2, "Şiddetli sallama (20 mm)", ["$T_s$ = 0.5 s'de 0.27, $T_s$ ≥ 1 s'de 1/6 ile tutarlı",
                                              "(sınıf ki-kare p 0.65–0.97)."])
    col.step(3, "Orta sallama (10 mm)", ["Karışma yavaş: $T_s$ = 2.5 s'de zar hala %69 olasılıkla",
                                          "başladığı yüzde. Karşı yüze geçiş nadir."])
    col.step(4, "Duyarlılık", ["Hız e ve μ'ye güçlü bağlı: orta sallamada $T_s$ = 1 s'de",
                               "oran e ve μ'ye göre 0.22–1.00."])
    col.note("Hata çubukları: Wilson %95. e = 0.5, μ = 0.3.")
    return fig


def belirlenme_sekil(kt):
    fig = st.canvas()
    ax = st.panel(fig, (150, 110, 780, 740))
    r3 = [r for r in kt if r["d0"] == 1e-3]
    t = [r["t"] for r in r3]
    p = [r["p"] for r in r3]
    # t >= 1.3 s'de onyukleme sinirda coker: hata cubugu cizilmez
    ust = [r["t"] < 1.3 for r in r3]
    ax.plot(t, p, color=st.INK, lw=1.4)
    ax.errorbar([x for x, u in zip(t, ust) if u], [y for y, u in zip(p, ust) if u],
                yerr=[[r["p"] - r["lo"] for r in r3 if r["t"] < 1.3], [r["hi"] - r["p"] for r in r3 if r["t"] < 1.3]],
                color=st.INK, marker="o", ms=6, lw=0, elinewidth=1.4, capsize=3)
    ax.plot([x for x, u in zip(t, ust) if not u], [y for y, u in zip(p, ust) if not u], "o", color=st.INK, ms=6)
    ax.axhline(0.167, color=st.FAINT, lw=1.2, ls=(0, (4, 3)))
    ax.text(0.94, 0.15, "bağımsız çekim 0.167", color=st.MUTED, fontsize=st.pt(15), ha="left", va="top")
    ax.axvline(1.3, color=st.MUTED, lw=1.0, ls=(0, (1.5, 2)))
    ax.text(1.29, 0.5, "sallama biter", color=st.MUTED, fontsize=st.pt(15), rotation=90, ha="right", va="center")
    ax.set_xlim(0.85, 1.45)
    ax.set_ylim(0, 1.05)
    grafik_ekseni(ax, "bozma anı $t$ (s)", "kopyanın referansla aynı yüz oranı", [0.9, 1.0, 1.1, 1.2, 1.3, 1.4], [0, 0.25, 0.5, 0.75, 1.0])
    col = st.Column(fig)
    col.title("Sonucun belirlenme anı", "Bozma anına göre aynı sonuç oranı")
    col.step(1, "Deney", ["Şiddetli sallama, $T_s$ = 1 s (0.3–1.3 s), e = 0.5, μ = 0.3.",
                          "30 başlangıç koşulu × 10 kopya; verilen andan sonraki",
                          "ilk temassız adımda 12 boyutlu durum 10⁻³ bozulur."])
    col.step(2, "Bulgu", ["Bitişten 0.4 s önce: 0.170, şanstan ayırt edilemiyor.",
                          "0.2 s önce 0.47, 0.1 s önce 0.66, bitişte 0.98."])
    col.step(3, "Yorum", ["Sonuç sallamanın son ~0.4 s'sinde belirleniyor.",
                          "t = 0.9 s'de 10⁻³ hassasiyetle bilinen durum",
                          "bağımsız çekimden ayırt edilemiyor."])
    col.note("Hata çubukları: başlangıç koşulu düzeyinde önyükleme %95 (t ≥ 1.3 s'de sınırda çöker).")
    return fig


def main():
    g, kt, ay = report()
    a = np.loadtxt(IZ_A)
    b = np.loadtxt(IZ_B)
    k = min(len(a), len(b))
    a, b = a[:k], b[:k]
    d = durum_farki(a, b)
    fig, render = ana_sekil(a, b, d)
    render(GOSTER)
    st.save_png(fig, OUT / "dice-predictability.png")
    st.save_png(karisma_sekil(g), OUT / "mixing.png")
    st.save_png(belirlenme_sekil(kt), OUT / "determination.png")
    if "--no-gif" in sys.argv:
        return
    fps, sure = 10, 14.0
    t_son = a[-1, 0]

    def kare(i):
        v = i / fps
        u = min(max((v - 1.0) / (sure - 3.0), 0), 1)
        render(0.3 + u * (t_son - 0.3))
    st.save_gif(fig, kare, int(sure * fps), OUT / "dice-predictability.gif", fps=fps, dpi=60)


if __name__ == "__main__":
    main()
