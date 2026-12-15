**English**　|　[中文](README.zh-CN.md)

# 567–572 · Three tests and the last three ranks

[English proof](proof.md) · [Checks](../../REPRODUCE.md)

**Partial results, pending independent review**

For equally weighted two-sided Gaussian tests with arbitrary correlations, including singular matrices, the draft gives two different bounds.

| Tests | Levels | Event with probability at most $\alpha$ |
| --- | --- | --- |
| $m=3$ | $0.9\le\alpha<1$ | Any Simes crossing |
| $m\ge4$ | $0<1-\alpha\le1/(4096m^4)$ | At least one of ranks $m-2,m-1,m$ crosses |

At three tests the first result complements the [draft for levels up to 5%](../559-566/). The [middle interval](../573-576/) joins the two ranges. With four tests the second result omits the smallest p-value crossing $\alpha/4$ on its own. For example, at $m=4$ the stated interval begins at $1-1/1048576$. The general conjecture remains open here.

| Note | Key step |
| --- | --- |
| [567](567-three-overlap.md) | A lower bound from overlapping central intervals |
| [568](568-three-separated.md) | Reduction to the sum of three squared correlations |
| [569](569-three-coincident.md) | Disagreement within a nearly identical pair |
| [570](570-last-three.md) | One observation inside the central interval |
| [571](571-last-groups.md) | Counting overlaps of representative events |
| [572](572-last-pairs.md) | The case of two pairs |

For comparison see the earlier [asymptotic three-direction argument](../051-100/54-three-high.md) allowing unequal weights, the [two-rank comparison](../553-558/553-joint-tail.md) for every level, and a separate [public working paper](https://github.com/Yolanda101/gaussian-simes-research) that lists a common upper interval for all trivariate covariances. No claim of priority is made.
