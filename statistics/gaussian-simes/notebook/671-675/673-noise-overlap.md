# 673　独立噪声趋零时，条件方差的加权积分必须比任意幂次更小

2026-12-15。条件定理，证明草稿待独立复核。采用 [672](672-localized-noise.md) 的最小元、单位方向 $u$ 和记号。设内部范数支撑点 $x\to u$，写
$$
 \tau=\sqrt{1-\|x\|^2},\qquad
 I(x)=\mathbb E\int_0^1 K_\nu(t)\frac{v_x(t)}{t}\,dt
     =\int\frac{v_x(t_s)}{t_s}\,d\Pi .
$$
则对任意 $m>0$，
$$
 \boxed{\qquad I(x)=o(\tau^m)\qquad(x\to u).\qquad} \tag{1}
$$
这是对所选最小元的必要条件。若没有这样的支撑点序列，则条件为空。

## 1　三个时间范围

记 $L=H+1/c$，取 $0<\epsilon<1/4$ 使 $L-c/\epsilon\le-1$。写 $t=t_s$、$z=y-s$、$z_t=G^{-1}(t)$、$b=|\langle x,Y\rangle|$。考虑
$$
 a=\tau^{1/4},\qquad d=\tau^{3/4}.
$$
在 $z\le\epsilon$ 上，[672 式 (1)](672-localized-noise.md) 的右边系数至多为 $-1$。在 $z>\epsilon$ 上分为以下三种情形。

* $t<a$。由 [671 式 (3)](671-near-unit-tail.md) 和 $v_x\le R_x$，这部分对 $I(x)$ 的贡献至多为 $C_N a^N$，对每个固定 $N>0$ 在 $x$ 充分接近 $u$ 时成立。
* $t\ge a$ 且 $|z_t-b|>d$。正态投影绝对值与 $b$ 相差至多 $\tau|N|$。因此 $v_x(t)\le\min(R_x(t),1-R_x(t))\le 2 e^{-d^2/(2\tau^2)}$。由 [671 式 (2)](671-near-unit-tail.md)，这部分对 $I(x)$ 的贡献至多为 $C a^{-3/2} e^{-1/(2\sqrt\tau)}$。
* $t\ge a$ 且 $|z_t-b|\le d$。记此部分连同 $z>\epsilon$ 的条件为 $E$。下一节对它使用平方差积分。

以上前两部分的贡献之和记为 $I_0$，故对每个 $m>0$，$I_0=o(\tau^m)$，取 $N>4m$ 即可。

## 2　靠近门槛时，平方差项至少放大一个趋于无穷的因子

在 $E$ 上固定数据与辅助路径。因 $z=y-s\le1-t$，有 $t\le1-\epsilon$，所以 $z_t$ 有正下界。取 $\tau$ 充分小使 $z_t\ge 4d$、$8d<\epsilon/2$。在 [667 式 (2)](../653-670/667-square-difference.md) 中把较大的余量变量写为 $s+w$，只用 $4d\le w\le8d$。令 $r=t_{s+w}$，则
$$
 r\ge t+w,\qquad z_r\le z_t-4d .
$$
第一式来自 $m$ 的 Lipschitz 常数为 1 及 $m(t_s)=s$，第二式来自 $G$ 的 Lipschitz 常数小于 1。端点 $r<1$ 由 $s+w<y$ 保证。

给定数据后可将高斯均值取为正的 $b$。由 $|z_t-b|\le d$，
$$
 1-R_x(r)\le\Phi(-3d/\tau),\qquad
 1-R_x(t)\ge\Phi(-d/\tau)-\Phi(-2d/\tau).
$$
后一式使用 $b+\tau N$ 在 $N\in[-2d/\tau,-d/\tau]$ 时处于 $[0,z_t]$。因 $d/\tau\to\infty$，上界最终至多为下界的一半。可用标准正态密度在 $[d/\tau,2d/\tau]$ 上的最小值及高斯上尾直接比较。因此 [672 式 (2)](672-localized-noise.md) 适用。

在上述区间 $k_c(z-w)\ge C_\epsilon k_c(z)$，其中 $C_\epsilon>0$，因为两个自变量都在 $[\epsilon/2,1]$。于是在 [667 式 (2)](../653-670/667-square-difference.md) 的非负积分中，仅保留此区间和 $E$，得到
$$
 \mathbb E\mathcal E_\nu(F_x/T)
 \ge C_\epsilon'\int_E\frac{v_x(t)}{t}\frac{t}{\sqrt d}\,d\Pi
 \ge C_\epsilon'\tau^{-1/8}\int_E\frac{v_x(t)}t\,d\Pi .
$$
这里 $tr\cdot v_x(t)/(4t^2)\ge v_x(t)/4$，而 $\int_{4d}^{8d}\lambda(w)dw$ 是正的常数乘 $1/\sqrt d$。

## 3　合并

令 $I_E$ 为 $E$ 的贡献，$I_-$ 为 $z\le\epsilon$ 的贡献。这两个数非负，且 $I(x)=I_0+I_E+I_-$。代回 [672 式 (1)](672-localized-noise.md)，
$$
 (C_\epsilon'\tau^{-1/8}-L) I_E+ I_-\le L I_0 .
$$
括号最终大于 1。由此得到 (1)。关键是先在路径上用 $z\le1-t$ 控制靠近终点的一段，再在另一区间使用 $t_{s+w}\ge t_s+w$。不需要对给定的原测度密度作光滑性假设。
