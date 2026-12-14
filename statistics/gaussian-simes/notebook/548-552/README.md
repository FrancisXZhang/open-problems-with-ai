# 548–552 · Three lines with gaps from 54° to 66° / 三条直线的间隔在 54° 至 66° 之间

[English proof](proof.md) · [中文证明](548-three-sectors.md) · [Checks / 复算](../../REPRODUCE.md)

**Proof draft for a special case, pending independent review / 特例证明草稿，待独立复核**

Take three unoriented lines through the origin in a plane. The three successive gaps over half a turn must each lie in $[54^\circ,66^\circ]$. Project the same standard Gaussian vector onto each line. The draft gives a strict two-sided Simes bound for every level and every positive allocation of mass, including any number of copies of each line.\
在半圈内依次排列三条过原点的直线，含首尾相接的三个间隔均须在 54° 至 66° 之间。对同一个平面标准高斯向量在三条线上的投影，草稿覆盖任意显著性水平、任意正权重，也允许每条线重复任意多次。

| Note / 笔记 | Main step / 关键步骤 |
| --- | --- |
| [548](548-three-sectors.md) | Probability formula and explicit deficit / 概率分解和显式余量 |
| [549](549-angle-trace.md) | Cancellation between two choices of the smallest projection / 跨不同最小投影的端点相消 |
| [550](550-angle-sign.md) | Maximum over weights when $\alpha\le 2\bar\Phi(0.065)$ / 对权重取最大值 |
| [551](551-high-angles.md) | Acceptance probability above that level / 更高水平的接受概率 |
| [552](552-sign-change.md) | Failure of the derivative sign near level one / 接近 1 时导数和可以变号 |

For example, at 5% with gaps $54^\circ,60^\circ,66^\circ$ in that order and weights $0.2,0.3,0.5$, the computed rejection probability is between 0.046790118456 and 0.046790118457. See the [interval calculations](../results/angle-integral-checks.txt).\
例如，取依次相邻的间隔为 54°、60°、66°，权重为 0.2、0.3、0.5，显著性水平为 5%，区间积分给出误报率约为 4.6790%。一般相关矩阵的猜想尚未解决。
