**English**　|　[中文](README.zh-CN.md)

# 603–606 · A sparse sequence equivalent to the full conjecture

[English proof](proof.md) · [Reproduction](../../REPRODUCE.md) · [Project](../../)

Write $F_{m,R}(\alpha)$ for the rejection probability and $B=(1-F_{m,R}(\alpha))/(1-\alpha)$. The conjecture asks whether $B\ge1$ for every finite table. The draft reduces its full scope to one asymptotic lower bound.

At $n=\lceil(\log_2 m)^{1/4}\rceil$ and $\alpha_m=1-n/\lceil\sqrt m\rceil$, [Note 606](606-sparse-diagonal.md) specifies a finite family of positive definite matrices with only $O(m\log m)$ nonzero off-diagonal entries. The minimum of $B$ over this family tends to its infimum over all finite dimensions, correlations and levels. **Whether that limit equals one remains open here.**

| Notes | Content |
| --- | --- |
| [603](603-random-mapping.md) | Random mapping for independent additions |
| [604](604-rooted-forest.md) | Conditional forest law and covariance |
| [605](605-level-transfer.md) | Transfer to higher levels with independent noise |
| [606](606-sparse-diagonal.md) | The explicit family and the equivalent asymptotic question |

From the [project directory](../../), use Python 3.10+ with assertions enabled.

~~~sh
python3 -B replay.py --forest
~~~

[Exact small-grid audit](../checks/audit_random_forest.py) · [Expected output](../results/random-forest-audit.txt) · Analytic proof draft pending independent review.
