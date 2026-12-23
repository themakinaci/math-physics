"""Asıl koşu: kopyasız, sonuç odaklı. Kaldığı yerden devam eder.

Kullanım: python3 ana.py <deney> [en_cok_sure_sn]
Deneyler:
  e08_dt   : e = 0.8, B = 20 mm, T_s = 1.0 s, 300 BK, dt 0.015625 ve 0.0078125 ms
  ana      : B ∈ {10, 20} mm × T_s ∈ {0.3, 0.5, 0.75, 1.0, 1.5, 2.5} s × 400 BK
  duyar    : B ∈ {10, 20} mm, T_s = 1.0 s, (e, μ) ∈ {(0.3, 0.3), (0.8, 0.3), (0.5, 0.2), (0.5, 0.5)}, 300 BK
  duvar    : B ∈ {10, 20} mm, T_s = 1.0 s, 128 ve 256 duvar bloğu; başlangıç koşulları ana deneydeki
             aynı hücrelerle ortak (400 BK), öteki ayarlar aynı. 64 blok sonucu ana.txt'dedir.
Her satır sonuc/<deney>.txt dosyasına yazılır: anahtar + kosucu2 çıktısı.
"""
import math
import os
import subprocess
import sys
import time
import numpy as np

import model
import ortak as p

DT = 1.5625e-5
DR = {0.3: 0.5, 0.5: 0.25, 0.8: 0.075}   # e -> dampratio (kalibre2.py)


def bk(n, tohum):
    return p.bk_uret(np.random.default_rng(tohum), n)


def isler(deney):
    """(anahtar, xml_kw, dt, Ts, B, yuz0, yaw0, x0, y0)"""
    out = []
    if deney == "e08_dt":
        for dt in (1.5625e-5, 7.8125e-6):
            for i, (y, yw, x, yy) in enumerate(bk(300, 801)):
                out.append(("dt%g_%d" % (dt * 1e6, i), dict(dt=dt, dampratio=DR[0.8]), dt, 1.0, 0.02, y, yw, x, yy))
    elif deney == "ana":
        for B in (0.01, 0.02):
            for Ts in (0.3, 0.5, 0.75, 1.0, 1.5, 2.5):
                for i, (y, yw, x, yy) in enumerate(bk(400, 1000 + int(B * 1e3) * 10 + int(Ts * 100))):
                    out.append(("B%g_T%g_%d" % (B * 1e3, Ts, i), dict(dt=DT), DT, Ts, B, y, yw, x, yy))
    elif deney == "duyar":
        for B in (0.01, 0.02):
            for e, mu in ((0.3, 0.3), (0.8, 0.3), (0.5, 0.2), (0.5, 0.5)):
                for i, (y, yw, x, yy) in enumerate(bk(300, 2000 + int(B * 1e3))):
                    out.append(("B%g_e%g_mu%g_%d" % (B * 1e3, e, mu, i), dict(dt=DT, dampratio=DR[e], mu=mu),
                                DT, 1.0, B, y, yw, x, yy))
    elif deney == "duvar":
        for B in (0.01, 0.02):
            for nd in (128, 256):
                for i, (y, yw, x, yy) in enumerate(bk(400, 1000 + int(B * 1e3) * 10 + 100)):
                    out.append(("B%g_N%d_%d" % (B * 1e3, nd, i), dict(dt=DT, n_duvar=nd), DT, 1.0, B, y, yw, x, yy))
    return out


def main(deney, sure):
    os.makedirs("sonuc", exist_ok=True)
    yol = "sonuc/%s.txt" % deney
    bitmis = set()
    if os.path.exists(yol):
        bitmis = {l.split()[0] for l in open(yol) if len(l.split()) == 14}
    kalan = [j for j in isler(deney) if j[0] not in bitmis]
    print("%s: toplam %d, kalan %d" % (deney, len(kalan) + len(bitmis), len(kalan)), flush=True)
    t0 = time.time()
    # aynı model ayarına sahip işleri gruplayarak 2 süreçle koş
    gruplar = {}
    for j in kalan:
        gruplar.setdefault(tuple(sorted(j[1].items())), []).append(j)
    for kw, js in gruplar.items():
        xml = "ana_%s.xml" % "_".join("%s%g" % kv for kv in kw)
        icerik = model.mjcf(**dict(kw))
        if not os.path.exists(xml) or open(xml).read() != icerik:
            if any(j[0] in bitmis for j in isler(deney) if tuple(sorted(j[1].items())) == kw):
                raise SystemExit("%s model.py ile uyusmuyor; bu grubun bitmis isleri eski modelle uretilmis" % xml)
            open(xml, "w").write(icerik)
        for bas in range(0, len(js), 40):
            if time.time() - t0 > sure:
                print("sure doldu, kaldigi yerden devam edilecek", flush=True)
                return
            parca = js[bas:bas + 40]
            satir = ["%d %.10g %.6g %.6g %d %.15f %.15f %.15f 0 0 0 0" % (k, j[2], j[3], j[4], j[5], j[6], j[7], j[8])
                     for k, j in enumerate(parca)]
            ps = [subprocess.Popen(["./kosucu2", xml], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
                  for _ in range(2)]
            for c, pr in enumerate(ps):
                pr.stdin.write("\n".join(satir[c::2]) + "\n"); pr.stdin.close()
            cikti = {}
            for pr in ps:
                for l in pr.stdout:
                    cikti[int(l.split()[0])] = l.split(None, 1)[1].strip()
                if pr.wait() != 0:
                    raise SystemExit("kosucu2 hata kodu %d" % pr.returncode)
            if len(cikti) != len(parca):
                raise SystemExit("eksik cikti: %d / %d" % (len(cikti), len(parca)))
            if os.path.exists(yol) and os.path.getsize(yol) > 0:
                with open(yol, "rb") as f_:
                    f_.seek(-1, 2)
                    if f_.read(1) != b"\n":
                        open(yol, "a").write("\n")  # yarım satırı kapat; analiz onu 14 sütun olmadığı için atlar
            with open(yol, "a") as f:
                for k, j in enumerate(parca):
                    f.write("%s %d %s\n" % (j[0], j[5], cikti[k]))
    print("bitti (%.0f s)" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1e9)
