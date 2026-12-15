**English**　|　[中文](README.zh-CN.md)

# 283–287 · Singular and nearly repeated tests

[Main draft](287-row-only.md) · [Unequal groups](284-singular-components.md) · [Checks](../../REPRODUCE.md)

**Small levels, pending review**

[Note 287](287-row-only.md) considers $m$ equally weighted tests for any fixed $L,H_0\ge1$. Its proposed bound requires
$$
 m\le\alpha^{-L},\qquad
 \sum_{j\ne i:\ |\rho_{ij}|\ge\delta}\rho_{ij}^2\le H_0\quad\text{for each }i .
$$
The threshold $\delta>0$ and the level cutoff depend on $L,H_0$. Correlations below the threshold may occur in every entry. Tests can coincide, nearly coincide or have exact linear dependencies. The general problem remains open here.

## Why singularity matters

With $X,Y$ independent standard normal variables, the three projections
$$
 X,\qquad (4X+3Y)/5,\qquad (4X-3Y)/5
$$
have correlations $4/5,4/5,7/25$. No two directions coincide, yet the three-variable correlation matrix is singular. [Note 283](283-connected-without-inverses.md) explains how two different sets of coefficients give the same optimal tilt.

| Notes | Role |
| --- | --- |
| [283](283-connected-without-inverses.md) · [284](284-singular-components.md) | Allow singular submatrices under pairwise separation and weight conditions. |
| [285](285-small-blocks.md) | Bound the probability saved within a group. |
| [286](286-block-crossings.md) | Control changes in other groups as directions move. |
| [287](287-row-only.md) | Remove pairwise separation for equal or nearly equal weights. |
