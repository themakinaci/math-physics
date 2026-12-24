-- Sicaklik geri beslemeli nokta reaktor kinetigi: denge, cok gruplu kararlilik,
-- ozdeger ve pozitif geri besleme analizi, yavas kip, salinim siniri ve Nordheim-Fuchs darbesi.
-- Derleme: lake build

module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

-- F1: Sicaklik geri beslemeli sistemde denge sicaklik artisi.
theorem equilibrium {b L l k r0 T0 T n C : ℝ} (hL : 0 < L) (hk : 0 < k)
    (hn : 0 < n)
    (h1 : (r0 - k * (T - T0) - b) / L * n + l * C = 0)
    (h2 : b / L * n - l * C = 0) : T - T0 = r0 / k := by
  have hsum : (r0 - k * (T - T0)) / L * n = 0 := by
    have hadd : ((r0 - k * (T - T0) - b) / L * n + l * C) + (b / L * n - l * C) = 0 := by
      rw [h1, h2, add_zero]
    have hrew : ((r0 - k * (T - T0) - b) / L * n + l * C) + (b / L * n - l * C) =
        (r0 - k * (T - T0)) / L * n := by
      field_simp [hL.ne']
      ring
    linarith
  have hdiv : (r0 - k * (T - T0)) / L = 0 := (mul_eq_zero.mp hsum).resolve_right hn.ne'
  have hnum : r0 - k * (T - T0) = 0 := (div_eq_zero_iff.mp hdiv).resolve_right hL.ne'
  exact eq_div_iff hk.ne' |>.mpr (by linarith)

-- F2: Cok gruplu gecikmis notron transfer fonksiyonu.
noncomputable def H {ι : Type*} [Fintype ι] (L : ℝ) (b l : ι → ℝ) (s : ℂ) : ℂ :=
  L * s + ∑ i, (b i : ℂ) * s / (s + l i)

private lemma term_re_im (bi li : ℝ) (s : ℂ) :
    (((bi : ℂ) * s / (s + (li : ℂ))).re =
      bi * (s.re * (s.re + li) + s.im ^ 2) / ((s.re + li) ^ 2 + s.im ^ 2)) ∧
    (((bi : ℂ) * s / (s + (li : ℂ))).im =
      bi * li * s.im / ((s.re + li) ^ 2 + s.im ^ 2)) := by
  constructor
  · simp only [Complex.div_re, Complex.mul_re, Complex.mul_im, Complex.add_re, Complex.add_im,
      Complex.ofReal_re, Complex.ofReal_im, Complex.normSq_apply]
    ring
  · simp only [Complex.div_im, Complex.mul_re, Complex.mul_im, Complex.add_re, Complex.add_im,
      Complex.ofReal_re, Complex.ofReal_im, Complex.normSq_apply]
    ring

-- F2: Negatif sicaklik geri beslemesinde karakteristik denklemin sag yari duzlemde koku yoktur.
theorem char_no_root {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau a : ℝ}
    (ht : 0 < tau) (ha : 0 < a) {s : ℂ} (hs : 0 ≤ s.re) :
    H L b l s * (1 + tau * s) ≠ -a := by
  have _ := ‹Nonempty ι›
  intro hEq
  have hH_re_eq : (H L b l s).re =
      L * s.re + ∑ i, b i * (s.re * (s.re + l i) + s.im ^ 2) / ((s.re + l i) ^ 2 + s.im ^ 2) := by
    unfold H
    rw [Complex.add_re, Complex.re_sum]
    simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    congr 1
    refine Finset.sum_congr rfl fun i _ => (term_re_im (b i) (l i) s).1
  have hH_im_eq : (H L b l s).im =
      L * s.im + ∑ i, b i * l i * s.im / ((s.re + l i) ^ 2 + s.im ^ 2) := by
    unfold H
    rw [Complex.add_im, Complex.im_sum]
    simp only [Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero]
    congr 1
    refine Finset.sum_congr rfl fun i _ => (term_re_im (b i) (l i) s).2
  have hd_pos : ∀ i, 0 < (s.re + l i) ^ 2 + s.im ^ 2 := fun i => by
    have h1 : 0 < s.re + l i := by linarith [hl i]
    nlinarith [sq_nonneg s.im]
  have hH_re_nonneg : 0 ≤ (H L b l s).re := by
    rw [hH_re_eq]
    have hsum : 0 ≤ ∑ i,
        b i * (s.re * (s.re + l i) + s.im ^ 2) / ((s.re + l i) ^ 2 + s.im ^ 2) := by
      refine Finset.sum_nonneg fun i _ => div_nonneg ?_ (hd_pos i).le
      have h1 : 0 < s.re + l i := by linarith [hl i]
      exact mul_nonneg (hb i).le (by nlinarith [sq_nonneg s.im])
    nlinarith
  have h1ts_re : ((1 : ℂ) + (tau : ℂ) * s).re = 1 + tau * s.re := by
    simp [Complex.mul_re]
  have h1ts_im : ((1 : ℂ) + (tau : ℂ) * s).im = tau * s.im := by
    simp [Complex.mul_im]
  have h1ts_re_pos : 0 < ((1 : ℂ) + (tau : ℂ) * s).re := by
    rw [h1ts_re]
    nlinarith
  have hprod_re : (H L b l s * (1 + tau * s)).re = -a := by
    have := congrArg Complex.re hEq
    simpa using this
  have hprod_im : (H L b l s * (1 + tau * s)).im = 0 := by
    have := congrArg Complex.im hEq
    simpa using this
  rcases lt_trichotomy s.im 0 with him_neg | him_zero | him_pos
  · have hsum_nonpos : ∑ i, b i * l i * s.im / ((s.re + l i) ^ 2 + s.im ^ 2) ≤ 0 := by
      refine Finset.sum_nonpos fun i _ => div_nonpos_of_nonpos_of_nonneg ?_ (hd_pos i).le
      have hbl : 0 < b i * l i := mul_pos (hb i) (hl i)
      nlinarith
    have hH_im_neg : (H L b l s).im < 0 := by
      rw [hH_im_eq]
      nlinarith
    have hmul_im : (H L b l s * (1 + tau * s)).im =
        (H L b l s).re * (tau * s.im) + (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re := by
      rw [Complex.mul_im, h1ts_im]
    have hneg : (H L b l s).re * (tau * s.im) +
        (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re < 0 := by
      have h1 : (H L b l s).re * (tau * s.im) ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos hH_re_nonneg (by nlinarith)
      have h2 : (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re < 0 :=
        mul_neg_of_neg_of_pos hH_im_neg h1ts_re_pos
      linarith
    linarith
  · have hH_im_zero : (H L b l s).im = 0 := by
      rw [hH_im_eq, him_zero]
      simp
    have h1ts_im_zero : ((1 : ℂ) + (tau : ℂ) * s).im = 0 := by
      rw [h1ts_im, him_zero, mul_zero]
    have hmul_re : (H L b l s * (1 + tau * s)).re =
        (H L b l s).re * ((1 : ℂ) + (tau : ℂ) * s).re := by
      rw [Complex.mul_re, hH_im_zero, h1ts_im_zero]
      ring
    have hnonneg : 0 ≤ (H L b l s * (1 + tau * s)).re := by
      rw [hmul_re]
      exact mul_nonneg hH_re_nonneg h1ts_re_pos.le
    linarith
  · have hsum_nonneg : 0 ≤ ∑ i, b i * l i * s.im / ((s.re + l i) ^ 2 + s.im ^ 2) := by
      refine Finset.sum_nonneg fun i _ => div_nonneg ?_ (hd_pos i).le
      have hbl : 0 < b i * l i := mul_pos (hb i) (hl i)
      nlinarith
    have hH_im_pos : 0 < (H L b l s).im := by
      rw [hH_im_eq]
      nlinarith
    have hmul_im : (H L b l s * (1 + tau * s)).im =
        (H L b l s).re * (tau * s.im) + (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re := by
      rw [Complex.mul_im, h1ts_im]
    have hpos : 0 < (H L b l s).re * (tau * s.im) +
        (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re := by
      have h1 : 0 ≤ (H L b l s).re * (tau * s.im) :=
        mul_nonneg hH_re_nonneg (by nlinarith)
      have h2 : 0 < (H L b l s).im * ((1 : ℂ) + (tau : ℂ) * s).re :=
        mul_pos hH_im_pos h1ts_re_pos
      linarith
    linarith

-- F3: Dogrusallastirilmis cok gruplu sicaklik geri besleme sisteminin tum ozdegerleri kararlidir.
theorem eigen_stable {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau k K : ℝ}
    (ht : 0 < tau) (hk : 0 < k) (hK : 0 < K)
    {s x z : ℂ} {y : ι → ℂ}
    (hne : ¬ (x = 0 ∧ z = 0 ∧ ∀ i, y i = 0))
    (e1 : L * s * x = -(∑ i, (b i : ℂ)) * x + ∑ i, (b i : ℂ) * y i - k * z)
    (e2 : ∀ i, s * y i = l i * (x - y i))
    (e3 : tau * s * z = K * x - z) : s.re < 0 := by
  by_contra hlt
  have hs : 0 ≤ s.re := le_of_not_gt hlt
  have hsli : ∀ i, s + (l i : ℂ) ≠ 0 := fun i h0 => by
    have hre := congrArg Complex.re h0
    simp only [Complex.add_re, Complex.ofReal_re, Complex.zero_re] at hre
    linarith [hl i]
  have hy : ∀ i, y i = (l i : ℂ) * x / (s + (l i : ℂ)) := fun i => by
    have hmul : (s + (l i : ℂ)) * y i = (l i : ℂ) * x := by
      linear_combination e2 i
    exact (eq_div_iff (hsli i)).mpr (by linear_combination hmul)
  have h1ts : (1 : ℂ) + (tau : ℂ) * s ≠ 0 := fun h0 => by
    have hre := congrArg Complex.re h0
    simp only [Complex.add_re, Complex.one_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, sub_zero, Complex.zero_re] at hre
    nlinarith
  have hz : z = (K : ℂ) * x / (1 + (tau : ℂ) * s) := by
    have hmul : (1 + (tau : ℂ) * s) * z = (K : ℂ) * x := by
      linear_combination e3
    exact (eq_div_iff h1ts).mpr (by linear_combination hmul)
  have hx : x ≠ 0 := by
    intro hx0
    apply hne
    refine ⟨hx0, ?_, ?_⟩
    · simp [hz, hx0]
    · intro i; simp [hy i, hx0]
  have hterm : ∀ i, (b i : ℂ) * s / (s + (l i : ℂ)) * x =
      (b i : ℂ) * x - (b i : ℂ) * y i := fun i => by
    rw [hy i]
    have hne_i := hsli i
    field_simp [hne_i]
    ring
  have hHx : H L b l s * x = -(k : ℂ) * z := by
    unfold H
    rw [add_mul, Finset.sum_mul]
    have hsum : ∑ i, (b i : ℂ) * s / (s + (l i : ℂ)) * x =
        (∑ i, (b i : ℂ)) * x - ∑ i, (b i : ℂ) * y i := by
      rw [Finset.sum_congr rfl fun i _ => hterm i, Finset.sum_sub_distrib, Finset.sum_mul]
    rw [hsum]
    linear_combination e1
  have hchar_x : H L b l s * (1 + (tau : ℂ) * s) * x = -(((k * K : ℝ) : ℂ)) * x := by
    calc H L b l s * (1 + (tau : ℂ) * s) * x
        = (H L b l s * x) * (1 + (tau : ℂ) * s) := by ring
      _ = (-(k : ℂ) * z) * (1 + (tau : ℂ) * s) := by rw [hHx]
      _ = (-(k : ℂ) * ((K : ℂ) * x / (1 + (tau : ℂ) * s))) * (1 + (tau : ℂ) * s) := by
          rw [hz]
      _ = -(((k * K : ℝ) : ℂ)) * x := by
          field_simp [h1ts]
          push_cast
          ring
  have hchar : H L b l s * (1 + (tau : ℂ) * s) = -(((k * K : ℝ) : ℂ)) :=
    mul_right_cancel₀ hx hchar_x
  exact char_no_root hL hb hl ht (mul_pos hk hK) hs hchar

-- F4: Pozitif sicaklik geri beslemesinde (a < 0) tam bir pozitif gercek kok vardir.
theorem unstable_of_neg {ι : Type*} [Fintype ι] [Nonempty ι] {L : ℝ} {b l : ι → ℝ}
    (hL : 0 < L) (hb : ∀ i, 0 < b i) (hl : ∀ i, 0 < l i) {tau a : ℝ}
    (ht : 0 < tau) (ha : a < 0) :
    ∃! w : ℝ, 0 < w ∧
      (L * w + ∑ i, b i * w / (w + l i)) * (1 + tau * w) = -a := by
  have _ := ‹Nonempty ι›
  set f : ℝ → ℝ := fun w => L * w + ∑ i, b i * w / (w + l i)
  set g : ℝ → ℝ := fun w => f w * (1 + tau * w)
  have hf_strict : StrictMonoOn f (Set.Ici 0) := by
    intro w1 hw1 w2 hw2 hlt
    have hw1' : 0 ≤ w1 := hw1
    have hw2' : 0 ≤ w2 := hw2
    have hL_lt : L * w1 < L * w2 := mul_lt_mul_of_pos_left hlt hL
    have hsum_le : ∑ i, b i * w1 / (w1 + l i) ≤ ∑ i, b i * w2 / (w2 + l i) := by
      refine Finset.sum_le_sum fun i _ => ?_
      have hd1 : 0 < w1 + l i := by linarith [hl i]
      have hd2 : 0 < w2 + l i := by linarith [hl i]
      have hdiff : b i * w2 / (w2 + l i) - b i * w1 / (w1 + l i) =
          b i * l i * (w2 - w1) / ((w1 + l i) * (w2 + l i)) := by
        field_simp [hd1.ne', hd2.ne']
        ring
      have hpos : 0 < b i * l i * (w2 - w1) / ((w1 + l i) * (w2 + l i)) :=
        div_pos (mul_pos (mul_pos (hb i) (hl i)) (sub_pos.mpr hlt)) (mul_pos hd1 hd2)
      linarith
    dsimp [f]
    linarith
  have hf_nonneg : ∀ w, 0 ≤ w → 0 ≤ f w := fun w hw => by
    dsimp [f]
    have hsum : 0 ≤ ∑ i, b i * w / (w + l i) :=
      Finset.sum_nonneg fun i _ => div_nonneg (mul_nonneg (hb i).le hw) (by linarith [hl i])
    nlinarith
  have hg_strict : StrictMonoOn g (Set.Ici 0) := by
    intro w1 hw1 w2 hw2 hlt
    have hw1' : 0 ≤ w1 := hw1
    have hw2' : 0 ≤ w2 := hw2
    have hf1 : 0 ≤ f w1 := hf_nonneg w1 hw1'
    have hf_lt : f w1 < f w2 := hf_strict hw1 hw2 hlt
    have hf2_pos : 0 < f w2 := lt_of_le_of_lt hf1 hf_lt
    have h1_pos : 0 < 1 + tau * w1 := by nlinarith
    have h1_lt : 1 + tau * w1 < 1 + tau * w2 := by nlinarith
    dsimp [g]
    nlinarith
  set M := -a / L
  have hM_pos : 0 < M := div_pos (neg_pos.mpr ha) hL
  have hg0 : g 0 ≤ -a := by
    have h0 : g 0 = 0 := by simp [g, f]
    linarith
  have hgM : -a ≤ g M := by
    have hsum : 0 ≤ ∑ i, b i * M / (M + l i) :=
      Finset.sum_nonneg fun i _ => div_nonneg (mul_nonneg (hb i).le hM_pos.le) (by linarith [hl i])
    have hfM : -a ≤ f M := by
      dsimp [f, M]
      have hLM : L * (-a / L) = -a := mul_div_cancel₀ (-a) hL.ne'
      linarith
    have h1M : 1 ≤ 1 + tau * M := by nlinarith
    dsimp [g]
    nlinarith
  have hcont : ContinuousOn g (Set.Icc 0 M) := by
    dsimp [g, f]
    refine ContinuousOn.mul ?_ (continuousOn_const.add (continuousOn_const.mul continuousOn_id))
    refine (continuousOn_const.mul continuousOn_id).add ?_
    refine continuousOn_finsetSum Finset.univ fun i _ => ?_
    refine (continuousOn_const.mul continuousOn_id).div
      (continuousOn_id.add continuousOn_const) fun x hx => ?_
    have : 0 < x + l i := by linarith [hx.1, hl i]
    exact this.ne'
  obtain ⟨w, hwIcc, hwg⟩ := intermediate_value_Icc hM_pos.le hcont ⟨hg0, hgM⟩
  have hw_pos : 0 < w := by
    rcases eq_or_lt_of_le hwIcc.1 with h0 | hpos
    · have : g 0 = 0 := by simp [g, f]
      rw [← h0, this] at hwg
      linarith
    · exact hpos
  refine ⟨w, ⟨hw_pos, hwg⟩, ?_⟩
  intro w' ⟨hw'_pos, hw'g⟩
  exact hg_strict.injOn hw'_pos.le hw_pos.le (hw'g.trans hwg.symm)

-- F5: Tek gruplu sicaklik geri besleme sisteminin ucuncu derece karakteristik polinomu.
def P (b L l tau a w : ℝ) : ℝ :=
  L * tau * w ^ 3 + (L + (b + L * l) * tau) * w ^ 2 + (b + L * l + a) * w + a * l

-- F5: Karakteristik polinomun w = -l noktasindaki degeri.
theorem P_at_neg_l (b L l tau a : ℝ) : P b L l tau a (-l) = -(l * b * (1 - l * tau)) := by
  unfold P
  ring

-- F5: l * tau < 1 iken (-l, 0) araliginda gercek bir kok vardir.
theorem slow_root {b L l tau a : ℝ} (hb : 0 < b) (hL : 0 < L) (hl : 0 < l)
    (ht : 0 < tau) (ha : 0 < a) (h : l * tau < 1) :
    ∃ w, -l < w ∧ w < 0 ∧ P b L l tau a w = 0 := by
  have _ := hL
  have _ := ht
  have hneg : P b L l tau a (-l) < 0 := by
    rw [P_at_neg_l]
    have h1 : 0 < 1 - l * tau := sub_pos.mpr h
    have h2 : 0 < l * b * (1 - l * tau) := mul_pos (mul_pos hl hb) h1
    linarith
  have hpos : 0 < P b L l tau a 0 := by
    unfold P
    have : 0 < a * l := mul_pos ha hl
    linarith
  have hcont : ContinuousOn (P b L l tau a) (Set.Icc (-l) 0) := by
    unfold P
    fun_prop
  obtain ⟨w, hwIcc, hwP⟩ :=
    intermediate_value_Icc (by linarith : -l ≤ 0) hcont ⟨hneg.le, hpos.le⟩
  refine ⟨w, ?_, ?_, hwP⟩
  · rcases eq_or_lt_of_le hwIcc.1 with rfl | hlt
    · linarith
    · exact hlt
  · rcases eq_or_lt_of_le hwIcc.2 with rfl | hlt
    · linarith
    · exact hlt

-- F6: L -> 0 limitinde salinim diskriminant kosulunun boyutsuz bicimi.
theorem osc_iff {b : ℝ} (hb : 0 < b) (a l tau : ℝ) :
    (b + a) ^ 2 - 4 * (b * tau) * (a * l) < 0 ↔
      (1 + a / b) ^ 2 < 4 * (l * tau) * (a / b) := by
  have hb2 : 0 < b ^ 2 := sq_pos_of_pos hb
  have hid : (1 + a / b) ^ 2 - 4 * (l * tau) * (a / b) =
      ((b + a) ^ 2 - 4 * (b * tau) * (a * l)) / b ^ 2 := by
    field_simp [hb.ne']
  constructor
  · intro h
    have hdiv : ((b + a) ^ 2 - 4 * (b * tau) * (a * l)) / b ^ 2 < 0 := div_neg_of_neg_of_pos h hb2
    linarith
  · intro h
    have hdiv : ((b + a) ^ 2 - 4 * (b * tau) * (a * l)) / b ^ 2 < 0 := by linarith
    exact (div_neg_iff.mp hdiv).resolve_left (fun hc => by linarith [hc.2]) |>.1

-- F6: th <= 1 oldugunda salinim kosulu saglanamaz.
theorem no_osc {th u : ℝ} (hu : 0 < u) (h : th ≤ 1) :
    ¬ (1 + u) ^ 2 < 4 * th * u := by
  nlinarith [sq_nonneg (1 - u)]

-- F6: th > 1 oldugunda salinim bolgesinin karekok cinsinden karakterizasyonu.
theorem osc_range {th u : ℝ} (hu : 0 < u) (h : 1 < th) :
    (1 + u) ^ 2 < 4 * th * u ↔
      Real.sqrt th - Real.sqrt (th - 1) < Real.sqrt u ∧
      Real.sqrt u < Real.sqrt th + Real.sqrt (th - 1) := by
  set s := Real.sqrt u
  set t := Real.sqrt th
  set r := Real.sqrt (th - 1)
  have hs_pos : 0 < s := Real.sqrt_pos.mpr hu
  have ht_pos : 0 < t := Real.sqrt_pos.mpr (by linarith)
  have hr_pos : 0 < r := Real.sqrt_pos.mpr (by linarith)
  have hs_sq : s ^ 2 = u := Real.sq_sqrt hu.le
  have ht_sq : t ^ 2 = th := Real.sq_sqrt (by linarith)
  have hr_sq : r ^ 2 = th - 1 := Real.sq_sqrt (by linarith)
  have hfac : (1 + u) ^ 2 - 4 * th * u =
      (1 + u + 2 * t * s) * ((s - (t - r)) * (s - (t + r))) := by
    calc (1 + u) ^ 2 - 4 * th * u
        = (1 + s ^ 2) ^ 2 - 4 * t ^ 2 * s ^ 2 := by rw [hs_sq, ht_sq]
      _ = (1 + s ^ 2 + 2 * t * s) * (1 + s ^ 2 - 2 * t * s) := by ring
      _ = (1 + u + 2 * t * s) * (s ^ 2 - 2 * t * s + t ^ 2 - (th - 1)) := by
          rw [hs_sq, ht_sq]; ring
      _ = (1 + u + 2 * t * s) * (s ^ 2 - 2 * t * s + t ^ 2 - r ^ 2) := by rw [hr_sq]
      _ = (1 + u + 2 * t * s) * ((s - (t - r)) * (s - (t + r))) := by ring
  have hpos : 0 < 1 + u + 2 * t * s := by nlinarith
  constructor
  · intro hlt
    have hprod_neg : (s - (t - r)) * (s - (t + r)) < 0 := by nlinarith
    rcases mul_neg_iff.mp hprod_neg with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact ⟨by linarith, by linarith⟩
    · linarith
  · rintro ⟨h1, h2⟩
    have hprod_neg : (s - (t - r)) * (s - (t + r)) < 0 :=
      mul_neg_of_pos_of_neg (by linarith) (by linarith)
    nlinarith

-- F7: Nordheim-Fuchs darbesinde birikimli enerjiye karsilik gelen sicaklik degiskeni.
noncomputable def z (p L k t : ℝ) : ℝ := p / k * (1 + Real.tanh (p * t / (2 * L)))

-- F7: Nordheim-Fuchs darbesinde notron gucu profili.
noncomputable def n (p L k c t : ℝ) : ℝ :=
  p ^ 2 / (2 * L * k * c) / Real.cosh (p * t / (2 * L)) ^ 2

private lemma hasDerivAt_tanh (x : ℝ) : HasDerivAt Real.tanh (1 / Real.cosh x ^ 2) x := by
  have hfun : Real.tanh = fun y => Real.sinh y / Real.cosh y := by
    funext y
    exact Real.tanh_eq_sinh_div_cosh y
  rw [hfun]
  have hd := (Real.hasDerivAt_sinh x).div (Real.hasDerivAt_cosh x) (Real.cosh_pos x).ne'
  have hval : (Real.cosh x * Real.cosh x - Real.sinh x * Real.sinh x) / Real.cosh x ^ 2 =
      1 / Real.cosh x ^ 2 := by
    have h1 : Real.cosh x * Real.cosh x - Real.sinh x * Real.sinh x = 1 := by
      have := Real.cosh_sq_sub_sinh_sq x
      linarith [sq (Real.cosh x), sq (Real.sinh x)]
    rw [h1]
  rwa [hval] at hd

private lemma hasDerivAt_linear_arg (p L t : ℝ) :
    HasDerivAt (fun s => p * s / (2 * L)) (p / (2 * L)) t := by
  have h1 : HasDerivAt (fun s => p * s) p t := by
    simpa using (hasDerivAt_id t).const_mul p
  exact h1.div_const (2 * L)

-- F7: Nordheim-Fuchs darbesi guc denklemini saglar.
theorem pulse_n {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    HasDerivAt (n p L k c) ((p - k * z p L k t) / L * n p L k c t) t := by
  have _ := hp
  set u : ℝ := p * t / (2 * L)
  have hu : HasDerivAt (fun s => p * s / (2 * L)) (p / (2 * L)) t := hasDerivAt_linear_arg p L t
  have hcosh : HasDerivAt (fun s => Real.cosh (p * s / (2 * L)))
      (Real.sinh u * (p / (2 * L))) t := hu.cosh
  have hcosh2 : HasDerivAt (fun s => Real.cosh (p * s / (2 * L)) ^ 2)
      (Real.sinh u * (p / (2 * L)) * Real.cosh u +
        Real.cosh u * (Real.sinh u * (p / (2 * L)))) t := by
    have hmul := hcosh.mul hcosh
    have hfun : ((fun s => Real.cosh (p * s / (2 * L))) *
          fun s => Real.cosh (p * s / (2 * L))) =
        fun s => Real.cosh (p * s / (2 * L)) ^ 2 := by
      funext s
      exact (sq (Real.cosh (p * s / (2 * L)))).symm
    rwa [hfun] at hmul
  have hcpos : 0 < Real.cosh u := Real.cosh_pos u
  have hdiv := (hasDerivAt_const t (p ^ 2 / (2 * L * k * c))).div hcosh2 (pow_ne_zero 2 hcpos.ne')
  have hval : (0 * Real.cosh u ^ 2 -
        p ^ 2 / (2 * L * k * c) *
          (Real.sinh u * (p / (2 * L)) * Real.cosh u +
            Real.cosh u * (Real.sinh u * (p / (2 * L))))) /
        (Real.cosh u ^ 2) ^ 2 =
      (p - k * z p L k t) / L * n p L k c t := by
    unfold z n
    rw [Real.tanh_eq_sinh_div_cosh]
    change (0 * Real.cosh u ^ 2 -
        p ^ 2 / (2 * L * k * c) *
          (Real.sinh u * (p / (2 * L)) * Real.cosh u +
            Real.cosh u * (Real.sinh u * (p / (2 * L))))) /
        (Real.cosh u ^ 2) ^ 2 =
      (p - k * (p / k * (1 + Real.sinh u / Real.cosh u))) / L *
        (p ^ 2 / (2 * L * k * c) / Real.cosh u ^ 2)
    have hL0 : L ≠ 0 := hL.ne'
    have hk0 : k ≠ 0 := hk.ne'
    have hc0 : c ≠ 0 := hc.ne'
    have hch0 : Real.cosh u ≠ 0 := hcpos.ne'
    field_simp [hL0, hk0, hc0, hch0]
    ring
  rw [hval] at hdiv
  exact hdiv

-- F7: Nordheim-Fuchs darbesi sicaklik (enerji) denklemini saglar.
theorem pulse_z {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    HasDerivAt (z p L k) (c * n p L k c t) t := by
  have _ := hp
  set u : ℝ := p * t / (2 * L)
  have hu : HasDerivAt (fun s => p * s / (2 * L)) (p / (2 * L)) t := hasDerivAt_linear_arg p L t
  have htanh : HasDerivAt (fun s => Real.tanh (p * s / (2 * L)))
      (1 / Real.cosh u ^ 2 * (p / (2 * L))) t := by
    have hcomp := (hasDerivAt_tanh u).comp t hu
    rwa [Function.comp_def] at hcomp
  have h1 : HasDerivAt (fun s => 1 + Real.tanh (p * s / (2 * L)))
      (0 + 1 / Real.cosh u ^ 2 * (p / (2 * L))) t := (hasDerivAt_const t (1 : ℝ)).add htanh
  have h2 := h1.const_mul (p / k)
  have hval : p / k * (0 + 1 / Real.cosh u ^ 2 * (p / (2 * L))) = c * n p L k c t := by
    unfold n
    change p / k * (0 + 1 / Real.cosh u ^ 2 * (p / (2 * L))) =
      c * (p ^ 2 / (2 * L * k * c) / Real.cosh u ^ 2)
    have hL0 : L ≠ 0 := hL.ne'
    have hk0 : k ≠ 0 := hk.ne'
    have hc0 : c ≠ 0 := hc.ne'
    have hch0 : Real.cosh u ≠ 0 := (Real.cosh_pos u).ne'
    field_simp [hL0, hk0, hc0, hch0]
    ring
  rw [hval] at h2
  exact h2

-- F7: Darbe gucu tepe degeriyle ustten sinirlidir.
theorem pulse_max {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) (t : ℝ) :
    n p L k c t ≤ p ^ 2 / (2 * L * k * c) := by
  unfold n
  have hA : 0 ≤ p ^ 2 / (2 * L * k * c) := by positivity
  have h1 : 1 ≤ Real.cosh (p * t / (2 * L)) := Real.one_le_cosh _
  have hsq : 1 ≤ Real.cosh (p * t / (2 * L)) ^ 2 := by nlinarith
  exact div_le_self hA hsq

-- F7: Darbe gucu t = 0 aninda tepe degerine ulasir.
theorem pulse_max_at_zero {p L k c : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) (hc : 0 < c) :
    n p L k c 0 = p ^ 2 / (2 * L * k * c) := by
  have _ := hp
  have _ := hL
  have _ := hk
  have _ := hc
  simp [n]

private lemma tendsto_tanh_atTop : Filter.Tendsto Real.tanh Filter.atTop (nhds 1) := by
  have heq : Real.tanh = fun x => (1 - Real.exp (-2 * x)) / (1 + Real.exp (-2 * x)) := by
    funext x
    rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq]
    have hmul : Real.exp (-x) * Real.exp (-x) = Real.exp (-2 * x) := by
      rw [← Real.exp_add]
      congr 1
      ring
    have hmul1 : Real.exp x * Real.exp (-x) = 1 := by
      rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have hd1 : Real.exp x + Real.exp (-x) ≠ 0 := by positivity
    have hd2 : 1 + Real.exp (-2 * x) ≠ 0 := by positivity
    rw [div_div_div_cancel_right₀ (by norm_num : (2 : ℝ) ≠ 0), div_eq_div_iff hd1 hd2]
    calc (Real.exp x - Real.exp (-x)) * (1 + Real.exp (-2 * x))
        = (Real.exp x - Real.exp (-x)) *
            (Real.exp x * Real.exp (-x) + Real.exp (-x) * Real.exp (-x)) := by
          rw [hmul1, hmul]
      _ = (Real.exp x * Real.exp (-x) - Real.exp (-x) * Real.exp (-x)) *
            (Real.exp x + Real.exp (-x)) := by
          ring
      _ = (1 - Real.exp (-2 * x)) * (Real.exp x + Real.exp (-x)) := by
          rw [hmul1, hmul]
  rw [heq]
  have hexp : Filter.Tendsto (fun x : ℝ => Real.exp (-2 * x)) Filter.atTop (nhds 0) :=
    Real.tendsto_exp_atBot.comp
      (Filter.tendsto_id.const_mul_atTop_of_neg (by norm_num : (-2 : ℝ) < 0))
  have hnum : Filter.Tendsto (fun x : ℝ => 1 - Real.exp (-2 * x)) Filter.atTop (nhds (1 - 0)) :=
    tendsto_const_nhds.sub hexp
  have hden : Filter.Tendsto (fun x : ℝ => 1 + Real.exp (-2 * x)) Filter.atTop (nhds (1 + 0)) :=
    tendsto_const_nhds.add hexp
  have hdiv : Filter.Tendsto
      (fun x : ℝ => (1 - Real.exp (-2 * x)) / (1 + Real.exp (-2 * x)))
      Filter.atTop (nhds ((1 - 0) / (1 + 0))) := hnum.div hden (by norm_num)
  have h1 : ((1 : ℝ) - 0) / (1 + 0) = 1 := by norm_num
  rwa [h1] at hdiv

private lemma tendsto_tanh_atBot : Filter.Tendsto Real.tanh Filter.atBot (nhds (-1)) := by
  have heq : Real.tanh = fun x => -Real.tanh (-x) := by
    funext x
    rw [Real.tanh_eq_sinh_div_cosh, Real.tanh_eq_sinh_div_cosh, Real.sinh_neg, Real.cosh_neg]
    ring
  rw [heq]
  exact (tendsto_tanh_atTop.comp Filter.tendsto_neg_atBot_atTop).neg

-- F7: Darbe baslangicinda (t -> -sonsuz) birikimli sicaklik artisi sifirdir.
theorem pulse_start {p L k : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) :
    Filter.Tendsto (z p L k) Filter.atBot (nhds 0) := by
  have _ := hk
  have hc_pos : 0 < p / (2 * L) := by positivity
  have harg : Filter.Tendsto (fun t => p * t / (2 * L)) Filter.atBot Filter.atBot := by
    have h : (fun t => p * t / (2 * L)) = fun t => (p / (2 * L)) * t := by
      funext t; ring
    rw [h]
    exact Filter.tendsto_id.const_mul_atBot hc_pos
  have htanh : Filter.Tendsto (fun t => Real.tanh (p * t / (2 * L))) Filter.atBot (nhds (-1)) :=
    tendsto_tanh_atBot.comp harg
  have h1 : Filter.Tendsto (fun t => p / k * (1 + Real.tanh (p * t / (2 * L))))
      Filter.atBot (nhds (p / k * (1 + (-1)))) :=
    tendsto_const_nhds.mul (tendsto_const_nhds.add htanh)
  have hval : p / k * (1 + (-1)) = 0 := by ring
  rw [hval] at h1
  exact h1

-- F7: Darbe sonunda (t -> +sonsuz) toplam sicaklik artisi 2 * p / k degerine yakinsar.
theorem pulse_end {p L k : ℝ} (hp : 0 < p) (hL : 0 < L) (hk : 0 < k) :
    Filter.Tendsto (z p L k) Filter.atTop (nhds (2 * p / k)) := by
  have _ := hk
  have hc_pos : 0 < p / (2 * L) := by positivity
  have harg : Filter.Tendsto (fun t => p * t / (2 * L)) Filter.atTop Filter.atTop := by
    have h : (fun t => p * t / (2 * L)) = fun t => (p / (2 * L)) * t := by
      funext t; ring
    rw [h]
    exact Filter.tendsto_id.const_mul_atTop hc_pos
  have htanh : Filter.Tendsto (fun t => Real.tanh (p * t / (2 * L))) Filter.atTop (nhds 1) :=
    tendsto_tanh_atTop.comp harg
  have h1 : Filter.Tendsto (fun t => p / k * (1 + Real.tanh (p * t / (2 * L))))
      Filter.atTop (nhds (p / k * (1 + 1))) :=
    tendsto_const_nhds.mul (tendsto_const_nhds.add htanh)
  have hval : p / k * (1 + 1) = 2 * p / k := by ring
  rw [hval] at h1
  exact h1

#print axioms equilibrium
#print axioms char_no_root
#print axioms eigen_stable
#print axioms unstable_of_neg
#print axioms P_at_neg_l
#print axioms slow_root
#print axioms osc_iff
#print axioms no_osc
#print axioms osc_range
#print axioms pulse_n
#print axioms pulse_z
#print axioms pulse_max
#print axioms pulse_max_at_zero
#print axioms pulse_start
#print axioms pulse_end
