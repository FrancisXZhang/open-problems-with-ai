# 1122　Two concentrated groups at every level / 两个集中组的全部显著性水平

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Main result / 主要结论](1121-all-group-levels.md) · [High levels / 高水平](1120-upper-lifting.md) · [Low and intermediate levels / 低水平与中间水平](../1098-1107/1106-to-zero.md) · [Algebra / 代数核验](../upper-groups.smt2)

## Main example / 主要例子

Let the $Z_i$ be jointly Gaussian with standard normal marginals and $p_i=2\Phi(-|Z_i|)$. Positive weights $w_i$ sum to one. Split the tests into two groups, each of total weight at least $1/3$.\
设 $Z_i$ 联合高斯，边际为标准正态，$p_i=2\Phi(-|Z_i|)$。各项正权重 $w_i$ 合计为 1。分成两个组，每组总权重至少为 $1/3$。

The draft gives **one constant** $\epsilon>0$ such that if every pair in the same group has absolute correlation at least $1-\epsilon$, then for **every** $0<\alpha<1$,\
草稿给出**同一个常数** $\epsilon>0$ 的存在性。只要同组各对的相关绝对值至少为 $1-\epsilon$，则对**全部** $0<\alpha<1$ 有

$$
    \Pr\{\exists\,S\ne\varnothing:\ p_i\le\alpha\sum_{j\in S}w_j
                           \text{ for all }i\in S\}\le\alpha .
$$

Cross-group correlations are unrestricted subject to positive semidefiniteness. The number of tests and the rank can be arbitrarily large. A singular matrix is allowed. Equality occurs exactly when the p-values coincide within each group and the representatives have absolute correlation zero or one. Any fixed positive minimum group weight works, with a possibly different constant.\
跨组相关只要求整体半正定，项数和秩可以任意大，允许奇异阵。等号恰在组内 p 值几乎必然相同，且两组代表的相关绝对值为 0 或 1 时取得。每组权重下限可换成任意固定正数，常数可能随之改变。

For example, consider $2n$ equally weighted tests in two equal groups. Even if $n$ increases and the level tends to one at the same time, the within-group requirement stays fixed. The proof gives no numerical value of $\epsilon$. The following three statements have different scopes.\
例如 $2n$ 项等权检验分成大小相同的两组。即使 $n$ 增长并且显著性水平同时趋向 1，组内条件也无需收紧。证明没有给出 $\epsilon$ 的具体数值。下表三条结论的适用范围不同。

| Groups / 分组 | Lower bound on absolute correlation / 相关绝对值下限 | Levels / 水平 |
| --- | --- | --- |
| [One group / 一个组](../1108-1115/1114-all-levels-tight.md) | $1-5\cdot10^{-13}$ | $0<\alpha<1$ |
| [Two groups, each weight at least 1/3 / 两组各至少占 1/3](../1093-1097/1094-two-means.md) | $0.99998$ within groups / 组内 | $0.01\le\alpha\le0.95$ |
| [Two groups, each weight at least 1/3 / 两组各至少占 1/3](1121-all-group-levels.md) | $1-\epsilon$ within groups, value unknown / 组内，数值未知 | $0<\alpha<1$ |

## Other consequences / 其他推论

* With a fixed positive lower bound on total group weights, the draft covers every level near a configuration of independent groups of identical p-values. The number of groups is bounded by that weight condition.\
  固定各组总权重的正下限后，组内 p 值完全相同、组间相互独立的配置附近，有一个邻域覆盖全部水平。组数受权重条件限制。
* For three groups of weights sufficiently close to $1/3$, the all-level result with unrestricted cross-correlations uses the [three-test draft](../573-576/573-three-levels.md). For four groups with weights near $1/4$, the corresponding intervals are $0<\alpha\le0.05$ and $0.9999\le\alpha<1$. These applications require sufficiently high absolute correlations within groups. See [Note 1121](1121-all-group-levels.md) for all dependencies.\
  三组权重充分接近 $1/3$ 时，跨组相关任意的全水平结论依赖[三项草稿](../573-576/573-three-levels.md)。四组权重接近 $1/4$ 时，对应区间为 $0<\alpha\le0.05$ 和 $0.9999\le\alpha<1$。两种应用均要求组内相关绝对值充分高。完整依赖见[第 1121 篇](1121-all-group-levels.md)。

## What happens near level one / 水平接近 1 的情形

[Note 1116](1116-upper-limits.md) bounds the probability of no rejection by considering one representative near zero at a time. If the limiting representatives are distinct and correlated, conditioning can reduce the remaining variances and give a strict gain.\
[第 1116 篇](1116-upper-limits.md)依次考察某组代表接近零的区间，给出不拒绝概率的下界。极限代表方向不同且有关联时，条件化会降低其余部分的方差，有机会带来严格余量。

Near independence the gain can disappear in the limit. [Note 1117](1117-upper-comparison.md) uses a standardized mean of a central subset to locate each interval and an unscaled mean of the full group to retain its variance loss. [Note 1118](1118-upper-errors.md) bounds the cost of higher thresholds after conditioning. [Note 1119](1119-upper-orthogonal.md) supplies extra length just outside the central intervals. [Note 1120](1120-upper-lifting.md) merges coincident limiting directions and spells out which lower-dimensional facts are required.\
接近独立时，极限中的余量可能消失。[第 1117 篇](1117-upper-comparison.md)用组内核心子集的标准化均值定位中心区间，用全组未经标准化的均值保留方差损失。[第 1118 篇](1118-upper-errors.md)控制条件化后较高门槛的代价。[第 1119 篇](1119-upper-orthogonal.md)在中心区间外侧找到额外长度。[第 1120 篇](1120-upper-lifting.md)合并极限中重合的方向，列出所需的低维前提。

## Checks and limits / 核验与局限

From statistics/gaussian-simes with Python 3.10 or later and Z3 available, run\
在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --upper-groups
~~~

[Fourteen real-algebra checks / 14 条实代数核验](../upper-groups.smt2) · [Output / 记录](../results/upper-groups-checks.txt)

The checks cover selected polynomial implications only. The asymptotics, Gaussian conditioning and other analytic arguments still require independent review. No priority claim is made. The general conjecture remains unresolved in this project.\
这些查询只覆盖选定的多项式推论。渐近分析、高斯条件化及其他解析论证仍待独立复核，不主张学术优先权。本项目尚未解决一般猜想。
