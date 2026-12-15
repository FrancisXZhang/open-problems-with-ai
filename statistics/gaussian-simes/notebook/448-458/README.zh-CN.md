[English](README.md)　|　**中文**

# 448–458 · 多种相关强度

[上界](448-variable-neighbours.md) · [抽样](457-random-retention.md) · [模型](458-group-counts.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

两个检验的相关系数即使趋于零，在极端位置仍有可能一起过线。第 448 篇让相关门槛随正在检查的 p 值变化。第 453 篇估计移动代价大的项合在一起占多少分。上界仍有正误差，对相关系数的分布仍有限制。

第 457 篇独立抽取检验，只需保留一次越界。在第 458 篇的具体模型中，两种方法合用时允许大组数任意变化，并在规模充分大时得到严格余量。起始规模未知。

| 笔记 | 推导 |
| --- | --- |
| [448](448-variable-neighbours.md) → [449](449-median-schedule.md) → [450](450-simultaneous-pairs.md) | 分项指定截止时间，估计两批同时过线的得分 |
| [451](451-relative-kernel.md) → [452](452-uniform-scores.md) → [453](453-charge-selection.md) | 控制移动给后续得分带来的变化 |
| [454](454-transfer-bound.md) → [455](455-variable-gap.md) → [456](456-three-scales.md) | 合并各段并给出严格例子 |
| [457](457-random-retention.md) → [458](458-group-counts.md) | 抽样保留一次越界 |
