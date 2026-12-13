# 288–291 · Beyond polynomial growth / 超过固定多项式的维数

[Statement and proof / 结论与证明](291-growing-degree.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial result, pending review / 局部草稿，待独立复核**

Suppose each row has $\sum_{j\ne i}\rho_{ij}^2\le H$ for a fixed $H$. For sufficiently large $m$, the draft gives the two-sided Gaussian Simes inequality throughout
$$
 0<\alpha\le(\log m)^{-20\,000\,000}.
$$
This upper endpoint eventually exceeds $m^{-\gamma}$ for every fixed $\gamma>0$. The exponent is large and the starting dimension is unknown. The bound gives no guarantee at a fixed 5% level.

若每行非对角相关平方和有固定上界，草稿把可覆盖的显著性水平上限从维数的负幂推到对数的负幂。这个上限仍趋于零，指数很大，维数起点未知。一般猜想尚未解决。

**Scope of the comparison / 比较范围**　The change of rate is relative to [Note 287](../283-287/). For equal weights and fixed $H$, [Notes 73–74](../051-100/73-energy-clusters.md) already address any fixed level below one for sufficiently large $m$. See also [Note 296](../292-296/).\
这里的增长率只和第 287 篇比较。等权且行平方和有固定上界时，第 73–74 篇的另一条路线已覆盖充分大维数下的固定 5%。

[Note 291](291-growing-degree.md) also allows a growing number of large correlations per row, subject to its explicit counting condition. Singular matrices and repeated directions are allowed. 第 291 篇另给出允许每行较大相关数增长的条件，允许奇异和完全重复的检验。

| Notes / 笔记 | Main step / 关键步骤 |
| --- | --- |
| [288](288-weak-tuples.md) | Count subsets with weak pairwise correlations. 计数彼此弱相关的下标集。 |
| [289](289-strong-neighbors.md) | Use separate bounds for three correlation ranges. 对三个相关范围分别估计。 |
| [290](290-order-crossings.md) | Follow the ordering as one projection changes. 用排序变化控制单次替换的误差。 |
| [291](291-growing-degree.md) | Merge isolated groups and recover the original weights. 合并孤立组并还原原始权重。 |

For comparison, [Note 287](../283-287/) keeps the correlation threshold fixed. [Note 267](../262-267/) imposes no row condition and covers a smaller range of dimensions. 第 287 篇使用固定的相关门槛。第 267 篇在较小的维数范围内允许任意相关。
