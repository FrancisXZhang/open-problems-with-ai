**English**　|　[中文](README.zh-CN.md)

# 256–261 · Local weight

[Proof notes](261-local-mass.md) · [Main draft](../250-fourteen-fifteenths.md) · [Checks](../../REPRODUCE.md)

**Draft for sufficiently small $\alpha$**　The cutoff is unknown. Independent review is pending. The general problem remains open here.

For each test, add up the weights of all tests whose absolute correlation with it is at least $\sqrt{1-10^{-8}}$. Include the test itself. For positive weights summing to one, [Note 261](261-local-mass.md) proposes the following sufficient condition.

$$
\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}}w_j\ge\alpha^{14/15}
\quad\Longrightarrow\quad
\Pr\left(\exists J\ne\varnothing:\max_{i\in J}p_i\le\alpha\sum_{j\in J}w_j\right)\le\alpha .
$$

For equal weights, each neighborhood must contain at least $\lceil m\alpha^{14/15}\rceil$ tests. This includes [Revision 4](../250-fourteen-fifteenths.md) and permits arbitrarily large finite groups of distinct tests. See [the positive definite example](261-local-mass.md).

| Notes | Step |
| --- | --- |
| [256](256-trimmed-radius.md) | Bound the loss within one group using the total weight of large deviations. |
| [257](257-neighborhood-groups.md) · [258](258-neighborhood-count.md) | Derive the groups near equality and count pairs of representatives. |
| [259](259-neighborhood-overlap.md) · [260](260-neighborhood-cost.md) | Separate overlaps from rejections that need members of other groups. |
| [261](261-local-mass.md) | Put the estimates together and characterize equality. |

With Python 3 and Z3, run `python3 -B replay.py --neighborhood` from the [project directory](../../). These three checks cover selected steps.
