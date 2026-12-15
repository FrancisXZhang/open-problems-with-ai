[English](README.md)　|　**中文**

# 428–438 · 权重相差很大的检验

[上界](428-weight-clocks.md) · [近似重复](437-cluster-times.md) · [算例](438-distinct-groups.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

如果最大权重趋零，并能将检验分成固定数目的子集，每个子集内不同项的最大绝对相关趋零，那么误报率的最大相对超出量趋零。允许最小权重任意快地缩小，不限制子集之间的相关。

第 437 篇用组总重确定一组近似重复检验的结束时间。第 438 篇给出了一个正负相关混合的正定例子，在远离 0 和 1 的固定水平区间内有严格余量。一般上界仍有正误差。

| 笔记 | 推导 |
| --- | --- |
| [428](428-weight-clocks.md) → [429](429-moving-set.md) → [430](430-frozen-scores.md) | 删除检验的误差与剩余计数 |
| [431](431-last-window.md) → [432](432-reverse-step.md) → [433](433-weight-bound.md) | 倒序替换每段的末次检验，再正序计算概率 |
| [434](434-weight-applications.md) → [435](435-weight-necessity.md) → [436](436-many-scales.md) | 允许一项大权重，推导逼近等号的必要条件 |
| [437](437-cluster-times.md) → [438](438-distinct-groups.md) | 保留相似检验各自的真实 p 值 |
