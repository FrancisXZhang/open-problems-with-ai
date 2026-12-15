# 736　相近方向、降维和有限分块表

2026-12-15。解析证明草稿待独立复核。一般双侧高斯 Simes 猜想尚未解决。

## Results and scope

For the original finite Simes test, suppose $R=R_k\oplus I_{m-k}$ with arbitrary Gaussian correlation matrix $R_k$. Write $F$ for its rejection probability, $\tau=\alpha k^2/m\le1$ and $\ell=1+\log(1/\tau)$. The draft derives
$$
 (F-\alpha)/(1-\alpha)\le C\tau^{3/2}\ell^3 .
$$
Under $1/2\le\alpha<1$ and $(1-\alpha)\sqrt m\le D$ it also gives a positive contribution to the lower bound on $(\alpha-F)/(1-\alpha)$ from pairs of nearly parallel directions. This restricts the geometry of a possible counterexample. The error can still exceed the positive contribution.

For the auxiliary ratio $Q$, the coefficient of $A^2$ at small total height $A$ is a pair integral, possibly infinite. For uniform directions on the two-dimensional sphere in $\mathbb R^3$, the draft gives $Q-1\sim A^2\log z_{A^2}$ with coefficient exactly 1. Here $2\bar\Phi(z_p)=p$ and the auxiliary remainder parameter $c$ is fixed and positive.

One proposed reduction fails. In each dimension $d\ge3$ there is a finite table with equal heights and $Q>1$ such that **every** orthogonal projection to a proper subspace of dimension at least two, followed by normalization, strictly increases $Q$. This does not settle what happens when starting below 1.

## 1　哪些结论直接涉及原问题

[733](733-three-masses.md) 对一部分检验相互独立且独立于剩余检验的情形，改进了拒绝率超过显著性水平时的误差上界。要点是保留两个上界中较小的一个，再对第三大质量积分。这个结论允许任意显著性水平，但需要 $\tau=\alpha k^2/m\le1$。

在上述附加水平条件下，[734](734-angle-scales.md) 让同一对检验在多个互斥的质量区间中贡献正余量。令 $\ell=1+\log(1/\tau)$。若 $F\ge\alpha$，那么前 $k$ 项中夹角正弦落在 $[1/(2\sqrt\ell),2/\sqrt\ell]$ 的对数除以 $k^2$，在 $\tau$ 很小时至多为 $C_D\sqrt\tau\,\ell^2$。

[735](735-orthogonal-groups.md) 把成对限制变成到正交直线的平均距离上界。若 $R_k$ 的秩为 $d$，当 $d\sqrt\tau\,\ell^3\to0$，满足上述假设且 $F\ge\alpha$ 的表，其相关部分必能按平均距离逼近一组正交轴。少数远离各轴的检验仍可能影响结论。

## 2　辅助量为什么有用

[726](726-central-slices.md) 说明，对任意给定的秩上限，存在严格反例等价于有相应秩的某个辅助表达到 $Q<1$。在第一个可能失败的秩上，每个中心截面的条件比值都严格大于 1，直接积分的界却有损失。

[727](727-projection-sign.md) 和 [728](728-weight-independent.md) 从两项相关开始，检查随机投影和仅看方向选择映射会带来的代价。[729](729-small-height.md) 推出有限截断误差界，[730](730-near-parallel.md) 再算尽二元系数的一个常数。若 $r$ 为绝对相关，则 $r\uparrow1$ 时 $J_{c,0}(r)\sim2/(1-r^2)$，而 $r=1$ 时恰有 $J_{c,0}(1)=0$。因此不能把几乎重合的一对直接按完全重合处理。

[731](731-sphere-rates.md) 给出球面均匀方向在二、三和更高维的不同渐近式。[732](732-adaptive-projection.md) 用这些差别构造固定等高度表，即使允许看完表中的全部方向和高度再选降维映射，也无法逐表保证 $Q$ 不增加。此处选择映射时不能使用随机高斯样本。辅助参数 $A$ 趋于零与原检验的显著性水平趋于零是两个不同的极限。

## 3　复算范围

[程序](../checks/audit_sphere.py)使用 Python 标准库和[已有的求积节点函数](../checks/audit_finite_directions.py)。[记录](../results/sphere-audit.txt)包含以下核对。

* 整数或有理数计算覆盖 1,628 个投影法向量、229,635 个保留最大两项的判定、496 个负四阶矩、98,280 张五项质量表和五个带权顶点的全部 1,024 种近邻图。近邻图只核对单步分组的加权计数，允许图本身不来自欧氏向量。
* 用 80 和 120 个节点的 Gauss–Legendre 求积核对中心截面损失、二阶相关导数，以及 [730](730-near-parallel.md) 中 $B$ 的两种积分表达。小角度下对四个固定的 $u$ 比较缩放后的 $B$ 和极限函数。大分位数使用正态尾与密度之比的截断渐近式。
* $K_2,K_3,K_4$ 是截断求积的浮点估计。$K_3=1$ 另有解析推导，见 [730 第 3 节](730-near-parallel.md)。浮点比较没有真值区间证书。有限检查不能验证连续极限、任意维数的结论或一般猜想。
