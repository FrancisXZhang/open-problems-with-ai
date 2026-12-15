**English**　|　[中文](README.zh-CN.md)

# 559–566 · Three tests up to 5%

[English proof](proof.md) · [Reproduction](../../REPRODUCE.md)

**Computer-assisted proof draft, pending independent review**

For **three equally weighted** two-sided Gaussian tests, the draft gives
$$
 \Pr\{p_{(1)}\le\alpha/3\ \text{or}\ p_{(2)}\le2\alpha/3\ \text{or}\ p_{(3)}\le\alpha\}
 \le\alpha\qquad (0<\alpha\le0.05).
$$
It allows all positive semidefinite correlation matrices. The three equality cases are independence, three identical p-values, or two identical p-values independent of the third. The general conjecture remains open here.

For example, at 1% the three cutoffs are $1/300,1/150,1/100$. The proof covers levels between such examples by bounding entire parameter intervals. [Zhang, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/2611.02513v1#page=7) cover 5% and a neighborhood of 5%. Theorem 2.1 gives a sufficiently small range at fixed dimension. This draft makes no priority claim.

| Note | Role |
| --- | --- |
| [561](561-three-low.md) | Four comparisons using pairs |
| [562](562-three-ends.md) | Weak dependence, nearly identical tests and equality |
| [563](563-three-angular.md) | Six pair probabilities by angular integration |
| [564](564-three-density.md) | Pair bounds after normalization |
| [565](565-three-middle.md) | Conditioning on two coordinates |
| [566](566-three-audit.md) | Coverage, checks and limitations |

## A separate limitation

[559](559-box-obstruction.md) and [560](560-slab-rigidity.md) construct a **non-Gaussian** family. Every proper subvector consists of independent standard normals. All the coordinate-box comparisons used in [the earlier argument](../553-558/) hold, yet Simes fails. A comparison along the sum of the other coordinates detects the obstruction. [English argument](obstruction.md) · [Exact examples](../results/box-obstruction-checks.txt)
