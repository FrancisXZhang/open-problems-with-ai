**English**　|　[中文](README.zh-CN.md)

# 377–382 · Many tests from few Gaussian variables

[Rank condition](381-rank-range.md) · [Limit and example](382-cube-limit.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Take $d$ independent standard Gaussians $Y_j$ and form $2^{d-1}$ tests with equal weights. Fix the first sign to avoid duplicates in a two-sided test.

$$
 Z_s=(Y_1+s_2Y_2+\cdots+s_dY_d)/\sqrt d,\qquad s_j\in\{-1,1\}.
$$

For this family [Note 382](382-cube-limit.md) derives the following limit for the Simes rejection probability under the global null, for each fixed $0<\alpha<1$.

$$
 \lim_{d\to\infty}F_d(\alpha)=\bar\Phi\!\left(\sqrt{2\log(1/\alpha)}\right).
$$

At a nominal 5% the limit is about 0.7188%. No finite cutoff for $d$ is asserted. [Note 381](381-rank-range.md) separately gives a sufficient condition for large finite rank based on the distribution of pairwise correlations.

| Notes | Argument |
| --- | --- |
| [377](377-free-horizon.md) → [378](378-block-increments.md) | Smooth the count and bound short intervals |
| [379](379-passage-gain.md) → [380](380-quadratic-tail.md) | Bound the margin and the remaining tail |
| [381](381-rank-range.md) | Apply a rank condition |
| [382](382-cube-limit.md) | Derive a limit and check finite moments |

The checks address finite computations and local algebra. The general conjecture remains open in this project.
