-- Oxford MAT 2009 Soru 7: M, X, W dizileri, yinelemeler, Pell denklemi ve sqrt(2) limiti.
-- Her n icin gecerli dizi sayisinin ve M ile baslayanlarin bicimsel ispati.
-- Derleme: lake build

module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Analysis.SpecificLimits.Basic
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Tactic.DeriveFintype

@[expose] public section

-- Indis: Lean'de n = 0, problemdeki n = 1 uzunluguna karsilik gelir.
def mx : ℕ → ℕ × ℕ
  | 0     => (1, 1)
  | n + 1 => ((mx n).1 + (mx n).2, 2 * (mx n).1 + (mx n).2)

def m (n : ℕ) : ℕ := (mx n).1
def x (n : ℕ) : ℕ := (mx n).2
def g (n : ℕ) : ℕ := 2 * m n + x n

@[simp] lemma m_zero : m 0 = 1 := rfl
@[simp] lemma x_zero : x 0 = 1 := rfl
@[simp] lemma m_succ (n : ℕ) : m (n + 1) = m n + x n := rfl
@[simp] lemma x_succ (n : ℕ) : x (n + 1) = 2 * m n + x n := rfl

-- Yineleme bagintilari.
theorem x_eq_g (n : ℕ) : x (n + 1) = g n := rfl

theorem m_rec (n : ℕ) : m (n + 2) = 2 * m (n + 1) + m n := by
  simp only [m_succ, x_succ]
  ring

theorem g_rec (n : ℕ) : g (n + 2) = 2 * g (n + 1) + g n := by
  simp only [g, m_succ, x_succ]
  ring

-- Pell denklemi: x_n^2 - 2 m_n^2 = (-1)^(n + 1).
theorem pell (n : ℕ) : (x n : ℤ) ^ 2 - 2 * (m n : ℤ) ^ 2 = (-1) ^ (n + 1) := by
  induction n with
  | zero => norm_num [m, x, mx]
  | succ n ih =>
    have hm : (m (n + 1) : ℤ) = (m n : ℤ) + (x n : ℤ) := by exact_mod_cast m_succ n
    have hx : (x (n + 1) : ℤ) = 2 * (m n : ℤ) + (x n : ℤ) := by exact_mod_cast x_succ n
    calc (x (n + 1) : ℤ) ^ 2 - 2 * (m (n + 1) : ℤ) ^ 2
        = (2 * (m n : ℤ) + (x n : ℤ)) ^ 2 - 2 * ((m n : ℤ) + (x n : ℤ)) ^ 2 := by rw [hx, hm]
      _ = -((x n : ℤ) ^ 2 - 2 * (m n : ℤ) ^ 2) := by ring
      _ = -((-1 : ℤ) ^ (n + 1)) := by rw [ih]
      _ = (-1 : ℤ) ^ (n + 1 + 1) := by ring

-- Alt sinir: m n >= n + 1 ve x n >= 1.
private lemma mx_lower (n : ℕ) : n + 1 ≤ m n ∧ 1 ≤ x n := by
  induction n with
  | zero => simp
  | succ n ih =>
    refine ⟨?_, ?_⟩
    · simp only [m_succ]
      omega
    · simp only [x_succ]
      omega

theorem m_pos (n : ℕ) : 0 < m n := by
  have h := (mx_lower n).1
  omega

-- Oran limiti: x_n / m_n -> sqrt 2.
theorem ratio_tendsto :
    Filter.Tendsto (fun n => (x n : ℝ) / (m n : ℝ)) Filter.atTop
      (nhds (Real.sqrt 2)) := by
  rw [tendsto_iff_dist_tendsto_zero]
  refine squeeze_zero (fun n => dist_nonneg) ?_ tendsto_one_div_add_atTop_nhds_zero_nat
  intro n
  have hm_pos : (0 : ℝ) < (m n : ℝ) := Nat.cast_pos.mpr (m_pos n)
  have hm_ne : (m n : ℝ) ≠ 0 := hm_pos.ne'
  have hm_ge : (n : ℝ) + 1 ≤ (m n : ℝ) := by exact_mod_cast (mx_lower n).1
  have hn1_pos : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hsqrt1 : (1 : ℝ) ≤ Real.sqrt 2 := by
    calc (1 : ℝ) = Real.sqrt 1 := Real.sqrt_one.symm
      _ ≤ Real.sqrt 2 := Real.sqrt_le_sqrt (by norm_num)
  have hr_nonneg : (0 : ℝ) ≤ (x n : ℝ) / (m n : ℝ) := by positivity
  have hsum_ge : (1 : ℝ) ≤ (x n : ℝ) / (m n : ℝ) + Real.sqrt 2 := by linarith
  have hsum_nonneg : (0 : ℝ) ≤ (x n : ℝ) / (m n : ℝ) + Real.sqrt 2 := by linarith
  have hpell_real : (x n : ℝ) ^ 2 - 2 * (m n : ℝ) ^ 2 = (-1 : ℝ) ^ (n + 1) := by
    exact_mod_cast pell n
  have hdiff :
      ((x n : ℝ) / (m n : ℝ) - Real.sqrt 2) * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2) =
      (-1 : ℝ) ^ (n + 1) / (m n : ℝ) ^ 2 := by
    have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    calc ((x n : ℝ) / (m n : ℝ) - Real.sqrt 2) * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2)
        = ((x n : ℝ) / (m n : ℝ)) ^ 2 - Real.sqrt 2 ^ 2 := by ring
      _ = ((x n : ℝ) ^ 2 - 2 * (m n : ℝ) ^ 2) / (m n : ℝ) ^ 2 := by
          rw [hsq]
          field_simp [hm_ne]
      _ = (-1 : ℝ) ^ (n + 1) / (m n : ℝ) ^ 2 := by rw [hpell_real]
  have habs_prod :
      |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2| * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2) =
      1 / (m n : ℝ) ^ 2 := by
    calc |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2| * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2)
        = |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2| * |(x n : ℝ) / (m n : ℝ) + Real.sqrt 2| := by
            rw [abs_of_nonneg hsum_nonneg]
      _ = |((x n : ℝ) / (m n : ℝ) - Real.sqrt 2) * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2)| := by
            rw [← abs_mul]
      _ = |(-1 : ℝ) ^ (n + 1) / (m n : ℝ) ^ 2| := by rw [hdiff]
      _ = |(-1 : ℝ) ^ (n + 1)| / |(m n : ℝ) ^ 2| := abs_div _ _
      _ = 1 / (m n : ℝ) ^ 2 := by
            rw [abs_pow, abs_neg, abs_one, one_pow, abs_of_nonneg (sq_nonneg _)]
  have hm_sq_ge : (n : ℝ) + 1 ≤ (m n : ℝ) ^ 2 := by
    nlinarith
  rw [Real.dist_eq]
  calc |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2|
      = |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2| * 1 := (mul_one _).symm
    _ ≤ |(x n : ℝ) / (m n : ℝ) - Real.sqrt 2| * ((x n : ℝ) / (m n : ℝ) + Real.sqrt 2) :=
        mul_le_mul_of_nonneg_left hsum_ge (abs_nonneg _)
    _ = 1 / (m n : ℝ) ^ 2 := habs_prod
    _ ≤ 1 / ((n : ℝ) + 1) := one_div_le_one_div_of_le hn1_pos hm_sq_ge

-- Harf alfabesi ve gecerli dizi tanimi.
set_option backward.isDefEq.respectTransparency false in
inductive Harf | M | X | W deriving DecidableEq, Fintype

def yasak (a b : Harf) : Prop := (a = .M ∧ b = .W) ∨ (a = .W ∧ b = .M)

instance instDecidableYasak (a b : Harf) : Decidable (yasak a b) :=
  inferInstanceAs (Decidable ((a = .M ∧ b = .W) ∨ (a = .W ∧ b = .M)))

def gecerli {n : ℕ} (w : Fin (n + 1) → Harf) : Prop :=
  ∀ i : Fin n, ¬ yasak (w i.castSucc) (w i.succ)

instance instDecidableGecerli {n : ℕ} (w : Fin (n + 1) → Harf) : Decidable (gecerli w) :=
  inferInstanceAs (Decidable (∀ i : Fin n, ¬ yasak (w i.castSucc) (w i.succ)))

-- Sayma icin yardimci kumeler.
private abbrev S (n : ℕ) : Finset (Fin (n + 1) → Harf) :=
  Finset.univ.filter (fun w => gecerli w)

private abbrev Sc (n : ℕ) (c : Harf) : Finset (Fin (n + 1) → Harf) :=
  Finset.univ.filter (fun w => gecerli w ∧ w 0 = c)

-- M <-> W degisimi gecerliligi korur.
private def swapMW : Harf → Harf
  | .M => .W
  | .X => .X
  | .W => .M

private lemma swapMW_swapMW (a : Harf) : swapMW (swapMW a) = a := by
  cases a <;> rfl

private lemma yasak_swapMW (a b : Harf) : yasak (swapMW a) (swapMW b) ↔ yasak a b := by
  cases a <;> cases b <;> simp [swapMW, yasak]

private lemma gecerli_swapMW {n : ℕ} (w : Fin (n + 1) → Harf) :
    gecerli (swapMW ∘ w) ↔ gecerli w := by
  simp only [gecerli, Function.comp_apply, yasak_swapMW]

private lemma card_Sc_W_eq_M (n : ℕ) : (Sc n .W).card = (Sc n .M).card := by
  refine Finset.card_bij (fun w _ => swapMW ∘ w) ?_ ?_ ?_
  · intro w hw
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and] at hw ⊢
    exact ⟨(gecerli_swapMW w).mpr hw.1, by simp [hw.2, swapMW]⟩
  · intro w₁ _ w₂ _ h
    funext i
    have hi := congrFun h i
    simp only [Function.comp_apply] at hi
    have := congrArg swapMW hi
    simpa only [swapMW_swapMW] using this
  · intro w hw
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and] at hw
    refine ⟨swapMW ∘ w, ?_, ?_⟩
    · simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and]
      exact ⟨(gecerli_swapMW w).mpr hw.1, by simp [hw.2, swapMW]⟩
    · funext i
      simp [swapMW_swapMW]

-- Ilk harfe gore ayirma: |S n| = 2 |Sc n M| + |Sc n X|.
private lemma card_S_eq (n : ℕ) : (S n).card = 2 * (Sc n .M).card + (Sc n .X).card := by
  have hdisjMX : Disjoint (Sc n .M) (Sc n .X) := by
    rw [Finset.disjoint_left]
    intro w h1 h2
    simp only [Sc, Finset.mem_filter] at h1 h2
    have hEq : (Harf.M : Harf) = Harf.X := h1.2.2.symm.trans h2.2.2
    cases hEq
  have hdisjMXW : Disjoint (Sc n .M ∪ Sc n .X) (Sc n .W) := by
    rw [Finset.disjoint_left]
    intro w h1 h2
    simp only [Sc, Finset.mem_union, Finset.mem_filter] at h1 h2
    rcases h1 with hM | hX
    · have hEq : (Harf.M : Harf) = Harf.W := hM.2.2.symm.trans h2.2.2
      cases hEq
    · have hEq : (Harf.X : Harf) = Harf.W := hX.2.2.symm.trans h2.2.2
      cases hEq
  have hunion : S n = (Sc n .M ∪ Sc n .X) ∪ Sc n .W := by
    ext w
    simp only [S, Sc, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro hw
      cases h0 : w 0 with
      | M => exact Or.inl (Or.inl ⟨hw, rfl⟩)
      | X => exact Or.inl (Or.inr ⟨hw, rfl⟩)
      | W => exact Or.inr ⟨hw, rfl⟩
    · rintro ((⟨hw, _⟩ | ⟨hw, _⟩) | ⟨hw, _⟩) <;> exact hw
  rw [hunion, Finset.card_union_of_disjoint hdisjMXW, Finset.card_union_of_disjoint hdisjMX,
    card_Sc_W_eq_M]
  ring

-- Basa harf ekleme: Fin.cons ile gecerlilik kosulu.
private lemma gecerli_cons {n : ℕ} (c : Harf) (w : Fin (n + 1) → Harf) :
    gecerli (Fin.cons c w) ↔ ¬ yasak c (w 0) ∧ gecerli w := by
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · have h0 := h 0
      rw [Fin.castSucc_zero, Fin.cons_zero, Fin.cons_succ] at h0
      exact h0
    · intro j
      have hj := h j.succ
      rw [← Fin.succ_castSucc, Fin.cons_succ, Fin.cons_succ] at hj
      exact hj
  · rintro ⟨h0, hw⟩ i
    refine Fin.cases ?_ ?_ i
    · rw [Fin.castSucc_zero, Fin.cons_zero, Fin.cons_succ]
      exact h0
    · intro j
      rw [← Fin.succ_castSucc, Fin.cons_succ, Fin.cons_succ]
      exact hw j

private lemma card_Sc_zero (c : Harf) : (Sc 0 c).card = 1 := by
  have h : Sc 0 c = {fun _ => c} := by
    ext w
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
    constructor
    · intro ⟨_, hw0⟩
      funext i
      rw [Fin.eq_zero i]
      exact hw0
    · rintro rfl
      refine ⟨fun i => Fin.elim0 i, rfl⟩
  rw [h, Finset.card_singleton]

private lemma card_Sc_X_succ (n : ℕ) : (Sc (n + 1) .X).card = (S n).card := by
  refine Finset.card_bij (fun v _ => Fin.tail v) ?_ ?_ ?_
  · intro v hv
    simp only [Sc, S, Finset.mem_filter, Finset.mem_univ, true_and] at hv ⊢
    have hv' : gecerli (Fin.cons (v 0) (Fin.tail v)) := by
      rw [Fin.cons_self_tail]
      exact hv.1
    exact ((gecerli_cons (v 0) (Fin.tail v)).mp hv').2
  · intro v₁ hv₁ v₂ hv₂ h
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and] at hv₁ hv₂
    calc v₁ = Fin.cons (v₁ 0) (Fin.tail v₁) := (Fin.cons_self_tail v₁).symm
      _ = Fin.cons Harf.X (Fin.tail v₁) := by rw [hv₁.2]
      _ = Fin.cons Harf.X (Fin.tail v₂) := by rw [h]
      _ = Fin.cons (v₂ 0) (Fin.tail v₂) := by rw [hv₂.2]
      _ = v₂ := Fin.cons_self_tail v₂
  · intro w hw
    simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hw
    refine ⟨Fin.cons Harf.X w, ?_, by simp⟩
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and]
    refine ⟨(gecerli_cons Harf.X w).mpr ⟨?_, hw⟩, by simp⟩
    simp [yasak]

private lemma card_Sc_M_succ (n : ℕ) :
    (Sc (n + 1) .M).card = (Sc n .M).card + (Sc n .X).card := by
  have hdisj : Disjoint (Sc n .M) (Sc n .X) := by
    rw [Finset.disjoint_left]
    intro w h1 h2
    simp only [Sc, Finset.mem_filter] at h1 h2
    have hEq : (Harf.M : Harf) = Harf.X := h1.2.2.symm.trans h2.2.2
    cases hEq
  rw [← Finset.card_union_of_disjoint hdisj]
  refine Finset.card_bij (fun v _ => Fin.tail v) ?_ ?_ ?_
  · intro v hv
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union] at hv ⊢
    have hv' : gecerli (Fin.cons Harf.M (Fin.tail v)) := by
      rw [← hv.2, Fin.cons_self_tail]
      exact hv.1
    rcases (gecerli_cons Harf.M (Fin.tail v)).mp hv' with ⟨hny, htail⟩
    cases h0 : Fin.tail v 0 with
    | M => exact Or.inl ⟨htail, rfl⟩
    | X => exact Or.inr ⟨htail, rfl⟩
    | W => exact False.elim (hny (Or.inl ⟨rfl, h0⟩))
  · intro v₁ hv₁ v₂ hv₂ h
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and] at hv₁ hv₂
    calc v₁ = Fin.cons (v₁ 0) (Fin.tail v₁) := (Fin.cons_self_tail v₁).symm
      _ = Fin.cons Harf.M (Fin.tail v₁) := by rw [hv₁.2]
      _ = Fin.cons Harf.M (Fin.tail v₂) := by rw [h]
      _ = Fin.cons (v₂ 0) (Fin.tail v₂) := by rw [hv₂.2]
      _ = v₂ := Fin.cons_self_tail v₂
  · intro w hw
    simp only [Sc, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and] at hw
    refine ⟨Fin.cons Harf.M w, ?_, by simp⟩
    simp only [Sc, Finset.mem_filter, Finset.mem_univ, true_and]
    rcases hw with ⟨hwg, hw0⟩ | ⟨hwg, hw0⟩
    · refine ⟨(gecerli_cons Harf.M w).mpr ⟨?_, hwg⟩, by simp⟩
      simp [yasak, hw0]
    · refine ⟨(gecerli_cons Harf.M w).mpr ⟨?_, hwg⟩, by simp⟩
      simp [yasak, hw0]

private lemma count_mx (n : ℕ) : (Sc n .M).card = m n ∧ (Sc n .X).card = x n := by
  induction n with
  | zero => exact ⟨card_Sc_zero .M, card_Sc_zero .X⟩
  | succ n ih =>
    refine ⟨?_, ?_⟩
    · rw [card_Sc_M_succ, ih.1, ih.2, m_succ]
    · rw [card_Sc_X_succ, card_S_eq, ih.1, ih.2, x_succ]

-- Her n icin gecerli dizi sayisi ve M ile baslayanlarin sayisi.
theorem count_m (n : ℕ) :
    (Finset.univ.filter (fun w : Fin (n + 1) → Harf =>
        gecerli w ∧ w 0 = .M)).card = m n :=
  (count_mx n).1

theorem count_g (n : ℕ) :
    (Finset.univ.filter (fun w : Fin (n + 1) → Harf => gecerli w)).card = g n := by
  change (S n).card = g n
  rw [card_S_eq, (count_mx n).1, (count_mx n).2, g]

#print axioms g_rec
#print axioms m_rec
#print axioms x_eq_g
#print axioms pell
#print axioms m_pos
#print axioms ratio_tendsto
#print axioms count_g
#print axioms count_m
