[English](README.md)　|　**中文**

# 256–261 · 邻域总权重

[中文证明](261-local-mass.md) · [主稿](../250-fourteen-fifteenths.md) · [复算](../../REPRODUCE.zh-CN.md)

**小水平证明草稿**　尚无显式水平起点。证明待独立复核，一般猜想仍未解决。

对每一项，把与它几乎完全相关的项的权重相加，计入自身。各项权重为正，合计为 1。第 261 篇提出以下充分条件。

$$
\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}}w_j\ge\alpha^{14/15}
\quad\Longrightarrow\quad
\Pr\left(\exists J\ne\varnothing:\max_{i\in J}p_i\le\alpha\sum_{j\in J}w_j\right)\le\alpha .
$$

等权时每个邻域要有至少 $\lceil m\alpha^{14/15}\rceil$ 项。第四版覆盖的情形自动满足。第 261 篇还给出项数可任意增加的正定例子。

| 笔记 | 步骤 |
| --- | --- |
| [256](256-trimmed-radius.md) | 用偏移较大的成员总权重估计单组余量。 |
| [257](257-neighborhood-groups.md) · [258](258-neighborhood-count.md) | 从接近等号的条件推出分组，再对代表计数。 |
| [259](259-neighborhood-overlap.md) · [260](260-neighborhood-cost.md) | 区分重复计算和必须跨组才能发生的拒绝。 |
| [261](261-local-mass.md) | 合并估计，给出等号条件。 |

在项目目录执行上面的命令可核对部分常数、有限样本和实代数不等式。完整的概率证明仍需人工复核。
