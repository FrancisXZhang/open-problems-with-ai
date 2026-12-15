# 960　Either sign within and between triples / 组内与组间均允许任意符号

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Theorem and example / 命题与例子](959-absolute-triples.md) · [Independent reference / 独立参考模型](958-mixed-sign-margin.md) · [Checks / 核验](../checks/check_positive_triples.py) · [Log / 输出](../results/positive-triples-checks.txt)

Partition $m=3N$ equally weighted Gaussian tests into triples. Keep only the within-triple blocks of the correlation matrix $R$ to form $R_0$. Put $P=R_0^{1/2}$, with $P^\dagger$ its Moore–Penrose inverse.\
将 $m=3N$ 个等权高斯检验分成三元组。保留相关矩阵 $R$ 的组内对角块得到 $R_0$，令 $P=R_0^{1/2}$，$P^\dagger$ 为其 Moore–Penrose 广义逆。

| Condition / 条件 | Range / 范围 |
| --- | --- |
| Absolute correlation within a triple / 组内每条相关的绝对值 | $0.2$ to $0.5$, inclusive / 从 $0.2$ 到 $0.5$，含端点 |
| Operator norm of $P^\dagger(R-R_0)P^\dagger$ / 组间归一化矩阵的算子范数 | $\le 0.0001$ |
| Sign of correlations / 相关符号 | Unrestricted / 任意 |
| Number of triples / 三元组数 | Any positive integer / 任意正整数 |
| Level / 显著性水平 | $0<\alpha\le0.05$ |

Under these assumptions, including singular cases, the draft gives the following bound for $p_i=2\Phi(-|Z_i|)$.\
在这些假设下，包括奇异情形，草稿对 $p_i=2\Phi(-|Z_i|)$ 给出

$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
   \le\alpha-\frac4{3125}\alpha^{91/50}N^{-41/50}.
$$

## What changed / 本次推进

If the product of the three correlations is positive, sign changes make all three positive. [955](955-positive-edge.md) separates two cases. When one correlation is smaller than the product of the other two, those two must both exceed 0.4. [956](956-positive-window.md) and [957](957-positive-loss.md) compare their contribution with the possible loss.\
若三条相关的乘积为正，调号后可使三条都为正。[955](955-positive-edge.md) 分成两类。一条相关小于另两条的乘积时，另两条都必须大于 0.4。[956](956-positive-window.md) 和 [957](957-positive-loss.md) 比较它们的贡献和可能的损失。

[958](958-mixed-sign-margin.md) combines these cases with the [negative case](../936-941/940-negative-cube.md) when triples are independent. [959](959-absolute-triples.md) then applies the [between-group comparison](../949-954/953-equal-comparison.md). The operator norm condition remains restrictive. The general two-sided Gaussian Simes conjecture is unresolved here.\
[958](958-mixed-sign-margin.md) 在独立参考模型中合并这些情形与[负相关情形](../936-941/940-negative-cube.md)。[959](959-absolute-triples.md) 再应用[组间扰动估计](../949-954/953-equal-comparison.md)。组间算子范数的限制仍然很强。这里尚未解决一般双侧高斯 Simes 猜想。
