# 797　All levels on correlation trees / 树形相关的全水平判据

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Forests / 森林](795-forest-all-levels.md) · [Chains / 链](796-tridiagonal.md) · [Stars / 星形](791-all-level-groups.md) · [Code / 程序](../checks/audit_bridge_edges.py) · [Log / 记录](../results/bridge-edges-audit.txt)

## Statements / 结论

Take standard Gaussian marginals $Z_i$ with correlation matrix $R$. Write $p_i=2\Phi(-|Z_i|)$. Give the tests positive weights $w_i$ summing to one. Draw an edge between distinct tests if their correlation is nonzero.\
取联合高斯向量，各边际为标准正态，相关矩阵为 $R$。记双侧 p 值为 $p_i=2\Phi(-|Z_i|)$。检验权重 $w_i$ 为正且和为 1。两个不同检验的相关系数非零时连一条边。

Each row is a sufficient condition in the draft for every finite number of tests, every choice of weights and every $0<\alpha<1$.\
下表每一行都是草稿中的一条充分条件。任意有限项数、任意上述权重和所有 $0<\alpha<1$ 都适用。

$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}p_i
                      \le\alpha\sum_{i\in S}w_i\right)\le\alpha .
$$

| Correlation graph / 相关图 | Sufficient condition / 充分条件 |
| --- | --- |
| [Forest / 无环图](795-forest-all-levels.md) | $\max_i\sum_{j\ne i}\lvert R_{ij}\rvert\le1/4$ |
| [Chain / 链](796-tridiagonal.md) | $R$ tridiagonal and $\lvert R_{i,i+1}\rvert\le2/11$ / 三对角且相邻相关绝对值至多 $2/11$ |
| [Star / 星形](791-all-level-groups.md) | $\sum_i\lvert r_i\rvert\le1/2$ for correlations $r_i$ with the center / 与中心的相关绝对值和至多 $1/2$ |

One can choose a different row for each connected component. In a star all tests except the center are mutually independent. [Note 791](791-all-level-groups.md) gives a less restrictive criterion as well. All conditions are on the correlation matrix itself. They may be checked after combining identical p-values and adding their weights. Equality under the displayed conditions holds precisely when the remaining variables are independent.\
不同连通分量可以用不同的行。星形组删除中心后其余检验相互独立。[第 791 篇](791-all-level-groups.md)还给出一个更宽的星形判据。这些条件直接看相关矩阵。允许先把相同的 p 值合并并将权重相加。满足表中条件时，恰在合并后完全独立的情况下取等号。

## Proof route / 证明路线

1. [790](790-weighted-boundary.md) revisits the [directed boundary formula](../051-100/79-boundary-shares.md). Fixing the largest eligible set at one threshold leaves a decreasing weight at the other threshold. / 在一个门槛处固定最大可选集，保留另一个门槛产生的递减权重。
2. [788](788-shifted-kernel.md)–[789](789-truncated-shift.md) compare two Gaussian densities averaged over random shifts. This proves the [star criterion](791-all-level-groups.md). / 比较随机平移后两个高斯密度的平均值，得到星形判据。
3. [792](792-kernel-signs.md)–[793](793-conditional-coordinates.md) bound the negative part of each kernel conditionally on the opposite side of an edge. / 给定边的一侧，控制另一侧核函数的负部。
4. [794](794-bridge-edge.md) splits a bridge into two sides and estimates the product of the two signed kernels. [795](795-forest-all-levels.md)–[796](796-tridiagonal.md) verify the regression bounds for forests and chains. / 把桥边两侧的核函数相乘，估计乘积的负部，再为无环图和链验证回归系数界。

The finite checks use rational arithmetic. They include 20,000 threshold grids and all 1,441 labelled trees on two to six vertices with one assignment of correlations per tree. The kernel samples use interval bounds for Gaussian exponentials. The code does not certify the proof for all inputs.\
有限核验使用有理数运算，覆盖 20,000 组门槛网格样本，以及 2 到 6 个顶点的全部 1,441 棵带标号树，每棵树按固定规则分配一组相关系数。核函数样本采用高斯指数函数的区间界。这些检查不能代替对一般输入的解析证明。

The argument relies on splitting a bridge. A triangle has no bridge even when its correlations are tiny. The general Gaussian Simes question remains open in this project.\
推导依赖桥边的两侧分解。一个三角形即使三条相关都极小，也没有桥边。项目中一般双侧高斯 Simes 问题仍未解决。
