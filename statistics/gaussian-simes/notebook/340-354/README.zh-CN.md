[English](README.md)　|　**中文**

# 340–354 · 对检验对取平均

[指数平均](349-average-criterion.md) · [平均平方较小](354-small-mean.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部草稿，待独立复核**

固定 $0<a<1$，取 $T=\log m$。对角置零，其余位置取相关系数的绝对值。草稿给出一个只用全矩阵平均值的充分条件。

$$
 \frac{1}{m^2}\sum_{i,j} \exp(C_a T\log T\, r_{ij})\le 2.
$$

对充分大的 $m$，在所有零假设均成立时，下式对整个 $0<\alpha\le a$ 区间成立。

$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le \alpha-d_a(\alpha/m)^2\log(m/\alpha)\sum_{i<j}\rho_{ij}^2 .
$$

常数和起始维数尚未算出。取 $a=0.05$ 时，目标覆盖从极小水平到 5% 的所有门槛，尚不能据此认证某个具体规模的试验。扩大证明范围不会改变原先 5% 的决策规则。

[第 354 篇](354-small-mean.md)允许少量不随维数变小的相关。固定任意 $q>0$ 后，也可以用下面这组条件。

$$
 \frac{T^2}{m^2}\sum_{i,j} r_{ij}^2\le T^{-q},\qquad
 \frac1{m^2}\sum_{i,j}\exp(C_{a,q}T r_{ij})\le 2 .
$$

<details>
<summary>为什么要证明整段显著性水平？</summary>

只凭单调性，从 5% 处的保证推不出 1% 处的保证。举一个**高斯模型以外**的例子。令 $p_1$ 在 $(0,1]$ 上均匀分布。把区间等分为 200 格，交换第 1 格与第 3 格，格内相对位置不变，其余格不动，得到 $p_2$。两项各自都均匀。

两项的规则是较小的 p 值不超过 $\alpha/2$，或两项都不超过 $\alpha$，满足任一条件就拒绝。在 5% 门槛，恰好前十格过线。在 1% 门槛，第 1、3 格满足第一条，第 2 格满足第二条，合计 $3/200=1.5\%$。这个例子不构成双侧高斯猜想的反例。

</details>

| 笔记 | 推导 |
| --- | --- |
| [340](340-flat-density.md) → [341](341-support-variation.md) | 常数密度的贡献抵消 |
| [342](342-random-pairing.md) → [343](343-average-cutoff.md) → [344](344-weak-logarithms.md) | 随机配对与弱相关下的首项 |
| [345](345-large-ranks.md) → [346](346-four-labels.md) → [347](347-pair-tail.md) | 平均平方很小时的逐对贡献 |
| [348](348-moment-bound.md) → [349](349-average-criterion.md) | 补足另一段，合并结论及两个奇异例子 |
| [350](350-averaged-rows.md) → [351](351-capped-boundary.md) → [352](352-boundary-error.md) | 行平均与排名上限 |
| [353](353-many-edges.md) → [354](354-small-mean.md) | 不交边计数与独立双块例子 |

一般猜想仍未解决。
