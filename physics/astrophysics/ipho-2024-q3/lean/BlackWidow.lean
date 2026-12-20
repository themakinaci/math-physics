-- IPhO 2024 Teori 3 (Kara dul pulsari): cift yildiz ve politrop yildiz ara sonuclari.
-- L1 noktasi, kutle aktarimi, disk sicakligi, bagli kalma, Lane-Emden (gamma = 2) ve kararlilik.
-- Derleme: lake build

module

public import Mathlib.Analysis.Calculus.Deriv.Inv
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Slope
public import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

-- A-3: Cift yildiz ekseninde iki kutle arasinda etkin potansiyel turevi (G = a = M1 = 1, M2 = 1/3).
noncomputable def dphi (x : ℝ) : ℝ :=
  1 / (x + 1 / 4) ^ 2 - (1 / 3) / (3 / 4 - x) ^ 2 - (4 / 3) * x

private lemma dphi_lo : 0 < dphi (3607 / 10000) := by
  unfold dphi
  norm_num

private lemma dphi_hi : dphi (3608 / 10000) < 0 := by
  unfold dphi
  norm_num

-- A-3: dphi fonksiyonunun (-1/4, 3/4) acik araliginda kesin azalan olmasi.
theorem dphi_strictAnti : StrictAntiOn dphi (Set.Ioo (-1 / 4) (3 / 4)) := by
  intro x hx y hy hxy
  simp only [dphi]
  have hx1 : 0 < x + 1 / 4 := by linarith [hx.1]
  have hy1 : 0 < y + 1 / 4 := by linarith [hy.1]
  have hx2 : 0 < 3 / 4 - x := by linarith [hx.2]
  have hy2 : 0 < 3 / 4 - y := by linarith [hy.2]
  have h1 : 1 / (y + 1 / 4) ^ 2 < 1 / (x + 1 / 4) ^ 2 := by
    apply div_lt_div_of_pos_left (by norm_num) (sq_pos_of_pos hx1)
    nlinarith
  have h2 : (1 / 3) / (3 / 4 - x) ^ 2 < (1 / 3) / (3 / 4 - y) ^ 2 := by
    apply div_lt_div_of_pos_left (by norm_num) (sq_pos_of_pos hy2)
    nlinarith
  linarith

-- A-3: L1 noktasinin (-1/4, 3/4) araliginda varligi ve tekilligi.
theorem L1_exists_unique :
    ∃! x, x ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4) ∧ dphi x = 0 := by
  have hcont : ContinuousOn dphi (Set.Icc (3607 / 10000 : ℝ) (3608 / 10000)) := by
    unfold dphi
    refine ContinuousOn.sub (ContinuousOn.sub ?_ ?_) ?_
    · refine continuousOn_const.div ?_ fun x hx ↦ ?_
      · exact (continuousOn_id.add continuousOn_const).pow 2
      · have hpos : 0 < x + 1 / 4 := by linarith [hx.1]
        exact pow_ne_zero 2 hpos.ne'
    · refine continuousOn_const.div ?_ fun x hx ↦ ?_
      · exact (continuousOn_const.sub continuousOn_id).pow 2
      · have hpos : 0 < 3 / 4 - x := by linarith [hx.2]
        exact pow_ne_zero 2 hpos.ne'
    · exact continuousOn_const.mul continuousOn_id
  have hmem : (0 : ℝ) ∈ Set.Icc (dphi (3608 / 10000)) (dphi (3607 / 10000)) :=
    ⟨dphi_hi.le, dphi_lo.le⟩
  obtain ⟨x, hxIcc, hx0⟩ := intermediate_value_Icc' (by norm_num) hcont hmem
  have hxIoo : x ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4) := ⟨by linarith [hxIcc.1], by linarith [hxIcc.2]⟩
  refine ⟨x, ⟨hxIoo, hx0⟩, ?_⟩
  rintro y ⟨hyIoo, hy0⟩
  exact dphi_strictAnti.injOn hyIoo hxIoo (hy0.trans hx0.symm)

-- A-3: L1 noktasinin sayisal sinirlari (0.3607 < x < 0.3608).
theorem L1_bounds : ∀ x ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4), dphi x = 0 →
    3607 / 10000 < x ∧ x < 3608 / 10000 := by
  intro x hx hx0
  have hlo : (3607 / 10000 : ℝ) ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4) := by norm_num
  have hhi : (3608 / 10000 : ℝ) ∈ Set.Ioo (-1 / 4 : ℝ) (3 / 4) := by norm_num
  constructor
  · by_contra h
    have hle : x ≤ 3607 / 10000 := not_lt.mp h
    rcases eq_or_lt_of_le hle with rfl | hlt
    · linarith [dphi_lo]
    · have := dphi_strictAnti hx hlo hlt
      linarith [dphi_lo]
  · by_contra h
    have hle : 3608 / 10000 ≤ x := not_lt.mp h
    rcases eq_or_lt_of_le hle with rfl | hlt
    · linarith [dphi_hi]
    · have := dphi_strictAnti hhi hx hlt
      linarith [dphi_hi]

-- A-4: Korunumlu kutle aktariminda yorunge yaricapi degisim hizi.
theorem adot_formula {M1 M2 a : ℝ → ℝ} {β a' t : ℝ}
    (h1 : HasDerivAt M1 β t) (h2 : HasDerivAt M2 (-β) t) (ha : HasDerivAt a a' t)
    (p1 : 0 < M1 t) (p2 : 0 < M2 t) (pa : 0 < a t)
    (hJ : HasDerivAt (fun s => a s * M1 s ^ 2 * M2 s ^ 2) 0 t) :
    a' = 2 * a t * β * (M1 t - M2 t) / (M1 t * M2 t) := by
  have _ := pa  -- a > 0 fiziksel kosul; ispatta gerekmez
  have h1sq : HasDerivAt (fun s => M1 s ^ 2) (((2 : ℕ) : ℝ) * M1 t ^ (2 - 1) * β) t :=
    (hasDerivAt_pow 2 (M1 t)).comp t h1
  have h2sq : HasDerivAt (fun s => M2 s ^ 2) (((2 : ℕ) : ℝ) * M2 t ^ (2 - 1) * (-β)) t :=
    (hasDerivAt_pow 2 (M2 t)).comp t h2
  have hprod := (ha.mul h1sq).mul h2sq
  have heq := hprod.unique hJ
  have hfac : M1 t * M2 t * (a' * (M1 t * M2 t) - 2 * a t * β * (M1 t - M2 t)) = 0 := by
    calc M1 t * M2 t * (a' * (M1 t * M2 t) - 2 * a t * β * (M1 t - M2 t))
        = (a' * M1 t ^ 2 + a t * (((2 : ℕ) : ℝ) * M1 t ^ (2 - 1) * β)) * M2 t ^ 2 +
            a t * M1 t ^ 2 * (((2 : ℕ) : ℝ) * M2 t ^ (2 - 1) * (-β)) := by norm_num; ring
      _ = 0 := heq
  have hmul_ne : M1 t * M2 t ≠ 0 := (mul_pos p1 p2).ne'
  have hzero : a' * (M1 t * M2 t) - 2 * a t * β * (M1 t - M2 t) = 0 :=
    (mul_eq_zero.mp hfac).resolve_left hmul_ne
  exact (eq_div_iff hmul_ne).mpr (by linarith)

-- A-5: Birikim diskinde birim yaricap basina serbest kalan kutlecekim gucu.
theorem energy_release (G M1 β r : ℝ) (hr : r ≠ 0) :
    HasDerivAt (fun s => -(G * M1 * β) / (2 * s)) (G * M1 * β / (2 * r ^ 2)) r := by
  have hden : HasDerivAt (fun s : ℝ => 2 * s) 2 r := by
    simpa using (hasDerivAt_id r).const_mul (2 : ℝ)
  have h2r : 2 * r ≠ 0 := mul_ne_zero two_ne_zero hr
  have h := (hasDerivAt_const r (-(G * M1 * β))).div hden h2r
  have heq : (0 * (2 * r) - -(G * M1 * β) * 2) / (2 * r) ^ 2 = G * M1 * β / (2 * r ^ 2) := by
    field_simp
    ring
  rwa [heq] at h

-- A-5: Yerel enerji dengesinden disk sicakligi profili.
theorem disk_temperature {G M1 β σ r T : ℝ} (hG : 0 < G) (hM : 0 < M1)
    (hβ : 0 < β) (hσ : 0 < σ) (hr : 0 < r) (hT : 0 < T) :
    σ * T ^ 4 * (4 * Real.pi * r) = G * M1 * β / (2 * r ^ 2) ↔
    T = (G * M1 * β / (8 * Real.pi * σ * r ^ 3)) ^ (1 / 4 : ℝ) := by
  set C : ℝ := G * M1 * β / (8 * Real.pi * σ * r ^ 3) with hCdef
  have hC : 0 < C := by positivity
  have hstep : σ * T ^ 4 * (4 * Real.pi * r) = G * M1 * β / (2 * r ^ 2) ↔ T ^ 4 = C := by
    rw [hCdef]
    have hden1 : (2 : ℝ) * r ^ 2 ≠ 0 := by positivity
    have hden2 : 8 * Real.pi * σ * r ^ 3 ≠ 0 := by positivity
    constructor
    · intro h
      rw [eq_div_iff hden2]
      have h' : σ * T ^ 4 * (4 * Real.pi * r) * (2 * r ^ 2) = G * M1 * β :=
        (eq_div_iff hden1).mp h
      calc T ^ 4 * (8 * Real.pi * σ * r ^ 3)
          = σ * T ^ 4 * (4 * Real.pi * r) * (2 * r ^ 2) := by ring
        _ = G * M1 * β := h'
    · intro h
      rw [eq_div_iff hden1]
      have h' : T ^ 4 * (8 * Real.pi * σ * r ^ 3) = G * M1 * β :=
        (eq_div_iff hden2).mp h
      calc σ * T ^ 4 * (4 * Real.pi * r) * (2 * r ^ 2)
          = T ^ 4 * (8 * Real.pi * σ * r ^ 3) := by ring
        _ = G * M1 * β := h'
  rw [hstep]
  constructor
  · intro h
    calc T = T ^ (1 : ℝ) := (Real.rpow_one T).symm
      _ = T ^ (((4 : ℕ) : ℝ) * (1 / 4 : ℝ)) := by norm_num
      _ = (T ^ ((4 : ℕ) : ℝ)) ^ (1 / 4 : ℝ) := Real.rpow_mul hT.le _ _
      _ = (T ^ (4 : ℕ)) ^ (1 / 4 : ℝ) := by rw [Real.rpow_natCast]
      _ = C ^ (1 / 4 : ℝ) := by rw [h]
  · intro h
    rw [h]
    calc (C ^ (1 / 4 : ℝ)) ^ (4 : ℕ) = (C ^ (1 / 4 : ℝ)) ^ ((4 : ℕ) : ℝ) :=
          (Real.rpow_natCast _ 4).symm
      _ = C ^ ((1 / 4 : ℝ) * ((4 : ℕ) : ℝ)) := (Real.rpow_mul hC.le _ _).symm
      _ = C ^ (1 : ℝ) := by norm_num
      _ = C := Real.rpow_one C

-- A-7: Izotrop patlama sonrasi cift sistemin bagli kalma kosulu.
theorem bound_iff {G a M1 M2 M1' : ℝ} (hG : 0 < G) (ha : 0 < a) :
    (G * (M1 + M2) / a) / 2 - G * (M1' + M2) / a < 0 ↔ (M1 - M2) / 2 < M1' := by
  have hGa : 0 < G / a := div_pos hG ha
  have hrew : (G * (M1 + M2) / a) / 2 - G * (M1' + M2) / a =
      (G / a) * ((M1 - M2) / 2 - M1') := by ring
  rw [hrew, mul_neg_iff]
  constructor
  · rintro (⟨_, h2⟩ | ⟨h1, _⟩) <;> linarith
  · intro h
    exact Or.inl ⟨hGa, by linarith⟩

-- B-5: gamma = 2 politrop yildiz icin boyutsuz yogunluk profili.
noncomputable def u2 (x : ℝ) : ℝ :=
  Real.sin (Real.sqrt (2 * Real.pi) * x) / (Real.sqrt (2 * Real.pi) * x)

private lemma sqrt_two_pi_pos : 0 < Real.sqrt (2 * Real.pi) :=
  Real.sqrt_pos.mpr (by positivity)

private lemma sqrt_two_pi_mul_surface :
    Real.sqrt (2 * Real.pi) * Real.sqrt (Real.pi / 2) = Real.pi := by
  rw [← Real.sqrt_mul (by positivity)]
  have h : 2 * Real.pi * (Real.pi / 2) = Real.pi ^ 2 := by ring
  rw [h, Real.sqrt_sq Real.pi_pos.le]

private lemma hasDerivAt_u2 {y : ℝ} (hy : y ≠ 0) :
    HasDerivAt u2
      ((Real.sqrt (2 * Real.pi) * y * Real.cos (Real.sqrt (2 * Real.pi) * y) -
        Real.sin (Real.sqrt (2 * Real.pi) * y)) /
        (Real.sqrt (2 * Real.pi) * y ^ 2)) y := by
  set k : ℝ := Real.sqrt (2 * Real.pi)
  have hk : k ≠ 0 := sqrt_two_pi_pos.ne'
  have hlin : HasDerivAt (fun s : ℝ => k * s) k y := by
    simpa using (hasDerivAt_id y).const_mul k
  have hsin : HasDerivAt (fun s : ℝ => Real.sin (k * s)) (Real.cos (k * y) * k) y :=
    (Real.hasDerivAt_sin (k * y)).comp y hlin
  have hdiv : HasDerivAt u2
      ((Real.cos (k * y) * k * (k * y) - Real.sin (k * y) * k) / (k * y) ^ 2) y :=
    hsin.div hlin (mul_ne_zero hk hy)
  convert hdiv using 1
  field_simp

-- B-5: u2 fonksiyonunun gamma = 2 Lane-Emden denklemini saglamasi.
theorem lane_emden_gamma2 {x : ℝ} (hx : 0 < x) :
    deriv (fun y => y ^ 2 * deriv u2 y) x + 2 * Real.pi * x ^ 2 * u2 x = 0 := by
  set k : ℝ := Real.sqrt (2 * Real.pi) with hkdef
  have hkpos : 0 < k := sqrt_two_pi_pos
  have hk : k ≠ 0 := hkpos.ne'
  have hksq : k ^ 2 = 2 * Real.pi := Real.sq_sqrt (by positivity)
  have hev : (fun y => y ^ 2 * deriv u2 y) =ᶠ[nhds x]
      (fun y => y * Real.cos (k * y) - Real.sin (k * y) / k) := by
    filter_upwards [Ioi_mem_nhds hx] with y hy
    have hy0 : y ≠ 0 := ne_of_gt hy
    rw [(hasDerivAt_u2 hy0).deriv, ← hkdef]
    field_simp [hk, hy0]
  have hlin : HasDerivAt (fun s : ℝ => k * s) k x := by
    simpa using (hasDerivAt_id x).const_mul k
  have hcos : HasDerivAt (fun s : ℝ => Real.cos (k * s)) (-Real.sin (k * x) * k) x :=
    (Real.hasDerivAt_cos (k * x)).comp x hlin
  have hsin : HasDerivAt (fun s : ℝ => Real.sin (k * s)) (Real.cos (k * x) * k) x :=
    (Real.hasDerivAt_sin (k * x)).comp x hlin
  have hterm1 : HasDerivAt (fun s : ℝ => s * Real.cos (k * s))
      (1 * Real.cos (k * x) + x * (-Real.sin (k * x) * k)) x :=
    (hasDerivAt_id x).mul hcos
  have hterm2 : HasDerivAt (fun s : ℝ => Real.sin (k * s) / k) (Real.cos (k * x) * k / k) x :=
    hsin.div_const k
  have hg : HasDerivAt (fun s : ℝ => s * Real.cos (k * s) - Real.sin (k * s) / k)
      (-k * x * Real.sin (k * x)) x := by
    convert hterm1.sub hterm2 using 1
    field_simp [hk]
    ring
  rw [hev.deriv_eq, hg.deriv]
  simp only [u2, ← hkdef]
  rw [← hksq]
  have hx0 : x ≠ 0 := hx.ne'
  field_simp [hk, hx0]
  ring

-- B-5: Merkez sinir kosulu (x -> 0 iken u2(x) -> 1).
theorem u2_center : Filter.Tendsto u2 (nhdsWithin 0 {0}ᶜ) (nhds 1) := by
  set k : ℝ := Real.sqrt (2 * Real.pi)
  have hk : k ≠ 0 := sqrt_two_pi_pos.ne'
  have hslope : Filter.Tendsto (fun t : ℝ => Real.sin t / t) (nhdsWithin 0 {0}ᶜ) (nhds 1) := by
    have h := hasDerivAt_iff_tendsto_slope.mp (Real.hasDerivAt_sin 0)
    rw [Real.cos_zero] at h
    refine h.congr fun t ↦ ?_
    simp [slope_def_field, div_eq_inv_mul]
  have hscale : Filter.Tendsto (fun x : ℝ => k * x) (nhdsWithin 0 {0}ᶜ) (nhdsWithin 0 {0}ᶜ) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · have hcont : Continuous (fun x : ℝ => k * x) := continuous_const.mul continuous_id
      have h0 : Filter.Tendsto (fun x : ℝ => k * x) (nhds 0) (nhds 0) := by
        simpa using hcont.tendsto 0
      exact h0.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with x hx
      exact mul_ne_zero hk hx
  exact hslope.comp hscale

-- B-5: Yildiz yuzeyi (x = sqrt(pi / 2) noktasinda u2 = 0).
theorem u2_surface : u2 (Real.sqrt (Real.pi / 2)) = 0 := by
  simp only [u2, sqrt_two_pi_mul_surface, Real.sin_pi, zero_div]

-- B-5: Ic bolgede (0 < x < sqrt(pi / 2)) boyutsuz yogunlugun pozitif olmasi.
theorem u2_pos {x : ℝ} (hx0 : 0 < x) (hx : x < Real.sqrt (Real.pi / 2)) : 0 < u2 x := by
  simp only [u2]
  have hk : 0 < Real.sqrt (2 * Real.pi) := sqrt_two_pi_pos
  have hkx_pos : 0 < Real.sqrt (2 * Real.pi) * x := mul_pos hk hx0
  have hkx_lt : Real.sqrt (2 * Real.pi) * x < Real.pi := by
    calc Real.sqrt (2 * Real.pi) * x
        < Real.sqrt (2 * Real.pi) * Real.sqrt (Real.pi / 2) := mul_lt_mul_of_pos_left hx hk
      _ = Real.pi := sqrt_two_pi_mul_surface
  exact div_pos (Real.sin_pos_of_pos_of_lt_pi hkx_pos hkx_lt) hkx_pos

-- B-9: Kucuk homolog salinimda birimsiz ivme fonksiyonu.
noncomputable def F (γ s : ℝ) : ℝ := -1 / s ^ 2 + s ^ (2 - 3 * γ)

-- B-9: Denge konumunda (s = 1) birimsiz ivmenin sifir olmasi.
theorem F_one (γ : ℝ) : F γ 1 = 0 := by
  simp [F]

-- B-9: Denge konumunda (s = 1) birimsiz ivmenin turevi.
theorem F_deriv (γ : ℝ) : HasDerivAt (F γ) (4 - 3 * γ) 1 := by
  have h1 : HasDerivAt (fun s : ℝ => -1 / s ^ 2) 2 1 := by
    have hsq := hasDerivAt_pow 2 (1 : ℝ)
    have hd := (hasDerivAt_const (1 : ℝ) (-1 : ℝ)).div hsq (by norm_num)
    have heq :
        (0 * (1 : ℝ) ^ 2 - (-1 : ℝ) * (((2 : ℕ) : ℝ) * (1 : ℝ) ^ (2 - 1))) /
          ((1 : ℝ) ^ 2) ^ 2 = 2 := by
      norm_num
    rwa [heq] at hd
  have h2 : HasDerivAt (fun s : ℝ => s ^ (2 - 3 * γ)) (2 - 3 * γ) 1 := by
    have hr := Real.hasDerivAt_rpow_const (p := 2 - 3 * γ) (x := (1 : ℝ)) (Or.inl one_ne_zero)
    simpa [Real.one_rpow] using hr
  have hadd : HasDerivAt (F γ) (2 + (2 - 3 * γ)) 1 := h1.add h2
  have heq : (2 : ℝ) + (2 - 3 * γ) = 4 - 3 * γ := by ring
  rwa [heq] at hadd

-- B-9: Kararlilik kosulu (4 - 3 * gamma < 0 <-> gamma > 4/3).
theorem stable_iff (γ : ℝ) : 4 - 3 * γ < 0 ↔ 4 / 3 < γ := by
  constructor <;> intro h <;> linarith

-- B-7: Yogunluk olceklemesinin (1 + e)^(-3) e = 0 noktasinda dogrusallastirilmasi.
theorem rho_lin : HasDerivAt (fun e : ℝ => (1 + e) ^ (-3 : ℤ)) (-3) 0 := by
  have h1 : HasDerivAt (fun e : ℝ => 1 + e) 1 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).const_add 1
  have hz := (hasDerivAt_zpow (-3 : ℤ) (1 + (0 : ℝ)) (Or.inl (by norm_num))).comp 0 h1
  have heq : ((-3 : ℤ) : ℝ) * (1 + (0 : ℝ)) ^ ((-3 : ℤ) - 1) * 1 = -3 := by norm_num
  rwa [heq] at hz

-- B-7: Kutlecekim ivmesi olceklemesinin (1 + e)^(-2) e = 0 noktasinda dogrusallastirilmasi.
theorem g_lin : HasDerivAt (fun e : ℝ => (1 + e) ^ (-2 : ℤ)) (-2) 0 := by
  have h1 : HasDerivAt (fun e : ℝ => 1 + e) 1 0 := by
    simpa using (hasDerivAt_id (0 : ℝ)).const_add 1
  have hz := (hasDerivAt_zpow (-2 : ℤ) (1 + (0 : ℝ)) (Or.inl (by norm_num))).comp 0 h1
  have heq : ((-2 : ℤ) : ℝ) * (1 + (0 : ℝ)) ^ ((-2 : ℤ) - 1) * 1 = -2 := by norm_num
  rwa [heq] at hz

#print axioms dphi_strictAnti
#print axioms L1_exists_unique
#print axioms L1_bounds
#print axioms adot_formula
#print axioms energy_release
#print axioms disk_temperature
#print axioms bound_iff
#print axioms lane_emden_gamma2
#print axioms u2_center
#print axioms u2_surface
#print axioms u2_pos
#print axioms F_one
#print axioms F_deriv
#print axioms stable_iff
#print axioms rho_lin
#print axioms g_lin
