# 292–296 · Growing row sums / 逐行平方和可增长

[Statement and proof / 结论与证明](296-growing-rows.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial result, pending review / 局部草稿，待独立复核**

For $e=10^{-6}$ and sufficiently large $m$, the draft proposes the usual two-sided Gaussian Simes bound under
$$
 \max_i\sum_{j\ne i}\rho_{ij}^2\le m^e,\qquad 0<\alpha\le 1-m^{-e}.
$$
Correlations may have either sign, the matrix may be singular, and the number of near copies per test can grow. The starting dimension is unknown. Even reaching 5% in this formula requires $\log m>51\,000$.

这组草稿允许每行相关平方和与接近重合的检验数同时增长。水平上限逐渐接近 1。仅使上式覆盖 5% 就需要 $\log m>51\,000$，证明所需的维数起点还未知。一般猜想尚未解决。

| Notes / 笔记 | Main step / 关键步骤 |
| --- | --- |
| [292](292-grid-tail.md) | Bound the probability of a large successful set. 控制大集合过线概率。 |
| [293](293-isolated-grid.md) | Merge isolated groups at a random threshold. 在随机门槛下合并孤立组。 |
| [294](294-moving-partner.md) | Vary one Gaussian residual while holding outside values fixed. 固定外部投影，改变一个伙伴的残差。 |
| [295](295-two-layers.md) | Use pairwise comparisons for more distant tests. 对较远的检验使用两项比较。 |
| [296](296-growing-rows.md) | Combine the bounds and characterize equality. 合并并给出等号条件。 |

[Notes 73–74](../051-100/73-energy-clusters.md) already cover fixed levels for sufficiently large dimensions under a fixed row bound. [Note 78](../051-100/78-energy-growth.md) permits growth with a fixed cap on near copies. 第 73–74 篇已处理固定行上界时的固定水平。第 78 篇还要求每项极近邻居数有固定上界。
