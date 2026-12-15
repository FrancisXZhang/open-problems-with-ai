# 1107　Tightly concentrated groups at small levels / 低显著性水平下的集中组

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Fixed minimum group weight / 固定组权重下限](1103-small-group-levels.md) · [Growing number of groups / 组数增长](1105-growing-centres.md) · [Intervals starting at zero / 向零延伸](1106-to-zero.md)

Let the $Z_i$ be jointly Gaussian with standard normal marginals. Assign positive weights $w_i$ summing to one and put $w(S)=\sum_{i\in S}w_i$. The target is\
设各项联合高斯，边际均为标准正态。取合计为 1 的正权重 $w_i$，记 $w(S)=\sum_{i\in S}w_i$。目标不等式为

$$
 \Pr\{\exists S\ne\varnothing:\ 2\Phi(-|Z_i|)\le\alpha w(S)
                         \text{ for every } i\in S\}\le\alpha .
$$

Equal weights give the ordinary two-sided Gaussian Simes inequality. The following drafts allow singular matrices and place no bound on the number of tests or the rank within any group. Equality requires and is implied by all off-diagonal correlations belonging to $\{-1,0,1\}$.\
等权时即通常的双侧高斯 Simes 不等式。以下草稿允许奇异阵，不限制每组的检验项数与秩。等号的充要条件是全部非对角相关属于 $\{-1,0,1\}$。

## Two ways to let the level approach zero / 水平趋近零的两种情形

**Arbitrary cross-correlations.** Fix a positive lower bound $m_0$ for every group's total weight. [Note 1103](1103-small-group-levels.md) gives $\varepsilon>0$ and $\alpha_0>0$ depending only on $m_0$. If absolute correlations within groups are at least $1-\varepsilon$, the bound holds throughout $0<\alpha\le\alpha_0$. The same within-group condition works all the way down to zero. The number of groups is at most $1/m_0$.\
**跨组相关任意。** 固定每组总权重的正下界 $m_0$。[第 1103 篇](1103-small-group-levels.md)给出只依赖 $m_0$ 的 $\varepsilon>0$ 和 $\alpha_0>0$。同组相关绝对值至少为 $1-\varepsilon$ 时，结论对全部 $0<\alpha\le\alpha_0$ 成立。组内条件不随水平下降而收紧。组数至多为 $1/m_0$。

**A growing number of groups.** Fix an upper bound $h<1$ on absolute correlations between groups, $h\ge0$. [Note 1105](1105-growing-centres.md) allows all sufficiently small levels depending only on $h$ if\
**组数可增长。** 固定跨组相关绝对值上界 $0\le h<1$。[第 1105 篇](1105-growing-centres.md)在下列条件下覆盖所有充分小的水平，起点只依赖 $h$。

$$
 w(D)\ge\alpha^{(1-h)^2/5000},\qquad
 \sqrt{1-\rho_{ij}^2}\le (1-h)^2/100000\quad (i,j\in D).
$$

For $h=1/2$, equally weighted groups can number up to $\alpha^{-1/20000}$. This grows very slowly. Neither result gives a numerical value of $\alpha_0$. The within-group conditions are stringent.\
例如 $h=1/2$ 时，等重组数可达 $\alpha^{-1/20000}$。增长非常慢。两条结论都未算出 $\alpha_0$ 的数值，且对组内相关的要求很高。

**Example / 例子** Take independent standard normals $Y,Y_i,N_{ij}$ and $t=10^{-6}$. In group $i$ include any positive finite number of pairs\
取相互独立的标准正态变量 $Y,Y_i,N_{ij}$，令 $t=10^{-6}$。在第 $i$ 组中放入一对或多对变量，对数可以是任意正整数。定义

$$
 X_i=\tfrac12 Y+\tfrac{\sqrt3}{2}Y_i,\qquad
 Z_{ij,\pm}=\sqrt{1-t^2}\,X_i\pm tN_{ij}.
$$

The smallest within-group correlation is $1-2t^2$, and the cross-group correlation is $(1-t^2)/4$. Give each group equal total weight. The pairs in one group have identical sums, so two or more pairs in a group make the matrix singular. Each extra pair supplies a new independent difference.\
组内最小相关为 $1-2t^2$，跨组相关为 $(1-t^2)/4$。各组总权重取相等。同组各对的和完全一样，有两个或更多这样的对时相关矩阵奇异。每增加一对，又多出一个独立的差。

## Connecting with fixed levels / 和固定水平的衔接

[Note 1106](1106-to-zero.md) combines the small-level comparison with [Note 1096](../1093-1097/1096-lifting.md). With two groups of weight at least $1/3$, some fixed within-group threshold below one works for every $0<\alpha\le0.95$, with arbitrary cross-correlations. Its value is unknown. The explicit threshold $0.99998$ from [Note 1094](../1093-1097/1094-two-means.md) still has the stated range $0.01\le\alpha\le0.95$.\
[第 1106 篇](1106-to-zero.md)把低水平比较与[第 1096 篇](../1093-1097/1096-lifting.md)接起来。两组权重各至少 $1/3$ 时，存在某个严格低于 1 的固定组内相关绝对值下限，覆盖 $0<\alpha\le0.95$，允许任意跨组相关。这个下限的数值未知。[第 1094 篇](../1093-1097/1094-two-means.md)的显式下限 $0.99998$ 仍按原范围 $0.01\le\alpha\le0.95$ 使用。

Three groups with weights sufficiently close to $1/3$ on $0<\alpha\le0.95$ use the [three-test draft](../573-576/573-three-levels.md). Four groups with weights sufficiently close to $1/4$ on $0<\alpha\le0.05$ use the [four-test draft](../1046-1062/1060-four-low.md). Both require sufficiently high absolute correlations within groups, without explicit neighborhood sizes.\
三组权重充分接近 $1/3$ 时，$0<\alpha\le0.95$ 的应用依赖[三项草稿](../573-576/573-three-levels.md)。四组权重充分接近 $1/4$ 时，$0<\alpha\le0.05$ 的应用依赖[四项草稿](../1046-1062/1060-four-low.md)。两者都要求组内相关绝对值充分高，未给出具体邻域大小。

## Proof and checks / 证明与核验

[Note 1098](1098-group-radius.md) controls the loss inside a group by measuring how much weight lies far from its representative. [Notes 1099](1099-isolated-crossings.md), [1100](1100-joint-crossings.md) and [1101](1101-missing-crossings.md) bound errors when one or several representatives are large. [Note 1102](1102-separated-centres.md) compares two- and three-coordinate tails. [Note 1104](1104-radial-crossings.md) scales all representatives together to avoid enumerating subsets.\
[第 1098 篇](1098-group-radius.md)通过远离代表方向的权重给出组内余量。[第 1099 篇](1099-isolated-crossings.md)、[1100](1100-joint-crossings.md) 和 [1101](1101-missing-crossings.md) 分别控制一个或多个代表偏大时的误差。[第 1102 篇](1102-separated-centres.md)比较两项与三项尾概率。[第 1104 篇](1104-radial-crossings.md)同时缩放全部代表，避免枚举组集。

From statistics/gaussian-simes, with Python 3.10 or later and Z3 on the executable path, run\
在 statistics/gaussian-simes 目录，使用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --radial-crossings
~~~

[Real-algebra checks / 实代数核验](../radial-crossings.smt2) · [Output / 记录](../results/radial-crossings-checks.txt)

The 21 queries check selected polynomial implications only. The probability arguments, Gaussian integrals and limiting steps still need independent review. The general conjecture remains unresolved here. No priority claim is made.\
21 条查询只核验选定的多项式推论。概率论证、高斯积分和极限步骤仍待独立复核。本项目尚未解决一般猜想，不主张学术优先权。
