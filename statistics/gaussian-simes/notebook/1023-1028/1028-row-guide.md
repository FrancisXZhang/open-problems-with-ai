# 1028　Sharp margins for dense correlation matrices / 稠密相关矩阵的最佳渐近余量

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](1026-sharp-rows.md) · [Finite checks / 有限维核验](1027-row-checks.md) · [Code / 程序](../checks/check_row_power.py) · [Output / 记录](../results/row-power-checks.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved.**\
**一般双侧高斯 Simes 猜想仍未解决。**

Each test may be correlated with every other test. Fix $p,H>0$ and impose a row bound on the absolute correlations raised to the power $p$. The correlation matrix may be singular, with either sign of correlation.\
每项可以与其余所有项都有非零相关。固定 $p,H>0$，把每行非对角相关绝对值的 $p$ 次幂加起来，要求总和不超过 $H$。允许奇异矩阵与任意相关符号。

$$
                 \max_i\sum_{j\ne i}|\rho_{ij}|^p\le H .
$$

Fix $0<\alpha<1$ and let $F$ denote the rejection probability of the equal-weight two-sided Gaussian Simes test. Set\
固定 $0<\alpha<1$。记等权双侧高斯 Simes 检验的拒绝概率为 $F$，并令

$$
 t=\alpha/m,\qquad a=\Phi^{-1}(1-t/2),\qquad
 V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

[Note 1026](1026-sharp-rows.md) derives the limiting smallest normalized gap over matrices satisfying the row bound, using a [one-dimensional integral](../1016-1022/1016-marked-exterior.md).\
[第 1026 篇](1026-sharp-rows.md)给出满足上述行约束的矩阵中，归一化余量下确界的极限。右侧只须计算一个[一维积分](../1016-1022/1016-marked-exterior.md)。

$$
 \lim_{m\to\infty}\inf_{R:\,V>0}
       \frac{\alpha-F}{t^2 a^2 V}=K_\alpha(h,h),\qquad
 h=\begin{cases}
        \lceil H\rceil, &0<p\le4,\\
        \lfloor H\rfloor+1, &p>4.
    \end{cases}
$$

**Why four?** When $H$ is an integer, $H+1$ exact copies exhaust the row bound. Adding independent noise of amplitude $s$ frees an amount of order $s^2$. This permits a new correlation $r$ of order $s^{2/p}$. Its squared contribution can dominate the cost of separating the copies, of order $s$, precisely when $p>4$. The lower bound checks this competition for arbitrary matrices.\
**为什么是四次幂？** 当 $H$ 是整数，$H+1$ 个完全相同的副本就把每行的额度用完了。加入幅度为 $s$ 的独立噪声，能腾出 $s^2$ 量级的额度，容许 $s^{2/p}$ 量级的新相关。新相关的平方要比拆开副本所付的 $s$ 量级代价占优势，恰好需要 $p>4$。下界论证对所有满足行约束的矩阵检查了这两项的影响。

At $H=1$ and 5%, the two limits are about 2.93838 and 2.92888. [Finite examples](1027-row-checks.md) show slow convergence. The argument does not give a starting dimension. It builds on the [earlier qualitative result](../297-300/300-row-tradeoff.md) and the [bounded-degree coefficient](../1016-1022/1022-sharp-guide.md).\
取 $H=1$、水平 5%，两侧极限分别约为 2.93838 和 2.92888。[有限维例子](1027-row-checks.md)显示收敛很慢。证明没有给出维数起点，使用了[早期的定性结论](../297-300/300-row-tradeoff.md)和[有界度的系数分析](../1016-1022/1022-sharp-guide.md)。

| Note / 笔记 | Step / 步骤 |
| --- | --- |
| [1023](1023-row-reduction.md) | Keep the two-test contributions in the interpolation estimates / 在协方差插值估计中保留二项余量 |
| [1024](1024-row-exterior.md) | Compare all relevant threshold decisions with independent representatives / 逐个门槛比较真实外部与独立代表 |
| [1025](1025-row-budget.md) | Control the cost of groups exhausting the row bound / 控制用满行额度的组所造成的误差 |
| [1026](1026-sharp-rows.md) · [1027](1027-row-checks.md) | Match the bound on both sides of the fourth power and check finite examples / 在四次幂分界两侧分别逼近下界，核查有限维例子 |
