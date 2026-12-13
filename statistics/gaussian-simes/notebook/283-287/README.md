# 283–287 · Singular and nearly repeated tests / 奇异与近乎重复的检验

[Main draft / 主要结论](287-row-only.md) · [Unequal groups / 不等组重](284-singular-components.md) · [Checks / 复算](../../REPRODUCE.md)

**Small levels, pending review / 小水平草稿，待独立复核**

[Note 287](287-row-only.md) considers $m$ equally weighted tests for any fixed $L,H_0\ge1$. Its proposed bound requires
$$
 m\le\alpha^{-L},\qquad
 \sum_{j\ne i:\ |\rho_{ij}|\ge\delta}\rho_{ij}^2\le H_0\quad\text{for each }i .
$$
The threshold $\delta>0$ and the level cutoff depend on $L,H_0$. Correlations below the threshold may occur in every entry. Tests can coincide, nearly coincide or have exact linear dependencies. The general problem remains open here.

对等权检验，第 287 篇只对每行较大相关的平方和加以限制。阈值 $\delta$ 由证明选择，可能极小。允许完全重合、任意接近重合及任意秩亏。$\alpha$ 必须充分小，没有显式起点。一般猜想尚未解决。

## Why singularity matters / 为什么要处理奇异性

With $X,Y$ independent standard normal variables, the three projections
$$
 X,\qquad (4X+3Y)/5,\qquad (4X-3Y)/5
$$
have correlations $4/5,4/5,7/25$. No two directions coincide, yet the three-variable correlation matrix is singular. [Note 283](283-connected-without-inverses.md) explains how two different sets of coefficients give the same optimal tilt.

这三个检验只依赖两个独立变量。任何两项都不重合，三项矩阵却不可逆。第 283 篇利用改变一次拒绝结果所需的窄区间，避免对奇异子阵求逆。

| Notes / 笔记 | Role / 用途 |
| --- | --- |
| [283](283-connected-without-inverses.md) · [284](284-singular-components.md) | Allow singular submatrices under pairwise separation and weight conditions. 在两两分离及权重条件下允许子阵奇异。 |
| [285](285-small-blocks.md) | Bound the probability saved within a group. 估计组内余量。 |
| [286](286-block-crossings.md) | Control changes in other groups as directions move. 控制移动投影时的跨组误差。 |
| [287](287-row-only.md) | Remove pairwise separation for equal or nearly equal weights. 等权或权重接近时去掉两两分离条件。 |

For less balanced weights, [Note 282](../277-282/) uses an additional eigenvalue condition. 复制比例更悬殊时，第 282 篇提供另一组需要子阵谱下界的条件。
