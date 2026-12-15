# 1187　从三个独立检验到第四项 / From three independent tests to a fourth

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想仍未解决。\
Computer-assisted drafts awaiting independent review. The general conjecture remains open here.

## 四项等权的全部水平 / Four equal weights at all levels

取三个独立标准正态 $X,Y,Z$，第四项为 $(X+Y+Z)/\sqrt3$。这个例子中，知道前三项就知道第四项。对这四个双侧 p 值，新草稿给出全部 $0<\alpha<1$ 下的严格不等式
$$
         \Pr\{\exists k\le4:\ p_{(k)}\le k\alpha/4\}<\alpha .
$$
把四项写成标准高斯向量在四个单位方向上的投影，每个方向可移动欧氏距离至多 $1/250$。这允许前三项彼此相关，第四项有独立噪声，也允许奇异矩阵。重排或调号不影响结论。[1183 式 (2)](1183-sum-four.md) 给出可从相关矩阵直接检查的充分条件。

Take three independent standard normals $X,Y,Z$ and their standardized sum $(X+Y+Z)/\sqrt3$. The fourth variable is determined by the others. The strict inequality above holds throughout a neighborhood in which each of the four unit projection vectors moves by at most $1/250$ in Euclidean distance. This allows dependence among the first three, extra noise in the fourth and singular correlation matrices. Permutations and sign changes are harmless. [Note 1183, Eq. (2)](1183-sum-four.md) gives a sufficient test on the correlation matrix.

| 水平 / Levels | 方法 / Method |
| --- | --- |
| $(0,0.05]$ | [1060](../1046-1062/1060-four-low.md)　引用四项任意相关的低水平草稿及等号分类 / Earlier four-test draft for arbitrary correlations, with equality cases |
| $[0.05,0.96]$ | [1183](1183-sum-four.md)　切割长方体体积和方向扰动上界 / Clipped box volumes and a bound on perturbing the directions |
| $[0.05,0.96]$ | [1184](1184-sum-audit.md)　另按 $X+Y$ 积分并扣除求积误差 / Separate integral over $X+Y$ with a quadrature remainder |
| $[0.96,1)$ | [1185](1185-sum-high.md)　固定接近零的一个坐标，扣除两两重叠 / Condition on a coordinate near zero and subtract pair overlaps |

[1186](1186-sum-groups.md) 允许把四项换成四个集中组，各组标准化均值须满足上面的方向条件。组内项数不限。该篇给出两段水平上的显式常数。借助 [1121](../1116-1122/1121-all-group-levels.md) 还得到一个覆盖所有水平的存在性结论，其组内常数尚未量化。

[Note 1186](1186-sum-groups.md) replaces the four tests by four groups of arbitrary finite sizes. Their standardized averages must satisfy the directional condition above. Two level ranges have explicit constants. [Note 1121](../1116-1122/1121-all-group-levels.md) also gives an all-level consequence with unspecified group tolerances.

## 从零开始增加第四项质量 / Increasing the fourth mass from zero

另取三个独立检验，各自质量 $T/3$，$0<T<1$。加入一个质量为 $s$ 的联合标准正态边际，和三项的相关分别为 $r_i$。任意非空子集中，若每个 p 值不超过子集质量之和，则拒绝。记拒绝概率为 $F(s)$，相应检验水平为 $T+s$。对 $0<\max_i|r_i|<1$，
$$
                         F'(0+)<1-\frac{1-T}{25}.
$$
这涵盖 $\sum_i r_i^2=1$，即新项完全由原三项线性决定。完全独立或完全复制一项时，导数等于 1。导数结论不提供可以一直走到等权的步长。

Separately, start with three independent tests of mass $T/3$ each and add a jointly Gaussian standard normal of mass $s$, with correlations $r_i$ to the original tests. Reject if every p-value in some nonempty subset is at most the sum of its masses. Write $F(s)$ for the rejection probability at level $T+s$. The derivative bound above holds for $0<\max_i|r_i|<1$, including $\sum_i r_i^2=1$. Independence and exact duplication give derivative one. The derivative bound does not carry the fourth mass all the way to equal weights.

* [1178](1178-contracted-triple.md) · [1179](1179-entry-cover.md)　缩紧一个变量的三个门槛，两套区间核验 / Three tightened cutoffs for one variable, checked by two interval methods.
* [1180](1180-three-insertion.md)　插入导数，另依赖[三项全部水平](../573-576/573-three-levels.md) / Initial derivative, also using the [three-test draft](../573-576/573-three-levels.md).
* [1181](1181-finite-insertion.md)　有限步例子，原质量各为 $1/6$，$|r_i|\le3/5$，额外噪声标准差至多 $1/6$，$0<s\le1/1200$ / A finite interval for original masses $1/6$, $|r_i|\le3/5$, extra noise standard deviation at most $1/6$ and $0<s\le1/1200$.
* [1182](1182-free-three-groups.md)　三组外少量总权重的推论，取消外部项与主组的相关限制，仍有其他条件 / Consequence for a small total weight outside three groups. Correlations with the main groups are unrestricted. Other conditions remain.

## 核验与缺口 / Verification and gaps

[整数程序 / Integer check](../checks/check_entry_strips.cpp) · [区间复算 / Interval audit](../checks/audit_entry_strips.py) · [有限步 / Finite step](../checks/check_finite_insertion.py) · [四项与组 / Four tests and groups](../checks/check_sum_four.py) · [另一种积分 / Alternative integral](../checks/audit_sum_four.py)

在项目的 statistics/gaussian-simes 目录运行以下命令。需要 Python 3.10 或以上、python-flint 0.9.0，以及支持 __int128 的 C++17 编译器。\
Run from statistics/gaussian-simes with Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler supporting __int128.

~~~sh
python3 -B replay.py --entry-strips
~~~

程序核验选定的不等式和区间覆盖。两套中段积分共用方向扰动估计和 Arb 库。这些草稿未经形式化验证。对一般四项，尚缺 $0.05<\alpha<0.9999$ 的统一论证。即使补齐四项，仍须找到对任意项数有效的论证，或严格反例。

The checks cover selected inequalities and interval covers. The two middle-range integrals share the directional comparison and the Arb library. These drafts have no formal verification. A uniform argument for arbitrary four-test matrices at $0.05<\alpha<0.9999$ is still missing. Even a complete four-test proof would leave the arbitrary-dimensional problem or a certified counterexample to find.
