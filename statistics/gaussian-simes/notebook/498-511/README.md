# 498–511 · Nearly repeated tests / 近乎重复的检验

[Theorem / 结论](507-all-levels.md) · [Random selection / 随机代表](510-random-representatives.md) · [Examples / 算例](508-cluster-examples.md) · [Checks / 核验](../../REPRODUCE.md)

**Partial draft, pending independent review / 局部证明草稿，待独立复核**

Take a fixed number of groups. Give each group at least a fixed positive share of the total weight. Let the largest distance $\sqrt{1-\rho_{ik}^2}$ within any group be sufficiently small. There is no bound on the number of tests, the rank of the whole system or the ratio of individual weights. The required distance is unknown.\
固定组数，每组总权重有固定正下界。要求同组任意两项的距离 $\sqrt{1-\rho_{ik}^2}$ 足够小。总项数、整体秩及单项权重比不受限。尚未算出可直接使用的距离上限。

| Setting / 条件 | Claim / 结论 |
| --- | --- |
| Two groups, arbitrary correlations between them / 两组，组间相关任意 | Simes holds for all levels. / 覆盖全部显著性水平。 |
| Any fixed number of groups with sufficiently weak correlations between groups / 任意固定组数，组间绝对相关充分小 | Same conclusion. / 同样覆盖全部水平。 |
| Three groups, arbitrary correlations between them / 三组，组间相关任意 | Simes holds for levels sufficiently close to 1. / 覆盖充分接近 1 的水平。 |
| Some selection of one test per group has a fixed positive lower eigenvalue bound / 存在一种每组选一项的选法，其相关阵有固定正谱下界 | At each level the original rejection probability is at most the average for randomly selected representatives. The bound for the representatives may still be open. / 每个水平下，原误报率不超过按权重随机选代表所得误报率的平均值。代表模型本身仍可能待解。 |

[500](500-cluster-question.md) sets out the hypotheses. [501–502](502-interior.md) compare the original system with its group centers. [503–506](503-central-intervals.md) handle levels tending to 1 by measuring acceptance regions. [509](509-rare-compression.md) and [511](511-small-level-review.md) give a second proof of the small-level step used in [507](507-all-levels.md).\
第 500 篇列出条件。第 501 至 502 篇比较原模型与组中心。第 503 至 506 篇用接受区域处理趋于 1 的水平。第 509 和 511 篇提供第 507 篇中小水平步骤的另一条证明。

[498](498-tail-averaging.md) and [499](499-noise-loss.md) can be read separately. They describe the effect of adding independent noise to infinitely repeated tests, including a first-order loss formula for each fixed finite starting system. The general finite conjecture remains open here.\
第 498 至 499 篇可以独立阅读。它们描述无限次重复时加独立噪声的效果，并给出每张固定有限原表的损失首项。一般有限猜想仍未解决。
