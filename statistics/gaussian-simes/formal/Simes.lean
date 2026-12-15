import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Fin
import Mathlib.Order.Fin.Basic

/-!
Deterministic lemmas in "Two-sided Gaussian Simes tests in dimensions three
and four". The inputs are real numbers or finite labels. No distributional
assumption is encoded here. See the accompanying verification ledger.
-/

namespace Simes
open Finset

section Events
variable {m : ℕ} (p : Fin m → ℝ) (t : ℝ)

/-- t is the level per test. Threshold ranks are one-based. -/
def crosses : Prop :=
  ∃ k : ℕ, 1 ≤ k ∧ k ≤ m ∧ k ≤ (univ.filter fun i => p i ≤ k * t).card

def good (s : Finset (Fin m)) : Prop :=
  s.Nonempty ∧ ∀ i ∈ s, p i ≤ s.card * t

theorem subset_test (ht : 0 ≤ t) :
    crosses p t ↔ ∃ s : Finset (Fin m), good p t s := by
  constructor
  · rintro ⟨k, hk, _, h⟩
    let s := univ.filter fun i => p i ≤ k * t
    have hs : k ≤ s.card := h
    refine ⟨s, card_pos.mp (lt_of_lt_of_le hk hs), ?_⟩
    intro i hi
    exact (mem_filter.mp hi).2.trans (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hs) ht)
  · rintro ⟨s, hn, h⟩
    have sub : s ⊆ univ.filter fun i => p i ≤ s.card * t :=
      fun i hi => mem_filter.mpr ⟨mem_univ _, h i hi⟩
    exact ⟨s.card, card_pos.mpr hn, by simpa using card_le_univ s, card_le_card sub⟩

theorem union_good (ht : 0 ≤ t) {s r : Finset (Fin m)}
    (hs : good p t s) (hr : good p t r) : good p t (s ∪ r) := by
  refine ⟨hs.1.mono subset_union_left, ?_⟩
  intro i hi
  rcases mem_union.mp hi with h | h
  · exact (hs.2 i h).trans (mul_le_mul_of_nonneg_right
      (Nat.cast_le.mpr (card_le_card subset_union_left)) ht)
  · exact (hr.2 i h).trans (mul_le_mul_of_nonneg_right
      (Nat.cast_le.mpr (card_le_card subset_union_right)) ht)

end Events

namespace Three
/- The four bins A,B,C,E in order. No independence is used. -/
abbrev Bin := Fin 4
def bit (x y : Bin) : ℤ := if x = y then 1 else 0
def hit (x y z : Bin) : ℤ :=
  if x = 0 ∨ y = 0 ∨ z = 0 ∨
    (x ≤ 1 ∧ y ≤ 1) ∨ (x ≤ 1 ∧ z ≤ 1) ∨ (y ≤ 1 ∧ z ≤ 1) ∨
    (x ≤ 2 ∧ y ≤ 2 ∧ z ≤ 2) then 1 else 0
def edge (x y : Bin) := bit x 0 * bit y 0 - bit x 1 * bit y 1
def rest (x y z : Bin) := hit x y z - bit x 0 - bit y 0 - bit z 0 +
  edge x y + edge x z + edge y z
def pos (x y z : Bin) : ℤ :=
  if (x = 0 ∧ y = 0 ∧ z = 0) ∨ (x = 2 ∧ y = 2 ∧ z = 2) ∨
    (x = 1 ∧ y = 2 ∧ z = 2) ∨ (x = 2 ∧ y = 1 ∧ z = 2) ∨
    (x = 2 ∧ y = 2 ∧ z = 1) then 1 else 0
def loss (x y : Bin) : ℤ :=
  if (x = 0 ∧ 2 ≤ y) ∨ (y = 0 ∧ 2 ≤ x) ∨
     (x = 1 ∧ y = 3) ∨ (x = 3 ∧ y = 1) then 1 else 0
def price (j : Bool) (x y : Bin) : ℤ :=
  if max x y = 3 then
    if min x y = 0 then 2 else if j ∧ min x y = 1 then 1 else 0
  else if !j ∧ x = 1 ∧ y = 1 then 3 else 1

set_option maxRecDepth 6000
set_option maxHeartbeats 5000000

theorem low_bins : ∀ x y z : Bin,
    max 0 (rest x y z) = pos x y z ∧
    rest x y z ≤ bit y 0 * bit z 0 + bit y 2 * bit z 2 +
      bit y 1 * bit z 2 + bit y 2 * bit z 1 ∧
    2 * hit x y z ≤ hit x x z + hit y y z + loss x y ∧
    ∀ j : Bool, 3 * hit x y z ≤ price j x y + price j x z + price j y z := by
  decide +kernel

def shift (x y z : Bin) := bit x 3 * (bit y 1 - bit y 0) * (bit z 2 + bit z 3)
def overlap (x y z : Bin) :=
  bit x 3 * bit y 2 + bit x 2 * bit y 3 + 2 * bit x 3 * bit y 3 * bit z 0
theorem high_bins : ∀ x y z : Bin, 2 * (1 - hit x y z) =
    overlap x y z + overlap y z x + overlap z x y + 2 * bit x 3 * bit y 3 * bit z 3 +
    shift x y z + shift x z y + shift y x z +
    shift y z x + shift z x y + shift z y x := by
  decide +kernel
end Three

section Geometry
/-- Multiplicities a and b are positive. This is the normalization used in
the close-direction comparison, with A,B the two conditional upper envelopes. -/
theorem merge (a b f A B g drop expand : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hg : 0 < g) (hA : g ≤ A) (hd : drop ≤ B) (he : expand ≤ B)
    (h : (a + b) * (f / g) - a ≤ b * (max drop expand / g)) :
    f ≤ (a * A + b * B) / (a + b) := by
  have h' : (a + b) * f - a * g ≤ b * max drop expand := by
    field_simp at h
    linarith
  apply (le_div_iff₀ (add_pos ha hb)).mpr
  linarith [mul_le_mul_of_nonneg_left hA ha.le,
    mul_le_mul_of_nonneg_left (max_le hd he) hb.le]

noncomputable def corner (a b u v : ℝ) :=
  a * u^2 - b * v^2 + (a*u - b*v)^2 / (b-a)

theorem corner_identity {a b : ℝ} (h : a ≠ b) (u v : ℝ) :
    corner a b u v = a*b*(u-v)^2 / (b-a) := by
  have hn := sub_ne_zero.mpr (Ne.symm h)
  unfold corner
  field_simp
  ring

theorem corner_nonneg {a b : ℝ} (h : a ≠ b) (hs : 0 ≤ a*b/(b-a)) (u v : ℝ) :
    0 ≤ corner a b u v := by
  rw [corner_identity h, mul_div_right_comm]
  exact mul_nonneg hs (sq_nonneg _)

/-- At a valley the loss is bounded by either slope magnitude. -/
theorem valley {a b u v width M : ℝ} (ha : a < 0) (hb : 0 < b)
    (hw : (u-v)^2 ≤ width^2) (hm : min (-a) b ≤ M) :
    -(M * width^2) ≤ corner a b u v := by
  have h := ha.trans hb
  have hc : -(min (-a) b) ≤ a*b/(b-a) := by
    apply (le_div_iff₀ (sub_pos.mpr h)).mpr
    rcases le_total (-a) b with hl|hl
    · rw [min_eq_left hl]
      nlinarith [sq_nonneg a]
    · rw [min_eq_right hl]
      nlinarith [sq_nonneg b]
  have hp : 0 ≤ min (-a) b := le_min (by linarith) hb.le
  rw [corner_identity h.ne, mul_div_right_comm]
  have he := mul_le_mul hm hw (sq_nonneg _) (hp.trans hm)
  linarith [mul_le_mul_of_nonneg_right hc (sq_nonneg (u-v))]
end Geometry

/- Simes step-up with two coordinates outside a forced block. The label 5
means that even the fourth threshold fails. -/
namespace Four
abbrev Bin := Fin 5
def passes (x : Bin) (k : ℕ) := x.val + 1 ≤ k

def q (d : ℕ) (x y : Bin) : ℕ :=
  if x.val + 1 ≤ d+2 ∧ y.val + 1 ≤ d+2 then d+2
  else if x.val + 1 ≤ d+1 ∨ y.val + 1 ≤ d+1 then d+1
  else d

def step (j x y : Bin) : ℕ :=
  if j < 4 ∧ x < 4 ∧ y < 4 then 4
  else if (j < 3 ∧ x < 3) ∨ (j < 3 ∧ y < 3) ∨ (x < 3 ∧ y < 3) then 3
  else if j < 2 ∨ x < 2 ∨ y < 2 then 2 else 1

/-- The two cases of Note 1046, including the narrow strips in (2). -/
theorem forced : ∀ j x y : Bin,
    let U := q 1 x y
    let W := q 2 x y
    1 ≤ U ∧ U < W ∧ W ≤ 4 ∧
    step j x y = (if j.val+1 ≤ W then W else U) ∧
    (W = 2 → U = 1) ∧
    (W = 3 → ((passes x 3 ∧ ¬passes y 4) ∨ (passes y 3 ∧ ¬passes x 4))) ∧
    (W = 4 → passes x 4 ∧ passes y 4) ∧
    (U < W - 1 → x.val+1 = W ∨ y.val+1 = W) := by
  unfold passes
  decide +kernel

/-- The ratio test used to reduce a short edge to a merge, Note 1060. -/
theorem short {h b s : ℝ} (hb : 2.23 < b) (hh : 0.5 < h) (hs : 0 ≤ s)
    (circle : h^2 + s^2 = 1) (small : b*s < 0.16) :
    0.95 < h ∧ b*s/h < 0.17 := by
  have hl : s < 0.08 := by nlinarith
  have ht : 0.95 < h := by nlinarith
  exact ⟨ht, (div_lt_iff₀ (show 0 < h by linarith)).mpr (by linarith)⟩
end Four

/-- The forced-set identity, before taking conditional expectations.
s is a greatest successful set after setting coordinate i to zero. -/
theorem restore {m : ℕ} (p : Fin m → ℝ) (t : ℝ) (i : Fin m)
    (s : Finset (Fin m)) (ht : 0 ≤ t) (hi : i ∈ s)
    (hs : good (fun j => if j = i then 0 else p j) t s)
    (largest : ∀ r, good (fun j => if j = i then 0 else p j) t r → r ⊆ s) :
    (p i ≤ s.card*t ↔ ∃ r, i ∈ r ∧ good p t r) ∧
    (p i ≤ s.card*t → good p t s ∧ ∀ r, good p t r → r ⊆ s) := by
  have sub : ∀ r, good p t r → r ⊆ s := by
    intro r hr
    apply largest
    refine ⟨hr.1, ?_⟩
    intro j hj
    dsimp only
    split
    · exact mul_nonneg (Nat.cast_nonneg _) ht
    · exact hr.2 j hj
  have back : p i ≤ s.card*t → good p t s := by
    intro h
    refine ⟨hs.1, ?_⟩
    intro j hj
    by_cases e : j = i
    · exact e.symm ▸ h
    · simpa [e] using hs.2 j hj
  refine ⟨⟨fun h => ⟨s, hi, back h⟩, ?_⟩, fun h => ⟨back h, sub⟩⟩
  rintro ⟨r, hir, hr⟩
  exact (hr.2 i hir).trans
    (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_card (sub r hr))) ht)

#print axioms Four.forced
#print axioms Four.short
#print axioms restore

#print axioms subset_test
#print axioms union_good
#print axioms Three.low_bins
#print axioms Three.high_bins
#print axioms merge
#print axioms corner_identity
#print axioms corner_nonneg
#print axioms valley
end Simes
