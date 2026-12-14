# 448–458 · Several correlation scales / 多种相关强度

[Bound / 上界](448-variable-neighbours.md) · [Sampling / 抽样](457-random-retention.md) · [Example / 模型](458-group-counts.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Two tests may move together in the tail even as their correlation tends to zero. Note 448 varies the correlation threshold with the p value under inspection. Note 453 bounds the combined score of the tests that are costly to move. The estimate still has a positive error and conditions on the distribution of correlations.\
两个检验的相关系数即使趋于零，在极端位置仍有可能一起过线。第 448 篇让相关门槛随正在检查的 p 值变化。第 453 篇估计移动代价大的项合在一起占多少分。上界仍有正误差，对相关系数的分布仍有限制。

Note 457 samples tests independently and checks one crossing. Combining the two arguments gives a strict bound for a specified model with any number of large groups. The starting size is unknown.\
第 457 篇独立抽取检验，只需保留一次越界。在第 458 篇的具体模型中，两种方法合用时允许大组数任意变化，并在规模充分大时得到严格余量。起始规模未知。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [448](448-variable-neighbours.md) → [449](449-median-schedule.md) → [450](450-simultaneous-pairs.md) | Set deadlines and count simultaneous crossings / 分项指定截止时间，估计两批同时过线的得分 |
| [451](451-relative-kernel.md) → [452](452-uniform-scores.md) → [453](453-charge-selection.md) | Bound the change in the remaining scores / 控制移动给后续得分带来的变化 |
| [454](454-transfer-bound.md) → [455](455-variable-gap.md) → [456](456-three-scales.md) | Combine intervals and prove a strict example / 合并各段并给出严格例子 |
| [457](457-random-retention.md) → [458](458-group-counts.md) | Preserve a crossing by random sampling / 抽样保留一次越界 |
