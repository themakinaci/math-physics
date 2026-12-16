"""Oxford MAT 2013, Soru 6: alinlarina sayi yazilan mantikcilar.

Alice'in sayisi A, Bob'un sayisi B; |A - B| = 1. Alice B'yi, Bob A'yi gorur.
Olasi durumlar (A, B) ciftleridir; her aciklama ortak bilgiye eklenir ve
kumeyi daraltir. Alice'in bilgisi bir satira (sabit B), Bob'un bilgisi bir
sutuna (sabit A) karsilik gelir.

Uc sik kaba kuvvetle cozulur. Animasyon (iii) sikkini gosterir: 10 x 10
izgarada 18 durum, her aciklamadan sonra 16, 8 ve 2 durum kalir.

Calistirma:  python solve.py          (PNG + GIF)
             python solve.py --no-gif (yalnizca PNG)
"""

import sys
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

OUT = Path(__file__).resolve().parent / "output"
SQUARES = {1, 4, 9}
PRIMES = {2, 3, 5, 7}


# ------------------------------------------------------------ hesap
def pairs(lo, hi, cond=lambda a, b: True):
    return {(a, b) for a in range(lo, hi + 1) for b in range(lo, hi + 1)
            if abs(a - b) == 1 and cond(a, b)}


def alice_knows(S, b):
    """Alice B'yi gorur; ayni B'ye karsilik tek A kaldiysa sayisini bilir."""
    return len({a for a, bb in S if bb == b}) == 1


def bob_knows(S, a):
    return len({b for aa, b in S if aa == a}) == 1


def alice_says(S, knows):
    return {(a, b) for a, b in S if alice_knows(S, b) == knows}


def bob_says(S, knows):
    return {(a, b) for a, b in S if bob_knows(S, a) == knows}


def charlie_iii(S):
    """'Bunu soyleseydim sayini bilirdin': kare olup olmama cevabi Alice'in
    adaylarini ayirir. Iki okuma: her cevapta ayirir / gercek cevapta ayirir."""
    def every_answer(a, b):
        cand = {x for x, bb in S if bb == b}
        return all(len({x for x in cand if (x in SQUARES) == ans}) <= 1
                   for ans in (True, False))

    def true_answer(a, b):
        cand = {x for x, bb in S if bb == b}
        return len({x for x in cand if (x in SQUARES) == (a in SQUARES)}) == 1

    r1 = {p for p in S if every_answer(*p)}
    r2 = {p for p in S if true_answer(*p)}
    assert r1 == r2, "iki okuma ayrisiyor"
    return r1


def solve_i(upper=60):
    """(i) Ust sinir yok; sonlu bir ust sinirla sinanir. Ust sinirdaki
    durum yalnizca yapay sinirdan dogar ve atilir."""
    S = alice_says(pairs(1, upper), True)
    return {(a, b) for a, b in S if b < upper}


def stages_ii():
    S0 = pairs(1, 10, lambda a, b: a in PRIMES)
    S1 = alice_says(S0, False)
    S2 = bob_says(S1, False)
    return [S0, S1, S2]


def stages_iii():
    S0 = pairs(1, 10)
    S1 = alice_says(S0, False)
    S2 = charlie_iii(S1)
    S3 = bob_says(S2, False)
    return [S0, S1, S2, S3]


STAGES = stages_iii()
ALL = sorted(STAGES[0])


# ------------------------------------------------------------ zaman cizelgesi
# Her asamada elenen noktalar 1.5 sn'de soner.
FADES = [(4.6, 6.1), (7.6, 9.1), (10.6, 12.1)]
T_FINAL = (13.3, 14.8)
T_SQ = FADES[1][0]          # tam kare sutunlari Charlie'nin adimiyla gorunur
END = 20.0
LABELS = ["", "Alice: “Bilmiyorum.”", "Charlie: “Bunu söyleseydim sayını bilirdin.”",
          "Bob: “Bilmiyorum.”"]


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def removed_at(p):
    """Noktanin elendigi asama (1, 2, 3) ya da hic elenmiyorsa None."""
    for i in range(1, 4):
        if p not in STAGES[i]:
            return i
    return None


def fade_of(p, t):
    """0: tam dolu, 1: tamamen sonmus."""
    i = removed_at(p)
    if i is None:
        return 0.0
    t0, t1 = FADES[i - 1]
    return float(ease((t - t0) / (t1 - t0)))


def stage_of(t):
    s = 0
    for i, (t0, _) in enumerate(FADES, 1):
        if t >= t0:
            s = i
    return s


def blank(ax):
    ax.clear()
    ax.set_facecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def _mix(c0, c1, w):
    """Iki renk arasinda dogrusal karisim (w = 0 -> c0)."""
    a = np.array([int(c0[i:i + 2], 16) for i in (1, 3, 5)], float)
    b = np.array([int(c1[i:i + 2], 16) for i in (1, 3, 5)], float)
    return "#" + "".join(f"{int(round(v)):02X}" for v in a + (b - a) * w)


# ------------------------------------------------------------ izgara
def draw_grid(ax, t, lw=1.0, px=16, ms=11.0, lab_dx=0.42):
    blank(ax)
    ax.set_xlim(-0.35, 11.1)
    ax.set_ylim(-0.35, 11.1)
    ax.set_aspect("equal")
    fs = st.pt(px)
    a0 = ease(t / 0.8)
    # eksenler
    ax.plot([0.3, 10.7], [0.3, 0.3], color=st.MUTED, lw=0.9 * lw, alpha=a0)
    ax.plot([0.3, 0.3], [0.3, 10.7], color=st.MUTED, lw=0.9 * lw, alpha=a0)
    sq = ease((t - T_SQ) / 0.8)
    for v in range(1, 11):
        ax.plot([v, v], [0.3, 0.18], color=st.MUTED, lw=0.8 * lw, alpha=a0)
        ax.plot([0.3, 0.18], [v, v], color=st.MUTED, lw=0.8 * lw, alpha=a0)
        col = _mix(st.MUTED, st.INK, sq) if v in SQUARES else st.MUTED
        ax.text(v, 0.05, f"{v}", color=col, fontsize=fs * 0.85, ha="center", va="top",
                alpha=a0, fontweight="semibold" if (v in SQUARES and sq > 0.5) else "regular")
        ax.text(0.05, v, f"{v}", color=st.MUTED, fontsize=fs * 0.85, ha="right",
                va="center", alpha=a0)
    ax.text(10.95, 0.05, "$A$", color=st.MUTED, fontsize=fs, ha="right", va="top", alpha=a0)
    ax.text(0.05, 10.95, "$B$", color=st.MUTED, fontsize=fs, ha="right", va="top", alpha=a0)
    # tam kare sutunlari (A = 1, 4, 9)
    for v in SQUARES:
        ax.plot([v, v], [0.45, 10.55], color=st.FAINT, lw=0.8 * lw, ls=(0, (2, 3)),
                alpha=sq, zorder=1)
    ax.text(10.7, 10.7, "kesikli: tam kare A", color=st.MUTED, fontsize=fs * 0.8,
            ha="right", va="top", alpha=sq)
    # B = A dogrusuna paralel iki dogru, soluk rehber
    g = ease((t - 0.4) / 0.8)
    ax.plot([1, 9], [2, 10], color=st.FAINT, lw=0.7 * lw, alpha=0.6 * g, zorder=1)
    ax.plot([2, 10], [1, 9], color=st.FAINT, lw=0.7 * lw, alpha=0.6 * g, zorder=1)
    # noktalar
    fin = ease((t - T_FINAL[0]) / (T_FINAL[1] - T_FINAL[0]))
    for i, (a, b) in enumerate(ALL):
        ap = ease((t - 0.6 - 0.08 * i) / 0.5)
        if ap <= 0:
            continue
        f = fade_of((a, b), t)
        face = _mix(st.INK, st.BG, f)
        edge = _mix(st.INK, st.FAINT, f)
        size = ms * lw
        if removed_at((a, b)) is None:
            size *= 1 + 0.35 * fin
            ax.plot([a], [b], "o", ms=size * 1.9, mfc="none", mec=st.INK, mew=1.0 * lw,
                    alpha=ap * fin, zorder=4)
        ax.plot([a], [b], "o", ms=size, mfc=face, mec=edge, mew=1.4 * lw, alpha=ap, zorder=5)
    # kalan iki noktanin etiketi
    for a, b in sorted(STAGES[3]):
        ax.text(a + lab_dx, b, f"({a}, {b})", color=st.INK, fontsize=fs * 0.85,
                ha="left", va="center", alpha=fin, zorder=6)


def readout_text(t):
    if t < 2.5:                # 18 noktanin hepsi belirdikten sonra
        return ""
    s = stage_of(t)
    # sayi, sonme bittiginde guncellenir
    n = len(STAGES[0])
    for i, (_, t1) in enumerate(FADES, 1):
        if t >= t1:
            n = len(STAGES[i])
    head = LABELS[s] + "  ·  " if s else ""
    if t >= T_FINAL[0]:
        return "Kalan durum: 2  ·  $A = 4$"
    return f"{head}Kalan durum: {n}"


def right_column(fig):
    col = st.Column(fig)
    col.title("Mantıkçıların alnındaki sayılar", "Oxford MAT 2013 · Soru 6 (iii)")
    col.step(1, "Soru",
             ["Charlie, Alice'in (A) ve Bob'un (B) alnına 1 ile 10 arasında",
              "(uçlar dahil), farkı 1 olan birer doğal sayı yazar ve bunu söyler.",
              "Her biri yalnızca diğerininkini görür. Üçü de doğruyu söyleyen",
              "mantıkçıdır. Alice: “Sayımı bilmiyorum. Sayım tam kare mi?”",
              "Charlie: “Bunu söyleseydim sayını bilirdin.”",
              "Bob: “Sayımı bilmiyorum.” Alice'in sayısı A nedir?"])
    col.step(2, "Alice bilmiyor",
             ["B = 1 ya da B = 10 olsaydı tek aday kalırdı."],
             [r"$B \notin \{1, 10\}$"])
    col.step(3, "Charlie",
             ["Cevap B − 1 ve B + 1'den tam olarak biri tam kareyse",
              "adayları ayırır."],
             [r"$B \in \{2, 3, 5, 8\}$"])
    col.step(4, "Bob bilmiyor",
             ["A = 4 dışında, nokta kalan her sütunda tek nokta vardır."],
             [r"$A = 4, \quad B \in \{3, 5\}$"])
    col.y += 8
    col.note("Kaynak: University of Oxford, Mathematics Admissions Test, 6 Kasım 2013")
    return col


# ------------------------------------------------------------ duzen
GRID_BOX = (80, 90, 800, 810)


def layout(fig):
    ag = st.panel(fig, GRID_BOX)
    x0, _, x1, y1 = st.LEFT
    ro = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    return ag, ro


def render_factory(ag, ro, lw=1.0, px=16, ms=11.0):
    def render(t):
        draw_grid(ag, t, lw, px, ms)
        ro.set_text(readout_text(t))
    return render


def report():
    print("(i)  ", sorted(solve_i()))
    s2 = stages_ii()
    print("(ii) ", " -> ".join(str(len(s)) for s in s2), sorted(s2[-1]))
    s3 = STAGES
    print("(iii)", " -> ".join(str(len(s)) for s in s3), sorted(s3[-1]))
    print("      Charlie sonrasi B:", sorted({b for _, b in s3[2]}))
    assert solve_i() == {(2, 1)}
    assert {a for a, _ in s2[-1]} == {5} and [len(s) for s in s2] == [8, 4, 2]
    assert {a for a, _ in s3[-1]} == {4} and [len(s) for s in s3] == [18, 16, 8, 2]
    assert {b for _, b in s3[2]} == {2, 3, 5, 8}


def main():
    report()
    fig = st.canvas()
    ag, ro = layout(fig)
    right_column(fig)
    render = render_factory(ag, ro)
    render(16.0)
    st.save_png(fig, OUT / "oxford-mat-2013-q6.png")

    if "--no-gif" in sys.argv:
        return
    fps = 10
    st.save_gif(fig, lambda i: render(i / fps), int(END * fps),
                OUT / "oxford-mat-2013-q6.gif", fps=fps, dpi=60)


if __name__ == "__main__":
    main()
