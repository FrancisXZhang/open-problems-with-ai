# 824　Independent triples with unequal correlations / 允许相关不等的独立三元组

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Statement and proof / 命题与证明](823-mixed-triples.md) · [Code / 程序](../checks/audit_pooled_triples.py) · [Log / 记录](../results/pooled-triples-audit.txt)

For two-sided Gaussian p-values, partition the tests into independent triples. Let $M$ be the maximum absolute correlation between distinct tests in a triple. Correlations within the triple may have different magnitudes and signs. The number of triples is arbitrary.\
对双侧高斯 p 值，将检验分为任意多个相互独立的三元组。记每组不同检验间的最大绝对相关为 $M$。组内三条相关可以大小不同、符号任意。

**Every level / 所有水平**

If $M\le0.001$ in every group, all tests within each triple have equal weights and the positive weights sum to one overall, the draft gives the following bound for every $0<\alpha<1$.\
当每个三元组满足 $M\le0.001$ 且组内等权，所有检验的正权重之和为 1 时，草稿给出任意 $0<\alpha<1$ 下的结论

$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}2\Phi(-|Z_i|)
                \le\alpha\sum_{i\in S}w_i\right)\le\alpha .
$$

With equal weights throughout this is the usual Simes inequality. The correlation range is narrow.\
全部等权时就是通常的 Simes 不等式。这里对相关的限制很强。

**At a specified level / 指定水平**

Arbitrary positive weights are allowed in a triple of total mass $h=\alpha\sum_{i\in B}w_i$ if $0<M<1/3$ and\
对总质量为 $h=\alpha\sum_{i\in B}w_i$ 的三元组，若 $0<M<1/3$ 且满足下式，则允许组内任意正权重

$$
 \left[\bar\Phi^{-1}(h/2)\right]^2
 \le \left(1-\frac{2M^2}{1-M}\right)(1/M-3).
$$

At $\alpha=0.05$ this covers 500 independent triples of equal total weight with $M\le0.05$. The weights can vary within each triple. A group with $M=0$ needs no restriction.\
例如在 $\alpha=0.05$ 下，允许 500 个独立三元组，每组总权重相同，组内权重可不同，$M\le0.05$。独立组 $M=0$ 无需附加限制。

**What changed / 证明的关键变化**

* [817](../805-817/817-unequal-triangle.md) gives a negative contribution from a single directed boundary on part of the integration domain. It does not violate Simes. / 单个方向在部分区域上积分后可以为负，这没有违反 Simes。
* [818](818-pooled-triples.md) adds all three conditional shares before comparing the six directed boundaries. [819](819-triple-center.md) gives the mass condition using a density from three Gaussian copies. / 先合计三项条件份额，再比较六个有向边界。利用三个高斯副本的密度得到总质量条件。
* [820](820-signed-permutations.md)–[821](821-triple-excess.md) use all 24 choices of signed permutations up to a simultaneous sign flip. [822](822-triple-tails.md) bounds the remaining tail probabilities directly. / 利用整体反号后剩余的 24 种排列与符号，最后直接比较剩余尾概率。

The [audit](../checks/audit_pooled_triples.py) checks both permutation identities on an exact polynomial grid, selected rational bounds and 1,012 discrete laws with fixed outside data. These checks leave the analytic Gaussian argument open to review. The general conjecture remains unresolved here.\
[核验程序](../checks/audit_pooled_triples.py)用精确多项式网格检查两条交换恒等式，另核验若干有理数界和 1,012 组离散分布与固定外部配置。高斯积分推导仍需复核。一般猜想尚未解决。
