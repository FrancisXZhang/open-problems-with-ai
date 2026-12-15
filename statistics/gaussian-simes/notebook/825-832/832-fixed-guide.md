# 832　Weak correlations within bounded groups / 组大小有上界时的弱相关判据

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Theorem / 命题与证明](831-fixed-blocks.md) · [Code / 程序](../checks/audit_fixed_blocks.py) · [Log / 记录](../results/fixed-blocks-audit.txt)

## What the bound covers / 适用范围

Fix an integer $N\ge2$. The draft gives a number $\rho_N>0$ for any finite number of mutually independent groups. Each group has at most $N$ standard Gaussian coordinates with absolute pairwise correlations at most $\rho_N$. Correlations can have different signs and magnitudes. Positive weights sum to one and are equal within each group.\
固定一个组大小上界 $N\ge2$。草稿给出只依赖 $N$ 的正数 $\rho_N$。任意有限个组相互独立，每组至多 $N$ 个标准正态边际，组内每一对的相关绝对值至多为 $\rho_N$，符号与大小可以不同。各项权重为正，总和为 1，组内等权。

For $p_i=2\Phi(-|Z_i|)$ and every $0<\alpha<1$, the proposed conclusion is\
对双侧高斯 p 值和全部显著性水平，草稿中的结论为

$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha\sum_{i\in S}w_i\right)\le\alpha .
$$

For instance, with groups of four the same positive correlation bound applies to ten groups and to a million groups. The proof gives no numerical value for four. For triples, [823](../818-824/823-mixed-triples.md) gives $0.001$. The argument does not give a single positive bound independent of $N$.\
例如，若每组有四项，十组与一百万组可以用同一条正上界。四项时的数值尚未算出。三项时，[823](../818-824/823-mixed-triples.md) 给出了 $0.001$。本证明没有给出对所有 $N$ 统一的正常数。

With equal weights throughout, the existence of a small enough bound also follows from the spectral result in [106](../101-141/106-uniform-all-levels.md). The argument here permits different weights across groups and proves a conditional bound for each group with outside data fixed.\
若全表等权，相应的存在性结论也可由[第 106 篇](../101-141/106-uniform-all-levels.md)的谱判据推出。这里允许不同组权重不同，并在固定组外数据时控制本组份额。

## Proof route / 证明路线

1. [825](825-count-thresholds.md) conditions on the outside data. It pools the contributions of all signed permutations at each threshold where a coordinate can change the outcome. / 固定组外数据，在改变检验结果的每道门槛上，合计全部排列与符号。
2. [826](826-small-fields.md) preserves both threshold factors in a small-parameter expansion. [827](827-common-threshold.md) estimates the effect of replacing internal absolute values by a common threshold. / 在小参数展开中保留两个门槛因子，另一段则估计把内部绝对值移回门槛引起的误差。
3. [828](828-row-exchange.md) exchanges the starting coordinate with another selected position. This gives strict monotonicity on an interval that grows as the correlations shrink. / 交换起点和另一个选中位置，得到严格单调的区间，该区间随相关趋弱而扩大。
4. [829](829-small-last-threshold.md) compares the relative change in the probability of failure even if that probability approaches zero. [830](830-large-last-threshold.md) treats rare events by bounding a single Gaussian rectangle from below. [831](831-fixed-blocks.md) combines the comparisons. / 当不成功概率趋零时比较其相对变化，罕见的同时达标事件则用一个高斯矩形作下界，最后合并各段。

## Scope of verification / 核验范围

The [audit](../checks/audit_fixed_blocks.py) compares boundary rules on 1,385,670 count configurations. It also checks 196 discrete examples, 5,670 evaluations of the quadratic swap formula, 50,360 signed permutations and 1,260 binomial comparisons. The proof of existence uses limits and still needs independent review. The general two-sided Gaussian Simes conjecture remains open in this project.\
[程序](../checks/audit_fixed_blocks.py)比较了 1,385,670 个计数配置下的门槛规则，还检查 196 个离散例子、5,670 次二次型交换、50,360 种带符号排列和 1,260 个二项分布比较。存在性证明用到极限论证，仍需独立复核。本项目尚未解决一般双侧高斯 Simes 猜想。
