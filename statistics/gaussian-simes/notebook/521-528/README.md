# 521–528 · Random representatives under arbitrary correlations / 任意相关下的随机代表

[Theorem / 命题](521-unrestricted-comparison.md) · [Endpoint / 系数端点](527-coefficient-one.md) · [All levels / 全部水平](528-separated-reduction.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial proof draft, pending independent review / 局部证明草稿，待独立复核**

Fix the number of groups, a positive lower bound for each group’s weight and a closed interval of levels inside $(0,1)$. In each group independently draw one representative in proportion to the member weights. Assign it the whole group weight. Let $F$ be the original rejection probability, $\bar F$ the average after this replacement and $2D$ the probability that two independent draws disagree on the **same data**.\
固定组数、组重的正下界及 $(0,1)$ 内的显著性水平闭区间。各组独立按权重抽一项代表全组。$F$ 是原表误报率，$\bar F$ 是代表表的平均误报率，$2D$ 是同一份数据上独立抽两张表得到不同决定的概率。

For each fixed $0<\eta<1$, if the largest within-group distance $\sqrt{1-\rho_{il}^2}$ is sufficiently small, Note 521 gives\
当组内最大距离充分小时，对任意预先固定的 $0<\eta<1$，第 521 篇给出

$$
 F+(1-\eta)D\le\bar F .
$$

The distance cutoff is unknown. The Gaussian variables may have arbitrary correlations, including singular dependence. [Note 527](527-coefficient-one.md) rules out setting $\eta=0$, even at 5%. This concerns the stronger comparison. The original Simes question remains open here.\
距离门槛尚未数值化。允许任意正负相关和奇异阵。即使在 5% 水平，第 527 篇也排除了直接令 $\eta=0$ 的加强式。原 Simes 猜想仍未解决。

[522](522-marginal-scale.md) and [523](523-localize-pair.md) select a pair of tables. [524](524-forward-count.md) tracks how much weight stays below the rejection thresholds as the data move. [525](525-inverse-count.md) controls how many choices can lead to the same point. [526](526-change-variables.md) combines the two counts. [528](528-separated-reduction.md) allows merging whole groups first to use one sampling distribution for every level.\
第 522 至 523 篇选出两张表，第 524 篇跟踪回退时保留的权重，第 525 篇反向限制同一点的重复计数，第 526 篇完成换元。第 528 篇允许先合并整组，用同一种抽样分布覆盖全部水平。
