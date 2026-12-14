# A second variation for the Gaussian Simes problem
# 高斯 Simes 问题的二阶变化

**Research draft, awaiting independent review.** The general two-sided inequality remains unresolved in this project.\
**研究草稿，待独立复核。** 项目尚未证明一般双侧不等式，也没有找到严格反例。

If a strict counterexample exists, [650](../650-652/650-one-point-increment.md) selects a limiting model minimizing normalized acceptance plus a linear cost in the block size parameter. Here we ask what happens when weight moves between groups of directions in this model. A necessary condition is the weighted inequality in [669](669-variance-inequality.md).\
若存在严格反例，[650](../650-652/650-one-point-increment.md) 可选出一个极限模型，使归一化接受概率加上规模参数的线性代价达到最小。本组笔记考察在这个模型的不同方向之间转移权重会发生什么。[669](669-variance-inequality.md) 给出由此推出的加权不等式。

For a bounded change of weights with mean zero, let $F(t)$ be the change in the conditional proportion of p-values at most $t$, and set $f(t)=F(t)/t$. The draft derives the following necessary condition.\
对一个均值为零的有界权重改动，令 $F(t)$ 表示给定公共高斯变量后，p 值不超过 $t$ 的比例变化，置 $f(t)=F(t)/t$。草稿得到以下必要条件。

$$
 \mathbb E\int_{0<t<r<1}tr\,K^{(2)}_\nu(t,r)(f(t)-f(r))^2\,dt\,dr
 \le \mathbb E\int_0^1 t f(t)^2(\partial_c+1/c)K_\nu(t)\,dt .
$$

The left side is strictly positive whenever the change affects the conditional distribution with positive probability. The right side contains a signed density. The open step is to find an admissible change violating this condition in every putative minimizing model, or to use another argument to exclude such models.\
只要权重调整有正概率改变条件分布，左侧就严格为正。右侧的密度可以变号。仍需在每个假定的最小模型中构造违反该条件的合法调整，或以其他方法排除这些模型。

## Reading guide / 阅读顺序

| Notes / 笔记 | Main step / 主要步骤 |
| --- | --- |
| [653](653-weighted-time.md) · [654](654-conditional-boundary.md) · [655](655-gaussian-boundary.md) · [656](656-curvature-jumps.md) | A weighted identity for Brownian hitting times gives the second derivative for one inserted test. Its coefficient can jump both at independence and at exact duplication. 从到达时间加权恒等式得到单项的二阶导数，独立和完全重合两处都可能不连续。 |
| [657](657-two-margins.md) · [658](658-last-prefix.md) · [659](659-joint-variation.md) · [660](660-cone-condition.md) | Joint expansion for finitely many actual tests and the allowed signs of their weight changes. 有限多个实际检验的联合展开和允许的参数变化符号。 |
| [661](661-moving-base.md) · [662](662-joint-stability.md) · [663](663-many-increments.md) · [664](664-distributed-variation.md) | Stability as the original height changes and control of the error as the number of new positions increases. 原表高度改变时的稳定性和新增位置增多时的统一误差。 |
| [665](665-signed-directions.md) · [666](666-uniform-calibration.md) · [667](667-square-difference.md) · [668](668-three-intervals.md) · [669](669-variance-inequality.md) | Signed changes of the direction distribution, calibration with an independent background and the two kernels in the inequality. 方向分布的有符号变化、独立背景的校准和不等式中的两个核。 |
| [670](670-variation-checks.md) | Exact discrete tests and floating-point comparisons for a barrier with one jump. 离散精确核验和单跳障碍的浮点比较。 |

[Code / 代码](../checks/audit_margin_variation.py) · [Output / 记录](../results/margin-variation-audit.txt) · [Replay / 复算](../../REPRODUCE.md). The checks do not certify the limiting arguments. 计算没有认证极限论证。
