# 935　Unequal negative correlations at 5% / 5% 水平下的不等负相关

2026-12-15 · Proof draft awaiting independent review / 证明草稿，待独立复核

[Theorem / 命题](933-mixed-negative.md) · [Larger groups / 更大的组](934-larger-neighbors.md) · [Script / 程序](../checks/check_unequal_window.py) · [Output / 记录](../results/unequal-window-checks.txt)

For an arbitrary finite number of independent Gaussian triples, suppose that after sign changes **all three correlations in each triple are at most $-1/3$**. They can be different. Positive semidefiniteness then forces all three to be at least $-7/9$. The draft allows singular triples, arbitrary positive weights summing to one, and every $0<\alpha\le0.05$.\
对任意有限个相互独立的高斯三元组，假设每组经调号后**三条相关都不大于 $-1/3$**，允许三条互不相同。半正定性自动保证三条都不小于 $-7/9$。草稿允许奇异三元组、和为 1 的任意正权重以及所有 $0<\alpha\le0.05$。

$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{i\in A}2\Phi(-|Z_i|)
           \le \alpha\sum_{i\in A}w_i\right)\le\alpha .
$$

[933](933-mixed-negative.md) also allows a mixture with independent single tests, arbitrary pairs, and two further classes of triples. A singular example with three distinct correlations is\
[933](933-mixed-negative.md) 还允许混合独立单项、任意二元组和另两类三元组。下面是三条相关互不相等的奇异例子
$$
          -\frac13,\qquad -\frac23,\qquad -\frac{2\sqrt{10}-2}{9}.
$$

## Proof outline / 证明提要

[930](930-one-edge.md) treats each ordered pair separately. [931](931-unequal-window.md) uses the regression residual to bound a conditional probability even when the covariance is close to singular. [932](932-general-exterior.md) controls how often the required threshold comparison can fail. Averaging both directions from a given test gives a positive margin.\
[930](930-one-edge.md) 分别处理每个有序对。[931](931-unequal-window.md) 利用回归残差，即使接近奇异也能控制条件概率。[932](932-general-exterior.md) 控制所需门槛比较失效的频率。对同一个起点的两条有向边取平均后得到正余量。

For equal negative correlations, [927](../924-929/927-singular-endpoint.md) covers the wider level range up to 10%. The present proof still leaves gaps for unequal triples such as $(-1/5,-2/5,-1/2)$ and for general Gaussian dependence.\
当组内三条负相关相等时，[927](../924-929/927-singular-endpoint.md) 覆盖至 10%。本篇对 $(-1/5,-2/5,-1/2)$ 这样的不等相关三元组以及一般高斯相关结构仍有缺口。
