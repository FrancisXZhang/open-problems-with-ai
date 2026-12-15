# 917　Singular triples with a standardized sum / 含标准化和的奇异三元组

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Groups / 多组结论](914-singular-groups.md) · [Averaging / 组外平均](916-scaled-shares.md) · [Checks / 核验](../checks/audit_singular_star.py) · [Results / 记录](../results/singular-star-audit.txt)

Each triple consists of two independent standard normal variables and their standardized sum. The third variable is determined exactly by the other two. Use independent groups and equal weights within each triple. Independent single tests may also be included.\
每组三项为两个独立标准正态变量和它们的标准化和。第三项完全由前两项决定。各组相互独立，组内三项等权，还可加入独立单项。
$$
                          X,\qquad Y,\qquad (X+Y)/\sqrt2 .
$$

For $p_i=2\Phi(-|Z_i|)$ and positive weights summing to one, each row below gives sufficient conditions for\
对 $p_i=2\Phi(-|Z_i|)$ 及和为 1 的正权重，下表每一行都是下式的充分条件
$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{j\in A}p_j
                  \le\alpha\sum_{j\in A}w_j\right)\le\alpha .
$$

| Triples / 三元组 | Weights / 权重 | Level / 水平 |
| --- | --- | --- |
| Any finite number / 任意有限组 | Equal within each triple / 仅组内等权 | $0<\alpha\le\alpha_*$ |
| Any finite number / 任意有限组 | Each member of a triple has weight at least $10^{-4}$ / 每个三元组成员权重至少为万分之一 | $0<\alpha<1$ |
| One, plus any number of independent single tests / 一组和任意多独立单项 | All tests equally weighted / 全部等权 | $0<\alpha<1$ |

Here $0.93150411293<\alpha_*<0.93150411297$. With at least one triple the inequality is strict. For equal weights the second row covers up to 10,000 tests. [916](916-scaled-shares.md) gives further cases with dependent tests outside a single triple.\
其中 $0.93150411293<\alpha_*<0.93150411297$。有三元组时严格。全部等权时，第二行覆盖不超过一万项的检验。[916](916-scaled-shares.md) 还给出一个三元组之外允许部分相关的情形。

## Why the ranges differ / 范围不同的原因

[911](911-singular-star.md)–[914](914-singular-groups.md) hold all outside data fixed. The level cutoff is sharp for that conditional argument with unrestricted group sizes and weights equal within each triple. The count of 10,000 is only sufficient. [915](915-scaling.md)–[916](916-scaled-shares.md) rescale the selected outside p-values and compare Gaussian densities to average over those data. This step assumes a positive definite outside correlation matrix.\
[911](911-singular-star.md) 至 [914](914-singular-groups.md) 把组外数据固定。在不限制检验总数、只要求组内等权时，临界水平对这套条件份额法是精确的。一万项仅是充分范围。[915](915-scaling.md) 至 [916](916-scaled-shares.md) 缩放入选的外部 p 值，通过密度比较对组外数据积分。这一步要求组外相关矩阵正定。

A separate [interval example](910-negative-curvature.md) shows that even with one independent pair, every second derivative along a nonzero direction preserving total mass can be negative. It still satisfies Simes. See the [script](../checks/check_negative_curvature.py) and [output](../results/negative-curvature-checks.txt).\
单独的[区间算例](910-negative-curvature.md)说明，即使有一对变量独立，保持总质量不变的所有非零方向也可能同时有负的二阶导数。该例仍满足 Simes 不等式。见[程序](../checks/check_negative_curvature.py)和[记录](../results/negative-curvature-checks.txt)。

**The general Gaussian Simes conjecture is unresolved here.** In particular, the last row does not establish the all-level result for arbitrarily many of these singular triples.\
**一般双侧高斯 Simes 猜想仍未解决。** 尤其是最后一行尚未覆盖任意多组这种奇异三元组的全部水平。
