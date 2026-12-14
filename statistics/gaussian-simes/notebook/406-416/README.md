# 406–416 · Gaussian groups / 多组高斯检验

[Result / 结论](406-block-transition.md) · [General formula / 积分公式](414-block-formula.md) · [Example / 算例](415-nonmonotone.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Can increasing positive correlations raise the chance of a false alarm? In [one model](415-nonmonotone.md), the limiting probability first rises and then falls. The Simes bound holds in this example.\
增大正相关会怎样改变误报率？第 415 篇给出一个先升后降的例子。这个现象与 Simes 猜想相容。

Take $J$ groups of $J$ tests each, with correlation $1/2$ within each group and $\kappa/\log(J^2)$ between groups. As $J$ grows, the draft gives the following limits at a nominal level of 5%.\
取 $J$ 组，每组 $J$ 项，组内相关为 $1/2$，组间相关为 $\kappa/\log(J^2)$。下表为名义水平 5% 时的极限值，有限维数的起点未知。

| $\kappa$ | Limiting rejection probability / 极限误报率 |
| --- | --- |
| $0$ | $2.5000\%$ |
| $1$ | $\approx 2.5199\%$ |
| $2$ | $\approx 2.4469\%$ |

![Limiting rejection rate / 极限误报率](block-transition.svg)

The wider result allows unequal groups, singular covariance and mixed signs between groups. It requires the bounds in [406 (1)](406-block-transition.md) and levels in a fixed closed interval inside $(0,1)$. The general conjecture remains open here.\
一般的分组结论允许组大小不等、奇异矩阵及组间正负相关，仍要求第 406 篇式 (1) 的矩阵条件和远离 0、1 的显著性水平。全体相关矩阵的猜想尚未解决。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [406](406-block-transition.md) → [407](407-trimmed-groups.md) → [408](408-pair-path.md) | Truncate extreme group averages and compare counts across thresholds / 截断极端组均值，比较各门槛上的计数 |
| [409](409-finite-mesh.md) → [410](410-block-deficit.md) | Bound all ranks and derive a necessary condition for equality in the limit / 控制所有排名，推导逼近等号的必要条件 |
| [411](411-poisson-thinning.md) | Compute the limit when the scaled mean square between groups vanishes / 组间相关的缩放平方平均趋零时计算极限 |
| [412](412-spectral-truncation.md) → [413](413-projected-counts.md) → [414](414-block-formula.md) | Keep the leading Gaussian components and integrate over them / 保留主要高斯分量并对它们积分 |
| [415](415-nonmonotone.md) → [416](416-explicit-loss.md) | Find the unique peak in one family and give an asymptotic bound for the larger class / 计算例子中的唯一峰值，给出更一般的渐近余量 |
