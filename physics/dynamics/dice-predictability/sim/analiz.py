"""Asıl koşu çıktılarının özeti."""
import math
import sys
from collections import defaultdict
import numpy as np
from scipy import stats

KARSI = {1: 6, 6: 1, 2: 5, 5: 2, 3: 4, 4: 3}


def oku(deney):
    g = defaultdict(list)
    for l in open("sonuc/%s.txt" % deney):
        a = l.split()
        if len(a) != 14:
            continue
        grup = a[0].rsplit("_", 1)[0]
        g[grup].append(dict(bk=int(a[0].rsplit("_", 1)[1]), y0=int(a[1]), y=int(a[2]), durdu=int(a[3]), sert=int(a[4]), sert_p=int(a[5]),
                            olay_p=int(a[6]), t=float(a[7]), kacti=int(a[8]), nufuz=float(a[9])))
    return g


def wilson(k, n):
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    z = 1.96; p = k / n
    m = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return p, m - h, m + h


def ozet(rs, ts=None):
    gec = [r for r in rs if r["y"] > 0]
    n = len(gec)
    ayni = sum(r["y"] == r["y0"] for r in gec)
    karsi = sum(r["y"] == KARSI[r["y0"]] for r in gec)
    yan = n - ayni - karsi
    yuzler = np.bincount([r["y"] for r in gec], minlength=7)[1:]
    chi_tek = stats.chisquare(yuzler).pvalue
    chi_sinif = stats.chisquare([ayni, karsi, yan], [n / 6, n / 6, 4 * n / 6]).pvalue
    pa = wilson(ayni, n); pk = wilson(karsi, n); py = wilson(yan, n)
    s = ("n %3d | ayni %.3f [%.3f, %.3f]  karsi %.3f [%.3f, %.3f]  yan %.3f [%.3f, %.3f] | sinif ki-kare p %.3g, yuz ki-kare p %.2f"
         % (n, *pa, *pk, *py, chi_sinif, chi_tek))
    if ts and ts >= 0.5:
        s += " | olay/s %.1f" % (np.mean([r["olay_p"] for r in rs if not r["kacti"]]) / (ts - 0.3))
    s += " | durmayan (kacan haric) %d kacan %d belirsiz %d en derin (gecerli) %.2f mm" % (
        sum(1 - r["durdu"] for r in rs if not r["kacti"]), sum(r["kacti"] for r in rs), sum(r["y"] == 0 for r in rs),
        min(r["nufuz"] for r in rs if not r["kacti"]))
    return s


if __name__ == "__main__":
    g = oku(sys.argv[1])
    def sira(x):
        p_ = x.split("_")
        return (p_[0], float(p_[1][1:]) if len(p_) > 1 and p_[1][0] == "T" else 0, x)
    for k in sorted(g, key=sira):
        ts = float(k.split("_")[1][1:]) if "_T" in k else (1.0 if sys.argv[1] != "ana" else None)
        print("%-16s %s" % (k, ozet(g[k], ts)))
    if sys.argv[1] == "e08_dt":
        a = {r["bk"]: r for r in g["dt15.625"]}; b = {r["bk"]: r for r in g["dt7.8125"]}
        ortak = [k for k in a if k in b and a[k]["y"] > 0 and b[k]["y"] > 0]
        x = np.array([a[k]["y"] != a[k]["y0"] for k in ortak]); y = np.array([b[k]["y"] != b[k]["y0"] for k in ortak])
        b01 = int((x & ~y).sum()); b10 = int((~x & y).sum())
        print("McNemar (yuz degistirme, BK ile eslestirilmis, gecersizler haric, %d cift): %d / %d, p = %.3f"
              % (len(ortak), b01, b10, stats.binomtest(b01, b01 + b10).pvalue if b01 + b10 else 1))
    if sys.argv[1] == "duvar":
        ana = oku("ana")
        for B in ("B10", "B20"):
            hucre = {64: ana[B + "_T1"], 128: g[B + "_N128"], 256: g[B + "_N256"]}
            for n1, n2 in ((64, 128), (128, 256), (64, 256)):
                a = {r["bk"]: r for r in hucre[n1]}; b = {r["bk"]: r for r in hucre[n2]}
                ortak = [k for k in a if k in b and a[k]["y"] > 0 and b[k]["y"] > 0]
                if any(a[k]["y0"] != b[k]["y0"] for k in ortak):
                    raise SystemExit("baslangic kosullari eslesmiyor")
                x = np.array([a[k]["y"] == a[k]["y0"] for k in ortak]); y = np.array([b[k]["y"] == b[k]["y0"] for k in ortak])
                b10 = int((x & ~y).sum()); b01 = int((~x & y).sum()); n = len(ortak)
                fark = (b01 - b10) / n
                sh = math.sqrt(b10 + b01 - (b01 - b10) ** 2 / n) / n
                yz = [np.bincount([r["y"] for r in hucre[m] if r["y"] > 0], minlength=7)[1:] for m in (n1, n2)]
                print("%s %d -> %d blok | %d cift, ayni farki %+.3f [%+.3f, %+.3f], McNemar %d / %d p = %.3f | 6 yuz ki-kare p = %.3f"
                      % (B, n1, n2, n, fark, fark - 1.96 * sh, fark + 1.96 * sh, b10, b01,
                         stats.binomtest(b10, b10 + b01).pvalue if b10 + b01 else 1, stats.chi2_contingency(yz).pvalue))
