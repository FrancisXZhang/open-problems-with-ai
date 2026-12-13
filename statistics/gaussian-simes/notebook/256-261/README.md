# 256–261 · Local weight / 邻域总权重

[中文证明](261-local-mass.md) · [Main draft / 主稿](../250-fourteen-fifteenths.md) · [Checks / 复算](../../REPRODUCE.md)

**Draft for sufficiently small $\alpha$ / 小水平证明草稿**　The cutoff is unknown. Independent review is pending. The general problem remains open here.\
尚无显式水平起点。证明待独立复核，一般猜想仍未解决。

For each test, add up the weights of all tests whose absolute correlation with it is at least $\sqrt{1-10^{-8}}$. Include the test itself. For positive weights summing to one, [Note 261](261-local-mass.md) proposes the following sufficient condition.\
对每一项，把与它几乎完全相关的项的权重相加，计入自身。各项权重为正，合计为 1。第 261 篇提出以下充分条件。

$$
\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}}w_j\ge\alpha^{14/15}
\quad\Longrightarrow\quad
\Pr\left(\exists J\ne\varnothing:\max_{i\in J}p_i\le\alpha\sum_{j\in J}w_j\right)\le\alpha .
$$

For equal weights, each neighborhood must contain at least $\lceil m\alpha^{14/15}\rceil$ tests. This includes [Revision 4](../250-fourteen-fifteenths.md) and permits arbitrarily large finite groups of distinct tests. See [the positive definite example](261-local-mass.md).\
等权时每个邻域要有至少 $\lceil m\alpha^{14/15}\rceil$ 项。第四版覆盖的情形自动满足。第 261 篇还给出项数可任意增加的正定例子。

| Notes / 笔记 | Step / 步骤 |
| --- | --- |
| [256](256-trimmed-radius.md) | Bound the loss within one group using the total weight of large deviations. 用偏移较大的成员总权重估计单组余量。 |
| [257](257-neighborhood-groups.md) · [258](258-neighborhood-count.md) | Derive the groups near equality and count pairs of representatives. 从接近等号的条件推出分组，再对代表计数。 |
| [259](259-neighborhood-overlap.md) · [260](260-neighborhood-cost.md) | Separate overlaps from rejections that need members of other groups. 区分重复计算和必须跨组才能发生的拒绝。 |
| [261](261-local-mass.md) | Put the estimates together and characterize equality. 合并估计，给出等号条件。 |

With Python 3 and Z3, run `python3 -B replay.py --neighborhood` from the [project directory](../../). These three checks cover selected steps.\
在项目目录执行上面的命令可核对部分常数、有限样本和实代数不等式。完整的概率证明仍需人工复核。
