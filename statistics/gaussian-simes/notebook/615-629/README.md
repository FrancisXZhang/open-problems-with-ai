# 615–629 · A Brownian bridge at the critical scale / 临界规模的布朗桥

[Project / 课题](../../) · [Finite checks / 有限核对](../../REPRODUCE.md) · [Earlier reduction / 此前归约](../603-606/)

**Open here.** In a table of $m$ tests let $k$ be arbitrarily dependent and the rest independent of each other and of that block. What happens to the acceptance probability divided by $1-\alpha$ when $k/\sqrt m\to A>0$ and $(1-\alpha)\sqrt m\to c\ge0$? The conjecture requires this ratio to be at least 1 in each finite Gaussian table.\
**一般问题尚未解决。** 在 $m$ 项检验中，允许前 $k$ 项任意相关，其余项彼此独立且独立于前 $k$ 项。当 $k/\sqrt m\to A>0$、$(1-\alpha)\sqrt m\to c\ge0$ 时，接受概率除以 $1-\alpha$ 会怎样变化？猜想要求每张有限高斯表的这个比值至少为 1。

[The limit](bridge.md) uses the running maximum of a Brownian bridge. At $c=0$ the same empirical limit can give every ratio in $[1,1+A^2]$ in one example. That example is conservative. [The minimum](minimum.md) over Gaussian limits and $c$ at fixed $A$ is attained. If it is below 1, it must occur at $0<c<\infty$. [The finite reduction](proof.md) converts a specified shortfall into an explicit sufficient number of ordinary tests. The bound can be enormous.\
[极限公式](618-growing-core.md)用布朗桥的运行最大值。[一个例子](620-endpoint-example.md)在 $c=0$ 时有相同的经验极限，比值的极限却可以取遍 $[1,1+A^2]$，变化方向使检验更保守。固定 $A$ 后，在高斯极限与 $c$ 上的[最小值](622-critical-minimum.md)可以取到。如果它低于 1，[第 625 篇](625-endpoint-exclusion.md)将最小元限制在 $0<c<\infty$。[第 628 篇](628-finite-witness.md)给出从假定超额反推有限检验数的公式，充分项数可能极大。

| English arguments | 中文推导 |
| --- | --- |
| [Random masses and the bridge](bridge.md) | [615 分组分布](615-critical-density.md) · [616 浓缩](616-critical-test.md) · [617 首次到达](617-bridge-maximum.md) · [618 增长分块](618-growing-core.md) · [619 端点条件](619-endpoint-control.md) · [620 端点例子](620-endpoint-example.md) |
| [Extrema and central projections](minimum.md) | [621 高斯极限](621-bridge-compactness.md) · [622 最小值](622-critical-minimum.md) · [623 右导数](623-endpoint-derivative.md) · [624 严格比较](624-bridge-comparison.md) · [625 排除零端点](625-endpoint-exclusion.md) |
| [Recursion and finite witnesses](proof.md) | [626 递推](626-bridge-recursion.md) · [627 步长](627-first-reinforcement.md) · [628 有限项数](628-finite-witness.md) · [629 有理网格](629-finite-grid.md) |

[Grouped counts](../checks/audit_critical_groups.py) · [Output](../results/critical-groups-audit.txt) · [Resampling and rounding](../checks/audit_critical_witness.py) · [Output](../results/critical-witness-audit.txt)

These are research drafts awaiting independent review. Finite checks cover selected calculations. The general conjecture, the sign of the minimum at every scale and claims of priority remain unsettled here.\
以上是待独立复核的研究草稿。有限核对只覆盖部分计算。尚未证明每个规模上的最小值都等于 1，也未主张首次发现。
