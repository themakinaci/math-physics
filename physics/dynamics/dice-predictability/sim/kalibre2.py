"""Temas modeli doğrulaması (sürüm 2).

1) e: düz yüz ve köşe, v = 0.3–2.0 m/s (başlangıç hızıyla), iki dt.
2) μ: eğik taban; zar tan θ < μ'de durmalı, tan θ > μ'de kaymalı.
3) Eğik çarpma: düz yüzle v_n = 1 m/s, v_t = 1 m/s; Coulomb (kayan çarpma) öngörüsü
   v_t' = v_t − μ(1 + e)v_n ile karşılaştırma.
4) En derin nüfuz.
"""
import math
import sys
import numpy as np
import mujoco
import model

RR, A = model.RR, model.A
YUKS_KOSE = (A / 2 - RR) * math.sqrt(3) + RR   # köşe aşağıdayken merkez yüksekliği


def kur(dt, dr, mu):
    open("kal.xml", "w").write(model.mjcf(dt=dt, dampratio=dr, mu=mu))
    m = mujoco.MjModel.from_xml_path("kal.xml")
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
    vz_son = vx_son = None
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
            break
    # temas anındaki gerçek yaklaşma hızı: 0.2 mm serbest düşüşte değişim
    vn_gercek = math.sqrt(vn ** 2 + 2 * 9.81 * 2e-4)
    return vz_son / vn_gercek, vx_son, min_d * 1e3


def egik_duzlem(m, d, egim):
    mujoco.mj_resetData(m, d)
    hj = m.joint("by")
    j = m.joint("zar"); q0 = j.qposadr[0]
    # zar eğik tabanda yüzü üstüne, taban çerçevesinde oturtulur
    c, s = math.cos(egim), math.sin(egim)
    piv = model.PIVOT_Z
    # taban çerçevesinde (0, 0, A/2) noktası, pivot etrafında y ekseninde egim kadar döner
    lz = A / 2 + 2e-5 - piv
    d.qpos[q0:q0 + 3] = [s * lz, 0, c * lz + piv]
    d.qpos[q0 + 3:q0 + 7] = [math.cos(egim / 2), 0, math.sin(egim / 2), 0]
    while d.time < 0.4:
        d.qpos[hj.qposadr[0]] = egim; d.qvel[hj.dofadr[0]] = 0
        mujoco.mj_step(m, d)
        if d.time < 0.1:
            x01 = d.qpos[q0:q0 + 3].copy()
    return np.linalg.norm(d.qpos[q0:q0 + 3] - x01) * 1e3  # son 0.3 s'deki yer değiştirme (mm)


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
        m, d = kur(3.125e-5, 0.25, mu)
        esik = math.degrees(math.atan(mu))
        r = ["%.0f°: %.3f mm" % (math.degrees(a), egik_duzlem(m, d, a))
             for a in (math.radians(esik - 3), math.radians(esik + 3))]
        print("mu %.1f (esik %.1f°): 0.3 s'de kayma  %s" % (mu, esik, "  ".join(r)))
    for mu in (0.2, 0.3, 0.5):
        m, d = kur(3.125e-5, 0.25, mu)
        e, vx, _ = carpma(m, d, 1.0, vt=1.0)
        e_ = 0.5
        ong = 1.0 - mu * (1 + e_) * 1.0
        print("egik carpma mu %.1f: v_t' benzetim %.3f m/s, Coulomb (kayan, donmesiz) %.3f m/s, e_n %.3f" % (mu, vx, ong, e))


if __name__ == "__main__":
    main()
