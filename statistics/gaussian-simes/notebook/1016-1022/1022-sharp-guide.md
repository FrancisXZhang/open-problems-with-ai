# 1022　Sharp asymptotic margins for bounded degree / 有界度相关图的最佳渐近余量

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](1020-sharp-degree.md) · [Coefficient / 系数](1018-degree-coefficient.md) · [Checks / 核验](1021-sharp-checks.md) · [Code / 程序](../checks/check_sharp_degree.py) · [Output / 输出](../results/sharp-degree-checks.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved.**\
**一般双侧高斯 Simes 猜想仍未解决。**

Fix a level $0<\alpha<1$. Suppose each Gaussian coordinate is correlated with at most $d$ others, with $d\ge1$ fixed. The graph may be connected. Correlations may have either sign and the matrix may be singular. Write $F$ for the probability that the equal-weight Simes test rejects and set\
固定 $0<\alpha<1$。假设每个高斯坐标至多与固定的 $d\ge1$ 个其他坐标有非零相关。图可以连通，相关可正可负，矩阵可以奇异。记等权 Simes 拒绝概率为 $F$，并令

$$
 t=\alpha/m,\qquad a=\Phi^{-1}(1-t/2),\qquad
 V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

The draft gives the exact limiting **smallest normalized gap** over all such correlation matrices. For $h=\lfloor(d+1)/2\rfloor$, the answer uses at most two [one-dimensional integrals](1016-marked-exterior.md).\
这份草稿给出这类矩阵中**归一化余量的下确界**在维数趋于无穷时的精确极限。写 $h=\lfloor(d+1)/2\rfloor$，答案最多需要两个[一维积分](1016-marked-exterior.md)。

$$
 \lim_{m\to\infty}\inf_{R:\,V>0}
        \frac{\alpha-F}{t^2 a^2 V}
 =
 \begin{cases}
 K_\alpha(h,h), & d\text{ odd},\\
 \min\{K_\alpha(h,h),K_\alpha(h,h+1)\}, & d\text{ even}.
 \end{cases}
$$

For example, at 5% with degree at most two, the limit is approximately **2.93838**. It measures how far the rejection probability falls below 5% after normalization. A pair of weakly correlated Gaussian variables, each copied a suitable number of times and supplemented by independent coordinates, approaches the bound.\
例如，5% 水平、最大度至多 2 时，极限约为 **2.93838**。它描述拒绝概率低于 5% 的差距经归一化后的大小。用一对很弱相关的高斯变量，各自取适当份数，再加入独立坐标，就能逼近下界。

The coefficient exceeds $4\log 2/(1-\alpha)$ for each fixed $d$. [Note 1020](1020-sharp-degree.md) includes comparable weights and a uniform lower bound for $0<\alpha\le b<1$ when the smallest test mass is sufficiently small. The starting dimension is unknown. The argument does not allow $d$ to grow arbitrarily with $m$.\
每个固定 $d$ 下，这个系数严格大于 $4\log 2/(1-\alpha)$。[第 1020 篇](1020-sharp-degree.md)还处理权重比有界的情形，并在最小单项质量充分小时给出对 $0<\alpha\le b<1$ 一致的下界。维数起点未知。该论证不允许 $d$ 随 $m$ 任意增长。

| Note / 笔记 | Role / 作用 |
| --- | --- |
| [1003](../996-1003/1003-degree-guide.md) | Earlier expansion by connected sets and coarse quantitative bound / 先前的连通集展开与初步定量界 |
| [1016](1016-marked-exterior.md) | Joint limit of two thresholds for independent external tests / 独立外部的两道门槛联合极限 |
| [1017](1017-mass-comparison.md) · [1018](1018-degree-coefficient.md) | Minimize the integral over external masses and pair sizes / 对外部质量与两组大小最小化积分 |
| [1019](1019-exterior-coupling.md) | Compare the thresholds on a dependent graph with those of independent representatives / 比较依赖图与独立代表的门槛 |
| [1020](1020-sharp-degree.md) · [1021](1021-sharp-checks.md) | Prove the bound, exhibit matching examples and check the constants by series and integration / 证明下界，构造匹配例子，用级数与积分核对常数 |
