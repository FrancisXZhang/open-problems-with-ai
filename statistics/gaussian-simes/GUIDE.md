**English**　|　[中文](GUIDE.zh-CN.md)

For the latest three-test and four-test results see the [second revision](../../preprints/001-gaussian-simes/low-dimensions/README.md). This guide covers earlier dimension bounds.

# Auditing the small-level bound

Start with the [two-page addendum](../../preprints/001-gaussian-simes/two-passes.pdf) and the [review order for Notes 262–267](notebook/262-267/). The earlier guide below covers the $14/15$ exponent.

## Revision 4

[English outline](../../preprints/001-gaussian-simes/paper.pdf) · [Chinese proof draft](notebook/250-fourteen-fifteenths.md) · [Checks](REPRODUCE.md) · [References](REFERENCES.md)

The draft proposes absolute constants $\alpha_0,c>0$. Write $a=\Phi^{-1}(1-\alpha/2)$. Under a centered Gaussian law with unit marginal variances, let $F$ be the probability that some nonempty set has every two-sided p-value at most $\alpha$ times its total weight. When the weights sum to one, each is at least $\alpha^{14/15}$ and $0<\alpha\le\alpha_0$, the proposed estimate is

$$
\alpha-F\ \ge\ c a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

Equal weights give the ordinary Simes event with $m\le\alpha^{-14/15}$. Neither constant is numerical. This does not settle arbitrary dimensions at a fixed testing level.

### Review order

1. [Note 250](notebook/250-fourteen-fifteenths.md) states the result. Only the original system is assumed close to equality. [Notes 217](notebook/217-standalone.md) and [221](notebook/221-group-count.md) give the local estimates used to group nearly identical directions. [Note 232](notebook/232-two-threshold-count.md) controls the number of strong pairs using two thresholds.
2. [Note 248](notebook/248-two-neighbor-classes.md) supplements [the previous triple estimates](notebook/233-triple-tilts.md). For two classes of neighbors of one coordinate, Cauchy–Schwarz on even tensor powers bounds the cross count by two sums of moments. Each sum must retain a full factor of the pair deficit. The logarithm table and the concavity argument for checking corners are separate checks.
3. [Note 249](notebook/249-deficit-split.md) uses the size of that deficit. If it is large, bound the supports before enumerating any outside coordinate. Otherwise use the resulting improvement in the number of pairs. At order three also check the diagonal contribution to the odd tensor estimate from [Note 236](notebook/236-weak-neighbor-pairs.md).
4. [Note 226](notebook/226-weak-support.md) keeps signed terms on weak sets. [Note 227](notebook/227-all-groups.md) compares the original and representative rules on the same sample. Both need the probability that at least one outside pair is active. [Note 250, Section 3](notebook/250-fourteen-fifteenths.md) gives the new constants and the final comparison.

The [checks](REPRODUCE.md) cover interval bounds, the logarithm table, a second computation of the weak-set bounds and fourteen real-algebra queries. They leave the probabilistic proof and its uniformity in the dimension to be reviewed.

## Earlier versions for arbitrary correlation signs

[Note 238](notebook/238-eleven-twelfths.md) proposes the same bound with $\gamma=11/12$ for sufficiently small $\alpha$. This improves the earlier [Revision 3](notebook/235-nine-tenths.md), which had $\gamma=9/10$.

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

## A different range with separated directions

[Note 243](notebook/243-separated.md) proposes that for a fixed upper bound $R$ on the largest-to-smallest weight ratio, there are constants $c_R,\alpha_0(R)>0$ such that
$$
\alpha-F\ge c_R a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2
$$
whenever $0<\alpha<\alpha_0(R)$, $m\le\alpha^{-21/20}$ and $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for every distinct pair. This permits singular laws and mixed signs. Almost coincident directions may violate the last condition. The cutoff is unknown.

1. [Note 239](notebook/239-triple-obstruction.md) constructs a block where the ratio of the raw triple sum to the pair deficit diverges, starting at the exponent $2\sqrt2/3$. The block satisfies Simes at every level.
2. [Note 240](notebook/240-local-row-count.md) gives each coordinate a local share. It can use all neighbors whose signed projection agrees strongly enough with that coordinate. Check the transfer of Gaussian mass to a narrow band, especially as the standardized threshold tends to zero. The second moment uses two different bounds on counts of neighboring pairs.
3. [Note 241](notebook/241-star-decomposition.md) splits the remaining error by the largest successful set. [Note 242](notebook/242-star-errors.md) bounds triples containing both a strong edge and an edge excluded by the local rule. These can be the same edge. The interpolation in Section 5 handles arbitrarily small correlations.
4. [Note 243](notebook/243-separated.md) first bounds the absolute error. For a hypothetical sequence approaching equality, this restricts the number of strong edges. A second application of the triple estimate makes the error smaller than the available deficit.

The [checks](REPRODUCE.md) cover scalar inequalities and small finite examples. They leave the probabilistic argument and its uniformity in the dimension to be reviewed.

### When directions form groups

[Note 246](notebook/246-group-range.md) proposes a bound with the factor $\sqrt{1-\rho_{ij}^2}$ restored in the deficit. Assume $w_i\ge\alpha^2$ and a fixed partition for the given system into at most $\alpha^{-21/20}$ groups. The largest-to-smallest ratio of total group weights is bounded by a fixed $R$. Write $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}$. Require $\sigma_{ij}\le a^{-8}$ within groups and $\sigma_{ij}\ge\alpha^{1/500}$ between groups. The level must still be sufficiently small.

[Note 244](notebook/244-cluster-shares.md) retains every member in the local calculation. [Note 245](notebook/245-cluster-weak.md) compares the original and representative systems on small sets of weakly correlated groups. When a successful set is maximal, the total weight of the groups it touches is at most twice its own weight outside a controlled exceptional event. This forces a core member to participate. Section 4 of Note 246 handles the case of tiny internal deviations with no strong edges between groups. An arbitrary correlation matrix need not admit the required partition.

[Note 247](notebook/247-necessary-concentration.md) derives a necessary condition for a violation at sufficiently small levels with equal weights and $m\le\alpha^{-21/20}$. Some coordinate must have more than $\alpha^{-\epsilon}$ coordinates within distance $\sigma_{ij}\le\alpha^{1/1000}$, for an unspecified absolute $\epsilon>0$. The count includes the center and any repeated directions. The argument first checks uniformity when the group weight ratio grows slower than every positive power of $1/\alpha$.
