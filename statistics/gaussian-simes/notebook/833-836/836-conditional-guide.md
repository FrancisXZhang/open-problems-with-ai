# 836　A limit of conditioning on outside data / 固定组外数据的局限

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Explicit matrix / 具体矩阵](835-explicit-obstruction.md) · [Code / 程序](../checks/audit_conditional_obstruction.py) · [Log / 记录](../results/conditional-obstruction-audit.txt)

**This example satisfies the Simes inequality.** It rules out a stronger requirement that would make a proof by independent groups particularly simple.\
**这个例子满足 Simes 不等式。** 它排除了一条看似可以简化分组证明的更强要求。

At a rejection, split one unit among the tests in the largest successful set in proportion to their weights. Otherwise assign zero. If each independent group’s expected share is bounded by its mass after fixing the outside data, summing proves Simes. [831](../825-832/831-fixed-blocks.md) obtains this for sufficiently weak correlations with equal weights within groups of bounded size.\
拒绝时，将 1 按权重分给最大成功集的成员。没有拒绝时，所有份额均为零。如果固定组外数据后，每组的期望份额都不超过本组质量，那么求和即可证明 Simes。[831](../825-832/831-fixed-blocks.md) 在组大小有界、组内等权且相关性足够弱时证明了这个充分条件。

[833](833-conditional-obstruction.md) gives the first-order term when two tests in a triple nearly coincide. [834](834-outside-data.md) shows that at any fixed level, a sufficiently large number of independent outside tests permits a reversal of the conditional comparison. Averaging over the outside tests restores a strict unconditional bound for the constructed examples.\
[833](833-conditional-obstruction.md) 推导三元组中两项接近重合时的一阶项。[834](834-outside-data.md) 说明，对任意给定水平，只要有足够多的独立外部检验，就能构造条件比较反向的例子。在这些例子中，平均掉外部数据后，无条件不等式仍然严格成立。

## An explicit example / 一个具体例子

Use 32 equally weighted tests and set $\alpha=2\bar\Phi(1/64)$ and $a=\alpha/32$. The first three tests have the positive definite matrix in [835](835-explicit-obstruction.md). The others are independent of each other and of the triple. Write $E$ for the event that all 29 outside p-values are in $(\alpha-a,\alpha)$. Its probability is $a^{29}$.\
用 32 项等权检验，取 $\alpha=2\bar\Phi(1/64)$ 和 $a=\alpha/32$。前三项使用[第 835 篇](835-explicit-obstruction.md)的正定矩阵。其余 29 项彼此独立，也与前三项独立。记所有 29 个外部 p 值均落在 $(\alpha-a,\alpha)$ 的事件为 $E$，其概率为 $a^{29}$。

| Quantity / 量 | Lower bound in the draft / 草稿下界 |
| --- | --- |
| Conditional excess of the triple’s share / 三元组条件份额的超额 $\mathbb E[H_1+H_2+H_3\mid E]-3a$ | $>10^{-20}$ |
| Unconditional margin / 无条件余量 $\alpha-\Pr(\text{reject})$ | $>6\cdot10^{-21}$ |

The bounds are conservative. The [audit](../checks/audit_conditional_obstruction.py) uses exact fractions for the matrix minors and error bounds. Ordinary double precision loses the distinction between two almost identical tests in this example. The analytic argument still needs independent review.\
下界很保守。[程序](../checks/audit_conditional_obstruction.py)用精确分数核验矩阵主子式与误差预算。普通双精度会丢失两项几乎重合的检验之间的差异。解析推导仍待独立复核。
