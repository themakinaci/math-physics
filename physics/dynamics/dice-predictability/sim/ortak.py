"""Ortak yardımcılar: model dosyası, koşucu çağrısı, başlangıç koşulları, oran aralığı, durum uzaklığı."""
import json
import math
import os
import subprocess
import sys
import numpy as np
from scipy import stats

import model

KOS = "./kosucu2"
SUTUN = ["no", "yuz", "durdu", "sert", "sert_plato", "olay_plato", "t", "kacti", "min_mm", "aci", "v", "w", "bozma_bekliyor"]


def model_yaz(dt, dr=0.25, mu=0.3):
    ad = "v2_%g_%g_%g.xml" % (dt * 1e6, dr, mu)
    icerik = model.mjcf(dt=dt, dampratio=dr, mu=mu)
    if not os.path.exists(ad) or open(ad).read() != icerik:
        open(ad, "w").write(icerik)
    return ad


def calistir(ad, isler, iz=False, cekirdek=2, izk="iz"):
    """isler: (dt, Ts, B, yuz0, yaw0, x0, y0, dx, dy, dyaw)"""
    satirlar = ["%d %.10g %.6g %.6g %d %.15f %.15f %.15f %.6e %.6e %.6e %d" % (i, *j, int(iz))
                for i, j in enumerate(isler)]
    parca = [satirlar[k::cekirdek] for k in range(cekirdek)]
    os.makedirs(izk, exist_ok=True)
    ps = [subprocess.Popen([KOS, ad, izk], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) for _ in parca]
    for p, pr in zip(ps, parca):
        p.stdin.write("\n".join(pr) + "\n"); p.stdin.close()
    out = {}
    for p in ps:
        for l in p.stdout:
            a = l.split()
            out[int(a[0])] = dict(zip(SUTUN[1:], [int(a[1]), int(a[2]), int(a[3]), int(a[4]), int(a[5]),
                                                  float(a[6]), int(a[7]), float(a[8]), float(a[9]),
                                                  float(a[10]), float(a[11])]))
        if p.wait() != 0:
            raise SystemExit("kosucu2 hata kodu %d" % p.returncode)
    return [out[i] for i in range(len(isler))]


def bk_uret(rng, n):
    out = []
    for _ in range(n):
        r = 0.018 * math.sqrt(rng.uniform()); f = rng.uniform(0, 2 * math.pi)
        out.append((int(rng.integers(1, 7)), rng.uniform(0, 2 * math.pi), r * math.cos(f), r * math.sin(f)))
    return out


def oran_ga(k, n):
    p = k / n
    return p, 1.96 * math.sqrt(max(p * (1 - p), 1e-12) / n)


def durum_farki(a, b):
    """Boyutsuz durum farkı: konum/L, yönelim açısı, hız/V, açısal hız/Ω."""
    L, V = model.A / 2, 0.5
    W = V / L
    dp = np.linalg.norm(a[:, 1:4] - b[:, 1:4], axis=1) / L
    # göreli dönme q_a^-1 q_b; açı = 2·atan2(|vektör kısmı|, |skaler kısmı|) (arccos'un 1 yakınındaki çözünürlük kaybı olmadan)
    wa, va = a[:, 4], a[:, 5:8]; wb, vb = b[:, 4], b[:, 5:8]
    w = wa * wb + np.sum(va * vb, axis=1)
    v = wa[:, None] * vb - wb[:, None] * va - np.cross(va, vb)
    da = 2 * np.arctan2(np.linalg.norm(v, axis=1), np.abs(w))
    dv = np.linalg.norm(a[:, 8:11] - b[:, 8:11], axis=1) / V
    dw = np.linalg.norm(a[:, 11:14] - b[:, 11:14], axis=1) / W
    return np.sqrt(dp ** 2 + da ** 2 + dv ** 2 + dw ** 2)


