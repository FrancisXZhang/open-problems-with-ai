# 954　A bound of 0.0001 between triples / 等权三元组之间的万分之一谱界

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Result / 结论](953-equal-comparison.md) · [Examples / 例子](../942-948/947-dense-singular.md) · [Code / 核验](../checks/check_equal_spectrum.py) · [Log / 记录](../results/equal-spectrum-checks.txt)

Let $m=3N$ be the number of equally weighted two-sided Gaussian tests. Within each triple, all three correlations must lie in $[-0.5,-0.2]$ after possible sign changes. Correlations **between** triples may have either sign. Keep only the within-triple blocks of $R$ to form $R_0$. Let $P$ be the positive semidefinite square root of $R_0$.\
将 $m=3N$ 个等权双侧高斯检验分为三元组。经坐标调号后，每组内三条相关分别在 $[-0.5,-0.2]$ 内。**组间**相关可以有正有负。只保留 $R$ 的组内对角块得到 $R_0$，令 $P$ 为 $R_0$ 的半正定平方根。

For every $0<\alpha\le0.05$, a sufficient condition is\
对每个 $0<\alpha\le0.05$，以下为充分条件
$$
 \left\|P^\dagger(R-R_0)P^\dagger\right\|_{\rm op}\le10^{-4}
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le\alpha-\frac{4}{3125}\alpha^{91/50}N^{-41/50}.
$$
Here $P^\dagger$ is the Moore–Penrose inverse. The norm applies to the full normalized matrix. The group count is unrestricted. All triples can be singular. [946](../942-948/946-correlated-triples.md) gives separate conditions for unequal weights and mixtures.\
这里 $P^\dagger$ 为 Moore–Penrose 广义逆。万分之一限制的是完整归一化矩阵的算子范数。组数不限，允许所有组都奇异。[946](../942-948/946-correlated-triples.md) 另给出了不等权和混合组的条件。

## How to verify / 如何核对

[949](949-equal-block-cost.md) strengthens the reference margin and the moment estimate for the selected mass. [950](950-chaos-moment.md) collects the Hermite polynomials of a given degree that involve the same groups. [951](951-low-support.md) handles two groups and the triangle term directly. [952](952-high-support.md) bounds the remaining series. [953](953-equal-comparison.md) compares all four error terms with the margin.\
[949](949-equal-block-cost.md) 收紧独立组的余量和入选质量的矩估计。[950](950-chaos-moment.md) 将涉及同一批组的同次 Hermite 多项式合起来估计。[951](951-low-support.md) 直接处理两组和三角形首项。[952](952-high-support.md) 控制剩余级数。[953](953-equal-comparison.md) 比较四项误差与余量。

The bound improves the earlier equal-weight condition $2^{-36}$. It remains a small perturbation result. The general two-sided Gaussian Simes conjecture is unresolved here.\
此界放宽了原来的等权条件 $2^{-36}$。它仍限于组间小扰动。这里尚未解决一般双侧高斯 Simes 猜想。
