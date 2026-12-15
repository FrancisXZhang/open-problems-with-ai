**English**　|　[中文](README.zh-CN.md)

# 607–614 · One dependent block and independent tests

[English proof](proof.md) · [Reproduction](../../REPRODUCE.md) · [Project](../../)

**All levels.** Suppose $k$ Gaussian tests have correlation matrix $R_k$, and the other $m-k$ tests are independent of each other and of this block. Put $r_{ij}=|(R_k)_{ij}|$ and
$$
 V_k=\frac{1}{k^2}\sum_{i<j\le k} r_{ij}^2\sqrt{1-r_{ij}^2}.
$$
For each $\mu>0$ the draft gives a constant $\kappa(\mu)>0$. If $m\ge16$, $V_k\ge\mu$ and $k\le\kappa(\mu)\sqrt m$, the two-sided Gaussian Simes rejection probability is strictly below $\alpha$ for every $0<\alpha<1$. The same constant works for all levels. Its numerical value is unknown.

In particular, adding sufficiently many independent tests to any fixed finite Gaussian block gives the inequality at every level. The [earlier reduction](../603-606/) permits an arbitrarily large constant multiplying $\sqrt m$. The present estimate requires a small constant depending on the block. The general conjecture remains open here.

| Notes | Result |
| --- | --- |
| [607](607-two-retained.md) · [608](608-secondary-mass.md) | Two bounds for the excess after normalizing by $1-\alpha$ |
| [609](609-basin-sizes.md) · [610](610-sparse-error.md) | Random masses and a uniform error bound with no lower bound on $V_k$ |
| [611](611-sparse-gain.md) | Strict gain from two large masses near level one |
| [612](612-random-pair-moments.md) · [613](613-moving-band.md) | Moments and simultaneous gains for many pairs |
| [614](614-all-level-sparse.md) | All levels and the remaining restriction |

[Exact finite check](../checks/audit_basin_sizes.py) · [Recorded output](../results/basin-sizes-audit.txt) · The analytic proofs await independent review.
