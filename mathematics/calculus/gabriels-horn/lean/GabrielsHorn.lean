-- Torricelli borazani (r(x) = 1/x, x >= 1): sonlu hacim ve sonsuz yuzey alani.
-- Lean 4 ve Mathlib ile bicimsel ispatlar.
-- Derleme: lake build

module

public import Mathlib.Analysis.SpecialFunctions.ImproperIntegrals

public section

open Real MeasureTheory Set

-- Yaricap fonksiyonu r(x) = 1/x ve x > 0 icin turevi r'(x) = -1/x^2.
lemma deriv_radius {x : ℝ} (hx : 0 < x) :
    deriv (fun t : ℝ => 1 / t) x = -1 / x ^ 2 := by
  have h : HasDerivAt (fun t : ℝ => t⁻¹) (-(x ^ 2)⁻¹) x := hasDerivAt_inv hx.ne'
  rw [show (fun t : ℝ => 1 / t) = (fun t : ℝ => t⁻¹) by ext t; exact one_div t, h.deriv,
    neg_div, one_div]

-- Hacim: pi * integral_1^inf (1/x)^2 dx = pi.
theorem volume_eq :
    (∫ x in Set.Ioi (1:ℝ), π * (1 / x) ^ 2) = π := by
  rw [MeasureTheory.integral_const_mul]
  have hcongr : Set.EqOn (fun x : ℝ => (1 / x) ^ 2) (fun x : ℝ => x ^ (-2 : ℝ)) (Set.Ioi 1) := by
    intro x hx
    dsimp only
    have hx0 : 0 < x := lt_trans zero_lt_one hx
    rw [one_div, inv_pow, ← Real.rpow_natCast, ← Real.rpow_neg hx0.le]
    norm_num
  rw [MeasureTheory.setIntegral_congr_fun measurableSet_Ioi hcongr]
  rw [integral_Ioi_rpow_of_lt (by norm_num : (-2 : ℝ) < -1) zero_lt_one, Real.one_rpow]
  ring

-- Yuzey alani integrandi (1, inf) uzerinde integrallenemez.
theorem surface_not_integrable :
    ¬ MeasureTheory.IntegrableOn
        (fun x : ℝ => 2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))
        (Set.Ioi 1) := by
  intro hint
  have hdiv : MeasureTheory.IntegrableOn
      (fun x : ℝ => (2 * π)⁻¹ * (2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2)))
      (Set.Ioi 1) := hint.const_mul (2 * π)⁻¹
  have hinv_int : MeasureTheory.IntegrableOn (fun x : ℝ => x ^ (-1 : ℝ)) (Set.Ioi 1) := by
    refine hdiv.mono' ?_ ?_
    · exact (continuousOn_id.rpow_const
        (fun x hx => Or.inl (lt_trans zero_lt_one hx).ne')).aestronglyMeasurable measurableSet_Ioi
    · filter_upwards [MeasureTheory.ae_restrict_mem measurableSet_Ioi] with x hx
      have hx0 : 0 < x := lt_trans zero_lt_one hx
      have hpi : (2 * π) ≠ 0 := by positivity
      have hsqrt : 1 ≤ Real.sqrt (1 + (1 / x ^ 2) ^ 2) :=
        calc (1 : ℝ) = Real.sqrt 1 := Real.sqrt_one.symm
          _ ≤ Real.sqrt (1 + (1 / x ^ 2) ^ 2) :=
              Real.sqrt_le_sqrt (le_add_of_nonneg_right (sq_nonneg _))
      rw [Real.norm_eq_abs, abs_of_nonneg (Real.rpow_nonneg hx0.le _), Real.rpow_neg_one, ← one_div]
      calc 1 / x
          = (1 / x) * 1 := (mul_one _).symm
        _ ≤ (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2) :=
            mul_le_mul_of_nonneg_left hsqrt (by positivity)
        _ = (2 * π)⁻¹ * (2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2)) := by
            rw [← mul_assoc, ← mul_assoc, inv_mul_cancel₀ hpi, one_mul]
  have hlt : (-1 : ℝ) < -1 := (integrableOn_Ioi_rpow_iff zero_lt_one).mp hinv_int
  exact lt_irrefl _ hlt

-- Guclu hal: yuzey alaninin Lebesgue integrali sonsuzdur.
theorem surface_lintegral_eq_top :
    (∫⁻ x in Set.Ioi (1:ℝ),
        ENNReal.ofReal (2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))) = ⊤ := by
  have hcont : ContinuousOn
      (fun x : ℝ => 2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))
      (Set.Ioi 1) := by
    refine ContinuousOn.mul ?_ ?_
    · refine continuousOn_const.mul (continuousOn_const.div continuousOn_id ?_)
      intro x hx
      exact (lt_trans zero_lt_one hx).ne'
    · refine ContinuousOn.sqrt (continuousOn_const.add ?_)
      refine (continuousOn_const.div (continuousOn_id.pow 2) ?_).pow 2
      intro x hx
      exact pow_ne_zero 2 (lt_trans zero_lt_one hx).ne'
  have hmeas : MeasureTheory.AEStronglyMeasurable
      (fun x : ℝ => 2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2))
      (MeasureTheory.volume.restrict (Set.Ioi 1)) :=
    hcont.aestronglyMeasurable measurableSet_Ioi
  have hnonneg : (0 : ℝ → ℝ) ≤ᵐ[MeasureTheory.volume.restrict (Set.Ioi 1)]
      (fun x : ℝ => 2 * π * (1 / x) * Real.sqrt (1 + (1 / x ^ 2) ^ 2)) := by
    filter_upwards [MeasureTheory.ae_restrict_mem measurableSet_Ioi] with x hx
    have hx0 : 0 < x := lt_trans zero_lt_one hx
    positivity
  by_contra hne
  exact surface_not_integrable
    ((MeasureTheory.lintegral_ofReal_ne_top_iff_integrable hmeas hnonneg).mp hne)

#print axioms volume_eq
#print axioms surface_not_integrable
#print axioms surface_lintegral_eq_top
