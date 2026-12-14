# 390–397 · Relative error / 相对误差

[Uniform bound / 一致上界](397-uniform-correlation.md) · [More general criterion / 相关分布条件](394-uniform-ratio.md) · [Strict bound / 严格上界](395-strict-ratio.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Let $F_R(\alpha)$ be the probability of a two-sided Gaussian Simes rejection under the global null. [Note 397](397-uniform-correlation.md) gives the following bound with a single absolute constant for all finite $m\ge2$, all correlation matrices and all levels.\
记 $F_R(\alpha)$ 为所有原假设成立时双侧高斯 Simes 检验的拒绝概率。第 397 篇推导的常数与检验数、相关矩阵和显著性水平都无关。

$$
 \sup_{0<\alpha<1}\frac{F_R(\alpha)}{\alpha}
 \le 1+C\left(\max_{i\ne j}|R_{ij}|\right)^{1/9}.
$$

The excess tends to zero as the largest absolute correlation between distinct tests tends to zero. The bound still allows a positive excess. The constant has no practical numerical value here.\
当最大非对角绝对相关趋零时，可能超出的比例也趋零。这个估计仍允许正误差，常数未数值化。一般猜想尚未解决。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [390](390-count-energy.md) → [391](391-log-gradient.md) | Integrate squared gradients over all thresholds / 在所有门槛上积分梯度平方 |
| [392](392-rotation.md) → [393](393-moving-noise.md) | Rotate the Gaussian input and bound first crossings / 旋转高斯输入，控制首次过线 |
| [394](394-uniform-ratio.md) | Allow some large correlations by counting pairs / 通过数出相关对容许部分大相关 |
| [395](395-strict-ratio.md) → [396](396-correlation-scale.md) | Obtain a strict bound on fixed level intervals under extra assumptions / 加上相关分布条件，在固定水平区间得到严格界 |
| [397](397-uniform-correlation.md) | Compare with independence on the shorter interval / 较短区间上直接与独立模型比较 |
