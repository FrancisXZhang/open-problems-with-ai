# 1006　Why averaging over deletions fails / 平均删项为何失效

2026-12-15 · Proof draft and interval checks, independent review pending / 证明草稿及区间核验，待独立复核

[Analytic family / 解析例子](1004-deletion-identity.md) · [5% certificate / 5% 证书](1005-deletion-certificate.md) · [Code / 程序](../checks/check_deletion_average.py) · [Output / 记录](../results/deletion-average-checks.txt)

**The original Simes conjecture remains unresolved.** These examples satisfy it strictly. They rule out one possible induction argument.\
**原 Simes 猜想仍未解决。** 这些例子都严格满足原不等式。它们排除了一种可能的归纳证明方法。

Let $F_m$ be the rejection probability with $m$ equally weighted two-sided Gaussian tests. Delete the $i$-th test and redistribute the same total level equally among the others. Denote the new probability by $F_{-i}$. If $F_m$ were always at most the average of the $F_{-i}$, induction would settle the conjecture.\
令 $F_m$ 为 $m$ 项等权双侧高斯检验的拒绝概率。删去第 $i$ 项，保持总显著性水平不变，重新均分权重。记新概率为 $F_{-i}$。如果 $F_m$ 总不超过这些低维概率的平均值，便能按项数归纳证明原猜想。

[Note 1005](1005-deletion-certificate.md) gives a positive definite example with every off-diagonal correlation strictly positive. With $m=1024$ and $\alpha=0.05$ it satisfies\
[第 1005 篇](1005-deletion-certificate.md)给出一个正定且所有非对角相关严格为正的例子。在 $m=1024,\ \alpha=0.05$ 时，

$$
            \frac1m\sum_i F_{-i}+2.4\times10^{-15}<F_m<0.05.
$$

Start with two copies each of a correlated pair and many copies of an independent third coordinate. An explicit perturbation removes exact duplicates. [Note 1004](1004-deletion-identity.md) also derives the reversal for each fixed $m\ge16$ at sufficiently small levels. For $m=16$ the sign reduces to $3^{12}>2^{19}$.\
构造从一对相关变量和一个独立的第三变量出发，前两者各复制两次，第三者复制多次，再用显式扰动消除完全重复。[第 1004 篇](1004-deletion-identity.md)还给出解析证明，对每个固定 $m\ge16$，水平充分小时会出现反向比较。在 $m=16$ 时判断符号只需 $3^{12}>2^{19}$。

The interval check uses both a three-variable identity and direct sorting on a finite grid. They share the same bivariate Gaussian bounds. The failure also rules out any fixed distribution over the deleted index that is independent of the correlation matrix. [Note 1009](../1007-1009/1009-all-deletions-guide.md) also rules out an upper bound using the best single deletion.\
区间核验分别使用三变量恒等式和有限格上的直接排序，两种方法共用同一套二元高斯概率界。这个例子也排除了预先固定、与相关矩阵无关的删项概率分布。[第 1009 篇](../1007-1009/1009-all-deletions-guide.md)进一步排除了按矩阵挑选最佳单个删项的上界。
