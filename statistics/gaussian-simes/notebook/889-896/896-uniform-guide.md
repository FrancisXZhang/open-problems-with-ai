# 896　One explicit radius for all positive weights / 全部正权重共用的显式半径

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Theorem / 命题](895-uniform-signed.md) · [Checks / 核验程序](../checks/audit_three_colors.py) · [Output / 记录](../results/three-colors-audit.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved here.** The draft gives one sufficient condition close to independence. The same numerical constant works for every finite dimension, all positive weights and all levels. It is extremely small.\
**一般双侧高斯 Simes 猜想仍未解决。** 这份草稿给出独立性附近的一个充分条件。任意有限维数、全部正权重与全部水平共用同一个数值常数。这个常数极小。

## Statement / 陈述

Let $Z\sim N_m(0,R)$ with unit marginal variances, $p_i=2\Phi(-|Z_i|)$, and $w_i>0$ with $\sum_iw_i=1$. For $0<\alpha<1$, write\
设 $Z$ 为边际方差均为 1 的中心高斯向量，相关矩阵为 $R$。双侧 p 值为 $p_i=2\Phi(-|Z_i|)$，正权重之和为 1。对 $0<\alpha<1$ 记
$$
 F=\Pr\{\exists S\ne\varnothing,
           \forall i\in S,\ p_i\le\alpha\sum_{j\in S}w_j\}.
$$
Equal weights give the usual Simes rejection event. The draft in [895](895-uniform-signed.md) gives\
等权时即通常的 Simes 拒绝事件。[895](895-uniform-signed.md) 给出
$$
 \boxed{\qquad \|R-I\|_{\rm op}\le2^{-615}
        \quad\Longrightarrow\quad F\le\alpha .\qquad}
$$

Under this condition equality holds exactly at independence. The norm is the largest absolute deviation of an eigenvalue of $R$ from 1. Mixed signs are allowed. Identical tests, including sign reversals, may be combined by adding their weights before checking the condition. General singular correlation matrices and unrestricted dependence are outside the result.\
在此条件下，恰好独立时取等号。左侧是 $R$ 的特征值与 1 的最大绝对差，允许混合符号。相同或翻号的检验可合并并相加权重，再检查条件。结论未覆盖一般奇异相关矩阵或任意相关结构。

For equal weights, [106](../101-141/106-uniform-all-levels.md) already gave an existence argument uniform in dimension and level. For arbitrary positive weights, the previous [explicit radius](../882-888/887-uniform-error.md) still decreased with dimension. Earlier bounds may be numerically larger at a given dimension.\
等权情形中，[106](../101-141/106-uniform-all-levels.md) 已有不依赖维数和水平的存在性论证。对于任意正权重，上一份[显式半径](../882-888/887-uniform-error.md)仍随维数缩小。在给定维数下，先前的界可能更宽。

## What the proof compares / 证明比较的两个量

Sort the weights in decreasing order. For each index keep only its correlations with earlier indices. Each resulting model is a star. Let $T$ be the sum of the margins $\alpha-F_h$ over these stars. Write $\epsilon=\|R-I\|_{\rm op}$ and let $Q$ be the nonnegative weighted sum of squared correlations in [895, equation (2)](895-uniform-signed.md).\
按权重从大到小排序。对每个位置仅保留它与更早位置的相关，得到一个星形模型。令 $T$ 为这些星形的余量 $\alpha-F_h$ 之和，$\epsilon=\|R-I\|_{\rm op}$，$Q$ 为 [895 式 (2)](895-uniform-signed.md) 中的非负加权相关平方和。证明的两条界为
$$
 T\ge2^{-193}(1-\alpha)Q,\qquad
 |(\alpha-F)-T|\le2^{421}(1-\alpha)\epsilon Q .
$$
The radius makes the second bound at most half the first. Both use the same weights even if a single weight is arbitrarily small.\
上述半径使右边的误差上界至多为左边余量下界的一半。即使某个权重任意小，两条界也使用相同的权重因子。

- [889](889-three-colors.md) divides the tests into three groups using two nested thresholds. [890](890-selected-tail.md) compares moments after selecting specific indices. [891](891-star-exception.md) bounds the cost of large Gaussian shifts. [892](892-star-uniform.md) obtains a star margin for every assignment of weights.\
  [889](889-three-colors.md) 用两个嵌套门槛把检验分成三组。[890](890-selected-tail.md) 比较指定标号入选后的矩。[891](891-star-exception.md) 控制高斯偏移过大的代价。[892](892-star-uniform.md) 对星形模型给出适用于所有权重的下界。
- [893](893-cycle-scale.md) uses cycles in a random mapping to set the common scale. [894](894-common-scale.md) applies it to the [signed expansion](../882-888/888-signed-guide.md). [895](895-uniform-signed.md) combines the estimates.\
  [893](893-cycle-scale.md) 用随机映射中的环选出共同尺度。[894](894-common-scale.md) 把它用于[带符号展开](../882-888/888-signed-guide.md)。[895](895-uniform-signed.md) 合并两条估计。

## Scope of the checks / 核验范围

The finite checks enumerate 104,890 threshold cells and 16,018 colored maps. They also compare moments and test 40 cases involving negative powers. The Gaussian estimates and the passage to arbitrary dimension need independent review. No claim of priority is made.\
有限核验枚举 104,890 个门槛网格单元与 16,018 张染色映射，另检查矩公式及 40 个涉及负幂的情形。高斯估计及任意维数的解析论证仍待独立复核。未主张首创性。
