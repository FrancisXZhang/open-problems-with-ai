# 982　All independent Gaussian triples / 任意独立高斯三元组

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Statement and proof / 命题与证明](981-all-independent-triples.md) · [Checks / 核验程序](../checks/check_near_copy.py) · [Output / 记录](../results/near-copy-checks.txt)

Let $Z$ be a centered Gaussian vector with unit variances. The coordinates may form any finite number of **independent groups of size at most three**. The correlation matrix within each group may be any positive semidefinite correlation matrix. Use equal weights and two-sided p-values $p_i=2\Phi(-|Z_i|)$.\
设 $Z$ 为边际方差均为 1 的中心高斯向量。各坐标可组成任意有限个**相互独立、每组至多三项**的组，每组可取任意半正定相关矩阵。检验等权，双侧 p 值为 $p_i=2\Phi(-|Z_i|)$。

$$
    0<\alpha\le0.05
    \quad\Longrightarrow\quad
    \Pr(\exists k:\ p_{(k)}\le k\alpha/m)\le\alpha .
$$

The draft gives equality precisely when every correlation belongs to $\{-1,0,1\}$. The general conjecture with unrestricted dependence and levels remains unresolved here.\
草稿给出的等号条件是各对相关系数都属于 $\{-1,0,1\}$。组间依赖和显著性水平均不受限制的一般猜想仍未解决。

## What closes the gap / 如何补上剩余区间

[Note 973](../968-974/973-large-triples.md) left a gap when the largest absolute correlation $h$ was between 0.995 and 1. Put $t=\alpha/m$, $G=2\bar\Phi$, and $L=\sqrt{1-h^2}\,G^{-1}(3t)$.\
[第 973 篇](../968-974/973-large-triples.md)在最大相关绝对值 $h$ 介于 0.995 和 1 时仍有空档。令 $t=\alpha/m$，$G=2\bar\Phi$，$L=\sqrt{1-h^2}\,G^{-1}(3t)$。

* For $L\le0.11$, [976](976-copy-comparison.md) replaces one member of the closest pair by a copy of the other. [977](977-copy-cost.md) bounds the cost. [978](978-copy-gain.md) and [979](979-copy-sum.md) combine the favorable crossings with the slack from the resulting pair.\
  $L\le0.11$ 时，[976](976-copy-comparison.md) 将最接近的两项之一换成另一项的副本。[977](977-copy-cost.md) 控制代价，[978](978-copy-gain.md) 和 [979](979-copy-sum.md) 将有利的越线事件与合并后的二元组余量相加。
* For $L\ge0.11$, [980](980-large-scaled.md) bounds the Gaussian densities on an interval scaled by the conditional standard deviation.\
  $L\ge0.11$ 时，[980](980-large-scaled.md) 按条件标准差选取积分区间，直接估计高斯密度。

The new script checks 64 local bin configurations, 202,997 configurations including external tests, and the finite inequalities in the two estimates. Earlier checks are still needed for the range up to 0.995. The analytic reductions require independent review.\
新脚本核验 64 种组内区间编号、202997 种含外部检验的配置，以及两段估计中的有限不等式。0.995 以内仍依赖此前的检查。解析推导待独立复核。
