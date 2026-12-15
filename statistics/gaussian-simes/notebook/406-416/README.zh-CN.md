[English](README.md)　|　**中文**

# 406–416 · 多组高斯检验

[结论](406-block-transition.md) · [积分公式](414-block-formula.md) · [算例](415-nonmonotone.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

增大正相关会怎样改变误报率？第 415 篇给出一个先升后降的例子。这个现象与 Simes 猜想相容。

取 $J$ 组，每组 $J$ 项，组内相关为 $1/2$，组间相关为 $\kappa/\log(J^2)$。下表为名义水平 5% 时的极限值，有限维数的起点未知。

| $\kappa$ | 极限误报率 |
| --- | --- |
| $0$ | $2.5000\%$ |
| $1$ | $\approx 2.5199\%$ |
| $2$ | $\approx 2.4469\%$ |

![极限误报率](block-transition.svg)

一般的分组结论允许组大小不等、奇异矩阵及组间正负相关，仍要求第 406 篇式 (1) 的矩阵条件和远离 0、1 的显著性水平。全体相关矩阵的猜想尚未解决。

| 笔记 | 推导 |
| --- | --- |
| [406](406-block-transition.md) → [407](407-trimmed-groups.md) → [408](408-pair-path.md) | 截断极端组均值，比较各门槛上的计数 |
| [409](409-finite-mesh.md) → [410](410-block-deficit.md) | 控制所有排名，推导逼近等号的必要条件 |
| [411](411-poisson-thinning.md) | 组间相关的缩放平方平均趋零时计算极限 |
| [412](412-spectral-truncation.md) → [413](413-projected-counts.md) → [414](414-block-formula.md) | 保留主要高斯分量并对它们积分 |
| [415](415-nonmonotone.md) → [416](416-explicit-loss.md) | 计算例子中的唯一峰值，给出更一般的渐近余量 |
