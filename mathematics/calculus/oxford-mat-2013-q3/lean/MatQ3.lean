-- Oxford MAT 2013 Soru 3: f_k(x) = x(x - k)(x - 2) egrisi ile x ekseni arasindaki alan.
-- Donme simetrisi, alan formulu, A(k) = A(2 - k) ozdesligi ve [0, 2] uzerindeki uclarin ispati.
-- Derleme: lake build

module

public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

@[expose] public section

-- Egri ve mutlak deger integrali olarak toplam alan.
def f (k x : ℝ) : ℝ := x * (x - k) * (x - 2)

noncomputable def A (k : ℝ) : ℝ := ∫ x in (0:ℝ)..2, |f k x|

-- (1, 0) noktasi etrafinda 180 derece donme simetrisi.
theorem rotation (k t : ℝ) : f k (1 + t) = -f (2 - k) (1 - t) := by
  simp only [f]
  ring

-- [0, k] ve [k, 2] araliklarinda f_k'nin isareti.
theorem f_nonneg {k x : ℝ} (hk : k ≤ 2) (hx0 : 0 ≤ x) (hxk : x ≤ k) : 0 ≤ f k x := by
  rw [f, mul_assoc]
  exact mul_nonneg hx0 (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith))

theorem f_nonpos {k x : ℝ} (hk : 0 ≤ k) (hkx : k ≤ x) (hx2 : x ≤ 2) : f k x ≤ 0 := by
  rw [f]
  exact mul_nonpos_of_nonneg_of_nonpos
    (mul_nonneg (by linarith) (by linarith)) (by linarith)

private lemma continuous_f (k : ℝ) : Continuous (f k) := by
  unfold f
  fun_prop

-- Alanin iki integralin farki biciminde yazilisi.
theorem area_eq_sub_integrals {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = (∫ x in (0:ℝ)..k, f k x) - ∫ x in k..2, f k x := by
  have hcont : Continuous (fun x ↦ |f k x|) := (continuous_f k).abs
  have hsplit : A k = (∫ x in (0:ℝ)..k, |f k x|) + ∫ x in k..2, |f k x| := by
    rw [A, ← intervalIntegral.integral_add_adjacent_intervals
      (hcont.intervalIntegrable 0 k) (hcont.intervalIntegrable k 2)]
  have hleft : (∫ x in (0:ℝ)..k, |f k x|) = ∫ x in (0:ℝ)..k, f k x := by
    refine intervalIntegral.integral_congr fun x hx ↦ ?_
    rw [Set.uIcc_of_le h0] at hx
    exact abs_of_nonneg (f_nonneg h2 hx.1 hx.2)
  have hright : (∫ x in k..2, |f k x|) = -∫ x in k..2, f k x := by
    rw [← intervalIntegral.integral_neg]
    refine intervalIntegral.integral_congr fun x hx ↦ ?_
    rw [Set.uIcc_of_le h2] at hx
    exact abs_of_nonpos (f_nonpos h0 hx.1 hx.2)
  rw [hsplit, hleft, hright, sub_eq_add_neg]

-- f_k icin ilkel fonksiyon ve alanin kapali formulu.
private noncomputable def F (k x : ℝ) : ℝ := x ^ 4 / 4 - (k + 2) * x ^ 3 / 3 + k * x ^ 2

private lemma hasDerivAt_F (k x : ℝ) : HasDerivAt (F k) (f k x) x := by
  have h : HasDerivAt (F k)
      (((4 : ℕ) : ℝ) * x ^ (4 - 1) / 4 - (k + 2) * (((3 : ℕ) : ℝ) * x ^ (3 - 1)) / 3 +
        k * (((2 : ℕ) : ℝ) * x ^ (2 - 1))) x :=
    (((hasDerivAt_pow 4 x).div_const 4).sub
      (((hasDerivAt_pow 3 x).const_mul (k + 2)).div_const 3)).add
      ((hasDerivAt_pow 2 x).const_mul k)
  have hf : ((4 : ℕ) : ℝ) * x ^ (4 - 1) / 4 - (k + 2) * (((3 : ℕ) : ℝ) * x ^ (3 - 1)) / 3 +
      k * (((2 : ℕ) : ℝ) * x ^ (2 - 1)) = f k x := by
    simp only [f]
    norm_num
    ring
  rwa [hf] at h

private lemma integral_f (k a b : ℝ) : ∫ x in a..b, f k x = F k b - F k a :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun x _ ↦ hasDerivAt_F k x) ((continuous_f k).intervalIntegrable a b)

theorem area_formula {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = -(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2 := by
  rw [area_eq_sub_integrals h0 h2, integral_f, integral_f]
  simp only [F]
  ring

-- Donme simetrisinden tum gercek k icin A(k) = A(2 - k).
theorem area_symm (k : ℝ) : A k = A (2 - k) := by
  have hrot : ∀ x : ℝ, |f k (2 - x)| = |f (2 - k) x| := by
    intro x
    have h := rotation k (1 - x)
    have hx1 : 1 + (1 - x) = 2 - x := by ring
    have hx2 : 1 - (1 - x) = x := by ring
    rw [hx1, hx2] at h
    rw [h, abs_neg]
  calc A k = ∫ x in (2 - 2 : ℝ)..(2 - 0), |f k x| := by
        simp only [A]
        norm_num
    _ = ∫ x in (0 : ℝ)..2, |f k (2 - x)| :=
        (intervalIntegral.integral_comp_sub_left (fun x ↦ |f k x|) 2).symm
    _ = ∫ x in (0 : ℝ)..2, |f (2 - k) x| :=
        intervalIntegral.integral_congr fun x _ ↦ hrot x
    _ = A (2 - k) := rfl

-- En kucuk deger A(1) = 1/2 ve esitlik kosulu.
theorem area_ge_half {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : 1 / 2 ≤ A k := by
  rw [area_formula h0 h2]
  have hu : (k - 1) ^ 2 ≤ 1 := by nlinarith
  have hdiff : -(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2 - 1 / 2 =
      (k - 1) ^ 2 * (1 - (k - 1) ^ 2 / 6) := by ring
  have hpos : 0 ≤ (k - 1) ^ 2 * (1 - (k - 1) ^ 2 / 6) := by
    apply mul_nonneg (sq_nonneg _)
    linarith
  linarith

theorem area_eq_half_iff {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : A k = 1 / 2 ↔ k = 1 := by
  rw [area_formula h0 h2]
  constructor
  · intro h
    have hu : (k - 1) ^ 2 ≤ 1 := by nlinarith
    have hfac : (k - 1) ^ 2 * (1 - (k - 1) ^ 2 / 6) = 0 := by
      calc (k - 1) ^ 2 * (1 - (k - 1) ^ 2 / 6)
          = -(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2 - 1 / 2 := by ring
        _ = 0 := by linarith
    rcases mul_eq_zero.mp hfac with hsq | hpos
    · have hk1 : k - 1 = 0 := sq_eq_zero_iff.mp hsq
      linarith
    · linarith
  · intro hk
    rw [hk]
    norm_num

-- En buyuk deger A(0) = A(2) = 4/3 ve esitlik kosulu.
theorem area_le_four_thirds {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) : A k ≤ 4 / 3 := by
  rw [area_formula h0 h2]
  have hu : (k - 1) ^ 2 ≤ 1 := by nlinarith
  have hdiff : 4 / 3 - (-(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2) =
      (1 - (k - 1) ^ 2) * (5 - (k - 1) ^ 2) / 6 := by ring
  have hpos : 0 ≤ (1 - (k - 1) ^ 2) * (5 - (k - 1) ^ 2) / 6 := by
    have h1 : 0 ≤ 1 - (k - 1) ^ 2 := by linarith
    have h5 : 0 ≤ 5 - (k - 1) ^ 2 := by linarith
    positivity
  linarith

theorem area_eq_four_thirds_iff {k : ℝ} (h0 : 0 ≤ k) (h2 : k ≤ 2) :
    A k = 4 / 3 ↔ k = 0 ∨ k = 2 := by
  rw [area_formula h0 h2]
  constructor
  · intro h
    have hu : (k - 1) ^ 2 ≤ 1 := by nlinarith
    have hfac : (1 - (k - 1) ^ 2) * (5 - (k - 1) ^ 2) = 0 := by
      calc (1 - (k - 1) ^ 2) * (5 - (k - 1) ^ 2)
          = 6 * (4 / 3 - (-(k - 1) ^ 4 / 6 + (k - 1) ^ 2 + 1 / 2)) := by ring
        _ = 0 := by linarith
    rcases mul_eq_zero.mp hfac with h1 | h5
    · have hprod : k * (k - 2) = 0 := by
        linarith [show 1 - (k - 1) ^ 2 = -(k * (k - 2)) by ring]
      rcases mul_eq_zero.mp hprod with hk0 | hk2
      · exact Or.inl hk0
      · exact Or.inr (by linarith)
    · linarith
  · rintro (hk | hk) <;> (rw [hk]; norm_num)

#print axioms rotation
#print axioms f_nonneg
#print axioms f_nonpos
#print axioms area_eq_sub_integrals
#print axioms area_formula
#print axioms area_symm
#print axioms area_ge_half
#print axioms area_eq_half_iff
#print axioms area_le_four_thirds
#print axioms area_eq_four_thirds_iff
