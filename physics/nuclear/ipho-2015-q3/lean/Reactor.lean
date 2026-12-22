-- IPhO 2015 Teori 3 (Nukleer reaktor tasarimi): kritik geometri, carpismada enerji
-- orani ve yakit cubugunda isi aktarimi sonuclari.
-- Derleme: lake build

module

public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Real.Pi.Bounds

@[expose] public section

-- C-1: Kacagin yaricap yonundeki payi icin ortak ust sinir.
theorem share_bound {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    p ^ 2 * (1 - p) ≤ 4 / 27 := by
  have _ := h1
  have hid : 4 / 27 - p ^ 2 * (1 - p) = (p - 2 / 3) ^ 2 * (p + 1 / 3) := by ring
  have hnonneg : 0 ≤ (p - 2 / 3) ^ 2 * (p + 1 / 3) :=
    mul_nonneg (sq_nonneg (p - 2 / 3)) (by linarith)
  linarith

-- C-1: Ortak esitsizlikte esitlik kosulu (p = 2/3).
theorem share_eq_iff {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    p ^ 2 * (1 - p) = 4 / 27 ↔ p = 2 / 3 := by
  have _ := h1
  have hid : 4 / 27 - p ^ 2 * (1 - p) = (p - 2 / 3) ^ 2 * (p + 1 / 3) := by ring
  have hpos : p + 1 / 3 ≠ 0 := by linarith
  constructor
  · intro heq
    have hzero : (p - 2 / 3) ^ 2 * (p + 1 / 3) = 0 := by linarith
    have hsq : (p - 2 / 3) ^ 2 = 0 := (mul_eq_zero.mp hzero).resolve_right hpos
    have hsub : p - 2 / 3 = 0 := sq_eq_zero_iff.mp hsq
    linarith
  · intro hp
    rw [hp]
    norm_num

private lemma cylinder_sq_identity {j R H B : ℝ} (hj : 0 < j) (hR : 0 < R)
    (hH : 0 < H) (hB : 0 < B) (h : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2) :
    let p := (j / R) ^ 2 / B ^ 2
    0 < p ∧ p < 1 ∧
      (Real.pi * R ^ 2 * H) ^ 2 * (p ^ 2 * (1 - p)) =
        (3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3) ^ 2 * (4 / 27) := by
  intro p
  have hpi : 0 < Real.pi := Real.pi_pos
  have hB2 : 0 < B ^ 2 := sq_pos_of_pos hB
  have hjr : 0 < (j / R) ^ 2 := sq_pos_of_pos (div_pos hj hR)
  have hph : 0 < (Real.pi / H) ^ 2 := sq_pos_of_pos (div_pos hpi hH)
  have hp0 : 0 < p := div_pos hjr hB2
  have h1mp : 1 - p = (Real.pi / H) ^ 2 / B ^ 2 := by
    dsimp [p]
    rw [one_sub_div hB2.ne']
    have : B ^ 2 - (j / R) ^ 2 = (Real.pi / H) ^ 2 := by linarith
    rw [this]
  have hp1 : p < 1 := by
    have : 0 < 1 - p := by rw [h1mp]; exact div_pos hph hB2
    linarith
  refine ⟨hp0, hp1, ?_⟩
  rw [h1mp]
  dsimp [p]
  have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hRhs : (3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3) ^ 2 * (4 / 27) =
      Real.pi ^ 4 * j ^ 4 / B ^ 6 := by
    calc (3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3) ^ 2 * (4 / 27)
        = (Real.sqrt 3 ^ 2 / 3) * (Real.pi ^ 4 * j ^ 4 / B ^ 6) := by ring
      _ = (3 / 3) * (Real.pi ^ 4 * j ^ 4 / B ^ 6) := by rw [hsq3]
      _ = Real.pi ^ 4 * j ^ 4 / B ^ 6 := by ring
  rw [hRhs]
  have hR0 : R ≠ 0 := hR.ne'
  have hH0 : H ≠ 0 := hH.ne'
  have hB0 : B ≠ 0 := hB.ne'
  field_simp [hR0, hH0, hB0]

private lemma le_of_sq_le_sq_pos {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (h : x ^ 2 ≤ y ^ 2) :
    x ≤ y := by
  nlinarith

private lemma eq_of_sq_eq_sq_pos {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (h : x ^ 2 = y ^ 2) :
    x = y := by
  nlinarith

-- C-1: Kritik silindir reaktor icin en kucuk hacim alt siniri.
theorem cylinder_volume_ge {j R H B : ℝ} (hj : 0 < j) (hR : 0 < R)
    (hH : 0 < H) (hB : 0 < B) (h : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2) :
    3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3 ≤ Real.pi * R ^ 2 * H := by
  obtain ⟨hp0, hp1, hid⟩ := cylinder_sq_identity hj hR hH hB h
  have hsb := share_bound hp0 hp1
  set V := Real.pi * R ^ 2 * H
  set L := 3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3
  have hV : 0 < V := by positivity
  have hL : 0 < L := by positivity
  have hsq : L ^ 2 ≤ V ^ 2 := by
    have hmul : V ^ 2 * (((j / R) ^ 2 / B ^ 2) ^ 2 * (1 - (j / R) ^ 2 / B ^ 2)) ≤
        V ^ 2 * (4 / 27) :=
      mul_le_mul_of_nonneg_left hsb (sq_nonneg V)
    linarith
  exact le_of_sq_le_sq_pos hL hV hsq

-- C-1: Silindir hacminin en kucuk degerine ulasma kosulu.
theorem cylinder_volume_eq_iff {j R H B : ℝ} (hj : 0 < j) (hR : 0 < R)
    (hH : 0 < H) (hB : 0 < B) (h : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2) :
    Real.pi * R ^ 2 * H = 3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3 ↔
    (j / R) ^ 2 = 2 * (Real.pi / H) ^ 2 := by
  obtain ⟨hp0, hp1, hid⟩ := cylinder_sq_identity hj hR hH hB h
  set p := (j / R) ^ 2 / B ^ 2
  set V := Real.pi * R ^ 2 * H
  set L := 3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2 / B ^ 3
  have hV : 0 < V := by positivity
  have hL : 0 < L := by positivity
  have hB2 : B ^ 2 ≠ 0 := (sq_pos_of_pos hB).ne'
  have hVL : V = L ↔ p ^ 2 * (1 - p) = 4 / 27 := by
    constructor
    · intro hEq
      have hsq : V ^ 2 * (p ^ 2 * (1 - p)) = V ^ 2 * (4 / 27) := by
        rw [hid, hEq]
      exact mul_left_cancel₀ (sq_pos_of_pos hV).ne' hsq
    · intro hEq
      have hsq : V ^ 2 = L ^ 2 := by
        have : L ^ 2 * (4 / 27) = V ^ 2 * (4 / 27) := by rw [← hid, hEq]
        linarith
      exact eq_of_sq_eq_sq_pos hV hL hsq
  rw [hVL, share_eq_iff hp0 hp1]
  dsimp [p]
  rw [div_eq_iff hB2]
  constructor <;> intro hEq <;> linarith

-- C-1: Hacim sabitken en uygun boyutlarda kacak teriminin en kucuk olmasi.
theorem leakage_min {j R H R0 H0 : ℝ} (hj : 0 < j) (hR : 0 < R) (hH : 0 < H)
    (hR0 : 0 < R0) (hH0 : 0 < H0) (hV : R ^ 2 * H = R0 ^ 2 * H0)
    (hopt : (j / R0) ^ 2 = 2 * (Real.pi / H0) ^ 2) :
    (j / R0) ^ 2 + (Real.pi / H0) ^ 2 ≤ (j / R) ^ 2 + (Real.pi / H) ^ 2 := by
  set S0 := (j / R0) ^ 2 + (Real.pi / H0) ^ 2
  set S := (j / R) ^ 2 + (Real.pi / H) ^ 2
  have hS0 : 0 < S0 := by positivity
  have hS : 0 < S := by positivity
  set B0 := Real.sqrt S0
  set B := Real.sqrt S
  have hB0 : 0 < B0 := Real.sqrt_pos.mpr hS0
  have hB : 0 < B := Real.sqrt_pos.mpr hS
  have hB0sq : (j / R0) ^ 2 + (Real.pi / H0) ^ 2 = B0 ^ 2 := (Real.sq_sqrt hS0.le).symm
  have hBsq : (j / R) ^ 2 + (Real.pi / H) ^ 2 = B ^ 2 := (Real.sq_sqrt hS.le).symm
  have hEq0 := (cylinder_volume_eq_iff hj hR0 hH0 hB0 hB0sq).mpr hopt
  have hGe := cylinder_volume_ge hj hR hH hB hBsq
  have hVpi : Real.pi * R ^ 2 * H = Real.pi * R0 ^ 2 * H0 := by
    calc Real.pi * R ^ 2 * H = Real.pi * (R ^ 2 * H) := by ring
      _ = Real.pi * (R0 ^ 2 * H0) := by rw [hV]
      _ = Real.pi * R0 ^ 2 * H0 := by ring
  set C := 3 * Real.sqrt 3 / 2 * Real.pi ^ 2 * j ^ 2
  have hC : 0 < C := by positivity
  have hdiv : C / B ^ 3 ≤ C / B0 ^ 3 := by
    change C / B ^ 3 ≤ Real.pi * R ^ 2 * H at hGe
    change Real.pi * R0 ^ 2 * H0 = C / B0 ^ 3 at hEq0
    linarith
  have hB3 : B0 ^ 3 ≤ B ^ 3 := by
    have hmul := (div_le_div_iff₀ (pow_pos hB 3) (pow_pos hB0 3)).mp hdiv
    nlinarith
  have hBle : B0 ≤ B := by
    by_contra hlt
    have hgt : B < B0 := lt_of_not_ge hlt
    have : B ^ 3 < B0 ^ 3 := pow_lt_pow_left₀ hgt hB.le (by norm_num)
    linarith
  have hB2le : B0 ^ 2 ≤ B ^ 2 := by nlinarith
  linarith

-- C-1: En uygun silindir boyutlari R ve H icin sayisal sinirlar.
theorem dimensions {R H : ℝ} (hR : 0 < R) (hH : 0 < H)
    (hs : 0.01021 * ((2.405 / R) ^ 2 + (Real.pi / H) ^ 2) = 0.008787)
    (hopt : (2.405 / R) ^ 2 = 2 * (Real.pi / H) ^ 2) :
    3.1750 < R ∧ R < 3.1751 ∧ 5.8654 < H ∧ H < 5.8655 := by
  have hR0 : R ≠ 0 := hR.ne'
  have hH0 : H ≠ 0 := hH.ne'
  have hR_eq : 0.01021 * (3 / 2 * (2.405 / R) ^ 2) = 0.008787 := by linarith
  have hRsq : R ^ 2 = 0.01021 * 3 * 2.405 ^ 2 / (2 * 0.008787) := by
    field_simp [hR0] at hR_eq ⊢
    linarith
  have hH_eq : 0.01021 * (3 * (Real.pi / H) ^ 2) = 0.008787 := by linarith
  have hHsq : H ^ 2 = 0.01021 * 3 / 0.008787 * Real.pi ^ 2 := by
    field_simp [hH0] at hH_eq ⊢
    linarith
  have hR_lo : (3.1750 : ℝ) ^ 2 < R ^ 2 := by rw [hRsq]; norm_num
  have hR_hi : R ^ 2 < (3.1751 : ℝ) ^ 2 := by rw [hRsq]; norm_num
  have hpi_lo : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have hpi_hi : Real.pi < (3.141593 : ℝ) := Real.pi_lt_d6
  have hH_lo : (5.8654 : ℝ) ^ 2 < H ^ 2 := by
    rw [hHsq]
    have hpisq : (3.141592 : ℝ) ^ 2 < Real.pi ^ 2 := by nlinarith
    have hnum : (5.8654 : ℝ) ^ 2 < 0.01021 * 3 / 0.008787 * (3.141592 : ℝ) ^ 2 := by norm_num
    nlinarith
  have hH_hi : H ^ 2 < (5.8655 : ℝ) ^ 2 := by
    rw [hHsq]
    have hpisq : Real.pi ^ 2 < (3.141593 : ℝ) ^ 2 := by nlinarith
    have hnum : 0.01021 * 3 / 0.008787 * (3.141593 : ℝ) ^ 2 < (5.8655 : ℝ) ^ 2 := by norm_num
    nlinarith
  exact ⟨by nlinarith, by nlinarith, by nlinarith, by nlinarith⟩

private lemma box_sq_diff {a b c B : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 < B) (h : Real.pi ^ 2 * (1 / a ^ 2 + 1 / b ^ 2 + 1 / c ^ 2) = B ^ 2) :
    let u := 1 / a ^ 2
    let v := 1 / b ^ 2
    let w := 1 / c ^ 2
    4 * ((a * b * c) ^ 2 - (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2) *
      (u + v + w) ^ 3 =
      (a * b * c) ^ 2 *
        ((u + v - 2 * w) ^ 2 * (4 * (u + v) + w) + 27 * w * (u - v) ^ 2) := by
  intro u v w
  have ha0 : a ≠ 0 := ha.ne'
  have hb0 : b ≠ 0 := hb.ne'
  have hc0 : c ≠ 0 := hc.ne'
  have hB0 : B ≠ 0 := hB.ne'
  have hpi0 : Real.pi ≠ 0 := Real.pi_pos.ne'
  have hB6 : B ^ 6 = Real.pi ^ 6 * (u + v + w) ^ 3 := by
    calc B ^ 6 = (B ^ 2) ^ 3 := by ring
      _ = (Real.pi ^ 2 * (u + v + w)) ^ 3 := by rw [← h]
      _ = Real.pi ^ 6 * (u + v + w) ^ 3 := by ring
  have hLsq : (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2 = 27 / (u + v + w) ^ 3 := by
    have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
    have hu_pos : 0 < u + v + w := by positivity
    have hdiv : (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2 =
        27 * Real.pi ^ 6 / B ^ 6 := by
      have : (3 * Real.sqrt 3 * Real.pi ^ 3) ^ 2 = 27 * Real.pi ^ 6 := by
        calc (3 * Real.sqrt 3 * Real.pi ^ 3) ^ 2
            = 9 * Real.sqrt 3 ^ 2 * Real.pi ^ 6 := by ring
          _ = 9 * 3 * Real.pi ^ 6 := by rw [hsq3]
          _ = 27 * Real.pi ^ 6 := by ring
      rw [div_pow, this]
      ring
    rw [hdiv, hB6]
    field_simp [hpi0, hu_pos.ne']
  rw [hLsq]
  have huvw : (a * b * c) ^ 2 * (u * v * w) = 1 := by
    dsimp [u, v, w]
    field_simp [ha0, hb0, hc0]
  have hu_ne : (u + v + w) ^ 3 ≠ 0 := by positivity
  calc 4 * ((a * b * c) ^ 2 - 27 / (u + v + w) ^ 3) * (u + v + w) ^ 3
      = 4 * (a * b * c) ^ 2 * (u + v + w) ^ 3 -
          4 * (27 / (u + v + w) ^ 3 * (u + v + w) ^ 3) := by ring
    _ = 4 * (a * b * c) ^ 2 * (u + v + w) ^ 3 - 4 * 27 := by
          rw [div_mul_cancel₀ _ hu_ne]
    _ = 4 * (a * b * c) ^ 2 * (u + v + w) ^ 3 -
          4 * 27 * ((a * b * c) ^ 2 * (u * v * w)) := by rw [huvw]; ring
    _ = (a * b * c) ^ 2 *
          ((u + v - 2 * w) ^ 2 * (4 * (u + v) + w) + 27 * w * (u - v) ^ 2) := by ring

-- sorunun otesi: Dikdortgen prizma reaktor icin en kucuk hacim alt siniri.
theorem box_volume_ge {a b c B : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 < B) (h : Real.pi ^ 2 * (1 / a ^ 2 + 1 / b ^ 2 + 1 / c ^ 2) = B ^ 2) :
    3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 ≤ a * b * c := by
  have hid := box_sq_diff ha hb hc hB h
  set u := 1 / a ^ 2
  set v := 1 / b ^ 2
  set w := 1 / c ^ 2
  have hu : 0 < u := by positivity
  have hv : 0 < v := by positivity
  have hw : 0 < w := by positivity
  have hrhs : 0 ≤ (a * b * c) ^ 2 *
      ((u + v - 2 * w) ^ 2 * (4 * (u + v) + w) + 27 * w * (u - v) ^ 2) := by
    have h1 : 0 ≤ (u + v - 2 * w) ^ 2 * (4 * (u + v) + w) :=
      mul_nonneg (sq_nonneg _) (by linarith)
    have h2 : 0 ≤ 27 * w * (u - v) ^ 2 := mul_nonneg (by linarith) (sq_nonneg _)
    exact mul_nonneg (sq_nonneg _) (add_nonneg h1 h2)
  have hden : 0 < (u + v + w) ^ 3 := by positivity
  have hnonneg : 0 ≤ 4 * ((a * b * c) ^ 2 - (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2) *
      (u + v + w) ^ 3 := by
    linarith [hid, hrhs]
  have hsq : (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2 ≤ (a * b * c) ^ 2 := by
    by_contra hlt
    have hneg : 4 * ((a * b * c) ^ 2 - (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2) *
        (u + v + w) ^ 3 < 0 :=
      mul_neg_of_neg_of_pos (by linarith) hden
    linarith
  have hV : 0 < a * b * c := by positivity
  have hL : 0 < 3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 := by positivity
  exact le_of_sq_le_sq_pos hL hV hsq

-- sorunun otesi: Dikdortgen prizma hacminin en kucuk degerine ulasma kosulu (kup).
theorem box_volume_eq_iff {a b c B : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hB : 0 < B) (h : Real.pi ^ 2 * (1 / a ^ 2 + 1 / b ^ 2 + 1 / c ^ 2) = B ^ 2) :
    a * b * c = 3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 ↔ a = b ∧ b = c := by
  have hid := box_sq_diff ha hb hc hB h
  set u := 1 / a ^ 2
  set v := 1 / b ^ 2
  set w := 1 / c ^ 2
  have hu : 0 < u := by positivity
  have hv : 0 < v := by positivity
  have hw : 0 < w := by positivity
  have hV : 0 < a * b * c := by positivity
  have hL : 0 < 3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3 := by positivity
  have hden : 0 < (u + v + w) ^ 3 := by positivity
  constructor
  · intro hEq
    have hzero : (a * b * c) ^ 2 *
        ((u + v - 2 * w) ^ 2 * (4 * (u + v) + w) + 27 * w * (u - v) ^ 2) = 0 := by
      rw [← hid, hEq]
      ring
    have hsum : (u + v - 2 * w) ^ 2 * (4 * (u + v) + w) + 27 * w * (u - v) ^ 2 = 0 :=
      (mul_eq_zero.mp hzero).resolve_left (sq_pos_of_pos hV).ne'
    have h1 : 0 ≤ (u + v - 2 * w) ^ 2 * (4 * (u + v) + w) :=
      mul_nonneg (sq_nonneg _) (by linarith)
    have h2 : 0 ≤ 27 * w * (u - v) ^ 2 := mul_nonneg (by linarith) (sq_nonneg _)
    have ht1 : (u + v - 2 * w) ^ 2 * (4 * (u + v) + w) = 0 := by linarith
    have ht2 : 27 * w * (u - v) ^ 2 = 0 := by linarith
    have huv : u = v := by
      have hsq : (u - v) ^ 2 = 0 := (mul_eq_zero.mp ht2).resolve_left (by linarith)
      linarith [sq_eq_zero_iff.mp hsq]
    have hvw : v = w := by
      have hsq : (u + v - 2 * w) ^ 2 = 0 := (mul_eq_zero.mp ht1).resolve_right (by linarith)
      linarith [sq_eq_zero_iff.mp hsq]
    have hab2 : a ^ 2 = b ^ 2 := by
      have h' : 1 / a ^ 2 = 1 / b ^ 2 := huv
      field_simp [ha.ne', hb.ne'] at h'
      linarith
    have hbc2 : b ^ 2 = c ^ 2 := by
      have h' : 1 / b ^ 2 = 1 / c ^ 2 := hvw
      field_simp [hb.ne', hc.ne'] at h'
      linarith
    exact ⟨eq_of_sq_eq_sq_pos ha hb hab2, eq_of_sq_eq_sq_pos hb hc hbc2⟩
  · rintro ⟨hab, hbc⟩
    have huv : u = v := by dsimp [u, v]; rw [hab]
    have hvw : v = w := by dsimp [v, w]; rw [hbc]
    have hzero : 4 * ((a * b * c) ^ 2 - (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2) *
        (u + v + w) ^ 3 = 0 := by
      rw [hid, huv, hvw]
      ring
    have hsq : (a * b * c) ^ 2 = (3 * Real.sqrt 3 * Real.pi ^ 3 / B ^ 3) ^ 2 := by
      have := (mul_eq_zero.mp hzero).resolve_right hden.ne'
      linarith
    exact eq_of_sq_eq_sq_pos hV hL hsq

-- B-3: Esnek carpismada en kucuk enerji orani katsayisi.
noncomputable def alpha (A : ℝ) : ℝ := ((A - 1) / (A + 1)) ^ 2

-- B-3: Esnek carpismada sacilma acisina bagli enerji orani.
noncomputable def G (A θ : ℝ) : ℝ := (A ^ 2 + 2 * A * Real.cos θ + 1) / (A + 1) ^ 2

-- B-3: Enerji oraninin alpha cinsinden esdeger ifadesi.
theorem G_eq {A : ℝ} (hA : 1 ≤ A) (θ : ℝ) :
    G A θ = ((1 + alpha A) + (1 - alpha A) * Real.cos θ) / 2 := by
  unfold G alpha
  have hA1 : A + 1 ≠ 0 := by linarith
  field_simp [hA1]
  ring

-- B-3: Enerji oraninin [alpha A, 1] araliginda kalmasi.
theorem G_bounds {A : ℝ} (hA : 1 ≤ A) (θ : ℝ) : alpha A ≤ G A θ ∧ G A θ ≤ 1 := by
  rw [G_eq hA θ]
  have h1ma : 0 ≤ 1 - alpha A := by
    unfold alpha
    have hA1 : A + 1 ≠ 0 := by linarith
    have hid : 1 - ((A - 1) / (A + 1)) ^ 2 = 4 * A / (A + 1) ^ 2 := by
      field_simp [hA1]
      ring
    rw [hid]
    positivity
  have hlo : -1 ≤ Real.cos θ := Real.neg_one_le_cos θ
  have hhi : Real.cos θ ≤ 1 := Real.cos_le_one θ
  constructor <;> nlinarith

-- B-3: Geri sacilmada (theta = pi) enerji oraninin alpha'ya esit olmasi.
theorem G_backward {A : ℝ} (hA : 1 ≤ A) : G A Real.pi = alpha A := by
  rw [G_eq hA, Real.cos_pi]
  ring

-- B-4: A = 20 icin carpismada en buyuk bagil enerji kaybi.
theorem max_loss : 1 - alpha 20 = 80 / 441 := by
  unfold alpha
  norm_num

-- A-4: Yakit cubugunda merkez ile yuzey arasindaki sicaklik farki.
theorem pin_temperature {T T' : ℝ → ℝ} {Q lam a : ℝ} (hl : 0 < lam) (ha : 0 < a)
    (hc : ContinuousOn T (Set.Icc 0 a))
    (hd : ∀ r ∈ Set.Ioo 0 a, HasDerivAt T (T' r) r)
    (he : ∀ r ∈ Set.Ioo 0 a, -lam * T' r * (2 * Real.pi * r) = Q * (Real.pi * r ^ 2)) :
    T 0 - T a = Q * a ^ 2 / (4 * lam) := by
  let g : ℝ → ℝ := fun r => T r + Q * r ^ 2 / (4 * lam)
  have hgc : ContinuousOn g (Set.Icc 0 a) := by
    refine hc.add ?_
    exact ((continuousOn_const.mul (continuousOn_id.pow 2)).div_const (4 * lam))
  have hgd : ∀ r ∈ Set.Ioo 0 a, HasDerivAt g 0 r := by
    intro r hr
    have hq : HasDerivAt (fun s : ℝ => Q * s ^ 2 / (4 * lam))
        (Q * (((2 : ℕ) : ℝ) * r ^ (2 - 1)) / (4 * lam)) r :=
      ((hasDerivAt_pow 2 r).const_mul Q).div_const (4 * lam)
    have hadd := (hd r hr).add hq
    have h0 : T' r + Q * (((2 : ℕ) : ℝ) * r ^ (2 - 1)) / (4 * lam) = 0 := by
      have heq := he r hr
      have hr0 : r ≠ 0 := hr.1.ne'
      have hpi0 : Real.pi ≠ 0 := Real.pi_pos.ne'
      have hl0 : lam ≠ 0 := hl.ne'
      have hT' : T' r = -(Q * r) / (2 * lam) := by
        rw [eq_div_iff (by positivity : (2 : ℝ) * lam ≠ 0)]
        have hfac : Real.pi * r * (T' r * (2 * lam) + Q * r) = 0 := by
          calc Real.pi * r * (T' r * (2 * lam) + Q * r)
              = -(-lam * T' r * (2 * Real.pi * r) - Q * (Real.pi * r ^ 2)) := by ring
            _ = 0 := by linarith
        have hzero : T' r * (2 * lam) + Q * r = 0 :=
          (mul_eq_zero.mp hfac).resolve_left (mul_ne_zero hpi0 hr0)
        linarith
      rw [hT']
      norm_num
      field_simp [hl0]
      ring
    rwa [h0] at hadd
  obtain ⟨_, _, hslope⟩ := exists_hasDerivAt_eq_slope g (fun _ => 0) ha hgc hgd
  have hga : g a - g 0 = 0 := by
    have hne : a - 0 ≠ 0 := by linarith
    have := (eq_div_iff hne).mp hslope
    linarith
  dsimp [g] at hga
  have : Q * (0 : ℝ) ^ 2 / (4 * lam) = 0 := by norm_num
  linarith

-- A-5: Yakit cubugunda birim uzunluktaki isil gucun sicaklik farki cinsinden ifadesi.
theorem linear_power {T T' : ℝ → ℝ} {Q lam a : ℝ} (hl : 0 < lam) (ha : 0 < a)
    (hc : ContinuousOn T (Set.Icc 0 a))
    (hd : ∀ r ∈ Set.Ioo 0 a, HasDerivAt T (T' r) r)
    (he : ∀ r ∈ Set.Ioo 0 a, -lam * T' r * (2 * Real.pi * r) = Q * (Real.pi * r ^ 2)) :
    Real.pi * a ^ 2 * Q = 4 * Real.pi * lam * (T 0 - T a) := by
  rw [pin_temperature hl ha hc hd he]
  field_simp [hl.ne']

#print axioms share_bound
#print axioms share_eq_iff
#print axioms cylinder_volume_ge
#print axioms cylinder_volume_eq_iff
#print axioms leakage_min
#print axioms dimensions
#print axioms box_volume_ge
#print axioms box_volume_eq_iff
#print axioms G_eq
#print axioms G_bounds
#print axioms G_backward
#print axioms max_loss
#print axioms pin_temperature
#print axioms linear_power
