# 677　在偏离中心的一小段时间上估计积分下界

2026-12-15。解析证明草稿待独立复核。本篇允许任意 $\mu$，固定 $A,c>0$。对 $0<\tau=\sqrt{1-\|x\|^2}\le1/2$，取 [676](676-linear-noise.md) 的 $X,F,I_1$，定义
$$
 \sigma_x(w)=\sqrt{1-\langle x,w\rangle^2},\qquad
 M_x(r)=\mu\{w:\sigma_x(w)\le r\}.
$$
存在常数 $\delta_0>0$ 和 $C\ge1$，使得当 $0<\delta\le\delta_0$、$2\tau\le r\le1$ 时，
$$
 \boxed{\quad I_1(x)\ge C^{-1}\delta
   \exp\left[-C\left(1+\frac{\delta^2}{\tau^2}
             +\frac{M_x(r)^2}{\delta}+\frac1r\right)\right].\quad} \tag{1}
$$
常数可依赖 $A,c$。若不在最小元附近，本篇允许 $I_1$ 为无穷。对充分小的 $\tau$，用 $\delta=\tau,\ r=1$ 可得
$$
 I_1(x)\ge \exp(-C_0/\tau). \tag{2}
$$

## 1　先随机选切点

令 $E=\{1\le X\le3/2\}$，其概率有绝对正常数下界 $\pi_0$。再用独立的 $U\sim{\rm Unif}[1,2]$ 取 $t=G(|X|)+\delta U$，只在 $E$ 上使用它。取 $\delta_0$ 使 $G(1)+2\delta_0<G(1/2)$。于是 $t$ 落在固定紧子区间，$1/2\le z_t\le3/2$，$|z_t-X|\le C_1\delta$。由
$$
 F(t)=\phi((z_t-X)/\tau)(1-e^{-2Xz_t/\tau^2})
$$
得到 $F(t)^2\ge C_2^{-1}\exp[-C_2(\delta/\tau)^2]$。给定数据后切点在长度 $\delta$ 的区间上均匀，故
$$
 I_1(x)\ge C_2^{-1}\delta e^{-C_2(\delta/\tau)^2}
       \mathbb E[\mathbf1_E K_\nu(t)] .
$$
这里切点只用于积分下界，变分所选的方向和权重仍然是确定的。

## 2　两种方式控制右边的负半次矩

令 $L_-=\int p^{-1/2}\,d\nu(p)$，$L_+(t)=\int_{(t,1]}(p-t)^{-1/2}\,d\nu(p)$。有 $\mathbb E L_-=2$。对右边有
$$
 \mathbb E[\mathbf1_E L_+(t)]
 \le 2M_x(r)/\sqrt\delta+C_3/\sqrt r . \tag{3}
$$
对 $\sigma_x(w)\le r$ 的方向给定全部数据和该方向私有噪声产生的 $p$。仅对 $U$ 平均，任意长度 $\delta$ 的区间上 $\mathbf1_{\{t<p\}}(p-t)^{-1/2}$ 的积分至多 $2\sqrt\delta$。这一步不受该方向与 $X$ 接近程度的影响。

对 $\sigma_x(w)>r$ 的方向只给定 $X,U$。用独立私有噪声生成 $Z_w$，其条件方差为
$$
 1-\frac{\langle x,w\rangle^2}{\|x\|^2}
     =\frac{\sigma_x(w)^2-\tau^2}{1-\tau^2}\ge 3r^2/4 .
$$
在 $E$ 上，$p=G(|Z_w|)>t$ 时 $|Z_w|\le3/2$，故这部分 $p$ 的条件密度至多 $C_4/r$。对 $p-t\le r$ 积分得到 $2C_4/\sqrt r$，其余至多 $1/\sqrt r$。对两组方向按 $\mu$ 平均即得 (3)。

## 3　从两段的通过概率得到下界

由 Markov 不等式，至少有 $\pi_0/2$ 的概率同时满足 $E$、
$L_-\le C_5$ 和 $L_+(t)\le C_5(M_x(r)/\sqrt\delta+1/\sqrt r)$。在固定紧子区间上，由 [645 式 (1)](../636-649/645-split-density.md) 和 [647 式 (1)](../636-649/647-density-positive.md)，
$$
 K_\nu(t)\ge C_6^{-1}\exp[-C_6(1+L_-^2+L_+(t)^2)] .
$$
这里分段后高度乘负半次矩在左边至多为 $A L_-$，右边为 $A L_+(t)$，无质量的一段因子取 1。将此下界代回第 1 节即得 (1)。与 [674](../671-675/674-concentration-obstruction.md) 不同之处在于 $\delta$ 可以大于 $\tau$，从而降低右侧近邻贡献所导致的代价。
