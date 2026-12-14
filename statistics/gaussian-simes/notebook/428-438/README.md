# 428–438 · Unequal weights / 权重相差很大的检验

[Bound / 上界](428-weight-clocks.md) · [Near copies / 近似重复](437-cluster-times.md) · [Example / 算例](438-distinct-groups.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Suppose the largest test weight tends to zero. If the tests can be split into a fixed number of sets with vanishing maximum absolute correlation inside each set, the upper bound on the relative excess tends to zero at all levels. The smallest weight may shrink arbitrarily fast, and the sets may depend on one another.\
如果最大权重趋零，并能将检验分成固定数目的子集，每个子集内不同项的最大绝对相关趋零，那么误报率的最大相对超出量趋零。允许最小权重任意快地缩小，不限制子集之间的相关。

[Note 437](437-cluster-times.md) lets a group of nearly identical tests share a cutoff determined by its total weight. [Note 438](438-distinct-groups.md) obtains a strict gap for a positive definite example with mixed signs. The general bound still has a positive error.\
第 437 篇用组总重确定一组近似重复检验的结束时间。第 438 篇给出了一个正负相关混合的正定例子，在远离 0 和 1 的固定水平区间内有严格余量。一般上界仍有正误差。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [428](428-weight-clocks.md) → [429](429-moving-set.md) → [430](430-frozen-scores.md) | Estimate the cost of removing tests and control the remaining counts / 删除检验的误差与剩余计数 |
| [431](431-last-window.md) → [432](432-reverse-step.md) → [433](433-weight-bound.md) | Replace the last test in each interval in reverse order, then sum the probabilities / 倒序替换每段的末次检验，再正序计算概率 |
| [434](434-weight-applications.md) → [435](435-weight-necessity.md) → [436](436-many-scales.md) | Allow a large weight and derive a necessary condition for approaching equality / 允许一项大权重，推导逼近等号的必要条件 |
| [437](437-cluster-times.md) → [438](438-distinct-groups.md) | Keep the individual p values of nearly identical tests / 保留相似检验各自的真实 p 值 |
