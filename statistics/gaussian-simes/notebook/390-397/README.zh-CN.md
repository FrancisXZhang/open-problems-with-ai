[English](README.md)　|　**中文**

# 390–397 · 相对误差

[一致上界](397-uniform-correlation.md) · [相关分布条件](394-uniform-ratio.md) · [严格上界](395-strict-ratio.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

记 $F_R(\alpha)$ 为所有原假设成立时双侧高斯 Simes 检验的拒绝概率。第 397 篇推导的常数与检验数、相关矩阵和显著性水平都无关。

$$
 \sup_{0<\alpha<1}\frac{F_R(\alpha)}{\alpha}
 \le 1+C\left(\max_{i\ne j}|R_{ij}|\right)^{1/9}.
$$

当最大非对角绝对相关趋零时，可能超出的比例也趋零。这个估计仍允许正误差，常数未数值化。一般猜想尚未解决。

| 笔记 | 推导 |
| --- | --- |
| [390](390-count-energy.md) → [391](391-log-gradient.md) | 在所有门槛上积分梯度平方 |
| [392](392-rotation.md) → [393](393-moving-noise.md) | 旋转高斯输入，控制首次过线 |
| [394](394-uniform-ratio.md) | 通过数出相关对容许部分大相关 |
| [395](395-strict-ratio.md) → [396](396-correlation-scale.md) | 加上相关分布条件，在固定水平区间得到严格界 |
| [397](397-uniform-correlation.md) | 较短区间上直接与独立模型比较 |
