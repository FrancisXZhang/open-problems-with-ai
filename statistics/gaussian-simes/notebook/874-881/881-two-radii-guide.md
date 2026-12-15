# 881　Two operator norms / 两种算子范数

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Statement / 命题](880-two-radii.md) · [Checks / 核验](../checks/audit_disjoint_moments.py) · [Output / 记录](../results/disjoint-moments-audit.txt)

**The general two-sided Gaussian Simes problem remains unresolved here.** These bounds describe a small neighborhood of independence. They cover all positive weights, arbitrary signs and all levels. The constants are extremely small.\
**一般双侧高斯 Simes 问题仍未解决。** 以下是在独立性附近得到的界，适用于所有正权重、任意相关符号和全部水平。常数极小。

## What changes with dimension / 维数怎样影响条件

Let $A=R-I$ and $B_{ij}=|A_{ij}|$. Write $u=(m+1)^{-1/2}$ and $H=1+\tfrac12\log(m+1)$. Each row gives a sufficient condition for the rejection probability to be at most $\alpha$ for every $0<\alpha<1$ in the [weighted test](880-two-radii.md).\
令 $A=R-I$，$B_{ij}=|A_{ij}|$，$u=(m+1)^{-1/2}$，$H=1+\tfrac12\log(m+1)$。下表任一行均足以保证[加权检验](880-two-radii.md)在全部水平的拒绝概率至多为 $\alpha$。

| Matrix / 矩阵 | Upper bound on its operator norm / 算子范数上限 |
| --- | --- |
| $A$ | $\max\{2^{-237}u,\ 2^{-297}\sqrt u/H^4\}$ |
| $B$ | $\max\{2^{-238}\sqrt u,\ 2^{-297}/H^4\}$ |

The second row permits an inverse power of a logarithm. It uses the norm after taking entrywise absolute values. That norm can be much larger because the signs can no longer cancel. [880](880-two-radii.md) gives refinements when the weights or the level are known. The earlier [bound](../869-873/872-uniform-weights.md) on the first norm was $2^{-227}u^3$. The new bounds decay more slowly, though the numerical constants can make the earlier result stronger in smaller dimensions.\
第二行中有一项只按对数的负四次方收紧。它要求先对每个矩阵元素取绝对值，正负号无法抵消，所测的范数可能大很多。[880](880-two-radii.md) 另给出了已知权重或水平时的条件。第一行范数[之前的界](../869-873/872-uniform-weights.md)为 $2^{-227}u^3$。新界随维数增加而收紧得较慢，受数值常数影响，较小维数下旧界可能更好。

## Two counting arguments / 两处计数

- [874](874-double-path.md) and [875](875-stronger-star.md) keep the full increase of a random threshold. Two deletion paths contribute a factor equal to the number of ways to split a single path in two.\
  [874](874-double-path.md) 与 [875](875-stronger-star.md) 保留随机门槛的完整增量。两条删除路径拼成一条后，每种切分都贡献一次。
- [876](876-scaled-remainder.md) uses random principal submatrices. [877](877-circuit-remainder.md) uses closed walks with two marked edges.\
  [876](876-scaled-remainder.md) 使用随机主子阵。[877](877-circuit-remainder.md) 使用带两条标记边的闭路。
- [878](878-disjoint-moments.md) counts disjoint paths to several distinct targets. Its exact integral allows a common scale adapted to the total Hermite degree. [879](879-log-remainder.md) applies it to both estimates.\
  [878](878-disjoint-moments.md) 同时计数通向多个不同终点的互不相交路径。精确积分允许按 Hermite 总次数选择共同尺度。[879](879-log-remainder.md) 将这个尺度用于上述两种估计。

The finite tests compare 17 double path identities over 7,670 cells, 1,100 mixed moments over 61,776 maps, 20,015 edge markings and 56 trace bounds. They do not certify the analytic argument.\
有限核验包括 7,670 个网格单元上的 17 个双路径恒等式、61,776 张映射上的 1,100 个联合矩、20,015 种边标记以及 56 个迹不等式。解析论证仍需单独复核。
