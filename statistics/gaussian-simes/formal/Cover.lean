import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

/-! A row is an upper sum and a rounded error, with its interval and geometry.
Probabilities and levels are multiplied by 10^9. The angular cutoff is in
millionths of a radian. No assertion about Arb or trigonometry is assumed
by the *finite* coverage proof. The transfer theorem states its inputs. -/
namespace Simes.Grid

structure Row where
  lo : ℕ
  hi : ℕ
  radius : ℕ
  samples : ℕ
  total : ℕ
  err : ℕ

/-- Each row must stay inside one of the five bands of Section 10. -/
def Row.band (r : Row) : Prop :=
  (50000000 ≤ r.lo ∧ r.hi ≤ 100000000 ∧ r.radius = 200000) ∨
  (100000000 ≤ r.lo ∧ r.hi ≤ 250000000 ∧ r.radius = 220000) ∨
  (250000000 ≤ r.lo ∧ r.hi ≤ 500000000 ∧ r.radius = 260000) ∨
  (500000000 ≤ r.lo ∧ r.hi ≤ 980000000 ∧ r.radius = 280000) ∨
  (980000000 ≤ r.lo ∧ r.hi ≤ 990000000 ∧ r.radius = 260000)

instance (r : Row) : Decidable r.band := by
  unfold Row.band
  infer_instance

def Row.ok (r : Row) (a : ℕ) : Prop :=
  r.lo = a ∧ a < r.hi ∧ r.hi ≤ 990000000 ∧ 0 < r.samples ∧
  r.band ∧ r.total + r.samples * (r.err + 65453) ≤ r.samples * a

instance (r : Row) (a : ℕ) : Decidable (r.ok a) := by
  unfold Row.ok
  infer_instance

def check (a : ℕ) : List Row → Bool
  | [] => false
  | r :: rs => decide (r.ok a) && (decide (r.hi = 990000000) || check r.hi rs)

theorem locate {x : ℝ} {a : ℕ} {rs : List Row}
    (hc : check a rs = true) (hl : (a : ℝ) ≤ x) (hr : x ≤ 990000000) :
    ∃ r ∈ rs, r.ok r.lo ∧ (r.lo : ℝ) ≤ x ∧ x ≤ r.hi := by
  induction rs generalizing a with
  | nil => simp [check] at hc
  | cons r rs ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true] at hc
    rcases hc with ⟨ok, tail⟩
    by_cases h : x ≤ r.hi
    · have he : r.lo = a := ok.1
      exact ⟨r, List.mem_cons_self, he.symm ▸ ok, he.symm ▸ hl, h⟩
    · rcases tail with endpt | cont
      · rw [endpt] at h
        norm_num at h
        exact (not_lt_of_ge hr h).elim
      · obtain ⟨s, hs, hp⟩ := ih cont (le_of_not_ge h)
        exact ⟨s, List.mem_cons_of_mem _ hs, hp⟩

/-- For a fixed configuration let sep be its least gap (in millionths),
and f the scaled rejection probability as a function of the scaled level.
The analytic bound and the grid sums at right endpoints are external inputs.
This result returns either the applicable close-pair branch, or the margin. -/
theorem transfer {rs : List Row} (hc : check 50000000 rs = true)
    (f : ℝ → ℝ) (mono : Monotone f) (sep x : ℝ)
    (hl : 50000000 ≤ x) (hr : x ≤ 990000000)
    (estimate : ∀ r ∈ rs, (r.radius : ℝ) ≤ sep →
      r.samples * f r.hi ≤ (r.total : ℝ) + r.samples * (r.err : ℝ)) :
    (∃ r ∈ rs, r.band ∧ (r.lo : ℝ) ≤ x ∧ x ≤ r.hi ∧ sep < r.radius) ∨
    f x + 65453 ≤ x := by
  obtain ⟨r, hr', ok, hx, hy⟩ := locate hc (by norm_num; exact hl) hr
  rcases lt_or_ge sep (r.radius : ℝ) with h | h
  · exact .inl ⟨r, hr', ok.2.2.2.2.1, hx, hy, h⟩
  right
  obtain ⟨_, _, _, hp, _, ht⟩ := ok
  have hp' : 0 < (r.samples : ℝ) := Nat.cast_pos.mpr hp
  have ht' : (r.total : ℝ) + r.samples * ((r.err : ℝ) + 65453) ≤
      (r.samples : ℝ) * (r.lo : ℝ) := by exact_mod_cast ht
  have hu : f (r.hi : ℝ) + 65453 ≤ (r.lo : ℝ) := by
    apply le_of_mul_le_mul_left _ hp'
    linarith [estimate r hr' h]
  exact (add_le_add_right (mono hy) 65453).trans (hu.trans hx)

#print axioms locate
#print axioms transfer
end Simes.Grid
