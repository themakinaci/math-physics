"""Temas modeli doğrulaması (sürüm 2).

1) e: düz yüz ve köşe, v = 0.3–2.0 m/s (başlangıç hızıyla), iki dt.
2) μ: eğik taban; zar tan θ < μ'de durmalı, tan θ > μ'de g·(sin θ − μ·cos θ) ivmesiyle kaymalı.
   İvme, zar bardak duvarına varmadan biten T1–T2 penceresinde hızdan ölçülür.
3) Eğik çarpma: düz yüzle v_n = 1 m/s. Katı cisim, dönmesiz Coulomb öngörüsü
   v_t' = max(0, v_t − μ(1 + e)v_n); 0 yapışma demektir, e aynı çarpmada ölçülen değerdir.
   Açısal hız ω_y ve alt yüzün kayma hızı v_t' − ω_y·A/2 birlikte yazılır.
4) Yapışma: katı cisimde kaymanın duracağı çarpmada kalan teğet hız oranı; yumuşak temas için e² beklenir.
5) En derin nüfuz.
"""
import math
import numpy as np
import mujoco
import model

RR, A, G = model.RR, model.A, 9.81
DT = 1.5625e-5        # asıl koşunun adımı
T1, T2 = 0.05, 0.25   # eğik taban ölçüm penceresi (s)
YUKS_KOSE = (A / 2 - RR) * math.sqrt(3) + RR   # köşe aşağıdayken merkez yüksekliği


def kur(dt, dr, mu):
    m = mujoco.MjModel.from_xml_string(model.mjcf(dt=dt, dampratio=dr, mu=mu))
    return m, mujoco.MjData(m)


def kose_quat():
    u = np.array([1, 1, 1]) / math.sqrt(3)
    ax = np.cross(u, [0, 0, -1.0]); ax /= np.linalg.norm(ax)
    ang = math.acos(np.dot(u, [0, 0, -1.0]))
    return np.r_[math.cos(ang / 2), math.sin(ang / 2) * ax]


def carpma(m, d, vn, vt=0.0, kose=False, egim=0.0):
    mujoco.mj_resetData(m, d)
    d.qpos[m.joint("by").qposadr[0]] = egim
    j = m.joint("zar"); q0, v0 = j.qposadr[0], j.dofadr[0]
    alt = YUKS_KOSE if kose else A / 2
    d.qpos[q0:q0 + 3] = [0, 0, alt + 2e-4]
    d.qpos[q0 + 3:q0 + 7] = kose_quat() if kose else [1, 0, 0, 0]
    d.qvel[v0:v0 + 3] = [vt, 0, -vn]
    zg = m.geom("zar").id
    temas_oldu = False
    vz_son = vx_son = wy_son = None
    min_d = 0
    while d.time < 0.2:
        mujoco.mj_step(m, d)
        temas = False
        for c in d.contact[:d.ncon]:
            if zg in (c.geom[0], c.geom[1]):
                temas = True; min_d = min(min_d, c.dist)
        if temas:
            temas_oldu = True
        elif temas_oldu:
            vz_son, vx_son = d.qvel[v0 + 2], d.qvel[v0]
            R = d.body("zar").xmat.reshape(3, 3)
            wy_son = float((R @ d.qvel[v0 + 3:v0 + 6])[1])   # dünya çerçevesinde
            break
    # temas anındaki gerçek yaklaşma hızı: 0.2 mm serbest düşüşte değişim
    vn_gercek = math.sqrt(vn ** 2 + 2 * 9.81 * 2e-4)
    return vz_son / vn_gercek, vx_son, min_d * 1e3, wy_son, vn_gercek


def egik_duzlem(m, d, egim):
    """Eğik tabanda T1–T2 penceresindeki ortalama ivme (m/s²), zarın toplam kayması (mm), temassız adım oranı."""
    mujoco.mj_resetData(m, d)
    hj, j = m.joint("by"), m.joint("zar"); q0, v0 = j.qposadr[0], j.dofadr[0]
    # zar eğik tabanda yüzü üstüne, taban çerçevesinde oturtulur;
    # (0, 0, A/2) noktası pivot etrafında y ekseninde egim kadar döner
    c, s = math.cos(egim), math.sin(egim)
    lz = A / 2 + 2e-5 - model.PIVOT_Z
    d.qpos[q0:q0 + 3] = [s * lz, 0, c * lz + model.PIVOT_Z]
    d.qpos[q0 + 3:q0 + 7] = [math.cos(egim / 2), 0, math.sin(egim / 2), 0]
    x0 = d.qpos[q0:q0 + 3].copy(); t, v, bos = [], [], 0
    while d.time < T2:
        d.qpos[hj.qposadr[0]] = egim; d.qvel[hj.dofadr[0]] = 0
        mujoco.mj_step(m, d)
        if d.time >= T1:
            t.append(d.time); v.append(d.qvel[v0] * c - d.qvel[v0 + 2] * s)   # yamaç aşağı hız
            bos += all(k.dist >= 0 for k in d.contact[:d.ncon])
    return np.polyfit(t, v, 1)[0], np.linalg.norm(d.qpos[q0:q0 + 3] - x0) * 1e3, bos / len(t)


def main():
    for dr, mu in [(0.25, 0.3), (0.075, 0.3), (0.5, 0.3)]:
        for dt in [3.125e-5, 1.5625e-5]:
            m, d = kur(dt, dr, mu)
            yuz = [carpma(m, d, v) for v in (0.3, 0.7, 1.4, 2.0)]
            kose = [carpma(m, d, v, kose=True) for v in (0.7, 1.4)]
            print("dampratio %.3f dt %.4g ms | e yuz (0.3/0.7/1.4/2.0 m/s): %s | e kose kutle (0.7/1.4): %s | en derin nufuz %.3f mm"
                  % (dr, dt * 1e3, " ".join("%.3f" % y[0] for y in yuz), " ".join("%.3f" % k[0] for k in kose),
                     min(y[2] for y in yuz + kose)))
    for mu in (0.2, 0.3, 0.5):
        m, d = kur(DT, 0.25, mu)
        esik = math.degrees(math.atan(mu))
        for ek in (-3, 3):
            a = math.radians(esik + ek)
            kuram = max(0.0, G * (math.sin(a) - mu * math.cos(a)))
            ivme, yol, _ = egik_duzlem(m, d, a)
            print("egik taban mu %.1f (esik %.1f°), %.1f°: ivme %.3f m/s2, kuram %.3f m/s2, toplam kayma %.2f mm (duvara 32 mm)"
                  % (mu, esik, esik + ek, round(ivme, 3) + 0.0, kuram, yol))
    a = math.atan(0.5) + math.radians(3)
    for ad, dt, koni, it in (("eliptik koni (temel)", DT, mujoco.mjtCone.mjCONE_ELLIPTIC, 100),
                             ("eliptik koni, 1000 iterasyon", DT, mujoco.mjtCone.mjCONE_ELLIPTIC, 1000),
                             ("eliptik koni, dt/2", DT / 2, mujoco.mjtCone.mjCONE_ELLIPTIC, 100),
                             ("piramit koni", DT, mujoco.mjtCone.mjCONE_PYRAMIDAL, 100)):
        m, d = kur(dt, 0.25, 0.5); m.opt.cone = koni; m.opt.iterations = it
        ivme, _, bos = egik_duzlem(m, d, a)
        print("egik taban mu 0.5, %s: ivme %.3f m/s2, temassiz adim orani %.2f" % (ad, ivme, bos))
    for vt in (0.3, 1.0, 2.0):
        for mu in (0.2, 0.3, 0.5):
            m, d = kur(DT, 0.25, mu)
            e, vx, _, wy, vn = carpma(m, d, 1.0, vt=vt)
            print("egik carpma v_t %.1f m/s mu %.1f: e_n %.3f, v_t' benzetim %.3f m/s, kati cisim %.3f m/s, omega_y %.1f rad/s, alt yuzun kayma hizi %.3f m/s"
                  % (vt, mu, e, vx, max(0.0, vt - mu * (1 + e) * vn), round(wy, 1) + 0.0, vx - wy * A / 2))
    for dr in (0.5, 0.25, 0.075):
        for tc in (0.0005, 0.001, 0.002):
            dt = min(DT, tc / 64)
            m = mujoco.MjModel.from_xml_string(model.mjcf(dt=dt, timeconst=tc, dampratio=dr, mu=0.5))
            e, vx, *_ = carpma(m, mujoco.MjData(m), 1.0, vt=0.1)
            print("yapisma dampratio %.3f timeconst %.1f ms (v_t 0.1 m/s, mu 0.5): kalan kayma orani %.3f, e_n^2 %.3f" % (dr, tc * 1e3, vx / 0.1, e * e))


if __name__ == "__main__":
    main()
