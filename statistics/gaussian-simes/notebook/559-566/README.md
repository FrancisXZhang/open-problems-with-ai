# 559–566 · Three tests up to 5% / 三项检验的全部低水平

[English proof](proof.md) · [中文证明](561-three-low.md) · [Reproduction / 复算](../../REPRODUCE.md)

**Computer-assisted proof draft, pending independent review / 计算机辅助证明草稿，待独立复核**

For **three equally weighted** two-sided Gaussian tests, the draft gives
$$
 \Pr\{p_{(1)}\le\alpha/3\ \text{or}\ p_{(2)}\le2\alpha/3\ \text{or}\ p_{(3)}\le\alpha\}
 \le\alpha\qquad (0<\alpha\le0.05).
$$
It allows all positive semidefinite correlation matrices. The three equality cases are independence, three identical p-values, or two identical p-values independent of the third. The general conjecture remains open here.\
对**三项等权**双侧高斯检验，草稿覆盖不超过 5% 的每个正水平，允许任意正负相关和奇异矩阵。等号情形为三项独立、三项相同、两项相同并与第三项独立。一般猜想仍未解决。

For example, at 1% the three cutoffs are $1/300,1/150,1/100$. The proof covers levels between such examples by bounding entire parameter intervals. [Zhang, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/2611.02513v1#page=7) cover 5% and a neighborhood of 5%. Theorem 2.1 gives a sufficiently small range at fixed dimension. This draft makes no priority claim.\
例如取 1% 时三档门槛为 $1/300,1/150,1/100$。程序对连续区间取上下界，覆盖各个例子之间的水平。张先扬预印本的定理 3.1 和推论 3.2 覆盖 5% 及其邻域，定理 2.1 给出固定维数下充分小的水平范围。本稿不主张首创性。

| Note / 笔记 | Role / 作用 |
| --- | --- |
| [561](561-three-low.md) | Four comparisons using pairs / 四种二元比较 |
| [562](562-three-ends.md) | Weak dependence, nearly identical tests and equality / 弱相关、接近重合与等号 |
| [563](563-three-angular.md) | Six pair probabilities by angular integration / 用角度积分控制六个二元概率 |
| [564](564-three-density.md) | Pair bounds after normalization / 归一化的密度界 |
| [565](565-three-middle.md) | Conditioning on two coordinates / 给定两项后的条件概率 |
| [566](566-three-audit.md) | Coverage, checks and limitations / 覆盖、核验与局限 |

## A separate limitation / 另一条路线的局限

[559](559-box-obstruction.md) and [560](560-slab-rigidity.md) construct a **non-Gaussian** family. Every proper subvector consists of independent standard normals. All the coordinate-box comparisons used in [the earlier argument](../553-558/) hold, yet Simes fails. A comparison along the sum of the other coordinates detects the obstruction. [English argument](obstruction.md) · [Exact examples](../results/box-obstruction-checks.txt)\
第 559、560 篇构造一族**非联合高斯**分布。任意真子向量均由独立标准高斯组成，原坐标盒比较也全部成立，Simes 仍会失效。沿其余坐标和的方向可以检测这个差别。这个例子与三项证明相互独立。
