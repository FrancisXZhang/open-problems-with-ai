**English**　|　[中文](README.zh-CN.md)

# 615–629 · A Brownian bridge at the critical scale

[Project](../../) · [Finite checks](../../REPRODUCE.md) · [Earlier reduction](../603-606/)

**Open here.** In a table of $m$ tests let $k$ be arbitrarily dependent and the rest independent of each other and of that block. What happens to the acceptance probability divided by $1-\alpha$ when $k/\sqrt m\to A>0$ and $(1-\alpha)\sqrt m\to c\ge0$? The conjecture requires this ratio to be at least 1 in each finite Gaussian table.

[The limit](bridge.md) uses the running maximum of a Brownian bridge. At $c=0$ the same empirical limit can give every ratio in $[1,1+A^2]$ in one example. That example is conservative. [The minimum](minimum.md) over Gaussian limits and $c$ at fixed $A$ is attained. If it is below 1, it must occur at $0<c<\infty$. [The finite reduction](proof.md) converts a specified shortfall into an explicit sufficient number of ordinary tests. The bound can be enormous.

| English arguments |
| --- |
| [Random masses and the bridge](bridge.md) |
| [Extrema and central projections](minimum.md) |
| [Recursion and finite witnesses](proof.md) |

[Grouped counts](../checks/audit_critical_groups.py) · [Output](../results/critical-groups-audit.txt) · [Resampling and rounding](../checks/audit_critical_witness.py) · [Output](../results/critical-witness-audit.txt)

These are research drafts awaiting independent review. Finite checks cover selected calculations. The general conjecture, the sign of the minimum at every scale and claims of priority remain unsettled here.
