**English**　|　[中文](README.zh-CN.md)

# Formal verification

[Paper](../../../preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Reproduction](../REPRODUCE.md) · [Axiom report](axioms.txt)

**Partial verification.** Lean 4.24.0 checks the following parts of the article. The Gaussian probability bounds in Theorems 1–3 still require mathematical review and the external numerical certificates. None of the three full theorems is asserted as a Lean theorem.

| Source and declarations | Scope |
| --- | --- |
| [Simes.lean](Simes.lean) · subset_test, union_good, restore | Any finite number of tests. Rank counts and successful sets are equivalent. Unions succeed. Restoring a forced coordinate determines its membership and the maximal set. |
| [Calibration.lean](Calibration.lean) · share_eq, share_sum, expected_share, calibrated_simes | Exact equality for finite laws satisfying the calibration identity below. |
| Simes.Three.low_bins, high_bins | All 64 triples. Positive remainder, pair bound, merge loss, both price tables in N561, and the pointwise acceptance expansion in N567. |
| Simes.Four.forced, short | All 125 label triples after forcing one of four tests, including the strip implication of N1046. Short-edge algebra in N1060. |
| Simes.merge, corner_identity, corner_nonneg, valley | Weighted comparison after normalization, moving-boundary algebra and bounds for one switch, §§11–13. |
| [Cover.lean](Cover.lean) · locate, transfer | Locate a covering row for an arbitrary real level. Given monotonicity and separated-case endpoint estimates, return an applicable merge band or a strict margin. |
| [Grid.lean](Grid.lean) · valid3, valid4 | Kernel reduction of the two finite lists, including the allowed merge radii, adjacent intervals and integer inequalities. |

## What is conditional

Let $t=\alpha/m$ and $C_i$ be the largest successful count when the $i$th p-value is set to zero. For a finite law with total mass one, the Lean calibration theorem assumes $t\ge0$ and

$$
 \Pr(C_i=k,\ p_i\le kt)=kt\Pr(C_i=k)
 \qquad(i=1,\ldots,m,\quad 0\le k\le m).
$$

It proves the exact rejection mass $mt$ by first proving expected share $t$ for each index. For independent uniform p-values and $mt\le1$ this input follows because the forced count depends only on the other coordinates. Binning at the fixed thresholds preserves the needed events. The passage from continuous independence to the finite inputs is explained in the paper. This input is **not** assumed for arbitrary Gaussian correlation.

For the planar transfer both the level and $F$ are scaled by $10^9$. The separation is in millionths of a radian. A row contains $(a,b,\beta,L,S,e)$ where $S$ is the largest sum of rounded grid values and $e$ is an upper integer for the scaled error. The kernel checks $S+L(e+65453)\le La$. The transfer takes $LF(b)\le S+Le$ as input when the minimum separation reaches the row's radius. It does not rederive that estimate.

## Replay

Use Lean through elan or a matching Lean and Lake installation. Run in this directory. The toolchain and all dependency revisions are pinned. A first run needs network access and several GB for Mathlib. The targeted cache command downloads only modules needed here and their dependencies.

~~~sh
lake exe cache get Mathlib.Tactic.Linarith Mathlib.Tactic.FieldSimp \
  Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Data.Real.Basic \
  Mathlib.Data.Finset.Card Mathlib.Data.Fintype.Card Mathlib.Data.Fintype.Fin \
  Mathlib.Order.Fin.Basic Mathlib.Algebra.BigOperators.Field \
  Mathlib.Algebra.BigOperators.Group.Finset.Sigma
lake build
~~~

For the complete audit below, also install Python 3.10+, python-flint 0.9.0, a C++17 compiler and the z3 executable. Tested with Z3 5.5.0. The [five polynomial queries](algebra.smt2) are supplementary solver checks. Each negated implication should give unsat.

~~~sh
python3 -B verify.py
~~~

The [audit](verify.py) elaborates the four source files again, compares the dependencies of 19 declarations with the recorded list, runs the five queries, then [recomputes](emit_grid.py) the 161 rows and compares the Lean source byte for byte. Only the usual Lean axioms propext, Classical.choice and Quot.sound appear, with smaller sets for some declarations. Both concrete coverage statements are axiom-free. No proof holes, native evaluation tactics or additional axioms are used.
