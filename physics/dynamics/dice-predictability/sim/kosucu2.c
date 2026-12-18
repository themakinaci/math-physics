/* Bardakta zar koşucusu, sürüm 2 (MuJoCo C API).
 * Kullanım: kosucu2 model.xml [iz_klasoru] < isler.txt
 * İş satırı: no dt Ts B yuz0 yaw0 x0 y0 dx dy dyaw iz
 *   yuz0: başlangıçta üstteki yüz (1..6), yaw0: düşey eksen etrafında dönme (rad)
 *   dx, dy (m), dyaw (rad): düzlem içi pertürbasyon (zar tabanda kalır, gömülme olmaz)
 * Çıktı satırı:
 *   no sonuc durdu sert sert_plato olay_plato t_son kacti min_mesafe_mm aci_derece v_son w_son bozma_bekliyor
 *   sonuc: 1..6, 0 belirsiz (en yakın yüz normali +z'ye 10 dereceden uzak), -1 kaçtı/anormal
 *   durdu: 1 durma ölçütü sağlandı, 0 süre doldu
 *   sert: bağıl normal hızı 0.1 m/s'yi aşan yeni temas sayısı (bütün koşu)
 *   sert_plato: aynı sayım, yalnızca sabit genlikli sallama evresinde
 *   olay_plato: plato evresinde sert çarpmalar, her sayılan olaydan sonra OLAY_ARA s sabit ölü süreyle (ses tepesi sayımıyla aynı kural)
 *   min_mesafe_mm: en derin temas nüfuzu (negatif)
 * T_KES ortam değişkeni verilirse koşu o anda kesilir (ayrışma ölçümleri için).
 * Durma ölçütü: sallama bittikten sonra 1 ms örnekleme ile |v| < 2 mm/s ve |ω| < 0.2 rad/s,
 *   0.2 s kesintisiz. En çok DURUL saniye beklenir.
 * Sert çarpma: anahtar = (bardak geom'u, temas noktasının zar çerçevesindeki sekizlisi).
 *   Anahtar SESSIZ süresince görülmediyse ve bağıl normal hız > SERT_V ise sayılır.
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <mujoco/mujoco.h>

#define KALDIR 0.3
#define BIRAK 0.3
#define DURUL 3.0
#define YUKSEK 0.05
#ifndef AX
#define AX 0.02
#endif
#ifndef FR
#define FR 4.0
#endif
#define TH0 (10.0 * M_PI / 180.0)
#define FIZ (M_PI / 3.0)
#define PSI (M_PI / 2.0)
#define RAMPA 0.15
#define RB 0.040
#define HCB 0.050
#define PIVZ 0.045
#define SESSIZ 0.002
#define SERT_V 0.1
#define OLAY_ARA 0.015
#define CARPMA_SURE 0.002
#define MB 1e6
#define IB 1e4

static double s5(double u) {
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  return u * u * u * (10 - 15 * u + 6 * u * u);
}

static double zarf(double tau, double Ts) { /* C2: beşinci dereceden geçiş */
  double r = RAMPA < Ts / 2 ? RAMPA : Ts / 2;
  if (tau <= 0 || tau >= Ts) return 0;
  if (tau < r) return s5(tau / r);
  if (tau > Ts - r) return s5((Ts - tau) / r);
  return 1;
}

static void hareket(double t, double Ts, double B, double h[3]) {
  double w = 2 * M_PI * FR;
  h[0] = h[1] = h[2] = 0;
  if (t < 0) return;
  if (t < KALDIR) { h[1] = YUKSEK * s5(t / KALDIR); return; }
  double tau = t - KALDIR;
  if (tau < Ts) {
    double e = zarf(tau, Ts);
    h[0] = AX * e * sin(w * tau);
    h[1] = YUKSEK + B * e * sin(w * tau + FIZ);
    h[2] = TH0 * e * sin(w * tau + PSI);
    return;
  }
  tau -= Ts;
  h[1] = YUKSEK * (1 - s5(tau / BIRAK));
}

/* yüz -> başlangıç kuaterniyonu (o yüz +z'ye bakar) */
static void yuz_quat(int y, double q[4]) {
  double s = sqrt(0.5);
  double t[7][4] = {{1,0,0,0}, {1,0,0,0}, {s,0,-s,0}, {s,s,0,0}, {s,-s,0,0}, {s,0,s,0}, {0,1,0,0}};
  memcpy(q, t[y], sizeof(double) * 4);
}

static void quat_carp(const double a[4], const double b[4], double r[4]) {
  r[0] = a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3];
  r[1] = a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2];
  r[2] = a[0]*b[2] - a[1]*b[3] + a[2]*b[0] + a[3]*b[1];
  r[3] = a[0]*b[3] + a[1]*b[2] - a[2]*b[1] + a[3]*b[0];
}

int main(int argc, char **argv) {
  char hata[1000];
  mjModel *m = mj_loadXML(argv[1], NULL, hata, sizeof(hata));
  if (!m) { fprintf(stderr, "%s\n", hata); return 1; }
  const char *izk = argc > 2 ? argv[2] : ".";
  mjData *d = mj_makeData(m);
  int zg = mj_name2id(m, mjOBJ_GEOM, "zar");
  int zb = mj_name2id(m, mjOBJ_BODY, "zar");
  int bb = mj_name2id(m, mjOBJ_BODY, "bardak");
  int qz = m->jnt_qposadr[mj_name2id(m, mjOBJ_JOINT, "zar")];
  int vz = m->jnt_dofadr[mj_name2id(m, mjOBJ_JOINT, "zar")];
  int jb[3] = {mj_name2id(m, mjOBJ_JOINT, "bx"), mj_name2id(m, mjOBJ_JOINT, "bz"),
               mj_name2id(m, mjOBJ_JOINT, "by")};
  const double kut[3] = {MB, MB, IB};
  const int yuz[3][2] = {{2, 5}, {3, 4}, {1, 6}};
  int nanahtar = m->ngeom * 8;
  long *son_gorulme = malloc(sizeof(long) * nanahtar);

  /* ön oturtma: zar 1 üstte, merkezde, duran bardakta 0.3 s, işin dt'siyle; denge yüksekliği */
  double z_denge = 0, oturtma_dt = -1;
  const char *kes = getenv("T_KES");
  double t_kes = kes ? atof(kes) : 1e9;
  const char *pani = getenv("P_ANI");
  double p_ani = pani ? atof(pani) : -1;
  const char *ptam = getenv("P_TAM");   /* verilirse: 12 boyutlu tam durum bozması, büyüklük P_TAM */
  double p_tam = ptam ? atof(ptam) : 0;
  char satir[512];
  while (fgets(satir, sizeof satir, stdin)) {
    long no; double dt, Ts, B, yaw0, x0, y0, dx, dy, dyaw; int yuz0, iz;
    if (sscanf(satir, "%ld %lf %lf %lf %d %lf %lf %lf %lf %lf %lf %d", &no, &dt, &Ts, &B, &yuz0,
               &yaw0, &x0, &y0, &dx, &dy, &dyaw, &iz) != 12) continue;
    m->opt.timestep = dt;
    if (dt != oturtma_dt) {
      mj_resetData(m, d);
      d->qpos[qz + 2] = 0.008 + 1e-5;
      while (d->time < 0.3) {
        for (int i = 0; i < 3; i++) { d->qpos[m->jnt_qposadr[jb[i]]] = 0; d->qvel[m->jnt_dofadr[jb[i]]] = 0; }
        mj_step(m, d);
      }
      z_denge = d->qpos[qz + 2];
      oturtma_dt = dt;
    }
    mj_resetData(m, d);
    double qy[4] = {cos((yaw0 + dyaw) / 2), 0, 0, sin((yaw0 + dyaw) / 2)}, qf[4], q[4];
    yuz_quat(yuz0, qf);
    quat_carp(qy, qf, q);
    int gec_boz = p_ani > 0;
    if (gec_boz) { qy[0] = cos(yaw0 / 2); qy[3] = sin(yaw0 / 2); quat_carp(qy, qf, q); }
    d->qpos[qz] = x0 + (gec_boz ? 0 : dx); d->qpos[qz + 1] = y0 + (gec_boz ? 0 : dy); d->qpos[qz + 2] = z_denge;
    for (int i = 0; i < 4; i++) d->qpos[qz + 3 + i] = q[i];
    for (int i = 0; i < nanahtar; i++) son_gorulme[i] = -1000000;
    FILE *fi = NULL;
    if (iz) { char ad[600]; snprintf(ad, sizeof ad, "%s/iz_%ld.txt", izk, no); fi = fopen(ad, "w"); }
    double t_bit = KALDIR + Ts + BIRAK, t_max = t_bit + DURUL;
    double p0 = KALDIR + RAMPA, p1 = KALDIR + Ts - RAMPA;
    long adim = 0, sert = 0, sert_plato = 0, olay_plato = 0, sessiz_adim = (long)ceil(SESSIZ / dt);
    int kacti = 0, durdu = 0;
    double son_sert = -1, son_olay = -1, sakin = 0, sonraki_sakin = t_bit, sonraki_iz = 0, min_mesafe = 0, h = 1e-6;
    if (t_max > t_kes) t_max = t_kes;
    while (d->time < t_max) {
      double ha[3], hg[3], hi[3];
      hareket(d->time, Ts, B, ha);
      hareket(d->time - h, Ts, B, hg);
      hareket(d->time + h, Ts, B, hi);
      for (int i = 0; i < 3; i++) {
        int a = m->jnt_dofadr[jb[i]];
        d->qpos[m->jnt_qposadr[jb[i]]] = ha[i];
        d->qvel[a] = (hi[i] - hg[i]) / (2 * h);
        d->qfrc_applied[a] = kut[i] * (hi[i] - 2 * ha[i] + hg[i]) / (h * h);
      }
      if (gec_boz && d->time >= p_ani) {
        int tem = 0;
        for (int i = 0; i < d->ncon; i++) if (d->contact[i].geom[0] == zg || d->contact[i].geom[1] == zg) tem = 1;
        if (!tem && (dx != 0 || dy != 0 || dyaw != 0)) {
          double q_eski[4], R_eski[9], w_dunya[3];
          for (int k = 0; k < 4; k++) q_eski[k] = d->qpos[qz + 3 + k];
          mju_quat2Mat(R_eski, q_eski);
          if (p_tam > 0) {
            /* 12 boyutlu rastgele yön (iş numarasıyla tohumlanır); ölçekler L, 1 rad, V, Ω */
            unsigned long long z_ = (unsigned long long)no * 0x9E3779B97F4A7C15ULL + 0x632BE59BD9B4E019ULL;
            z_ = (z_ ^ (z_ >> 30)) * 0xBF58476D1CE4E5B9ULL; z_ = (z_ ^ (z_ >> 27)) * 0x94D049BB133111EBULL; z_ ^= z_ >> 31;
            unsigned short tohum[3] = {(unsigned short)(z_ & 0xffff), (unsigned short)((z_ >> 16) & 0xffff), (unsigned short)((z_ >> 32) & 0xffff)};
            for (int k = 0; k < 5; k++) erand48(tohum);
            double u[12], nn = 0;
            for (int k = 0; k < 12; k++) {
              double a = erand48(tohum), b = erand48(tohum);
              u[k] = sqrt(-2 * log(a + 1e-300)) * cos(2 * M_PI * b); nn += u[k] * u[k];
            }
            nn = sqrt(nn);
            const double Ld = 0.008, Vd = 0.5, Wd = 0.5 / 0.008;
            double dw_dunya[3];
            for (int k = 0; k < 3; k++) {
              d->qpos[qz + k] += p_tam * Ld * u[k] / nn;
              d->qvel[vz + k] += p_tam * Vd * u[6 + k] / nn;
              dw_dunya[k] = p_tam * Wd * u[9 + k] / nn;
            }
            double rv[3] = {p_tam * u[3] / nn, p_tam * u[4] / nn, p_tam * u[5] / nn}, dq[4], q2[4];
            double th = sqrt(rv[0]*rv[0] + rv[1]*rv[1] + rv[2]*rv[2]);
            dq[0] = cos(th / 2);
            for (int k = 0; k < 3; k++) dq[1 + k] = th > 0 ? sin(th / 2) * rv[k] / th : 0;
            quat_carp(dq, d->qpos + qz + 3, q2);
            for (int k = 0; k < 4; k++) d->qpos[qz + 3 + k] = q2[k];
            /* dünya açısal hızına Δω ekle, sonra gövdeye çevir (aşağıda) */
            mju_mulMatVec(w_dunya, R_eski, d->qvel + vz + 3, 3, 3);
            for (int k = 0; k < 3; k++) w_dunya[k] += dw_dunya[k];
            { double R_yeni[9], wb[3]; mju_quat2Mat(R_yeni, d->qpos + qz + 3); mju_mulMatTVec(wb, R_yeni, w_dunya, 3, 3);
              for (int k = 0; k < 3; k++) d->qvel[vz + 3 + k] = wb[k]; }
            fprintf(stderr, "bozma %ld t=%.5f\n", no, d->time);
            gec_boz = 0;
            goto bozma_bitti;
          } else {
            /* havada: konumu ve dünya düşeyi etrafındaki yönelimi kaydır */
            d->qpos[qz] += dx; d->qpos[qz + 1] += dy;
            double dq[4] = {cos(dyaw / 2), 0, 0, sin(dyaw / 2)}, q2[4];
            quat_carp(dq, d->qpos + qz + 3, q2);
            for (int k = 0; k < 4; k++) d->qpos[qz + 3 + k] = q2[k];
          }
          /* ω gövde çerçevesinde: önce eski yönelimle dünyaya, sonra yeni yönelimle gövdeye */
          {
            double R_yeni[9], wb[3];
            mju_mulMatVec(w_dunya, R_eski, d->qvel + vz + 3, 3, 3);
            mju_quat2Mat(R_yeni, d->qpos + qz + 3);
            mju_mulMatTVec(wb, R_yeni, w_dunya, 3, 3);
            for (int k = 0; k < 3; k++) d->qvel[vz + 3 + k] = wb[k];
          }
          fprintf(stderr, "bozma %ld t=%.5f\n", no, d->time);
          gec_boz = 0;
        }
      }
      bozma_bitti:;
      mj_step(m, d);
      adim++;
      int bu_adim_sert = 0;
      for (int i = 0; i < d->ncon; i++) {
        mjContact *c = d->contact + i;
        int g = c->geom[0] == zg ? c->geom[1] : (c->geom[1] == zg ? c->geom[0] : -1);
        if (g < 0) continue;
        if (c->dist < min_mesafe) min_mesafe = c->dist;
        /* temas noktasının zar çerçevesindeki sekizlisi */
        double r[3], rl[3];
        for (int k = 0; k < 3; k++) r[k] = c->pos[k] - d->xpos[3*zb+k];
        mju_mulMatTVec(rl, d->xmat + 9*zb, r, 3, 3);
        int anahtar = g * 8 + (rl[0] > 0) + 2 * (rl[1] > 0) + 4 * (rl[2] > 0);
        if (adim - son_gorulme[anahtar] > sessiz_adim && !bu_adim_sert && d->time - son_sert > CARPMA_SURE) {
          double vz6[6], vb6[6], rb[3], pz[3], pb[3];
          mj_objectVelocity(m, d, mjOBJ_XBODY, zb, vz6, 0);
          mj_objectVelocity(m, d, mjOBJ_XBODY, bb, vb6, 0);
          for (int k = 0; k < 3; k++) rb[k] = c->pos[k] - d->xpos[3*bb+k];
          mju_cross(pz, vz6, r); mju_cross(pb, vb6, rb);
          /* normal zardan bardağa doğru yönlendirilir; yaklaşma pozitif */
          double isaret = c->geom[0] == zg ? 1.0 : -1.0, vn = 0;
          for (int k = 0; k < 3; k++) vn += ((vz6[3+k] + pz[k]) - (vb6[3+k] + pb[k])) * c->frame[k] * isaret;
          if (vn > SERT_V) {
            bu_adim_sert = 1; son_sert = d->time;
            sert++;
            if (d->time >= p0 && d->time <= p1) {
              sert_plato++;
              if (d->time - son_olay > OLAY_ARA) { olay_plato++; son_olay = d->time; }
            }
          }
        }
        son_gorulme[anahtar] = adim;
      }
      if (fi && d->time >= sonraki_iz - 1e-12) {
        fprintf(fi, "%.5f", d->time);
        for (int k = 0; k < 7; k++) fprintf(fi, " %.15e", d->qpos[qz + k]);
        double Rz[9], wd[3];
        mju_quat2Mat(Rz, d->qpos + qz + 3);
        mju_mulMatVec(wd, Rz, d->qvel + vz + 3, 3, 3);
        for (int k = 0; k < 3; k++) fprintf(fi, " %.15e", d->qvel[vz + k]);
        for (int k = 0; k < 3; k++) fprintf(fi, " %.15e", wd[k]);
        fprintf(fi, " %ld\n", sert);
        sonraki_iz += 0.001;
      }
      {
        double px = d->xpos[3*zb] - ha[0], py = d->xpos[3*zb+1], pz = d->xpos[3*zb+2] - ha[1] - PIVZ;
        double cc = cos(ha[2]), ss = sin(ha[2]);
        double lx = cc*px - ss*pz, lz = ss*px + cc*pz + PIVZ;
        double rr = sqrt(lx*lx + py*py), dz = lz - HCB;
        int dis = lz < -0.002 || (lz < HCB ? rr > RB + 0.002 : sqrt(rr*rr + dz*dz) > RB + 0.002);
        if (dis || min_mesafe < -0.002) { kacti = 1; break; }
      }
      if (d->time > t_bit && d->time >= sonraki_sakin) {
        sonraki_sakin += 0.001;
        double v = 0, w = 0;
        for (int i = 0; i < 3; i++) { v += d->qvel[vz+i]*d->qvel[vz+i]; w += d->qvel[vz+3+i]*d->qvel[vz+3+i]; }
        if (sqrt(v) < 2e-3 && sqrt(w) < 0.2) sakin += 0.001; else sakin = 0;
        if (sakin >= 0.2) { durdu = 1; break; }
      }
    }
    if (fi) fclose(fi);
    int sonuc = -1; double aci = 180;
    if (!kacti) {
      double *R = d->xmat + 9*zb;
      double en = -2; int ek = 0, isr = 0;
      for (int j = 0; j < 3; j++) {
        double zc = R[6 + j];
        if (fabs(zc) > en) { en = fabs(zc); ek = j; isr = zc > 0 ? 0 : 1; }
      }
      aci = acos(en > 1 ? 1 : en) * 180 / M_PI;
      sonuc = aci > 10 ? 0 : yuz[ek][isr];
    }
    double vv = 0, ww = 0;
    for (int i = 0; i < 3; i++) { vv += d->qvel[vz+i]*d->qvel[vz+i]; ww += d->qvel[vz+3+i]*d->qvel[vz+3+i]; }
    printf("%ld %d %d %ld %ld %ld %.4f %d %.4f %.3f %.2e %.2e %d\n", no, sonuc, durdu, sert, sert_plato, olay_plato,
           d->time, kacti, min_mesafe * 1e3, aci, sqrt(vv), sqrt(ww), gec_boz);
    fflush(stdout);
  }
  free(son_gorulme);
  mj_deleteData(d); mj_deleteModel(m);
  return 0;
}
