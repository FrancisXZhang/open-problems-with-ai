# 567–572 · Three tests and the last three ranks / 三项检验与最后三档

[English proof](proof.md) · [三项证明](567-three-overlap.md) · [任意项数的三档证明](570-last-three.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial results, pending independent review / 局部结论，待独立复核**

For equally weighted two-sided Gaussian tests with arbitrary correlations, including singular matrices, the draft gives two different bounds.\
对等权双侧高斯检验，允许任意相关和奇异矩阵。这两项结论的范围不同。

| Tests / 项数 | Levels / 水平 | Event with probability at most $\alpha$ / 概率不超过 $\alpha$ 的事件 |
| --- | --- | --- |
| $m=3$ | $0.9\le\alpha<1$ | Any Simes crossing / 任意一档越线 |
| $m\ge4$ | $0<1-\alpha\le1/(4096m^4)$ | At least one of ranks $m-2,m-1,m$ crosses / 最后三档至少一档越线 |

At three tests the first result complements the [draft for levels up to 5%](../559-566/). The [middle interval](../573-576/) joins the two ranges. With four tests the second result omits the smallest p-value crossing $\alpha/4$ on its own. For example, at $m=4$ the stated interval begins at $1-1/1048576$. The general conjecture remains open here.\
三项结论与[不超过 5% 的证明草稿](../559-566/)相互补充，[中段证明](../573-576/)衔接这两个区间。四项时第二条漏掉最小 p 值独自越过 $\alpha/4$ 的情形，且起点高达 $1-1/1048576$。一般猜想仍未解决。

| Note / 笔记 | Key step / 关键步骤 |
| --- | --- |
| [567](567-three-overlap.md) | A lower bound from overlapping central intervals / 用中心区间重叠给出接受概率下界 |
| [568](568-three-separated.md) | Reduction to the sum of three squared correlations / 化为三条边的平方和 |
| [569](569-three-coincident.md) | Disagreement within a nearly identical pair / 利用接近重合的两项偶尔出现的分歧 |
| [570](570-last-three.md) | One observation inside the central interval / 先固定一个未越线的坐标 |
| [571](571-last-groups.md) | Counting overlaps of representative events / 代表事件的重叠 |
| [572](572-last-pairs.md) | The case of two pairs / 两对同时接近重合 |

For comparison see the earlier [asymptotic three-direction argument](../051-100/54-three-high.md) allowing unequal weights, the [two-rank comparison](../553-558/553-joint-tail.md) for every level, and a separate [public working paper](https://github.com/Yolanda101/gaussian-simes-research) that lists a common upper interval for all trivariate covariances. No claim of priority is made.\
可对照先前允许不等权的三方向渐近推导、全水平的两档比较，以及另一公开工作稿所列的三维共同高水平区间。本稿不主张首创性。
