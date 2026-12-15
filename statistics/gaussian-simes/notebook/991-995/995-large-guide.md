# 995　Large systems at fixed levels / 固定水平下的大规模检验

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](994-large-systems.md) · [Checks / 核验](../checks/check_limit_shares.py) · [Output / 记录](../results/limit-shares-checks.txt)

Fix a maximum group size $d$ and a level cap $0<b<1$. For sufficiently large $m$, the draft proves the ordinary two-sided Gaussian Simes inequality **simultaneously for all $0<\alpha\le b$**. Groups must be mutually independent. Within each group any positive semidefinite correlation matrix is allowed, including singular matrices and mixed signs.\
固定组大小上限 $d$ 和水平上限 $0<b<1$。总项数 $m$ 充分大时，草稿证明普通双侧高斯 Simes 不等式**对全部 $0<\alpha\le b$ 同时成立**。各组须相互独立，组内允许任意半正定相关阵，包括奇异阵和正负相关并存的情形。

$$
 m\ge m_0(d,b),\qquad 0<\alpha\le b
 \quad\Longrightarrow\quad
 \Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}\le\alpha.
$$

Equality holds exactly when every pair has correlation in $\{-1,0,1\}$. [Note 994](994-large-systems.md) also gives a quantitative weighted version. The proof supplies no numerical value for $m_0(d,b)$. It leaves the general conjecture unresolved.\
等号成立当且仅当各对相关都属于 $\{-1,0,1\}$。[第 994 篇](994-large-systems.md)还给出了加权定量版本。证明尚未给出 $m_0(d,b)$ 的具体数值。一般猜想仍未解决。

## Three regimes / 三个适用范围

| Draft / 草稿 | What can vary / 允许变化的量 | What is fixed / 限制 |
| --- | --- | --- |
| [981](../976-982/981-all-independent-triples.md) | Any total count / 任意总项数 | Groups of at most three, level up to 5% / 每组至多三项，水平至 5% |
| [989](../983-990/989-bounded-groups.md) | Any total count / 任意总项数 | Fixed group size bound, sufficiently small level / 组大小上限固定，水平充分小 |
| [994](994-large-systems.md) | Any level up to a fixed $b<1$ / 任意不超过给定 $b<1$ 的水平 | Fixed group size bound, sufficiently large total count / 组大小上限固定，总项数充分大 |

All three statements in the table use equal weights and independent groups. For example, at 5% with groups of four, the last row leaves a finite range of smaller system sizes to investigate. Its upper endpoint is unknown.\
表中的三行都针对等权、组间独立的情形。例如每组四项、水平 5% 时，最后一行把剩余总项数限制在一个有限范围内。该范围的上端点仍未知。

## Why the level can stay fixed / 为什么可以固定显著性水平

[991](991-uniform-exterior.md) controls the second moment of the threshold imposed by the other groups. [992](992-limit-shares.md) integrates each coordinate's share along a ray. Its upper bound still holds when the external thresholds differ across subsets. [993](993-variable-pairs.md) controls separated Gaussian directions. [994](994-large-systems.md) treats directions that nearly coincide and combines the estimates.\
[991](991-uniform-exterior.md) 控制其余组所产生门槛的二阶矩。[992](992-limit-shares.md) 沿一条射线逐项积分，即使不同子集面对不同外部门槛，份额上界仍成立。[993](993-variable-pairs.md) 处理彼此分离的高斯方向。[994](994-large-systems.md) 对几乎重合的方向做比较并合并各界。

The [script](../checks/check_limit_shares.py) checks 88,641 cells for the moment recursion and 63,680 individual integrals along 13,600 rays using exact arithmetic. These tests cover finite examples. The uniform probability bounds require the analytic argument.\
[脚本](../checks/check_limit_shares.py)对 88641 个配置检查二阶矩递推，并用精确算术核验 13600 条射线上的 63680 个单项积分。这些检查覆盖有限例子，一致概率界依赖解析证明。

外部组的检验在 20 个等长区间上取置换，同组用相同的随机区间编号，不同组独立。每一项可在相应区间内补上均匀小数部分，得到连续均匀边际。质量和强制质量为 $1/20$ 的整数倍，故区间内位置不影响任何检验。射线部分枚举每个 $L_i\in\{1,2,3,4\}$、二至五项的两个权重向量和五种门槛函数。按所有子集的端点切分区间，用公分母精确加总，并检查所有项同时取等号的充要条件。
