# 439–447 · Overlapping neighbourhoods / 重叠的相关邻域

[Bound / 上界](439-neighbour-times.md) · [Three tests / 三项算例](440-median-time.md) · [Example / 模型](447-edge-model.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

How far into the tail must one observation move before it is likely to bring its neighbours across the threshold? Note 440 uses a conditional probability of one half to define a time for each test. A test may have many strongly correlated neighbours and the neighbourhoods may overlap.\
一个观测值要多极端，才有一半的机会带动同向邻项过线？第 440 篇用这个条件概率给每个检验确定检查时间。强相关的邻项可以很多，各项的邻域也可以重叠。

The estimate in Note 439 has a positive error. It requires small mean squared correlation and a restriction on intermediate correlations. Note 447 gives a family with a strict gap for sufficiently large systems. Its starting size is unknown.\
第 439 篇要求相关系数平方的加权平均很小，并对中等相关另有限制。上界仍有正误差。第 447 篇中每个检验涉及两个顶点，得到充分大规模下的严格余量。起始规模未知。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [439](439-neighbour-times.md) → [440](440-median-time.md) → [441](441-future-matrix.md) | Select times and bound early and late contributions / 确定时间并限制过早和过晚的贡献 |
| [442](442-moving-width.md) → [443](443-long-block.md) → [444](444-block-transfer.md) | Compare counts with convex functions over a whole interval / 在整个区间用凸函数控制计数 |
| [445](445-neighbour-bound.md) → [446](446-neighbour-gap.md) → [447](447-edge-model.md) | Sum the bounds and derive a strict example / 合并各段并给出严格例子 |
