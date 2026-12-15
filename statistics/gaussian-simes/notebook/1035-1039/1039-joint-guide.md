# 1039　When the level approaches one / 当显著性水平趋于 1

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](1037-joint-rates.md) · [Sharper estimate / 下界](1036-imbalance-margin.md) · [Checks / 核验](1038-joint-checks.md) · [Code / 程序](../checks/check_joint_rates.py) · [Output / 记录](../results/joint-rates-checks.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved.**\
**一般双侧高斯 Simes 猜想仍未解决。**

The number of tests $m$ grows. Let the level be $\alpha=1-c_0m^{-\xi}$, with $c_0>0$. Bound the off-diagonal sum of squared correlations in each row by $H_0m^\theta$, with $H_0\ge1$. The regime of the matching bounds below is\
让检验数 $m$ 增长，显著水平为 $\alpha=1-c_0m^{-\xi}$，其中 $c_0>0$。每行非对角相关平方和不超过 $H_0m^\theta$，其中 $H_0\ge1$。以下匹配上下界的参数范围为

$$
         0<\xi<\theta,\qquad \theta+6\xi<1/200 .
$$

Let $F$ be the equal-weight two-sided Gaussian Simes rejection probability. Put $t=\alpha/m$, $z_t=\Phi^{-1}(1-t/2)$ and $V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}$. [Note 1037](1037-joint-rates.md) gives the limiting smallest normalized gap.\
记等权双侧高斯 Simes 拒绝概率为 $F$，令 $t=\alpha/m$，$z_t=\Phi^{-1}(1-t/2)$ 及 $V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}$。[第 1037 篇](1037-joint-rates.md)给出归一化余量下确界的极限。

$$
 \lim_{m\to\infty}
     \inf_{\substack{R:\,V>0\\ \max_i\sum_{j\ne i}\rho_{ij}^2\le H_0m^\theta}}
       \frac{(1-\alpha)(\alpha-F)}{t^2 z_t^2 V}
                      =4\log2\,(1-\theta-\xi).
$$

The factor in the [previous lower bound](../1029-1034/1032-growing-sharp.md) was $1-\theta-6\xi$. The improvement to $1-\theta-\xi$ comes from retaining the extra margin when two selected masses differ. Two groups of repeated tests with weak correlation between groups attain the limit asymptotically.\
[前一个下界](../1029-1034/1032-growing-sharp.md)中的因子是 $1-\theta-6\xi$。保留两批入选质量不相等时的额外余量后，可以提高到 $1-\theta-\xi$。用两个内部完全重复、彼此弱相关的组补上独立检验，可以渐近逼近这个界。

The growth restriction remains strong. The [qualitative inequality](../297-300/300-row-tradeoff.md) was already available in this range. The lower bound also applies for $\xi\ge\theta$ under the same restriction $\theta+6\xi<1/200$, but the proof that it is sharp stops at $\xi<\theta$. No starting dimension has been computed.\
增长速度限制仍然很强。此前的[定性不等式](../297-300/300-row-tradeoff.md)已覆盖这段范围。若 $\xi\ge\theta$ 且仍满足 $\theta+6\xi<1/200$，新下界依然适用，尚未确定它在这一区域是否最佳。未给出维数起点。

| Note / 笔记 | Role / 作用 |
| --- | --- |
| [1035](1035-exchange-product.md) | Compare the finite weights with a product law and bound the probability of a large sum / 用乘积分布比较有限权重，控制总量过大的概率 |
| [1036](1036-imbalance-margin.md) | Use the quadratic term in the entropy bound / 利用二元熵下界的二次项 |
| [1037](1037-joint-rates.md) | Prove the lower bound and analyze the matching construction / 证明下界，分析匹配构造 |
| [1038](1038-joint-checks.md) | Check 957 moment cases and 16 series evaluations / 核查 957 组矩和 16 组级数 |
