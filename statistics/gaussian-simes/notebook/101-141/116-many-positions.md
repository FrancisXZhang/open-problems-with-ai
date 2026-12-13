# 116　一次涉及很多坐标的项，以及只涉及两个坐标的项

2026-12-13。证明草稿。设 $0<r<1$ 固定，$R$ 的谱偏差 $\|R-I\|_{\rm op}\le r$，$m\ge16$。记
$$
t=\alpha/m,\quad \delta=1-\alpha,\quad w=t/\delta^2,\quad
\rho_{ab}=|R_{ab}|\ (a\ne b),\quad
\mu=\frac1m\sum_{a<b}\rho_{ab}^2,\quad
e(s)=\frac{1-s}{1+s}.
$$
本篇考虑 $w\downarrow0$，包含固定维数下 $\alpha\downarrow0$、固定水平下 $m\to\infty$ 以及 $\alpha\to1$ 但 $m\delta^2\to\infty$ 的序列。记
$$
\mathcal L(w)=\frac1m\sum_{a<b}\rho_{ab}^2 w^{e(\rho_{ab})},\qquad
\mathcal L(w)\ge \mu w\quad(0<w\le1).
$$
使用 [103](103-symmetric-hermite.md) 的对称 Hermite 展开。$k$ 为一个乘积涉及的不同坐标数，$2d$ 为总次数。每个有指标的坐标次数至少为 2，故 $d\ge k$。

## 1　支撑为二的实际下界

记 $\alpha-F_\rho$ 为只留一个相关系数 $\rho$、其余项独立时的总余量。对任何固定 $\kappa>0$，存在 $c_{r,\kappa}>0$，使 $w$ 充分小后
$$
\alpha-F_\rho\ge c_{r,\kappa}\,\delta\, t\,\rho^2 w^{e(|\rho|)+\kappa}\quad(|\rho|\le r).
\tag{1}
$$
于是支撑为二的贡献之和至少 $c_{r,\kappa}\delta\alpha w^\kappa \mathcal L(w)$。

**证明。** 翻号取 $\rho\ge0$。沿用 [105](105-independent-pair.md) 的 $U,W$。先找一组档，使
$$
P\{c w\le W\le C w,\ W/3\le U\le 2W/3\}\ge c\delta.\tag{2}
$$
若 $\alpha<1/2$，只取 $W=2t,\ U=t$，其概率 $\delta(1-2t)^{m-3}\ge c\delta$，而 $t\le w\le4t$。若 $\alpha\ge1/2$，写 $s=\delta^{-2}\ge4$，$w\le1/64$ 保证 $s\le m/32$。当 $s<32$ 同样取 $W=2t$，用 $2t\le2/m$ 即可。当 $s\ge32$，对 $\lceil s/8\rceil\le l\le\lfloor s/4\rfloor$ 取 $W=lt$，再取中间三分之一的 $U$。由 105 式 (4) 每个 $l$ 概率至少 $c\delta/l$，求和得 (2)。

写 $z=G^{-1}(W),\ G(x)=2\bar\Phi(x),\ \sigma=\sqrt{1-\rho^2}$。在 (2) 的档中 $w$ 充分小后 $z\ge1$。只取 $3W/4\le G(x)\le7W/8$，则 $J(x)\ge1/8$，$x\ge z$ 且 $x-z\le\log(4/3)/z$，后一个界由向右平移尾积分得到。因 $\rho\le r<1$，$w$ 充分小后 $0\le z-\rho x\le(1-\rho)z$，所以
$$
\begin{aligned}
\phi_\sigma(z-\rho x)-\phi_\sigma(z+\rho x)
&=\phi_\sigma(z-\rho x)(1-e^{-2\rho x z/\sigma^2})\\
&\ge c\,\rho\,\phi(z)\exp(\rho z^2/(1+\rho)).
\end{aligned}
$$
所取区间长至少 $W/(16\phi(z))$。由正态尾单次分部积分，$W\ge c e^{-z^2/2}/(1+z)$，另有 $z^2\le2\log(1/W)$。于是
$$
W\exp(\rho z^2/(1+\rho))
\ge c\, W^{e(\rho)} (1+z)^{-2\rho/(1+\rho)}
\ge c_\kappa w^{e(\rho)+\kappa}.
$$
由 [105 式 (5)](105-independent-pair.md) 或 [107 式 (1)](107-spectrum-audit.md) 代回即得 (1)。小 $\rho$ 时仍完整保留了 $\rho^2$。

## 2　支撑足够多的项

在 103 式 (3) 中，存在固定整数 $K=K_r\ge4$，使全部 $k\ge K$ 项的绝对值之和至多
$$
C_r\delta\alpha\,\mu w^2.\tag{3}
$$
这里绝对值在相同分拆合并后取。取 $q=(1+r)/2,\ \beta=e(q)>0$。按 [107 式 (2)](107-spectrum-audit.md) 及分拆计数（直接用 $D=(R-I)/r$ 缩放），高斯侧每一总次数 $2d$ 的系数绝对值之和至多
$$
C_r \mu\,r^d \exp(C\sqrt d\log(2+d)).
$$
由 [115 式 (1)](115-local-projection.md) 中全部 $s_i=q$，用 $\sqrt{N_{\boldsymbol k}}\le m^{k/2}$ 得到独立侧
$$
|E_I[\mathbf1_A P_{\boldsymbol k}]|
\le (C_q k)^{2k}\delta\,\alpha^{k/2} q^{-d} w^{k\beta/2} .\tag{4}
$$
选 $K$ 使 $K\beta/4\ge2$。若 $K\le k\le w^{-\beta/16}$，充分小的 $w$ 保证 $(C_q k)^{2k}\le w^{-k\beta/4}$。于是 (4) 至多 $\delta\alpha q^{-d} w^2$。利用 $r/q<1$ 按 $d$ 求和得到 (3) 的这一部分。

当 $k>w^{-\beta/16}$，必有 $d>w^{-\beta/16}$。若 $\alpha\ge1/2$，由 [108 式 (5)](108-poisson-ballot.md) 得独立侧至多 $\delta\exp(Cd^{3/4})$。若 $\alpha<1/2$，独立侧直接由二阶范数界控制为 1，此时 $\delta\ge1/2,\ \alpha=m\delta^2 w\ge w$。因此两种情况均可用 $2\delta\alpha w^{-1}\exp(C d^{3/4})$。相乘再求和，指数尾部 $\sum_{d>w^{-\beta/16}} r^d\exp(C' d^{3/4})$ 比 $w^3$ 更小，故同样得到 (3)。

**接下来只需处理中间项。** $3\le k<K$，$k$ 有固定上界但每个位置的次数可以任意大。此时 115 的 $(Ck)^{2k}$ 可以直接进常数。具体见 [117](117-cluster-projection.md)。
