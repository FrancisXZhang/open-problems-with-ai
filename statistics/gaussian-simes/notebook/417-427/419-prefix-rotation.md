# 419　保留公共高斯变量的前段比较

2026-12-14。解析推导，待独立复核。沿用 [417](417-near-partners.md) 的 $M\le C$ 及水平区间。取独立的 $Y,X\sim N_m(0,R)$，令
$$
 \ell=100\log\log T,\quad \sigma^2=\ell/T,\quad b=\sqrt{1-\sigma^2},\quad Z=bY+\sigma X .
$$
$Y$ 和 $Z$ 都有原分布。在底层标准高斯空间写各坐标为单位向量上的投影。以下梯度、凸集均在底层空间取。设
$$
 W=(\log T)^{1/10},\quad V=T-W,\quad
 H_t(Y)=\frac{e^t}m\#\{i:|Y_i|\ge z(t)\},\quad P(Y)=\sup_{0\le t\le V} H_t(Y).
$$

## 1　共同网格

置 $d=W^{-1/8},\ \rho=d^5,\ L=1000\log(1/d)$。对 [391](../390-397/391-log-gradient.md) 的
$$
 U_t=\int_0^\infty e^{-(1-d)u} H_{(t-du)_+}\,du,\quad
 f_t=\log(h+U_t),\quad D_t=\|\nabla f_t\|^2/A(t),
 \quad A(t)=(\phi(z(t))/\bar\Phi(z(t)))^2
$$
改进高次矩估计。其第 3 节用两个独立指数变量把两个软化门槛都降低到 $s=(t-d\max(U,U'))_+$。改用 [418 式 (1)](418-pair-band.md)，得到
$$
 \mathbb E S_i(t)S_j(t)
 \le C e^{tf(r_{ij})}\mathbb E e^{2d\max(U,U')}
 \le C'e^{tf(r_{ij})}.
$$
对 $r>\rho$，$\int_0^V e^{tf(r)}dt\le e^{Tf(r)} e^{-W\rho}/\rho$。代入 391 式 (2) 中的 $N_t$，并沿用该篇第 3 节末的分支估计，得到
$$
 \int_0^V\mathbb E D_t^{10}\,dt
 \le C d^{-20}(d^{45}+ M\rho^{-1}e^{-W\rho}).\tag{1}
$$

令 $b_t^2=(1-L/A(t))_+$，$P_c$ 为相关参数为 $c$ 的高斯平均算子。按 [392 第 2 节](../390-397/392-rotation.md) 的旋转公式，下列两个量的 20 次矩之和至多 $C(L+\ell)^{10}\mathbb E D_t^{10}$，
$$
 |f_t(Y)-f_t(Z)|,\qquad
 (f_t(Y)-\log(h+P_{b_t}U_t(Y)))_+ .
$$
第一个量使用 $(1-b^2)A(t)\le 2\ell(1+T)/T$，第二个量用条件 Jensen。取 0 和步长 $d$、均匀偏移的网格点直到 $V$ 之前。由 (1) 及 Markov 不等式，存在确定的偏移量使两种量有任何一项在网格上超过 $d$ 的概率至多
$$
 C(L+\ell)^{10}d^{-41}(d^{45}+ M\rho^{-1}e^{-W\rho})=o(1).
$$
这里 $\ell=O(\log(1/d))$，$W\rho=d^{-3}$。这个比较重新估计了失败概率，未套用 392 的时间区间假设。

## 2　逼近整个前段最大值

对两个输入均有 $H_t\le U_t\le(1-d)^{-1}\sup_{s\le t}H_s$，且左网格点 $v$ 满足 $H_t\le e^d H_v$。由 [306 式 (4)](../305-309/306-smoothed-maximal.md)，$\mathcal M=\sup_{t\ge0}H_t$ 满足 $\Pr(\mathcal M>x)\le e/x$。故网格上的第一种比较给出 $P(Y)-P(Z)=o_{\Pr}(1)$。

用 [392](../390-397/392-rotation.md) 的 $B_v$ 和 [393 第 3 节](../390-397/393-moving-noise.md) 的凸延长 $C_v$，令 $Q=\max_v C_v(Y)$。第二种比较与 392 第 3 节的截断给出 $P(Y)\le e^{4d}Q+4dh$，失败概率为 $o(1)$。由 [403 式 (2)](../398-405/403-prefix-equivalence.md)，$Q\le P(Y)+2d^4\mathcal M(Y)$。于是
$$
 |Q-P(Y)|+|Q-P(Z)|=o_{\Pr}(1).\tag{2}
$$
这里 393 的延长误差和 403 的上界仅使用 $L,d$ 及 $b_v$ 的定义。

## 3　前段结束时的积分

记 $E=\{Q\ge h\},\ D=E^c$。$D$ 为中心对称开凸集。按 393 第 4 节在网格上逐次用门槛 $h$ 检查，保留未过线区域上最后的积分。每次首次过线时在 $\mathcal M(Y)\le1/d$ 上有 $B_v\ge h-d^3$，故
$$
 (h-d^3)(\Pr(E)-ed)+\mathbb E[\mathbf1_D H_V(Y)]\le1 .\tag{3}
$$
同样对 $a=(1+h_-)/2$ 使用，有 $\Pr(Q<a)\ge p_0>0$。第 403 篇第 3 节的凹性比较可取两个端点 $h-2\eta,h+2\eta$，故对充分小的固定 $\eta>0$，
$$
 \Pr(|Q-h|\le\eta)\le C\eta,\qquad
 \Pr(D,H_V(Y)\ge h-\eta)+\Pr(D,H_V(Z)\ge h-\eta)\le C'\eta+o(1).
$$
后一式用 (2)。由此 $E$ 与两个真实前段越界事件的对称差概率都趋零。只在第一个事件中保留 $Y$，后面可在给定 $Y$ 时分析 $Z$ 的极小 p 值。
