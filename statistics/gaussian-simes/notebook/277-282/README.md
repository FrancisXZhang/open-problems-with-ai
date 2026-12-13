# 277–282 · Repeated tests / 重复检验

[Statement and proof / 结论与证明](282-polynomial-copies.md) · [Checks / 复算](../../REPRODUCE.md) · [Previous bound / 前一版](../268-276/275-overlap-unions.md)

**Draft, pending review / 草稿待复核**

Suppose an experiment has $n$ tests, with some tests repeated. Identical two-sided p-values are merged and their multiplicities become weights. For any fixed $L\ge1$, the draft allows $n\le\alpha^{-L}$ for sufficiently small $\alpha$, with arbitrary multiplicities. The previous argument restricted the largest group relative to the average group.

将完全相同的双侧 p 值合并后，各组人数可以悬殊。例如可取 $L=4$，一半检验共用一个 p 值，另一半各用不同方向。允许检验数量增长得更快，但没有给出可用的显著性水平起点。

Two conditions remain on the merged correlation matrix. Each row must have bounded total squared correlation above a fixed threshold. Every principal submatrix up to a fixed size must have a uniform positive lower eigenvalue bound. The full matrix can be singular. The constants and required size depend on the fixed parameters.

合并后仍要求每行较大相关的平方和有界，且一定规模以内的主子阵有统一的正特征值下界。整个矩阵可以奇异。这个规模可能极大。[一般相关矩阵的草稿](../262-267/267-two-pass.md)仍限于更小的范围。

| Notes / 笔记 | What to check / 复核重点 |
| --- | --- |
| [277](277-insertions.md) · [278](278-moving-boundaries.md) | Bound the number of boundary coordinates and simultaneous solutions. 控制边界坐标和联立门槛解的个数。 |
| [279](279-query-calculus.md) · [280](280-query-derivatives.md) | Include jumps when the selected set changes. 对入选集合变化引起的跳跃求导。 |
| [281](281-query-sums.md) · [282](282-polynomial-copies.md) | Sum over indices, then take limits to include singular matrices. 对下标求和，再用极限处理奇异矩阵。 |

The general conjecture remains open in this project. 本项目尚未得到一般证明或反例。
