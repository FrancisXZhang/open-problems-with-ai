# 1045　Three regimes near level one / 显著性水平接近 1 时的三个区间

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](1043-sharp-transition.md) · [Example / 例子](1044-transition-checks.md) · [Code / 核验程序](../checks/check_critical_kernel.py) · [Output / 输出](../results/critical-kernel-checks.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved.**\
**一般双侧高斯 Simes 猜想仍未解决。**

How close can the rejection probability get to the nominal level after accounting for the amount of correlation? The draft answers this asymptotically for two classes of correlation matrices and a restricted range of growth rates.\
把相关程度考虑进去后，拒绝概率究竟能有多接近显著性水平？草稿对两类相关矩阵、在受限的增长速度下，给出归一化余量的最佳渐近系数。

Set $\alpha=1-c_0m^{-\xi}$ and $H_m=H_0m^\theta$, with $c_0>0$, $H_0\ge1$. Both exponents are fixed. The restriction is strong.\
令 $\alpha=1-c_0m^{-\xi}$，$H_m=H_0m^\theta$，其中 $c_0>0$、$H_0\ge1$。两个指数都固定，增长速度限制很强。

$$
                  \xi>0,\quad \theta\ge0,\quad \theta+6\xi<1/200.
$$

Use one row constraint at a time. The correlation matrix may be singular and correlations may have either sign.\
每次只选下列一种行约束。允许相关矩阵奇异，相关可正可负。

| Constraint / 约束 | Parameter / 参数 |
| --- | --- |
| $\max_i\sum_{j\ne i}\rho_{ij}^2\le H_m$ · Row sum of squares / 逐行平方和 | $A=c_0H_0$ |
| $\max_i\#\{j\ne i:\rho_{ij}\ne0\}\le H_m$ · Maximum degree / 最大度 | $A=c_0H_0/2$ |

Let $F$ be the equal-weight two-sided Gaussian Simes rejection probability. Write $t=\alpha/m$, $z_t=\Phi^{-1}(1-t/2)$ and $V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}$. Over matrices satisfying the chosen constraint, the claimed limit is\
记 $F$ 为等权双侧高斯 Simes 拒绝概率，令 $t=\alpha/m$，$z_t=\Phi^{-1}(1-t/2)$，$V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}$。在满足所选行约束的矩阵中，草稿得到

$$
 \lim_{m\to\infty}\inf_{R:\ V>0}
       \frac{(1-\alpha)(\alpha-F)}{t^2 z_t^2 V}
 =
 \begin{cases}
     4\log2\,(1-\theta-\xi),&\xi<\theta,\\
     \min\{(1-2\xi)\mathcal K(A),\,4(1-3\xi)\},&\xi=\theta,\\
     4(1-2\xi-\theta),&\xi>\theta.
 \end{cases}
$$

The [function $\mathcal K$](1041-critical-kernel.md) decreases continuously from 4 to $4\log2$. Two constructions compete on the middle line. One places repeated tests on a weakly correlated pair, the other places them among the independent outside variables. [Note 1044](1044-transition-checks.md) verifies that the preferred construction can differ between the two row constraints.\
[函数 $\mathcal K$](1041-critical-kernel.md)从 4 连续严格递减到 $4\log2$。中间一行需要比较两个构造。一个将副本放在弱相关的一对变量上，另一个将副本放在独立的外围变量上。[第 1044 篇](1044-transition-checks.md)核验了一个具体例子，两种约束下占优的构造不同。

| Notes / 笔记 | Role / 作用 |
| --- | --- |
| [1035–1039](../1035-1039/1039-joint-guide.md) | The earlier proof covered the first regime / 先前的匹配证明覆盖第一段 |
| [1040](1040-critical-laws.md) · [1041](1041-critical-kernel.md) | Obtain the limiting laws and the integral on the boundary / 求出极限分布和临界线上的积分 |
| [1042](1042-critical-transfer.md) · [1043](1043-sharp-transition.md) | Transfer the lower bound and match it by finite Gaussian constructions / 转回实际高斯门槛并构造匹配上界 |
| [1044](1044-transition-checks.md) | Enclose the crossover by integration and an independent series / 用积分和级数分别包围分界点 |

The [qualitative inequality](../297-300/300-row-tradeoff.md) was already available for this growth range. The contribution here is the sharp asymptotic coefficient. There is no numerical starting dimension or proof for arbitrary correlation matrices.\
此前的[定性不等式](../297-300/300-row-tradeoff.md)已覆盖这一增长范围。这里进一步确定最佳渐近系数。没有给出数值化的维数起点，也没有得到无行约束的一般证明。
