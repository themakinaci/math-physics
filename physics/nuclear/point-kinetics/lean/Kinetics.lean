-- Nokta reaktor kinetigi: tek ve cok gruplu karakteristik denklem kokleri,
-- kararlilik siniri, kapali cozum ve dogrusal guc artisi icin ters problem.
-- Derleme: lake build

module

public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

-- Tek gruplu nokta reaktor kinetigi karakteristik polinomu.
def P (b L l r w : ℝ) : ℝ := L * w ^ 2 + (b - r + l * L) * w - l * r

-- Karakteristik polinomun iki gercek koku vardir ve -l kokler arasindadir.
theorem two_roots {b L l : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (r : ℝ) :
    ∃ w1 w2, w2 < -l ∧ -l < w1 ∧ ∀ w, P b L l r w = 0 ↔ w = w1 ∨ w = w2 := by
  set B := b - r + l * L
  set D := B ^ 2 + 4 * L * l * r
  have hD_eq : D = (b - r - l * L) ^ 2 + 4 * L * l * b := by
    dsimp [D, B]; ring
  have h4 : 0 < 4 * L * l * b := by positivity
  have hD_pos : 0 < D := by
    rw [hD_eq]
    have hsq : 0 ≤ (b - r - l * L) ^ 2 := sq_nonneg _
    linarith
  set s := Real.sqrt D
  have hs_pos : 0 < s := Real.sqrt_pos.mpr hD_pos
  have hs_sq : s ^ 2 = D := Real.sq_sqrt hD_pos.le
  refine ⟨(-B + s) / (2 * L), (-B - s) / (2 * L), ?_, ?_, ?_⟩
  · have hlt : -(b - r - l * L) < s := by
      have h1 : (b - r - l * L) ^ 2 < s ^ 2 := by rw [hs_sq, hD_eq]; linarith
      nlinarith
    have hnum : -B - s < -l * (2 * L) := by dsimp [B]; linarith
    exact (div_lt_iff₀ (by positivity : 0 < 2 * L)).mpr hnum
  · have hlt : b - r - l * L < s := by
      have h1 : (b - r - l * L) ^ 2 < s ^ 2 := by rw [hs_sq, hD_eq]; linarith
      nlinarith
    have hnum : -l * (2 * L) < -B + s := by dsimp [B]; linarith
    exact (lt_div_iff₀ (by positivity : 0 < 2 * L)).mpr hnum
  · intro w
    have hL0 : L ≠ 0 := hL.ne'
    have hfac : P b L l r w = L * (w - (-B + s) / (2 * L)) * (w - (-B - s) / (2 * L)) := by
      have h4L : 4 * L ≠ 0 := by positivity
      apply mul_left_cancel₀ h4L
      have h1 : 4 * L * (L * (w - (-B + s) / (2 * L)) * (w - (-B - s) / (2 * L))) =
          (2 * L * w + B) ^ 2 - s ^ 2 := by
        field_simp [hL0]
        ring
      rw [h1, hs_sq]
      unfold P
      dsimp [D, B]
      ring
    rw [hfac]
    constructor
    · intro h0
      rcases mul_eq_zero.mp h0 with h1 | h2
      · rcases mul_eq_zero.mp h1 with hL' | hw1
        · exact absurd hL' hL0
        · exact Or.inl (sub_eq_zero.mp hw1)
      · exact Or.inr (sub_eq_zero.mp h2)
    · rintro (rfl | rfl) <;> ring

private lemma vieta_of_roots {b L l r w1 w2 : ℝ} (h : w2 < w1)
    (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) :
    L * (w1 + w2) = -(b - r + l * L) ∧ L * w1 * w2 = -l * r := by
  unfold P at h1 h2
  have hsub : (w1 - w2) * (L * (w1 + w2) + (b - r + l * L)) = 0 := by
    calc (w1 - w2) * (L * (w1 + w2) + (b - r + l * L))
        = (L * w1 ^ 2 + (b - r + l * L) * w1 - l * r) -
          (L * w2 ^ 2 + (b - r + l * L) * w2 - l * r) := by ring
      _ = 0 - 0 := by rw [h1, h2]
      _ = 0 := by ring
  have hsum : L * (w1 + w2) + (b - r + l * L) = 0 :=
    (mul_eq_zero.mp hsub).resolve_left (sub_ne_zero.mpr h.ne')
  constructor
  · linarith
  · nlinarith

-- Negatif reaktivitede (r < 0) tum karakteristik kokler negatiftir.
theorem roots_neg {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : r < 0) :
    ∀ w, P b L l r w = 0 → w < 0 := by
  intro w hw
  by_contra hlt
  have hge : 0 ≤ w := le_of_not_gt hlt
  unfold P at hw
  have h1 : 0 ≤ L * w ^ 2 := mul_nonneg hL.le (sq_nonneg w)
  have h2 : 0 ≤ (b - r + l * L) * w := mul_nonneg (by nlinarith) hge
  have h3 : 0 < -l * r := by nlinarith
  linarith

-- Pozitif reaktivitede (r > 0) tek bir pozitif kok vardir.
theorem root_pos_unique {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : 0 < r) :
    ∃! w, 0 < w ∧ P b L l r w = 0 := by
  obtain ⟨w1, w2, hw2, hw1, hroots⟩ := two_roots hb hL hl r
  have hP1 : P b L l r w1 = 0 := (hroots w1).mpr (Or.inl rfl)
  have hP2 : P b L l r w2 = 0 := (hroots w2).mpr (Or.inr rfl)
  have hprod : L * w1 * w2 = -l * r := (vieta_of_roots (by linarith) hP1 hP2).2
  have hw2_neg : w2 < 0 := by linarith
  have hw1_pos : 0 < w1 := by
    by_contra hgt
    have hle : w1 ≤ 0 := le_of_not_gt hgt
    have hnonneg : 0 ≤ L * w1 * w2 :=
      mul_nonneg_of_nonpos_of_nonpos (mul_nonpos_of_nonneg_of_nonpos hL.le hle) hw2_neg.le
    have hneg : -l * r < 0 := by nlinarith
    linarith
  refine ⟨w1, ⟨hw1_pos, hP1⟩, ?_⟩
  rintro w ⟨hw_pos, hwP⟩
  rcases (hroots w).mp hwP with rfl | rfl
  · rfl
  · linarith

-- Kritik durumda (r = 0) kokler 0 ve -(b / L + l) degerleridir.
theorem roots_zero {b L l : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (w : ℝ) :
    P b L l 0 w = 0 ↔ w = 0 ∨ w = -(b / L + l) := by
  have _ := hb
  have _ := hl
  have hL0 : L ≠ 0 := hL.ne'
  have hfac : P b L l 0 w = L * w * (w + (b / L + l)) := by
    unfold P
    field_simp [hL0]
    ring
  rw [hfac]
  constructor
  · intro h0
    rcases mul_eq_zero.mp h0 with h1 | h2
    · rcases mul_eq_zero.mp h1 with hL' | hw0
      · exact absurd hL' hL0
      · exact Or.inl hw0
    · exact Or.inr (by linarith)
  · rintro (rfl | rfl) <;> ring

-- Gecikmis kritik bolgede (r < b) pozitif buyume hizinin ust siniri.
theorem growth_bound {b L l r : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l) (hr : r < b)
    {w : ℝ} (hw : 0 < w) (h : P b L l r w = 0) : w < l * r / (b - r) := by
  have _ := hb
  unfold P at h
  have hbr : 0 < b - r := sub_pos.mpr hr
  rw [lt_div_iff₀ hbr]
  have h1 : 0 < L * w ^ 2 := mul_pos hL (sq_pos_of_pos hw)
  have h2 : 0 < l * L * w := by positivity
  have hEq : w * (b - r) = l * r - L * w ^ 2 - l * L * w := by
    have : L * w ^ 2 + (b - r + l * L) * w - l * r =
        L * w ^ 2 + w * (b - r) + l * L * w - l * r := by ring
    linarith
  linarith

-- Cok gruplu nokta reaktor kinetiginde inhour fonksiyonu.
noncomputable def F {ι : Type*} [Fintype ι] (L : ℝ) (b l : ι → ℝ) (w : ℝ) : ℝ :=
  w * (L + ∑ i, b i / (w + l i))

private lemma F_eq_sum_sub {ι : Type*} [Fintype ι] {L : ℝ} {b l : ι → ℝ} {w : ℝ}
    (hw : ∀ i, 0 < w + l i) :
    F L b l w = w * L + ∑ i, b i * (1 - l i / (w + l i)) := by
  unfold F
  rw [mul_add, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  have hne : w + l i ≠ 0 := (hw i).ne'
  field_simp [hne]
  ring

-- Inhour fonksiyonu en buyuk kutbun saginda kesin artandir.
theorem F_strictMono {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) :
    StrictMonoOn (F L b l) {w | ∀ i, 0 < w + l i} := by
  intro w1 hw1 w2 hw2 hlt
  rw [F_eq_sum_sub hw1, F_eq_sum_sub hw2]
  have hterm : w1 * L < w2 * L := mul_lt_mul_of_pos_right hlt hL
  have hsum : ∑ i, b i * (1 - l i / (w1 + l i)) < ∑ i, b i * (1 - l i / (w2 + l i)) := by
    refine Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun i _ => ?_
    have h1 : 0 < w1 + l i := hw1 i
    have hdiv : l i / (w2 + l i) < l i / (w1 + l i) :=
      div_lt_div_of_pos_left (hl i) h1 (by linarith)
    exact mul_lt_mul_of_pos_left (by linarith) (hb i)
  linarith

-- Ana bolgede baskin kokun isareti reaktivitenin isaretiyle aynidir.
theorem F_sign {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i)
    {w r : ℝ} (hw : ∀ i, 0 < w + l i) (h : F L b l w = r) :
    (0 < w ↔ 0 < r) ∧ (w < 0 ↔ r < 0) := by
  have _ := hl
  have hsum : 0 < ∑ i, b i / (w + l i) :=
    Finset.sum_pos (fun i _ => div_pos (hb i) (hw i)) Finset.univ_nonempty
  have hM : 0 < L + ∑ i, b i / (w + l i) := by linarith
  have hr : r = w * (L + ∑ i, b i / (w + l i)) := by rw [← h]; rfl
  rw [hr]
  constructor
  · constructor <;> intro hx <;> nlinarith
  · constructor <;> intro hx <;> nlinarith

-- Her gercek reaktivite icin ana bolgede tek bir kok vardir.
theorem F_root_exists_unique {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) (r : ℝ) :
    ∃! w, (∀ i, 0 < w + l i) ∧ F L b l w = r := by
  obtain ⟨i0, _, hi0⟩ := Finset.exists_min_image Finset.univ l Finset.univ_nonempty
  set K := max 0 (-r) + 1
  have hK : 0 < K := by positivity
  have hKr : -r < K := by dsimp [K]; linarith [le_max_right (0 : ℝ) (-r)]
  have hl0 : 0 < l i0 := hl i0
  have hb0 : 0 < b i0 := hb i0
  set eps := min (l i0 / 2) (l i0 * b i0 / (2 * K))
  have heps_pos : 0 < eps := lt_min (by positivity) (by positivity)
  have heps_half : eps ≤ l i0 / 2 := min_le_left _ _
  have heps_K : eps ≤ l i0 * b i0 / (2 * K) := min_le_right _ _
  set a := -l i0 + eps
  set c := max 0 (r / L)
  have ha_neg : a ≤ -l i0 / 2 := by dsimp [a]; linarith
  have ha_lt0 : a < 0 := by linarith
  have hc_nonneg : 0 ≤ c := le_max_left _ _
  have hac : a ≤ c := by linarith
  have ha_dom : ∀ i, 0 < a + l i := by
    intro i
    have hle : l i0 ≤ l i := hi0 i (Finset.mem_univ i)
    dsimp [a]
    linarith
  have hFa : F L b l a ≤ r := by
    have hterm_nonneg : ∀ i ∈ (Finset.univ : Finset ι), 0 ≤ b i / (a + l i) :=
      fun i _ => (div_pos (hb i) (ha_dom i)).le
    have hsingle : b i0 / (a + l i0) ≤ ∑ i, b i / (a + l i) :=
      Finset.single_le_sum hterm_nonneg (Finset.mem_univ i0)
    have hsum_ge : b i0 / eps ≤ L + ∑ i, b i / (a + l i) := by
      have ha0 : a + l i0 = eps := by dsimp [a]; ring
      rw [← ha0]
      linarith
    have hmul1 : F L b l a ≤ a * (b i0 / eps) := by
      unfold F
      exact mul_le_mul_of_nonpos_left hsum_ge ha_lt0.le
    have hmul2 : a * (b i0 / eps) ≤ (-l i0 / 2) * (b i0 / eps) :=
      mul_le_mul_of_nonneg_right ha_neg (div_pos hb0 heps_pos).le
    have hmul3 : (-l i0 / 2) * (b i0 / eps) ≤ -K := by
      have h1 : 2 * K * eps ≤ l i0 * b i0 := by
        have := (le_div_iff₀ (by positivity : 0 < 2 * K)).mp heps_K
        linarith
      have h2 : K ≤ (l i0 * b i0) / (2 * eps) :=
        (le_div_iff₀ (by positivity : 0 < 2 * eps)).mpr (by linarith)
      have h3 : (-l i0 / 2) * (b i0 / eps) = -((l i0 * b i0) / (2 * eps)) := by ring
      linarith
    linarith
  have hFc : r ≤ F L b l c := by
    have hc_dom : ∀ i, 0 < c + l i := fun i => by linarith [hl i]
    have hsum_nonneg : 0 ≤ ∑ i, b i / (c + l i) :=
      Finset.sum_nonneg fun i _ => (div_pos (hb i) (hc_dom i)).le
    have h1 : c * L ≤ F L b l c := by
      unfold F
      nlinarith
    have h2 : r / L ≤ c := le_max_right _ _
    have h3 : r ≤ c * L := (div_le_iff₀ hL).mp h2
    linarith
  have hcont : ContinuousOn (F L b l) (Set.Icc a c) := by
    unfold F
    refine continuousOn_id.mul (continuousOn_const.add ?_)
    refine continuousOn_finsetSum Finset.univ fun i _ => ?_
    refine continuousOn_const.div (continuousOn_id.add continuousOn_const) ?_
    intro x hx
    have : 0 < x + l i := by linarith [hx.1, ha_dom i]
    exact this.ne'
  obtain ⟨w, hwIcc, hwEq⟩ := intermediate_value_Icc hac hcont ⟨hFa, hFc⟩
  have hw_dom : ∀ i, 0 < w + l i := fun i => by linarith [hwIcc.1, ha_dom i]
  refine ⟨w, ⟨hw_dom, hwEq⟩, ?_⟩
  intro w' ⟨hw'_dom, hw'Eq⟩
  exact (F_strictMono hL hb hl).injOn hw'_dom hw_dom (hw'Eq.trans hwEq.symm)

-- Kapali cozumdeki birinci ustel terimin agirlik katsayisi.
noncomputable def A (L r w1 w2 : ℝ) : ℝ := (r / L - w2) / (w1 - w2)

-- Basamak reaktivite altinda normalize notron yogunlugu cozumu.
noncomputable def n (L r w1 w2 t : ℝ) : ℝ :=
  A L r w1 w2 * Real.exp (w1 * t) + (1 - A L r w1 w2) * Real.exp (w2 * t)

private lemma hasDerivAt_exp_lincomb (c1 c2 w1 w2 t : ℝ) :
    HasDerivAt (fun s => c1 * Real.exp (w1 * s) + c2 * Real.exp (w2 * s))
      (c1 * w1 * Real.exp (w1 * t) + c2 * w2 * Real.exp (w2 * t)) t := by
  have h1 : HasDerivAt (fun s => Real.exp (w1 * s)) (Real.exp (w1 * t) * w1) t := by
    simpa using ((hasDerivAt_id t).const_mul w1).exp
  have h2 : HasDerivAt (fun s => Real.exp (w2 * s)) (Real.exp (w2 * t) * w2) t := by
    simpa using ((hasDerivAt_id t).const_mul w2).exp
  have hsum := (h1.const_mul c1).add (h2.const_mul c2)
  convert hsum using 1
  ring

-- Kapali cozum t = 0 aninda 1 degerini alir.
theorem n_zero {L r w1 w2 : ℝ} (h : w2 < w1) : n L r w1 w2 0 = 1 := by
  have _ := h
  simp [n]

-- Kapali cozumun t = 0 anindaki turevi r / L degerine esittir.
theorem n_deriv_zero {L r w1 w2 : ℝ} (h : w2 < w1) : HasDerivAt (n L r w1 w2) (r / L) 0 := by
  have hd : HasDerivAt (n L r w1 w2)
      (A L r w1 w2 * w1 * Real.exp (w1 * 0) + (1 - A L r w1 w2) * w2 * Real.exp (w2 * 0)) 0 :=
    hasDerivAt_exp_lincomb (A L r w1 w2) (1 - A L r w1 w2) w1 w2 0
  have hval : A L r w1 w2 * w1 * Real.exp (w1 * 0) +
      (1 - A L r w1 w2) * w2 * Real.exp (w2 * 0) = r / L := by
    have hne : w1 - w2 ≠ 0 := sub_ne_zero.mpr h.ne'
    simp only [mul_zero, Real.exp_zero, mul_one]
    unfold A
    field_simp [hne]
    ring
  rwa [hval] at hd

-- Kapali cozum ikinci mertebe nokta kinetik diferansiyel denklemini saglar.
theorem n_ode {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (t : ℝ) :
    L * deriv (deriv (n L r w1 w2)) t + (b - r + l * L) * deriv (n L r w1 w2) t
      - l * r * n L r w1 w2 t = 0 := by
  have _ := hb
  have _ := hL
  have _ := hl
  have _ := h
  have hd1 : deriv (n L r w1 w2) = fun s =>
      A L r w1 w2 * w1 * Real.exp (w1 * s) + (1 - A L r w1 w2) * w2 * Real.exp (w2 * s) := by
    funext s
    exact (hasDerivAt_exp_lincomb (A L r w1 w2) (1 - A L r w1 w2) w1 w2 s).deriv
  have hd2 : deriv (deriv (n L r w1 w2)) t =
      A L r w1 w2 * w1 * w1 * Real.exp (w1 * t) +
      (1 - A L r w1 w2) * w2 * w2 * Real.exp (w2 * t) := by
    rw [hd1]
    exact (hasDerivAt_exp_lincomb (A L r w1 w2 * w1) ((1 - A L r w1 w2) * w2) w1 w2 t).deriv
  rw [hd2, hd1]
  unfold n
  have hcomb : L * (A L r w1 w2 * w1 * w1 * Real.exp (w1 * t) +
        (1 - A L r w1 w2) * w2 * w2 * Real.exp (w2 * t)) +
      (b - r + l * L) * (A L r w1 w2 * w1 * Real.exp (w1 * t) +
        (1 - A L r w1 w2) * w2 * Real.exp (w2 * t)) -
      l * r * (A L r w1 w2 * Real.exp (w1 * t) +
        (1 - A L r w1 w2) * Real.exp (w2 * t)) =
      A L r w1 w2 * Real.exp (w1 * t) * P b L l r w1 +
      (1 - A L r w1 w2) * Real.exp (w2 * t) * P b L l r w2 := by
    unfold P
    ring
  rw [hcomb, h1, h2]
  ring

-- Negatif reaktivitede (r < 0) notron yogunlugu sifira yakinsar.
theorem n_decays {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (hr : r < 0) :
    Filter.Tendsto (n L r w1 w2) Filter.atTop (nhds 0) := by
  have _ := h
  have hw1 : w1 < 0 := roots_neg hb hL hl hr w1 h1
  have hw2 : w2 < 0 := roots_neg hb hL hl hr w2 h2
  have he1 : Filter.Tendsto (fun t => Real.exp (w1 * t)) Filter.atTop (nhds 0) :=
    Real.tendsto_exp_atBot.comp (Filter.tendsto_id.const_mul_atTop_of_neg hw1)
  have he2 : Filter.Tendsto (fun t => Real.exp (w2 * t)) Filter.atTop (nhds 0) :=
    Real.tendsto_exp_atBot.comp (Filter.tendsto_id.const_mul_atTop_of_neg hw2)
  have ht1 : Filter.Tendsto (fun t => A L r w1 w2 * Real.exp (w1 * t))
      Filter.atTop (nhds (A L r w1 w2 * 0)) := tendsto_const_nhds.mul he1
  have ht2 : Filter.Tendsto (fun t => (1 - A L r w1 w2) * Real.exp (w2 * t))
      Filter.atTop (nhds ((1 - A L r w1 w2) * 0)) := tendsto_const_nhds.mul he2
  change Filter.Tendsto (fun t => A L r w1 w2 * Real.exp (w1 * t) +
      (1 - A L r w1 w2) * Real.exp (w2 * t)) Filter.atTop (nhds 0)
  simpa using ht1.add ht2

-- Pozitif reaktivitede (r > 0) notron yogunlugu sinirsiz buyur.
theorem n_grows {b L l r w1 w2 : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (h : w2 < w1) (h1 : P b L l r w1 = 0) (h2 : P b L l r w2 = 0) (hr : 0 < r) :
    Filter.Tendsto (n L r w1 w2) Filter.atTop Filter.atTop := by
  have _ := hb
  have hprod : L * w1 * w2 = -l * r := (vieta_of_roots h h1 h2).2
  have hprod_neg : L * w1 * w2 < 0 := by nlinarith
  have hw2 : w2 < 0 := by
    by_contra hlt
    have hge : 0 ≤ w2 := le_of_not_gt hlt
    have : 0 ≤ L * w1 * w2 := mul_nonneg (mul_nonneg hL.le (by linarith)) hge
    linarith
  have hw1 : 0 < w1 := by
    by_contra hgt
    have hle : w1 ≤ 0 := le_of_not_gt hgt
    have : 0 ≤ L * w1 * w2 :=
      mul_nonneg_of_nonpos_of_nonpos (mul_nonpos_of_nonneg_of_nonpos hL.le hle) hw2.le
    linarith
  have hA : 0 < A L r w1 w2 := by
    unfold A
    exact div_pos (by have := div_pos hr hL; linarith) (sub_pos.mpr h)
  have ht1 : Filter.Tendsto (fun t => A L r w1 w2 * Real.exp (w1 * t))
      Filter.atTop Filter.atTop :=
    (Real.tendsto_exp_atTop.comp (Filter.tendsto_id.const_mul_atTop hw1)).const_mul_atTop hA
  have ht2 : Filter.Tendsto (fun t => (1 - A L r w1 w2) * Real.exp (w2 * t))
      Filter.atTop (nhds 0) := by
    have he2 : Filter.Tendsto (fun t => Real.exp (w2 * t)) Filter.atTop (nhds 0) :=
      Real.tendsto_exp_atBot.comp (Filter.tendsto_id.const_mul_atTop_of_neg hw2)
    simpa using (tendsto_const_nhds (x := 1 - A L r w1 w2)).mul he2
  exact ht1.atTop_add ht2

-- Ters problemde dogrusal artan normalize guc profili.
noncomputable def N (tau t : ℝ) : ℝ := 1 + t / tau

-- Ters problemde oncu cekirdek gecikme terimi.
noncomputable def Lag (l tau t : ℝ) : ℝ := (1 - Real.exp (-l * t)) / (l * tau)

-- Ters problemde gecikmis notron oncu yogunlugu.
noncomputable def C (b L l tau t : ℝ) : ℝ := b / (l * L) * (N tau t - Lag l tau t)

-- Dogrusal guc artisi icin gereken reaktivite profili.
noncomputable def R (b L l tau t : ℝ) : ℝ := (b * Lag l tau t + L / tau) / N tau t

private lemma hasDerivAt_N (tau t : ℝ) : HasDerivAt (N tau) (1 / tau) t := by
  have h1 : HasDerivAt (fun s => 1 + s / tau) (0 + 1 / tau) t :=
    (hasDerivAt_const t (1 : ℝ)).add ((hasDerivAt_id t).div_const tau)
  rw [zero_add] at h1
  exact h1

-- Ters problem cozumu notron yogunlugu denklemini saglar.
theorem inverse_n {b L l tau : ℝ} (hL : 0 < L) (hl : 0 < l) (htau : 0 < tau)
    {t : ℝ} (ht : 0 < t) :
    HasDerivAt (N tau) ((R b L l tau t - b) / L * N tau t + l * C b L l tau t) t := by
  have hN : HasDerivAt (N tau) (1 / tau) t := hasDerivAt_N tau t
  have hNt : N tau t ≠ 0 := by
    unfold N
    have : 0 < t / tau := div_pos ht htau
    linarith
  have hval : (R b L l tau t - b) / L * N tau t + l * C b L l tau t = 1 / tau := by
    unfold R C
    have hL0 : L ≠ 0 := hL.ne'
    have hl0 : l ≠ 0 := hl.ne'
    have htau0 : tau ≠ 0 := htau.ne'
    field_simp [hL0, hl0, htau0, hNt]
    ring
  rwa [hval]

-- Ters problem cozumu oncu yogunlugu denklemini saglar.
theorem inverse_C {b L l tau : ℝ} (hL : 0 < L) (hl : 0 < l) (htau : 0 < tau)
    {t : ℝ} (ht : 0 < t) :
    HasDerivAt (C b L l tau) (b / L * N tau t - l * C b L l tau t) t := by
  have _ := ht
  have hN : HasDerivAt (N tau) (1 / tau) t := hasDerivAt_N tau t
  have hLag : HasDerivAt (Lag l tau) (Real.exp (-l * t) / tau) t := by
    unfold Lag
    have hexp : HasDerivAt (fun s => Real.exp (-l * s)) (Real.exp (-l * t) * (-l)) t := by
      simpa using ((hasDerivAt_id t).const_mul (-l)).exp
    have hsub : HasDerivAt (fun s => 1 - Real.exp (-l * s))
        (0 - Real.exp (-l * t) * (-l)) t := (hasDerivAt_const t (1 : ℝ)).sub hexp
    have hdiv := hsub.div_const (l * tau)
    have hval : (0 - Real.exp (-l * t) * (-l)) / (l * tau) = Real.exp (-l * t) / tau := by
      field_simp [hl.ne', htau.ne']
      ring
    rwa [hval] at hdiv
  have hC : HasDerivAt (C b L l tau) (b / (l * L) * (1 / tau - Real.exp (-l * t) / tau)) t := by
    unfold C
    exact (hN.sub hLag).const_mul (b / (l * L))
  have hval : b / (l * L) * (1 / tau - Real.exp (-l * t) / tau) =
      b / L * N tau t - l * C b L l tau t := by
    unfold C Lag
    field_simp [hL.ne', hl.ne', htau.ne']
    ring
  rwa [hval] at hC

#print axioms two_roots
#print axioms roots_neg
#print axioms root_pos_unique
#print axioms roots_zero
#print axioms growth_bound
#print axioms F_strictMono
#print axioms F_sign
#print axioms F_root_exists_unique
#print axioms n_zero
#print axioms n_deriv_zero
#print axioms n_ode
#print axioms n_decays
#print axioms n_grows
#print axioms inverse_n
#print axioms inverse_C
