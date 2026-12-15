# 1015　A deletion obstruction at every level / 每个水平都有删项障碍

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](1013-any-level-deletion.md) · [Positive integral / 正积分](1012-deletion-sign.md) · [Checks / 核验说明](1014-limit-checks.md) · [Code / 程序](../checks/check_deletion_limit.py) · [Output / 记录](../results/deletion-limit-checks.txt)

**The Gaussian Simes conjecture remains unresolved.** This result concerns a proposed proof by induction.\
**高斯 Simes 猜想仍未解决。** 这里的结果针对一种归纳证明方法。

Fix any level $0<\alpha<1$. There are positive definite Gaussian correlation matrices with every off-diagonal entry strictly positive for which removing **any one test** and dividing the same level equally among the remaining tests strictly decreases the rejection probability. The original probability is already below $\alpha$.\
任意固定 $0<\alpha<1$。可以构造正定、全部非对角元严格为正的高斯相关阵，使得**无论删去哪一项**，只要保持总显著性水平不变、把权重在剩余项中均分，拒绝概率都会严格降低。原来的拒绝概率也已经小于 $\alpha$。

$$
                  \max_i F_{-i}(\alpha)<F_m(\alpha)<\alpha .
$$

The matrix may depend on $\alpha$. For any fixed cap $b<1$, the construction works for every $0<\alpha\le b$ and every sufficiently large multiple of four. The starting dimension is unknown. A [separate interval certificate](../1007-1009/1008-all-deletions.md) gives a concrete example with 512 tests at 5%.\
相关矩阵可以随 $\alpha$ 变化。给定任一固定的上限 $0<b<1$，当总项数是充分大的四的倍数时，这个构造对全部 $0<\alpha\le b$ 都有效。维数起点未知。另有一份[区间证书](../1007-1009/1008-all-deletions.md)，在 5% 水平给出 512 项的具体例子。

## Proof outline / 证明提要

Use independent Gaussian pairs and duplicate each coordinate. All single deletions are equivalent by symmetry. The construction then adds common and independent noise to obtain a positive definite matrix. The key is the sign of a small difference between two second-order coefficients.\
从独立高斯二元组出发，每个坐标复制成两份，由对称性所有单项删除等价。最后加入共同噪声和独立噪声，使矩阵正定。关键是判断两个二阶系数之间一个很小的差的符号。

| Note / 笔记 | Step / 步骤 |
| --- | --- |
| [1007](../1007-1009/1007-symmetric-deletion.md) · [1008](../1007-1009/1008-all-deletions.md) | Bound the density remainder and count the sets selected at two thresholds / 控制密度余项并计算两道门槛的入选集合分布 |
| [1010](1010-deletion-limit.md) | Keep the first-order change when one representative loses half its mass / 保留一个代表失去半份质量时的一阶变化 |
| [1011](1011-deletion-transform.md) | Convert the resulting series to a one-dimensional integral / 将所得级数转成一维积分 |
| [1012](1012-deletion-sign.md) | Integrate by parts and use $s<(1-s^2)/(-2\log s)<1$ for $0<s<1$ / 分部积分并使用对数平均数的严格界 |
| [1013](1013-any-level-deletion.md) | Transfer the sign to finite positive definite systems / 把极限符号转回有限维正定系统 |
| [1014](1014-limit-checks.md) | Check exact polynomial identities and compare the original series with the final integral / 核对多项式恒等式，分别从原级数和最终积分复算 |

Earlier notes include [an eight-test example at high levels](../001-050/11-dimension.md) and [examples for small levels](../1007-1009/1007-symmetric-deletion.md). This argument covers every fixed level between 0 and 1. It leaves open proof methods that change the weights differently or add a correction term.\
早先有[高水平下的八项例子](../001-050/11-dimension.md)和[小水平下的例子](../1007-1009/1007-symmetric-deletion.md)。这次覆盖了 0 与 1 之间的每个固定水平。其他权重调整或带补偿项的证明方法仍值得研究。
