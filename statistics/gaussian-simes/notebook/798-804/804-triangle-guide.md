# 804　Triangles with equal negative correlations / 等负相关三元组

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[All levels / 全水平](800-negative-triangles.md) · [Thresholds / 门槛表](802-triangle-masses.md) · [Limits / 极限](803-triangle-limits.md) · [Code / 核验](../checks/audit_triangle_cutoff.py) · [Log / 记录](../results/triangle-cutoff-audit.txt)

## Result / 结果

Form any finite number of independent triples of standard Gaussian variables. In each triple, allow fixed sign flips so that the three pairwise correlations all equal $-r$. The value of $r$ can differ between triples. Allow extra independent tests or components satisfying the [tree criteria](../788-797/797-forest-guide.md). Assign arbitrary positive weights $w_i$ summing to one and use two-sided p-values $p_i=2\Phi(-|Z_i|)$.\
取任意有限个相互独立的高斯三元组，边际均为标准正态。每组允许固定的符号翻转，使组内三条相关都等于 $-r$，组间的 $r$ 可以不同。还可加入独立检验或满足[树形判据](../788-797/797-forest-guide.md)的独立分量。赋任意总和为 1 的正权重，使用双侧高斯 p 值。

If each triple has $0\le r\le1/5$, the draft gives the bound below for every $0<\alpha<1$. A nonzero correlation makes the inequality strict after exact copies are combined.\
若每个三元组都有 $0\le r\le1/5$，则草稿在所有 $0<\alpha<1$ 下给出下式。合并完全复制项后，仍有非零相关就严格成立。

$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}p_i
           \le\alpha\sum_{i\in S}w_i\right)\le\alpha .
$$

One may also use stronger negative correlations when the triple has enough mass $h=\alpha\sum_{i\ \mathrm{in\ triple}}w_i$. Examples from the [interval calculations](802-triangle-masses.md) follow.\
当三元组的质量 $h$ 达到要求时，还可允许更强的负相关。以下为[区间核验](802-triangle-masses.md)中的几个充分值。质量等于显著性水平乘以该组三项权重之和。

| Range / 范围 | Sufficient mass / 充分质量 |
| --- | --- |
| $0\le r\le1/5$ | Any positive mass / 任意正质量 |
| $0\le r\le 1/4$ | $h\ge0.029$ |
| $0\le r\le 3/10$ | $h\ge0.238$ |
| $0\le r\le 1/3$ | $h\ge0.414$ |
| $0\le r\le 2/5$ | $h\ge0.727$ |

For instance, take $\alpha=0.05$. Give a triple with correlations $-1/4$ weights $0.30,0.20,0.08$. Its mass is $0.029$. The remaining $0.42$ of the total weight can be split among independent triples with $r\le1/5$.\
例如在 $\alpha=0.05$ 时，给三条相关均为 $-1/4$ 的三元组分配 $0.30,0.20,0.08$ 的权重，质量恰为 $0.029$。剩余 $0.42$ 的权重可以分给若干相互独立、各自 $r\le1/5$ 的三元组。

## Proof route / 证明路线

[798](798-mills-comparison.md)–[799](799-triangle-integral.md) integrate out the third variable in a directed boundary term. [800](800-negative-triangles.md) uses the resulting sign even with all tests outside the triple fixed. This allows groups to be combined.\
先在有向边界积分中消去第三个变量。即使把三元组以外的检验值任意固定，仍可确定这一项的符号，从而可以合并独立组。

[801](801-triangle-cutoff.md) proves that the local integral has a unique positive cutoff for stronger correlations. [802](802-triangle-masses.md) converts it to a test on the triple's mass. [803](803-triangle-limits.md) proves monotonicity and gives both endpoint limits.\
较强负相关下，局部积分存在唯一的正临界点。把它换算成组质量门槛，可以证明其单调性和两端的渐近式。

The cutoff is sharp for a local comparison. Below the stated mass the full inequality can still hold. The finite checks do not certify the entire argument. Arbitrary correlation matrices remain unresolved here.\
临界点刻画的是一项局部比较的适用范围。质量不足时，完整不等式仍有可能成立。有限核验不能认证整套证明，本项目尚未解决任意相关矩阵的情形。
