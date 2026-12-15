import Simes
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Field

/-!
Section 2. A distribution on the finitely many bins is sufficient here.
The law need only satisfy the displayed calibration equalities for the count
after forcing one label. No Gaussian density or independence axiom is used.
-/

namespace Simes
open Finset
open scoped Classical
noncomputable section

variable {m : ℕ} (p : Fin m → ℝ) (t : ℝ)

def winners := univ.filter fun i => ∃ s, i ∈ s ∧ good p t s

theorem win_iff (i : Fin m) : i ∈ winners p t ↔ ∃ s, i ∈ s ∧ good p t s := by
  simp [winners]

theorem contains_all (s : Finset (Fin m)) (h : good p t s) : s ⊆ winners p t :=
  fun i hi => (win_iff p t i).mpr ⟨s, hi, h⟩

theorem winners_good (ht : 0 ≤ t) (h : (winners p t).Nonempty) :
    good p t (winners p t) := by
  refine ⟨h, ?_⟩
  intro i hi
  obtain ⟨s, hi', hs⟩ := (win_iff p t i).mp hi
  exact (hs.2 i hi').trans (mul_le_mul_of_nonneg_right
    (Nat.cast_le.mpr (card_le_card (contains_all p t s hs))) ht)

def force (i : Fin m) := winners (fun j => if j = i then 0 else p j) t
def count (i : Fin m) := (force p t i).card

theorem forced_mem (ht : 0 ≤ t) (i : Fin m) : i ∈ force p t i := by
  apply (win_iff _ _ i).mpr
  exact ⟨{i}, by simp, by simp [good, ht]⟩

theorem count_pos (ht : 0 ≤ t) (i : Fin m) : 0 < count p t i :=
  card_pos.mpr ⟨i, forced_mem p t ht i⟩

def share (i : Fin m) : ℝ := if p i ≤ count p t i * t then 1 / (count p t i : ℝ) else 0

theorem share_eq (ht : 0 ≤ t) (i : Fin m) : share p t i =
    if i ∈ winners p t then 1 / ((winners p t).card : ℝ) else 0 := by
  have hi := forced_mem p t ht i
  have hg := winners_good (fun j => if j = i then 0 else p j) t ht ⟨i, hi⟩
  have r := restore p t i (force p t i) ht hi hg (contains_all _ _)
  by_cases h : p i ≤ count p t i * t
  · have hmem := (win_iff p t i).mpr (r.1.mp h)
    have he : force p t i = winners p t :=
      Subset.antisymm (contains_all p t _ (r.2 h).1)
        ((r.2 h).2 _ (winners_good p t ht ⟨i,hmem⟩))
    rw [share, if_pos h, if_pos hmem, count, he]
  · have hm : i ∉ winners p t := fun z => h (r.1.mpr ((win_iff p t i).mp z))
    rw [share, if_neg h, if_neg hm]

def rejection : ℝ := if crosses p t then 1 else 0

theorem share_sum (ht : 0 ≤ t) : ∑ i, share p t i = rejection p t := by
  have hc : crosses p t ↔ (winners p t).Nonempty := by
    rw [subset_test p t ht]
    constructor
    · rintro ⟨s, hs⟩
      exact hs.1.mono (contains_all p t s hs)
    · exact fun h => ⟨_, winners_good p t ht h⟩
  simp_rw [share_eq p t ht]
  rw [sum_ite_mem, univ_inter, sum_const, nsmul_eq_mul, rejection]
  by_cases hw : (winners p t).Nonempty
  · rw [if_pos (hc.mpr hw)]
    have h : 0 < ((winners p t).card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hw)
    field_simp
  · rw [if_neg (mt hc.mp hw), not_nonempty_iff_eq_empty.mp hw]
    simp

variable {Ω : Type} [Fintype Ω] (P : Ω → Fin m → ℝ) (μ : Ω → ℝ)

/-- A joint mass identity for each bin of the forced count. It follows
from a uniform marginal independent of that count when 0 ≤ m*t ≤ 1. -/
def calibrated : Prop := ∀ i : Fin m, ∀ k ∈ range (m+1),
  (∑ a : Ω, if count (P a) t i = k then
    (if P a i ≤ k*t then μ a else 0) else 0) =
    (k:ℝ)*t * (∑ a : Ω, if count (P a) t i = k then μ a else 0)

theorem expected_share (ht : 0 ≤ t) (mass : ∑ a, μ a = 1)
    (hc : calibrated t P μ) (i : Fin m) :
    ∑ a, μ a * share (P a) t i = t := by
  have hk (a : Ω) : count (P a) t i ∈ range (m+1) := by
    apply mem_range.mpr
    apply Nat.lt_succ_of_le
    simpa [count] using card_le_univ (force (P a) t i)
  have split_sum (f : Ω → ℝ) :
      ∑ a, f a = ∑ k ∈ range (m+1), ∑ a, if count (P a) t i = k then f a else 0 := by
    rw [sum_comm]
    exact sum_congr rfl fun a _ => by rw [sum_ite_eq, if_pos (hk a)]
  calc
    _ = ∑ k ∈ range (m+1), ∑ a, if count (P a) t i = k then
        μ a * share (P a) t i else 0 := split_sum _
    _ = ∑ k ∈ range (m+1), (t * ∑ a, if count (P a) t i = k then μ a else 0) := by
      apply sum_congr rfl
      intro k h
      by_cases hz : k = 0
      · subst k
        simp [(count_pos _ t ht i).ne']
      have hp : 0 < (k:ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hz)
      have e := congrArg (fun x : ℝ => x / (k:ℝ)) (hc i k h)
      dsimp only at e
      rw [sum_div] at e
      rw [show t * (∑ a, if count (P a) t i = k then μ a else 0) =
        ((k:ℝ)*t * (∑ a, if count (P a) t i = k then μ a else 0)) / k by field_simp,
        ← e]
      apply sum_congr rfl
      intro a _
      by_cases eq : count (P a) t i = k
      · simp [share, eq, mul_ite, div_eq_mul_inv, ite_mul]
      · simp [eq]
    _ = t := by rw [← mul_sum, ← split_sum μ, mass, mul_one]

/-- For a finite law satisfying calibration, rejection has mass m*t. -/
theorem calibrated_simes (ht : 0 ≤ t) (mass : ∑ a, μ a = 1)
    (hc : calibrated t P μ) :
    (∑ a, μ a * rejection (P a) t) = (m:ℝ)*t := by
  simp_rw [← share_sum _ t ht, mul_sum]
  rw [sum_comm]
  simp [expected_share t P μ ht mass hc]

#print axioms share_eq
#print axioms share_sum
#print axioms expected_share
#print axioms calibrated_simes
end
end Simes
