# 769　A lower bound on the new test's weight / 新增检验的权重下界

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Main result / 主要结论](768-heavy-center.md) · [Earlier bounds / 前一组界](../744-761/761-star-guide.md) · [Code / 核验程序](../checks/audit_star_subsets.py) · [Log / 输出](../results/star-subsets-audit.txt)

## What changes / 放宽了什么条件

Suppose the original tests use independent standard normals $X_1,\ldots,X_n$. Add one test based on any standardized Gaussian linear combination of those variables and independent noise $N$. Use two-sided Gaussian p-values for every test.\
原来的检验来自任意有限个独立标准正态变量。新增检验来自它们和独立标准正态噪声的任意标准化线性组合。各项都使用双侧高斯 p 值。

$$
 Y=\sum_i r_i X_i+\tau N,\qquad \sum_i r_i^2+\tau^2=1 .
$$

Let the new test have weight $w$ and split the remaining $1-w$ among the original tests in any positive proportions. At level $\alpha$, reject if all p-values in some nonempty subset are at most $\alpha$ times the weight of that subset.\
新增检验占权重 $w$，余下的 $1-w$ 任意分配给原来的检验，各权重为正。若某个非空子集的全部 p 值都不超过 $\alpha$ 乘该子集的权重和，就拒绝。

The draft proves the existence of absolute constants $e,a_*>0$ such that\
草稿给出以下存在性结论，其中 $e,a_*>0$ 是绝对常数，

$$
 0<\alpha\le a_*,\qquad w\ge\alpha^e
 \quad\Longrightarrow\quad \Pr(\text{reject})\le\alpha .
$$

All coefficient vectors are allowed, including $\tau=0$. Equality occurs only for independence or exact duplication up to sign. Any fixed positive share $w$ qualifies for sufficiently small levels. The constants are not calibrated for a particular numerical level.\
允许所有系数向量，包括 $\tau=0$。只有独立和完全复制（允许反号）能取等号。任何固定正比例 $w$ 最终都满足条件。常数尚未数值化，不能直接断言适用于 5% 水平。

## Where to check the proof / 复核入口

* [762](762-star-noise.md)–[764](764-star-comparison.md) estimate the interaction among a given set of correlations with a positive noise margin. / 在剩余方差有正下界时，估计一组相关共同作用的误差。
* [765](765-small-derivatives.md) chooses the coordinates to differentiate using one ordering for each subset size. / 对给定子集大小只用一份排序，选择需要求导的坐标。
* [766](766-transfer-derivatives.md) uses two integrations by parts. The resulting boundary terms are central to the estimate near singularity. / 对两个不同坐标各分部积分一次，利用端点密度控制接近奇异时的误差。
* [767](767-sum-subsets.md) sums those errors before [768](768-heavy-center.md) passes to zero noise and applies [760](../744-761/760-star-endpoints.md) near duplication. / 先对子集求和，再令噪声趋零，最后对近复制情形使用前一组结果。

[Finite checks](../checks/audit_star_subsets.py) cover 10,323 subsets with small residual variance and 140 sums with a fixed label. Floating-point quadrature compares two evaluations of 96 Gaussian rectangle integrals, including 48 with opposite coordinate signs. It differentiates the log density in a correlation parameter on one side and uses spatial derivatives and endpoint terms on the other.\
[有限检查](../checks/audit_star_subsets.py)覆盖 10,323 个剩余方差很小的子集及 140 个固定标签的求和。另对 96 个高斯矩形积分作浮点求积，其中 48 个取相反符号。两边分别用对相关参数的对数密度导数，以及空间导数和端点项。

These checks do not certify the estimates for arbitrary dimension. The theorem still assumes independence after removing one test. Cases with much smaller $w$ require separate arguments.\
有限检查不认证任意维数下的解析估计。结论仍要求删去一项后其余检验独立。权重 $w$ 更小时需要另行论证。
