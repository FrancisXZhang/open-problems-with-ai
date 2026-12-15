# 1034　Sharp margins with growing row bounds / 行上限增长时的最佳渐近余量

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Sharp limit / 最佳极限](1032-growing-sharp.md) · [Uniform bound / 一致下界](1031-growing-margin.md) · [Finite identity / 有限恒等式](1029-exchange-pair.md) · [Checks / 核验](1033-exchange-checks.md) · [Code / 程序](../checks/check_pair_exchange.py) · [Output / 记录](../results/pair-exchange-checks.txt)

**The general two-sided Gaussian Simes conjecture remains unresolved.**\
**一般双侧高斯 Simes 猜想仍未解决。**

Let $F$ be the rejection probability for the equal-weight two-sided Gaussian Simes test. Use $t=\alpha/m$, $z_t=\Phi^{-1}(1-t/2)$, and\
记等权双侧高斯 Simes 检验的拒绝概率为 $F$，令 $t=\alpha/m$，$z_t=\Phi^{-1}(1-t/2)$，并记

$$
               V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

At any fixed $0<\alpha<1$, let the maximum off-diagonal sum of squared correlations grow as far as $m^\theta$ with **$0<\theta<1/200$**. The draft derives the following sharp limit. The graph may be dense and the correlation matrix may be singular.\
任取固定 $0<\alpha<1$，允许每行非对角相关平方和上限以 $m^\theta$ 增长，要求 **$0<\theta<1/200$**。草稿给出下列最佳极限。允许稠密相关图与奇异相关阵。

$$
 \lim_{m\to\infty}
   \inf_{\substack{R:\,V>0\\ \max_i\sum_{j\ne i}\rho_{ij}^2\le m^\theta}}
   \frac{\alpha-F}{t^2 z_t^2 V}
                =\frac{4(1-\theta)\log2}{1-\alpha}.
$$

The same limit holds under a maximum-degree bound of $m^\theta$. Two weakly correlated variables, each copied about $m^\theta/2$ times, and independent remaining coordinates approach this limit. No starting dimension has been computed. The formula assumes a growing bound. See [fixed degrees](../1016-1022/1022-sharp-guide.md) and [fixed row bounds](../1023-1028/1028-row-guide.md) for the different constants there.\
把条件改为最大度不超过 $m^\theta$，极限相同。取一对很弱相关的变量，各有约 $m^\theta/2$ 个副本，其余坐标独立，就能逼近这个极限。维数起点未知。该式要求上限趋于无穷，[固定最大度](../1016-1022/1022-sharp-guide.md)和[固定行上限](../1023-1028/1028-row-guide.md)的系数另有公式。

## How the proof works / 证明提要

The key calculation swaps the order in which two tests are forced into a selected set. Pairing the two sums makes the contribution of independent outside tests a nonnegative weighted sum of two-test gaps. Its total weight has an exact formula in the outside masses.\
关键计算是交换两项被强制选入的顺序。把两份求和配对后，外部独立检验的影响可以写成双项余量的非负加权和。权重总和有精确的有限公式。

| Note / 笔记 | Step / 步骤 |
| --- | --- |
| [1029](1029-exchange-pair.md) · [1033](1033-exchange-checks.md) | Pair the sums and check 485 mass configurations by counting / 配对求和，按格计数核查 485 种质量配置 |
| [1030](1030-uniform-pair.md) | Retain the entropy bound even for highly unequal masses / 质量很不均衡时仍保留二元熵下界 |
| [1031](1031-growing-margin.md) | Return to correlated outside tests under the conditions of [Note 300](../297-300/300-row-tradeoff.md) / 在[第 300 篇](../297-300/300-row-tradeoff.md)的条件下回到相关外部 |
| [1032](1032-growing-sharp.md) | Match the bound and treat slowly increasing levels separately / 逼近下界，另给水平缓慢趋于 1 时的估计 |

[Note 300](../297-300/300-row-tradeoff.md) already gives the qualitative inequality in the displayed range. The new step determines the best asymptotic coefficient. When $\alpha$ approaches 1, [Note 1032, Section 5](1032-growing-sharp.md) gives a quantitative lower bound under extra rate restrictions. Its optimality is open here.\
[第 300 篇](../297-300/300-row-tradeoff.md)已覆盖上式范围内的定性不等式。这一步确定了最佳渐近系数。若 $\alpha$ 也趋于 1，[第 1032 篇第 5 节](1032-growing-sharp.md)在附加的速度限制下给出定量下界，尚未确定其最优性。
