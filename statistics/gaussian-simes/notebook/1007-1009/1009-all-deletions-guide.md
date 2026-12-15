# 1009　Every deletion can lower the probability / 删去任何一项都可能降低概率

2026-12-15 · Proof draft and interval certificate, independent review pending / 证明草稿及区间证书，待独立复核

[Symmetric family / 对称构造](1007-symmetric-deletion.md) · [5% example / 5% 例子](1008-all-deletions.md) · [Code / 程序](../checks/check_all_deletions.py) · [Output / 记录](../results/all-deletions-checks.txt)

**The general Simes conjecture is still unresolved.** This example rules out a suggested way of proving it by induction.\
**一般 Simes 猜想仍未解决。** 这个例子排除的是一条候选归纳证明路线。

Write $F_m$ for the two-sided Gaussian Simes rejection probability. Let $F_{-i}$ be the same probability after deleting test $i$ and sharing the same total level equally among the remaining tests. [The preceding example](../1004-1006/1006-deletion-guide.md) rules out a bound by the average over deletions. Could one pick the best deletion using the correlation matrix?\
记 $F_m$ 为双侧高斯 Simes 拒绝概率。删去第 $i$ 项，保持总显著性水平不变并重新等分权重，记新概率为 $F_{-i}$。[前一组例子](../1004-1006/1006-deletion-guide.md)排除了平均删项上界。如果利用相关矩阵挑选最好的一项删去，是否可以得到上界？

[Note 1008](1008-all-deletions.md) constructs a positive definite $512\times512$ correlation matrix with strictly positive off-diagonal entries. At the 5% level,\
[第 1008 篇](1008-all-deletions.md)构造了一个 $512\times512$ 的正定相关矩阵，全部非对角元都严格为正。在 5% 水平下，

$$
            \boxed{\ \max_{1\le i\le512} F_{-i}+10^{-23}<F_{512}<0.05.\ }
$$

Even the largest probability after a deletion is too small to upper-bound the original one. Both sides satisfy Simes strictly. The claim concerns the probabilities for fixed tests, with the matrix available when choosing a deletion. It does not study data-dependent testing rules.\
删项后最大的拒绝概率仍小于原概率。两边都严格满足 Simes 不等式。这里比较的是固定检验规则下的概率，允许根据矩阵选择删去哪一项。未研究观察样本后临时改变检验规则的情形。

[Note 11](../001-050/11-dimension.md) already ruled out this induction for eight tests at high levels, including a certificate at 90%. The present construction addresses the 5% level and levels approaching zero.\
[第 11 篇](../001-050/11-dimension.md)已用八项在较高水平否定这类归纳，其中包括 90% 水平的证书。这次的构造处理 5% 以及趋于零的水平。

## How the sign was checked / 如何确认符号

* [1007](1007-symmetric-deletion.md) uses independent Gaussian pairs with two copies of each coordinate. Symmetry makes all deletions equivalent. An analytic calculation gives a reversal for every fixed multiple of four starting at 16, at sufficiently small levels.\
  [1007](1007-symmetric-deletion.md) 使用独立高斯二元组，每个坐标取两个副本。由对称性，所有删项等价。解析计算表明，对从 16 起任意固定的四的倍数，充分小水平下都会反向。
* [1008](1008-all-deletions.md) computes the joint law of the selected sets at two thresholds. Integer counts, interval arithmetic and an analytic remainder bound certify the sign. Adding common and independent noise makes the matrix positive definite.\
  [1008](1008-all-deletions.md) 计算两道门槛下入选集合的联合分布。整数计数、区间算术及解析余项界共同确定符号。再加入共同噪声和独立噪声，使矩阵正定。

The difference is deliberately tiny. The point of the example is the strict sign. The [program](../checks/check_all_deletions.py) avoids rounding the nearly singular matrix to ordinary floating point.\
例子中的概率差极小，数学上关键的是严格符号。[程序](../checks/check_all_deletions.py)避免将接近奇异的矩阵舍入为普通浮点数。
