# Auditing the small-level bound

[English outline](../../preprints/001-gaussian-simes/paper.pdf) · [Chinese proof draft](notebook/235-nine-tenths.md) · [Checks](REPRODUCE.md) · [References](REFERENCES.md)

The draft proposes absolute constants $\alpha_0,c>0$. Write $a=\Phi^{-1}(1-\alpha/2)$. Under a centered Gaussian law with unit marginal variances, let $F$ be the probability that some nonempty set has every two-sided p-value at most $\alpha$ times its total weight. When the weights sum to one, each is at least $\alpha^{9/10}$ and $0<\alpha\le\alpha_0$, the proposed estimate is

$$
\alpha-F\ \ge\ c a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

Equal weights give the ordinary Simes event with $m\le\alpha^{-9/10}$. Neither constant is numerical. This does not settle arbitrary dimensions at a fixed testing level.

## Review order

1. [Note 235](notebook/235-nine-tenths.md) states the result and gives the parameter changes in the final argument. The near-equality assumption applies only to the original system.
2. [Note 217, Section 2](notebook/217-standalone.md) controls the first local success. [Note 221, Sections 2–5](notebook/221-group-count.md) compares its median with the weight of a group. In [Note 232](notebook/232-two-threshold-count.md), check why the lighter group can use the heavier group’s own threshold. The second moment in Section 3 limits repeated counting.
3. [Note 233](notebook/233-triple-tilts.md) uses [the row estimate](notebook/231-outsider-degree.md) and [the two-item deficit](notebook/225-triangle-cost.md) to bound the sum over triples. The integer check needs only feasible nonnegative coefficients for the Gaussian shift.
4. [Note 226](notebook/226-weak-support.md) retains signed terms on weak sets. [Note 234](notebook/234-many-neighbors.md) replaces the estimate when one outside coordinate is strongly correlated with a member of the set. Check which edge is counted against the deficit and why the same outside coefficient works for every position.
5. [Note 227](notebook/227-all-groups.md) compares the two rules on the same sample. Use Section 3 of [Note 235](notebook/235-nine-tenths.md) for the new estimate on outside mass and both small-distance regimes. [Note 228, Section 3](notebook/228-four-fifths.md) converts the result to the original correlations.

Two interval programs check the scalar bound for shared neighbors. The SMT-LIB file checks nine real-algebra statements. The Gaussian argument still needs independent review.

## Supplement for arbitrary correlation signs

[Note 238](notebook/238-eleven-twelfths.md) proposes the same bound with $\gamma=11/12$ for sufficiently small $\alpha$. The five-page outline above has $\gamma=9/10$. Both still require independent review.

1. [Note 236](notebook/236-weak-neighbor-pairs.md) removes a common projection. Two neighbors that are nearly orthogonal then have residuals with negative inner product. Odd tensor powers control those negative terms by the positive terms, including a separate diagonal contribution. The two-group example attains the counting exponent under the pair-count assumption alone.
2. [Note 237](notebook/237-shared-neighbors.md) bounds the number of admissible tuples by their two-coordinate projections. Check the entropy argument for an odd number of positions. The two ways of fixing a strong edge each use the deficit once. The second choice is available only when the leading position has a strong connection.
3. [The direct check](notebook/checks/audit_joint_direct.py) and [the interval check](notebook/checks/audit_eleven_twelfths_bounds.py) verify the same scalar comparison with different subdivisions. They share the analytic assumptions.

## Separate result for weak correlations

[Note 229](notebook/229-growing-order.md) selects the truncation order using the average squared correlation. [Note 230](notebook/230-growing-constants.md) tracks constants. For equal weights write $A=\log(1/\alpha)$, $L=\log(m/\alpha)$, $\mu=\max_{i\ne j}|\rho_{ij}|$ and $\eta=m^{-2}\sum_{i\ne j}\rho_{ij}^2$. The separate draft proposes

$$
 A\ge1000,\qquad \mu L\le\frac{A^2}{1000(A+\log L)}
 \quad\Longrightarrow\quad F\le\alpha-\frac{\alpha^2 L\eta}{400}.
$$

Here $F$ denotes the Simes rejection probability. The estimate applies to any finite number of tests under the stated correlation bound. Its explicit cutoff applies only to this supplement. Check the corner subtraction in the density integral and the count of matchings when sampling indices with replacement. [Finite checks](notebook/checks/audit_growing_order.py) cover integer configurations only.
