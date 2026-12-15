# 1177　How fast can a new test increase rejection? / 新增一项后，拒绝概率能涨多快？

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Interval estimate / 区间估计](1172-shift-curvature.md) · [Selection lemma / 筛选引理](1173-selected-moment.md) · [Derivative / 导数界](1174-insertion-angle.md) · [Necessary condition / 反例限制](1175-minimal-projection.md) · [Groups / 分组应用](1176-projection-lifting.md)

## A local question / 一个局部问题

Start with independent standard normal variables $X_1,\ldots,X_n$ and positive masses $t_i$ of sum $T<1$. Reject if some nonempty set has all its two-sided p-values at most the sum of its masses. Add a standard normal $Y$ with mass $s>0$, keeping all old masses fixed. Write $F(s)$ for the probability of rejection. Initially $F(0)=T$. The new level is $T+s$.\
从独立标准正态变量 $X_1,\ldots,X_n$ 出发，给各项分配正质量 $t_i$，合计为 $T<1$。若某个非空集合中所有双侧 p 值都不超过集合的质量之和，就拒绝。现在加入质量为 $s>0$ 的标准正态变量 $Y$，旧质量不变。记拒绝概率为 $F(s)$。起点是 $F(0)=T$，新的显著性水平是 $T+s$。

Set $r_i=\operatorname{Corr}(Y,X_i)$ and $R^2=\sum r_i^2$. For each $i$, form a smaller table by replacing $X_i$ with $(Y-r_i X_i)/\sqrt{1-r_i^2}$ at the same mass, leaving the other original tests unchanged.\
令 $r_i=\operatorname{Corr}(Y,X_i)$ 和 $R^2=\sum r_i^2$。针对每个 $i$，做一张替换表。用 $(Y-r_i X_i)/\sqrt{1-r_i^2}$ 替换 $X_i$，保留原质量，其他原项不动。

**If each replacement table has rejection probability at most $T$**, the new bound in [1174](1174-insertion-angle.md) is\
**若每张替换表的拒绝概率都不超过 $T$**，[第 1174 篇](1174-insertion-angle.md)的新上界为

$$
       0<R^2\le\frac45\quad\Longrightarrow\quad
            F'(0+)<T+\frac54(1-T)R^2\le1 .
$$

The earlier sufficient restriction in [59](../051-100/59-star-entry.md) was $R^2\le1/3$. The fraction $4/5$ bounds a squared projection, which is the share of variance of $Y$ explained by the original independent normals. It does not measure progress toward the general conjecture.\
[第 59 篇](../051-100/59-star-entry.md)原先的充分条件为 $R^2\le1/3$。这里 $4/5$ 限制的是投影长度平方，即原独立变量能解释的 $Y$ 的方差比例。这个数字与通用证明的完成度无关。

Take three equal masses $1/6$ and $Y=(X_1+X_2+X_3+W)/2$ with $W$ an independent standard normal. The replacement premise follows from the [three-test draft](../573-576/573-three-levels.md). Here $T=1/2,\ R^2=3/4$ and $F'(0+)<31/32$. Thus $F(s)<1/2+s$ for sufficiently small positive $s$. The bound gives no specific permissible $s$ and does not settle four equal masses.\
举例，三个原质量都取 $1/6$，$Y=(X_1+X_2+X_3+W)/2$，其中 $W$ 是独立标准正态。由[等权三项草稿](../573-576/573-three-levels.md)，替换前提成立。此时 $T=1/2,\ R^2=3/4$，得到 $F'(0+)<31/32$。所以对充分小的正 $s$ 有 $F(s)<1/2+s$。允许的 $s$ 还没有具体数值，由此也推不出四项等权结论。

## What changed in the proof? / 证明中改了什么？

* [1172](1172-shift-curvature.md) controls the second derivative of the probability that a shifted normal falls in an interval centered at zero, as a function of the logarithm of the half-width. The bound includes the second moment inside the interval.\
  [1172](1172-shift-curvature.md)把平移正态落入对称区间的概率看成对数半宽的函数。二阶导数的下界中保留了区间内的二阶矩。
* [1173](1173-selected-moment.md) controls that moment even with a random half-width that decreases as the original absolute coordinates grow. In the standardized case, the elementary comparison is $(Y^2-1)\mathbf1_{\{|Y|<b\}}\le(Y^2-1)\mathbf1_{\{b\ge1\}}$. The proof uses independence of the original coordinates and averages over signs. A differential inequality then controls two opposite changes in scale at once.\
  [1173](1173-selected-moment.md)允许半宽随原坐标绝对值的增大而减小。标准化后，关键的逐点比较是 $(Y^2-1)\mathbf1_{\{|Y|<b\}}\le(Y^2-1)\mathbf1_{\{b\ge1\}}$。对符号取平均后利用原坐标独立性控制二阶矩，再用微分不等式同时比较放大和缩小两种情形。
* [1175](1175-minimal-projection.md) uses minimality to supply the replacement premise for a possible sequence of counterexamples with the fewest directions, an interior limiting level and independent positive limiting masses. Every vanishing-mass direction must then have limiting squared projection zero or greater than $4/5$.\
  [1175](1175-minimal-projection.md)研究方向数最少的假想反例序列。若水平有内点极限，正极限质量的方向彼此独立，最小性就给出替换前提。每个质量趋零的方向，其极限投影长度平方只能为零或大于 $4/5$。
* [1176](1176-projection-lifting.md) allows a fixed number of separated directions of small total weight outside three or four concentrated groups of nearly equal weight, under the stated correlation restriction. The level cap must be fixed below one. Four groups still require the low or high level ranges proved in the underlying drafts.\
  [1176](1176-projection-lifting.md)在三组或四组近等权的集中组外，允许固定个数、方向分离且总权重很小的额外项，须满足文中的相关限制。水平上限须固定小于 1，四组仍须处于早期草稿所覆盖的低水平或高水平区间。

## Verification / 核验

For the bounded region in 1172, an [integer certificate](../checks/check_shift_curvature.py) uses 16,017 terminal squares. A [separate Arb program](../checks/audit_shift_curvature.py) uses different coordinates and verifies 38,720 boxes after excluding those outside the region. Both enclose continuous ranges. [Sixteen algebra checks](../shift-curvature.smt2) test selected implications with Z3.\
第 1172 篇的有界区域由[整数证书](../checks/check_shift_curvature.py)划分为 16,017 个终止方格，另一个 [Arb 程序](../checks/audit_shift_curvature.py)换用其他坐标，排除范围外的方格后核验 38,720 个方格。两者都覆盖连续参数区间。[16 条实代数检查](../shift-curvature.smt2)用 Z3 核验部分推论。

[Integer output / 整数输出](../results/shift-curvature-checks.txt) · [Arb output / 区间输出](../results/shift-curvature-audit.txt) · [Z3 output / 代数输出](../results/shift-curvature-algebra.txt)

These checks leave the analytic reductions and earlier dependencies to be reviewed. There is no proof that every possible counterexample can be reduced to this boundary regime. The general problem remains open in this project.\
解析归约和早期依赖仍待独立审查。尚未证明每个可能的反例都能归约到上述边界情形。本项目仍未得到通用证明或认证反例。
