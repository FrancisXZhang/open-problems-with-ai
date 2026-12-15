# 1156　A concentrated group with a fixed number of exceptions / 一个集中组和任意固定个数的例外项

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Statement / 主要结论](1155-fixed-exceptions.md) · [Reduction / 一般归约](1149-exterior-lifting.md) · [Exact tests / 精确检查](../checks/check_fixed_exceptions.py)

## How far does this go? / 这次走到了哪里？

Fix an integer $k\ge1$ **before** choosing the number $n$ of tests. The draft gives the existence of $n_0(k)>k$ and $\epsilon(k)>0$. For $n\ge n_0(k)$, suppose some $n-k$ coordinates of a centered Gaussian vector with unit marginal variances have all pairwise absolute correlations at least $1-\epsilon(k)$. The other $k$ coordinates can have any correlations consistent with positive semidefiniteness. With $p_i=2\Phi(-|Z_i|)$, the conclusion is\
在选取检验总数 $n$ **之前**，先固定整数 $k\ge1$。草稿给出 $n_0(k)>k$ 和 $\epsilon(k)>0$ 的存在性。对 $n\ge n_0(k)$，设中心高斯向量各项方差为 1，其中有 $n-k$ 项两两相关的绝对值至少为 $1-\epsilon(k)$。其余 $k$ 项的相关只需服从半正定条件。取 $p_i=2\Phi(-|Z_i|)$，则

$$
 \Pr\{\exists\,1\le j\le n:\ p_{(j)}\le j\alpha/n\}\le\alpha
                      \qquad(0<\alpha<1).
$$

For example, one may fix $k=10$. The ten exceptions can point in ten mutually orthogonal directions. Their number stays fixed while the large group may grow. The draft gives no numerical threshold for either $n$ or the correlations. It does not justify setting $k=n-1$.\
例如，先取 $k=10$。这十项可沿十个互相正交的方向。它们的个数固定，大组可继续增长。草稿没有给出项数或相关的具体门槛。不能据此取 $k=n-1$。

[1141](../1133-1142/1141-uniform-two-groups.md) allowed two groups, each concentrated around one line, at arbitrary weights. Here the exceptional directions can be far apart. In the weighted version their total weight must be sufficiently small, and each exception must carry at least a fixed positive fraction of that total. [1149](1149-exterior-lifting.md) also treats two exceptions with one arbitrarily lighter than the other when the main group retains a fixed positive share.\
[第 1141 篇](../1133-1142/1141-uniform-two-groups.md)允许两组分别集中在两条直线附近，权重任意。这次允许例外方向彼此相距很远。加权版本要求例外项总权重充分小，每项占该总量的比例有固定正下界。[第 1149 篇](1149-exterior-lifting.md)还处理了只有两个例外项、大组权重有固定正下界、其中一个例外项可以比另一个轻任意多的情形。

## Proof map / 证明路线

1. [1143](1143-exterior-cutoffs.md) bounds the probability of an exterior subset just missing its own threshold. [1144](1144-core-comparison.md), [1145](1145-exterior-lines.md) and [1146](1146-spread-comparison.md) compare the original test with a representative near level one. In a two-dimensional section, each exterior direction can remove a short interval. One has to check the length remaining in each section.\
   先估计外部子集刚好没有单独越过门槛的概率。水平趋于 1 时，把大组与一个代表比较。在二维截面中，每个外部方向都会去掉一小段，证明需逐段检查剩余长度。
2. [1147](1147-exterior-tails.md) gives the low-level comparison. [1148](1148-exterior-means.md) uses the variance lost by taking the group mean at interior levels. [1149](1149-exterior-lifting.md) states the precise finite-dimensional premise needed for a more general result.\
   水平趋零时比较两种检验的尾部概率，中间水平利用组均值的方差下降。一般归约明确列出更广结论需要的有限维前提。
3. With a single representative, [1150](1150-many-light.md) compares two intervals for that coordinate. [1151](1151-light-scales.md) and [1152](1152-light-dispersion.md) quantify how much is lost when nearly coincident outside directions differ, both along and perpendicular to the representative.\
   大组压成一项后，比较这项所在的两个区间。对近乎重合的外部方向，同时计算它们沿代表方向及垂直于代表方向的差异所产生的余量。
4. [1153](1153-light-overlaps.md) controls the overlap of different classes. [1154](1154-light-collapse.md) handles the final case of near duplicates and invokes the weak correlation draft [44](../001-050/44-unscaled-all.md). [1155](1155-fixed-exceptions.md) puts the group back and uses [48](../001-050/48-all-weights.md) for fixed dimension at low levels.\
   先控制不同类之间的重叠，再处理同类接近重合的情形并使用弱相关草稿。最后把大组放回去，低水平时还用到了固定维数的早期结果。

## Two checks by hand / 两个手算检查

Use units of $1/20$. The large mass is 8 and five exterior masses are $(2,1,1,3,2)$, grouped into $(3,4,2)$ in that order. The level is $17/20$.\
以 $1/20$ 为单位，大项的质量为 8，五个外部质量为 $(2,1,1,3,2)$，依次分成三类，质量为 $(3,4,2)$。水平是 $17/20$。

* Take exterior p-values $(2,4,7,9,10)$ in the same units and representatives $(4,9,10)$. The first item can succeed alone. After compression no exterior subset can succeed on its own. Completing the first class adds one unit of mass and the representative is two units above the successful member. This illustrates why the size of the difference matters in 1154.\
  取外部 p 值为 $(2,4,7,9,10)$，代表为 $(4,9,10)$，仍以 $1/20$ 为单位。原来第一项可以单独成功，压缩后外部没有子集能单独成功。补齐第一类增加了一个单位的质量，代表却比成功成员高两个单位。第 1154 篇需要控制差异的大小。
* Take all five exterior p-values equal to one unit. All three classes succeed individually. The exterior rejection indicator minus the sum of class indicators is $1-3=-2$. Subtracting the three pair overlaps gives $-3$, which is too small as an upper bound. The three-class error term in 1153 is needed.\
  五个外部 p 值均取一个单位。三类各自都成功，外部拒绝指示量减去各类单独拒绝指示量之和为 $1-3=-2$。只减去三个两两重叠会给出 $-3$，不能作为上界。这说明第 1153 篇必须保留三类同时越过门槛的误差项。

## Verification and limits / 核验和局限

[24 polynomial implications](../fixed-exceptions.smt2) were checked with Z3. [The finite grid](../checks/check_fixed_exceptions.py) compares cuts for 248,832 exterior tuples and 995,328 choices of representatives counted with those tuples. Across 32,448 comparisons where the p-value range in each class is at most one unit, the original cut never exceeds the collapsed cut. Omitting the triple remainder fails in 264 tests. These counts are deterministic. They have no sampling interpretation.\
[24 条多项式推论](../fixed-exceptions.smt2)使用 Z3 检查。[有限网格程序](../checks/check_fixed_exceptions.py)枚举 248,832 组外部数值，连同代表选择共 995,328 次比较。在类内 p 值极差均至多为一个单位的 32,448 次比较中，原检验允许大项成功的最大 p 值没有超过压缩检验的对应值。若省略三类修正，有 264 次检查失败。这些是确定性计数，没有抽样概率含义。

[Solver output / 求解器输出](../results/fixed-exceptions-checks.txt) · [Grid output / 网格输出](../results/fixed-exceptions-grid.txt)

The checks cover selected steps. The analytic probability estimates, subsequence arguments and earlier dependencies still need independent review. This project has neither a complete proof nor a certified counterexample for the general conjecture.\
这些核验覆盖部分步骤。解析概率估计、子列论证与早期依赖仍需独立复核。本项目尚未得到一般猜想的完整证明或认证反例。
