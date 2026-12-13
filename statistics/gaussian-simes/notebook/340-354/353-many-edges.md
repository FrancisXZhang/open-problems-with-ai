# 353　用多组互不相交的边控制大排名

2026-12-13。局部解析草稿，待独立复核。接 [352](352-boundary-error.md)。这里扩展 [345](345-large-ranks.md) 的两边计数。边的数目可以增长，因而需要控制的指数平均也随之变化。

## 1　条件

沿用 352 的定义，$m^{-10}\le\alpha\le a<1$。设
$$
 L^{-24}\le v\le(\log L)^{-64},\qquad
 d=\left\lceil 8+\frac{16\log L}{\log(1/v)}\right\rceil ,
 \qquad Q(Bd)\le2 \tag{1}
$$
其中 $B\ge 300$ 也满足 352 对 $B$ 的要求。则对充分大的 $m$，
$$
 \alpha-F_R(\alpha)\ge c'_a\alpha^2 v/L .\tag{2}
$$
常数 $c'_a$ 为正。注意 $d=O(\log L)$，且 $r=\max_{i\ne j}|\rho_{ij}|\le3/(Bd)$，故 $2dr\le1/32$。

取 $0<\eta<1/20$ 使 $ae^{8\eta}<1$。令 $H=\lceil C_H\log L\rceil,\ J=\lceil C_J\log L\rceil$，先取 $C_H$ 再取 $C_J$ 足够大，保证
$$
 (a e^{8\eta})^{H-2}\le L^{-30},\qquad
 H+2d\le\eta J .
$$
352 式 (1) 中 $J^6(1+\log J)v^{1/8}=o(1)$。只需证明 $F_R-F_J=o(\alpha^2 v/L)$。

## 2　先在实际过线位置上作一个二择一的计数

同 345 一样，用 $y=J e^{j\eta}\le m$ 的网格，$p=\min(\alpha,e^\eta y t)$。若在 $[y,e^\eta y]$ 有成功排名，则至少 $\lceil y\rceil$ 个位置的 p 值不超过 $p$。固定任意一批这样的 $\lceil y\rceil$ 个位置。以 $X_{ij}>\eta/(10H)$ 连边。考虑在这批位置中删除至多 $2d$ 个顶点后的剩余图。

若有一种删除使剩余无序边数小于 $E_0=\eta^2 y^2/(2H)$，则继续删除度数超过 $\eta y/H$ 的顶点，至多再删除 $\eta y$ 个。依次挑选 $H$ 个位置，每次禁用新选位置及其邻居。每步仍有至少
$$
 y-2d-\eta y-H-H\eta y/H\ge(1-4\eta)y
$$
种选择。得到至少 $((1-4\eta)y)^H$ 个有序的互异无边列。每个固定无边列同时过线的概率至多 $(p e^\eta)^H$，见 345 第 4 节。故此类样本在本段的概率至多
$$
 \left(\frac{\alpha e^{2\eta}}{1-4\eta}\right)^H
 \le(\alpha e^{8\eta})^H\le C_a\alpha^2 L^{-30}.
$$
这里 $-\log(1-4\eta)\le 4\eta/(1-4\eta)\le5\eta$。

否则，无论如何删去至多 $2d$ 个位置，剩下至少 $E_0$ 条边。逐次选边并删去两端，便有至少 $E_0^d$ 个有序的互不相交边列。后面通过所有固定下标的联合概率估计其期望。先允许一次删除的原因是疏松的图中许多边可能共用极少数端点。

## 3　按两种不同配对取平均

从全部位置独立均匀抽 $2d$ 次，按顺序两两配对。令 $C$ 表示各指定对都是边且所有下标互异。单对为边的概率至多 $100H^2 v/\eta^2$，所以
$$
 \Pr(C)\le(100H^2 v/\eta^2)^d .
$$
令 $M$ 为抽取位置间全部 $\binom{2d}2$ 个 $X$ 之和。对互异位置，由 $2dr\le1/32$ 和 [342 第 2 节](342-random-pairing.md)，它们同时过线的概率至多 $p^{2d}e^{6M}$。Cauchy 不等式和 342 第 1 节的随机配对给出
$$
 \mathbb E[\mathbf1_C e^{6M}]
 \le \Pr(C)^{1/2}\big(\mathbb E e^{12M}\big)^{1/2}
 \le (100H^2v/\eta^2)^{d/2} Q(24d)^{d/2}.
$$
最后一式中指数平均允许下标重复，直接在 $2d$ 个位置上随机重新配对再取 Jensen 不等式。此处无需假设指定为边的事件与 $M$ 独立。

因此第二类样本的概率至多
$$
 \frac{(mp)^{2d}}{E_0^d}(100H^2 v/\eta^2)^{d/2}2^{d/2}
 \le (C_\eta\alpha^2 H^2\sqrt v)^d
 \le \alpha^2 v^{3d/8}\le \alpha^2 v^3 L^{-6}.
$$
因为 $C_\eta H^2\le v^{-1/8}$ 对充分大 $L$ 成立，且 $d\ge8+16\log L/\log(1/v)$。有序下标还给每条边指定方向，因此计数只会增大。

两类概率对 $O_a(L)$ 段相加，与 $\alpha^2 v/L$ 的比值至多 $C_a(L^{-28}/v+v^2 L^{-4})=o(1)$，这里 $v\ge L^{-24}$。这证明 (2)。
