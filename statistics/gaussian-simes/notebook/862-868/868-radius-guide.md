# 868　One spectral bound for all positive weights / 一个谱界覆盖所有正权重

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Statement / 命题](867-spectral-radius.md) · [Reduction / 归约](../853-861/858-star-reduction.md) · [Star bound / 星形界](866-star-square-sum.md) · [Checks / 程序](../checks/audit_star_threshold.py) · [Output / 记录](../results/star-threshold-audit.txt)

**The general conjecture remains open here.** The draft treats a neighborhood of independence whose size is independent of both the number of tests and the weights. It shrinks as the level approaches 1.\
**一般猜想仍未解决。** 这份草稿处理独立性附近的情形。范围不依赖检验数或权重，但随显著性水平趋于 1 而缩小。

## Statement / 陈述

Let $Z$ be centered Gaussian with unit variances and correlation matrix $R$. Set $p_i=2\bar\Phi(|Z_i|)$. Choose positive weights summing to 1. Write $F$ for the probability that some nonempty set $S$ satisfies $p_i\le\alpha\sum_{j\in S} w_j$ for every $i\in S$. The usual Simes test uses equal weights.\
设 $Z$ 为中心高斯向量，边际方差为 1，相关阵为 $R$，取双侧 p 值。若某个非空集合内各项 p 值均不超过显著性水平乘以集合总权重，就拒绝。记拒绝概率为 $F$。权重为正且和为 1，等权即原问题。

Fix $0<\alpha_0<1$. [867](867-spectral-radius.md) gives the following implication for every finite number of tests, all such weights and all $0<\alpha\le\alpha_0$.\
固定 $0<\alpha_0<1$。[867](867-spectral-radius.md) 给出的蕴含式对任意有限项数、全部上述权重和所有 $0<\alpha\le\alpha_0$ 同时成立。
$$
 \|R-I\|_{\rm op}\le2^{-199}(1-\alpha_0)^6
 \quad\Longrightarrow\quad
 \alpha-F\ge 2^{-18}(1-\alpha)^3\alpha^{33/16}
               \sum_{i\ne j}R_{ij}^2(w_iw_j)^{17/16}.
$$
The norm is the largest absolute deviation of an eigenvalue from 1. The numerical constant is extremely small. The condition forces positive definiteness but permits dense correlations of both signs, even when absolute row sums grow without bound.\
左端范数是各特征值偏离 1 的最大绝对值。常数极小。条件要求正定，允许稠密的正负相关，绝对行和可以随维数无限增长。

## How the proof fits together / 证明如何衔接

1. Sort the tests by decreasing weight. For each test, keep only the correlations linking it to earlier tests. [858](../853-861/858-star-reduction.md) sums the margins of these star models and bounds the error using [853](../853-861/853-analytic-split.md) through [856](../853-861/856-star-coefficients.md).\
   按权重从大到小排序。对每一项，只保留它与前面各项的相关。[858](../853-861/858-star-reduction.md) 合计这些星形模型的余量，再用 [853](../853-861/853-analytic-split.md) 至 [856](../853-861/856-star-coefficients.md) 控制误差。
2. [862](862-tilted-threshold.md) bounds the change in a random threshold under a Gaussian shift. [863](863-threshold-moments.md) combines that estimate with a seventh moment calculation.\
   [862](862-tilted-threshold.md) 估计正态均值改变时的随机门槛增量。[863](863-threshold-moments.md) 将其与七阶矩计算结合。
3. For an edge of a star, [864](864-two-negative-parts.md) controls both negative contributions. [865](865-star-positive.md) uses a separate event when one outside test can move the threshold abruptly. [866](866-star-square-sum.md) compares the two bounds.\
   对星形中的一条边，[864](864-two-negative-parts.md) 控制两个方向的负部。[865](865-star-positive.md) 对一个外部检验足以使门槛跳升的情形单独取事件。[866](866-star-square-sum.md) 比较正负两侧的界。

The [earlier criterion](../853-861/860-unweighted-rows.md) allows a larger spectral radius when certain absolute row sums are bounded. The [weighted spectral criterion](../853-861/857-signed-spectrum.md) covers every level with one bound depending on the weights.\
[先前判据](../853-861/860-unweighted-rows.md)在部分绝对行和有界时允许较大的谱半径。[加权谱判据](../853-861/857-signed-spectrum.md)对指定权重用同一个界覆盖全部水平。

The new checks cover 16,968 grid cells for the moment recursion, 75,973 marked path selections and 20,592 threshold crossings. They test finite identities and constants. The Gaussian estimates require separate review.\
新增核验覆盖矩递推的 16,968 个网格单元、75,973 组路径标记和 20,592 次门槛跨越。程序只检查有限恒等式与常数。高斯概率估计仍须独立审查。
