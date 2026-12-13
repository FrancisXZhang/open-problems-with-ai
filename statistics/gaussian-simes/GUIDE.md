# How to audit the small-level argument

[Project report](README.md) · [Reproduction](REPRODUCE.md) · [References](REFERENCES.md) · [Chinese draft](notebook/223-halfplus.md)

**Status on 13 December 2026.** This is a guide to an AI-generated proof draft. Independent review is pending. The project has no general solution or certified counterexample.

## What is being claimed

For a finite centered Gaussian vector with unit marginal variances, write $p_i=2\Phi(-|Z_i|)$. The draft proposes an absolute $\alpha_0>0$ such that

$$
0<\alpha\le\alpha_0,\quad m\le\alpha^{-101/200}
\quad\Longrightarrow\quad
\Pr\{\exists k\le m:\ p_{(k)}\le k\alpha/m\}\le\alpha .
$$

All signs of correlation and singular matrices are allowed. The proof uses a more general formulation. Assign positive weights summing to one. A nonempty set succeeds if every member has p-value at most $\alpha$ times the weight of the set. Each weight must be at least $\alpha^{101/200}$. Equal weights recover the displayed claim.

The cutoff is existential. In particular, plugging a conventional testing level into the dimension bound alone would be unjustified. The result would imply validity for all sufficiently large $m$ at all levels up to $m^{-200/101}$.

## Which parts to read

1. **Allocate a rejection.** [Note 217, Sections 1–2](notebook/217-standalone.md) starts from the largest successful set. Its members divide a unit payout in proportion to their weights. Condition on the Gaussian residual orthogonal to one member. A restricted one-sided rule is monotone as that member's absolute projection increases. The draft bounds the gap in its payout and the variation of its first success location.
2. **Identify almost identical directions.** [Note 221](notebook/221-group-count.md) mixes two independent residual samples to compare mass above a threshold with mass in a narrow band. This links a median success threshold to the weight of a group of nearly identical directions. The argument uses all rows in a group to bound its diameter.
3. **Count correlated pairs.** [Note 218, Sections 1–2](notebook/218-global-count.md) bounds simultaneous band hits by using the correlations between the partners themselves. The unknown total count occurs on both sides. Its coefficient on the right tends to zero. [Note 221, Section 6](notebook/221-group-count.md) changes the numerical bounds to include absolute correlations up to 0.51.
4. **Compare actual merging.** [Note 222](notebook/222-group-loss.md) shows how a gain can occur while all other groups miss the threshold. A loss requires a different set of inequalities. Check the case where only part of an outside group participates. The proposed strict gain would contradict the minimal number of coordinates in a counterexample.
5. **Compare errors with pair contributions.** [Note 217, Sections 5–7](notebook/217-standalone.md) separates the exact independent contribution and pair deficits. [Note 219](notebook/219-three-weights.md) chooses one pair for each triple using its weights and correlations. [Note 220](notebook/220-selective-triples.md) keeps signed expectations for triples whose correlations are all below 0.001 in absolute value.
6. **Use the final parameters.** [Note 223](notebook/223-halfplus.md) replaces a density estimate that can fail for singular triples with exponential tilting. It also updates the parameter comparisons. Earlier constants in Notes 217–220 apply to their own versions of the argument.

## What a replication can establish

Run [the checks](REPRODUCE.md) and inspect the [integer box program](notebook/checks/audit_halfplus_triples.py). It bounds functions on continuous parameter boxes using directed integer rounding. A separate [SMT-LIB file](notebook/halfplus-lemmas.smt2) asks seven questions in real algebra. Other scripts enumerate finite examples to test set inclusions. Each method has a different scope.

A reviewer can start with the passage from a sample-dependent successful set to a fixed interval in Note 222, Section 4, or the uniformity of the band estimates in Note 221, Section 5. The programs do not check these analytic steps. A useful correction identifies the exact implication, the assumptions it needs, and which later claims it affects.
