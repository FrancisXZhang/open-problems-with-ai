[English](README.md)　|　**中文**

# 398–405 · 首次越界

[子集判据](402-shift-overlap.md) · [首次越界](404-crossing-profile.md) · [例子](405-two-populations.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

从 1 开始降低 p 值门槛 $u$。每到一档就数一数有多少个 p 值不超过它，再除以全局零假设下的期望个数 $mu$。只要有一档达到 $1/\alpha$ 就拒绝。

假定检验数趋于无穷，相关矩阵满足第 399 篇条件 (1)，显著性水平趋于区间内部的值。若误报率逼近显著性水平，则可以抽出子列，使下式在非增函数 $b$ 的每个连续点成立。这里 $S$ 是任意趋于无穷且不超过 $\log m$ 的尺度。

$$
 H_t=\frac{\#\{i:p_i\le e^{-t}\}}{m e^{-t}},\qquad
 H_{xS}\xrightarrow{\Pr} b(x),\qquad
 \Pr\left(\sup_{0\le t\le xS}H_t\ge1/\alpha\right)
 \longrightarrow \frac{1-b(x)}{h-b(x)} .
$$

例如在 5% 水平，若 $b(x)=1/2$，则到这一步为止曾经越界的概率必须趋于 $1/39$。这只是条件推论。一般猜想仍未解决。

| 笔记 | 推导 |
| --- | --- |
| [398](398-retained-labels.md) → [399](399-subset-gain.md) | 由一批检验限制总体误报率 |
| [400](400-early-counts.md) → [401](401-retained-squares.md) | 推导计数集中性和相关平方的必要条件 |
| [402](402-shift-overlap.md) | 直接用相关矩阵检查判据 |
| [403](403-prefix-equivalence.md) → [404](404-crossing-profile.md) | 定位首次越界，分出更小的子问题 |
| [405](405-two-populations.md) | 在一族奇异矩阵上应用子集判据 |
