# 459–465 · Crossing at different times / 不同时间的越界

[Reduction / 归约](462-window-reduction.md) · [Limit / 极限](463-small-windows.md) · [Example / 例子](465-many-layers.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Write time as $t=-\log p$. A test can contribute to many thresholds. Notes 459–462 assign it a single time window and bound the combined error outside the assigned windows. This part works for arbitrary Gaussian correlations. The error can be made small along sequences with vanishing weighted mean squared correlation, including the diagonal.\
用 $t=-\log p$ 表示时间。一个检验可能在很多门槛上有贡献。第 459–462 篇给每个保留的检验指定一个时间段，统一控制其他时段的误差。这一步允许任意高斯相关。当包含对角的加权平均相关平方趋零时，误差可以任意小。

The remaining events can overlap. For two groups of equal mass at 5%, the separate bounds $1/39$ and $1/40$ add up to more than 5%. Under independence the product correction gives exactly 5% at those bounds. Note 463 controls the correction when each window carries little mass and the groups have independent noise components. This gives an asymptotic bound. The finite problem remains open here.\
保留事件的重叠程度很重要。两组各占一半时，$1/39$ 和 $1/40$ 加起来超过 5%，若独立则扣去两者乘积恰为 5%。第 463 篇在每段总重很小且各组带有独立噪声的条件下控制重叠，得到渐近界。一般有限问题仍未解决。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [459](459-retained-pairs.md) → [460](460-simultaneous-cutoffs.md) | Bound pair correlations and choose cutoffs simultaneously / 成对指数界与截止时间的同时选择 |
| [461](461-count-increments.md) → [462](462-window-reduction.md) | Control increments and reduce to disjoint groups / 控制增量并分成不交的检验组 |
| [463](463-small-windows.md) → [464](464-layer-criterion.md) → [465](465-many-layers.md) | Bound the union probability and test the assumptions / 并集概率、分层判据与模型比较 |
