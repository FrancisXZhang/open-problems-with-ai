# 846　Dependent pairs and arbitrary weights / 组间相关的成对检验与任意权重

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Paired model / 成对模型](845-shared-contrasts.md) · [Weak correlations / 弱相关](844-log-weights.md) · [Code / 核验程序](../checks/audit_shared_contrasts.py) · [Output / 记录](../results/shared-contrasts-audit.txt)

The drafts give two sufficient conditions for every $0<\alpha<1$. The general two-sided Gaussian Simes problem remains open here. The numerical constants are conservative.\
这组草稿给出两个适用于所有显著性水平的充分条件。一般双侧高斯 Simes 猜想在此仍未解决。常数很保守。

For positive weights summing to 1, let $F$ be the probability that some nonempty set $S$ satisfies $2\Phi(-|Z_i|)\le\alpha\sum_{j\in S} w_j$ for all $i\in S$. Equal weights give the usual test.\
给定和为 1 的正权重，若有非空集合使其中每个双侧 p 值都不超过显著性水平乘以该集合总权重，就拒绝。$F$ 为拒绝概率。等权时即原问题。

## A singular family / 一个奇异矩阵族

Take $m=2N$, $N\ge2$, equal weights and $N+1$ independent standard normals $U_1,\ldots,U_N,V$. Form the pairs\
取 $m=2N$、$N\ge2$，全表等权。用 $N+1$ 个独立标准正态变量组成以下各对检验，
$$
 Z_{j,\pm}=\sqrt{1-s^2}U_j\pm sV,\qquad
 s=2^{-25}/m^2 .
$$
All pairs share the same $V$. Every off-diagonal correlation is nonzero, the matrix has rank $N+1$, and some triangles have negative correlation product. [845](845-shared-contrasts.md) gives $F<\alpha$ and covers arbitrary dependence among the contrast variables $V_j$ in place of the common $V$. It also gives conditions for unequal weights and weakly correlated centers.\
全部组共享同一个 $V$。任意两项都相关，矩阵秩为 $N+1$，有些三角形的相关乘积为负。[845](845-shared-contrasts.md) 给出 $F<\alpha$。还可用任意相关的 $V_j$ 代替同一个 $V$，并有不等权和中心弱相关的版本。

The proof compares a pair with the two choices of a single representative, averaging the resulting rejection probabilities in proportion to the original weights. [837](837-pair-decision.md) and [838](838-private-variance.md) bound the two signs of the difference. [839](839-two-test-gain.md) and [840](840-pair-isolation.md) cover very small levels. [841](841-all-level-merge.md) combines them. It requires a positive lower bound on the conditional variance of the standardized sum and a Simes bound after deleting the pair.\
将两项权重合并到其中一项，有两种选择。证明把两种拒绝率按原权重取平均，与合并前直接比较。[837](837-pair-decision.md) 和 [838](838-private-variance.md) 分别估计差的两个符号，[839](839-two-test-gain.md) 和 [840](840-pair-isolation.md) 处理极小水平。[841](841-all-level-merge.md) 合并两段。需要标准化的和保有正的条件方差，还需要删除这对后的 Simes 界。

## Weak correlations with unequal weights / 不等权的弱相关条件

For any finite number of tests with correlation matrix $R$, [844](844-log-weights.md) gives the implication\
对于任意有限项数和相关矩阵 $R$，[844](844-log-weights.md) 给出
$$
 \sum_{i\ne j} R_{ij}^2\log(e/w_i)\log(e/w_j)\le 2^{-80}
 \quad\Longrightarrow\quad F\le\alpha .
$$
The inequality is strict if any correlation is nonzero. This criterion applies to the representatives in the paired model. For small levels, [842](842-weighted-pair.md) bounds the contribution from each pair, while [843](843-three-derivatives.md) controls terms involving at least three coordinates by differentiating in just three masses. Larger levels use [87](../051-100/87-regression-simes.md).\
存在非零相关时严格成立。这个判据适用于前述成对模型中每组选一项后的代表表。小水平下，[842](842-weighted-pair.md) 给出每对贡献的下界，[843](843-three-derivatives.md) 只对三个质量求导，控制涉及至少三个位置的项。较大水平使用 [87](../051-100/87-regression-simes.md)。

The exact checks cover 43,610 decisions, 8,960 random maps, six signed integrals on finite grids and 216 even multigraphs. They verify finite identities and selected constants. The continuous probability estimates require analytic review.\
精确核验覆盖 43,610 组拒绝决定、8,960 张随机映射、六个有限网格上的有符号积分和 216 张各顶点度数为偶数的多重图。它们检查有限恒等式和部分常数。连续概率估计仍需解析审查。
