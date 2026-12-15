# 873　All levels and arbitrary weights / 全部水平与任意权重

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Statement / 命题](872-uniform-weights.md) · [Checks / 核验程序](../checks/audit_normalized_threshold.py) · [Output / 记录](../results/normalized-threshold-audit.txt)

**The general two-sided Gaussian Simes conjecture remains open here.** The draft gives an explicit neighborhood of independence. For each fixed number of tests the same neighborhood works for every positive weight vector and every level. Its radius is extremely small.\
**一般双侧高斯 Simes 猜想仍未解决。** 草稿给出独立性附近的一个显式范围。固定项数后，同一个范围适用于全部正权重和所有显著性水平。半径极小。

## Statement / 陈述

Take a centered Gaussian vector with correlation matrix $R$ and unit variances. Set $p_i=2\Phi(-|Z_i|)$ and let $w_i>0$ sum to 1. Let $F$ be the probability that some nonempty set $S$ has $p_i\le\alpha\sum_{j\in S}w_j$ for every member. Equal weights give the original test.\
设中心高斯向量的相关矩阵为 $R$，边际方差为 1。双侧 p 值为 $p_i=2\Phi(-|Z_i|)$，正权重和为 1。若某个非空集合中每项的 p 值都不超过显著性水平乘以该集合总权重，就拒绝。用 $F$ 表示拒绝概率，等权即原问题。

Write $v=\sum_i w_i^2$. The draft in [872](872-uniform-weights.md) gives\
令 $v=\sum_i w_i^2$。[872](872-uniform-weights.md) 中的充分条件和结论为
$$
 \|R-I\|_{\rm op}\le
 2^{-227}\left((1-\alpha)^2+\alpha^2 v\right)^{3/2}
 \quad\Longrightarrow\quad
 \alpha-F\ge 2^{-16}(1-\alpha)\alpha^{33/16}
      \sum_{i\ne j}R_{ij}^2 (w_iw_j)^{17/16}.
$$

The norm is the largest absolute deviation of an eigenvalue from 1. The following smaller radii can be used without knowing the level in advance.\
左端范数是各特征值偏离 1 的最大绝对值。下面的半径无需预先指定显著性水平。

| Available information / 已知量 | Sufficient radius / 充分半径 |
| --- | --- |
| Number of tests $m$ / 只知道检验数 | $2^{-227}(m+1)^{-3/2}$ |
| Squared weights $v$ / 知道权重平方和 | $2^{-227}(v/(1+v))^{3/2}$ |
| Some weight is at least $1/2$ / 有一项权重至少为一半 | $2^{-227}5^{-3/2}$ |

The first row makes the existence result in [44](../001-050/44-unscaled-all.md) quantitative. It still depends on $m$. For equal weights [106](../101-141/106-uniform-all-levels.md) has a separate existence argument independent of $m$. At a fixed upper level below 1, [867](../862-868/867-spectral-radius.md) gives another explicit radius independent of both $m$ and the weights.\
第一行将 [44](../001-050/44-unscaled-all.md) 的存在性结论数值化，半径仍随 $m$ 缩小。等权时 [106](../101-141/106-uniform-all-levels.md) 另有不依赖 $m$ 的存在性论证。若预先指定小于 1 的水平上限，[867](../862-868/867-spectral-radius.md) 另给出不依赖项数和权重的显式范围。

## Where the factor comes from / 为什么出现这个因子

The earlier [star reduction](../853-861/858-star-reduction.md) replaces a general matrix with a sum of contributions from models that each keep one central test connected to earlier tests. The error bound there deteriorates as $\alpha$ approaches 1.\
先前的[星形归约](../853-861/858-star-reduction.md)把一般矩阵的贡献分解成多个模型之和，每个模型只保留一个中心与排在它前面的检验之间的相关。原有误差界在水平趋近 1 时变差。

- [869](869-distinct-paths.md) uses the fact that a path cannot repeat an index. It also estimates the unused mass after a random threshold has been reached.\
  [869](869-distinct-paths.md) 利用路径不能重复经过同一标号的性质，并估计达到随机门槛后剩余的质量。
- [870](870-normalized-integral.md) cancels a factor in an ordered integral. [871](871-normalized-star.md) keeps the matching factor in the star margin. Both sides now contain $1-\alpha$.\
  [870](870-normalized-integral.md) 在有序积分中先约去一个因子。[871](871-normalized-star.md) 在星形余量中保留相同的因子。误差和余量都带有一次 $1-\alpha$。
- [872](872-uniform-weights.md) compares the bounds and minimizes a quadratic in $\alpha$.\
  [872](872-uniform-weights.md) 比较两个界，再对关于 $\alpha$ 的二次式求最小值。

The exact tests cover 120 path integrals, 118,908 grid cells in the complementary recursion and 13,128 comparisons of Jacobian factors, including a slack of $10^{-40}$. They check finite identities and selected bounds. The analytic argument still needs independent review.\
精确核验包括 120 个路径积分、互补门槛递推的 118,908 个网格单元及 13,128 次 Jacobian 因子比较，含剩余质量为 $10^{-40}$ 的情形。它们检查有限恒等式与部分界。解析证明仍须独立审查。
