[English](README.md)　|　**中文**

# 283–287 · 奇异与近乎重复的检验

[主要结论](287-row-only.md) · [不等组重](284-singular-components.md) · [复算](../../REPRODUCE.zh-CN.md)

**小水平草稿，待独立复核**

$$
 m\le\alpha^{-L},\qquad
 \sum_{j\ne i:\ |\rho_{ij}|\ge\delta}\rho_{ij}^2\le H_0\quad\forall\,i .
$$

对等权检验，第 287 篇只对每行较大相关的平方和加以限制。阈值 $\delta$ 由证明选择，可能极小。允许完全重合、任意接近重合及任意秩亏。$\alpha$ 必须充分小，没有显式起点。一般猜想尚未解决。

## 为什么要处理奇异性

$$
 X,\qquad (4X+3Y)/5,\qquad (4X-3Y)/5
$$

这三个检验只依赖两个独立变量。任何两项都不重合，三项矩阵却不可逆。第 283 篇利用改变一次拒绝结果所需的窄区间，避免对奇异子阵求逆。

| 笔记 | 用途 |
| --- | --- |
| [283](283-connected-without-inverses.md) · [284](284-singular-components.md) | 在两两分离及权重条件下允许子阵奇异。 |
| [285](285-small-blocks.md) | 估计组内余量。 |
| [286](286-block-crossings.md) | 控制移动投影时的跨组误差。 |
| [287](287-row-only.md) | 等权或权重接近时去掉两两分离条件。 |

复制比例更悬殊时，[第 282 篇](../277-282/README.zh-CN.md)提供另一组需要子阵谱下界的条件。
