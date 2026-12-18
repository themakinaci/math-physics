"""Köprü testi 2: bozma anı sallama sonuna göre kaydırılır; BK düzeyinde önyükleme.
Kullanım: python3 kopru2.py <ofset_s> <delta0>   (ofset sallama bitişine göre: t = 0.3 + T_s + ofset)"""
import json, math, os, subprocess, sys, numpy as np, model, ortak as p
TS, n, k, dt = 1.0, 30, 10, 1.5625e-5
ofs, d0 = float(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(4242); bks = p.bk_uret(rng, n)
sat = []; no = 0
for y, yw, x, yy in bks:
    sat.append("%d %g %g 0.02 %d %.15f %.15f %.15f 0 0 0 0" % (no, dt, TS, y, yw, x, yy)); no += 1
    for _ in range(k):
        f = rng.uniform(0, 2*math.pi); s = d0/math.sqrt(2)
        sat.append("%d %g %g 0.02 %d %.15f %.15f %.15f %.6e %.6e %.6e 0" % (no, dt, TS, y, yw, x, yy, s*0.008*math.cos(f), s*0.008*math.sin(f), s)); no += 1
XML = "art_temel.xml"
if open(XML).read() != model.mjcf(dt=dt):
    raise SystemExit("art_temel.xml model.py ile uyusmuyor")
env = dict(os.environ, P_ANI=str(0.3 + TS + ofs), P_TAM=str(d0))
ps = [subprocess.Popen(["./kosucu2", XML], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env) for _ in range(2)]
out = {}; tb = []
for c, pr in enumerate(ps): pr.stdin.write("\n".join(sat[c::2]) + "\n"); pr.stdin.close()  # paralel başlat
for c, pr in enumerate(ps):
    o, e = pr.communicate()  # stdout ve stderr birlikte boşaltılır
    for l in o.splitlines(): a = l.split(); out[int(a[0])] = (int(a[1]), int(a[12]))
    for l in e.splitlines(): tb.append((int(l.split()[1]), float(l.split()[2][2:])))
    if pr.returncode != 0: raise SystemExit("kosucu2 hata kodu %d" % pr.returncode)
ref = [out[i*(k+1)][0] for i in range(n)]
kop = [[out[i*(k+1)+1+j] for j in range(k)] for i in range(n)]
gecerli_no = {i*(k+1)+1+j for i in range(n) for j in range(k) if out[i*(k+1)][0] > 0 and out[i*(k+1)+1+j][0] > 0}
tb = [t for no_, t in tb if no_ in gecerli_no]
json.dump(dict(ofs=ofs, d0=d0, ref=ref, kop=kop, tb=tb), open("sonuc/kopru_v3_%g_%g.json" % (ofs, d0), "w"))
# yalnız bozması gerçekleşen kopyalar
oran_bk = []; tum = []
for i in range(n):
    if ref[i] <= 0: continue
    v = [c[0] == ref[i] for c in kop[i] if c[1] == 0 and c[0] > 0]
    tum += v
    if v: oran_bk.append((sum(v), len(v)))
K = sum(tum); N = len(tum)
z = 1.96; ph = K/N; m = (ph + z*z/(2*N))/(1+z*z/N); h = z*math.sqrt(ph*(1-ph)/N + z*z/(4*N*N))/(1+z*z/N)
bs = []
for _ in range(2000):
    s_ = rng.integers(0, len(oran_bk), len(oran_bk)); a = sum(oran_bk[i][0] for i in s_); b = sum(oran_bk[i][1] for i in s_)
    bs.append(a/b)
from scipy import stats
tam_bk = sum(1 for a, b in oran_bk if a == k)  # 10 kopyanın hepsi geçerli ve referansla aynı
cp = stats.binomtest(tam_bk, len(oran_bk)).proportion_ci(method="exact")
print("ofset %+.2f s (t = %.2f s), d0 %.0e (12 boyut): bozulan %d / %d kopya (%d BK); gercek bozma ani medyan %.3f, ceyrekler %.3f-%.3f s; kopya = referans %.3f, BK onyukleme [%.3f, %.3f]; butun kopyalari referansla ayni BK %d / %d (Clopper-Pearson %%95 [%.3f, %.3f])"
      % (ofs, 0.3+TS+ofs, d0, N, n*k, len(oran_bk), np.median(tb), *np.percentile(tb, [25, 75]), ph, *np.percentile(bs, [2.5, 97.5]), tam_bk, len(oran_bk), cp.low, cp.high))
