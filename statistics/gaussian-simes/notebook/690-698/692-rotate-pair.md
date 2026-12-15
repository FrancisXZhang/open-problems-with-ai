# 692　保留方向差，同时控制其他方向的两个负半次矩

2026-12-15。条件定理，解析证明草稿待独立复核。采用 [691](691-close-unit-pair.md) 的两个单位方向、$\sigma,d,X,W$ 和 $d_u(w)$。记
$$
 h_0=\frac1{d\sqrt{\log d}},\qquad
 m_K=\mu\{w:\sigma^2<d_u(w)\le K/d\},\quad K\ge1 .
$$
存在固定的 $b_0>0$ 和 $C_0<\infty$，与 $K$ 无关，使对每个固定 $K$ 和充分小的 $\sigma$，
$$
 \boxed{\quad
 I(u,v)\ge b_0 h_0\, e^{-d/8}
     \exp[-C_0(1+\sqrt d+m_K^2/h_0+d/K)] .
 \quad} \tag{1}
$$
这里 $K$ 仅是距离截断常数，密度仍记为 $K_\nu$。

## 1　从一组稀有样本取得残差限制

分解公共正态序列为 $X$ 和与之独立的正交补 $Y_\perp$，$W$ 是后者中的一个标准正态坐标。对每个 $w$ 写
$$
 Z_w=\langle u,w\rangle X+Q_w,\qquad
 Q_w=\langle w,Y_\perp\rangle+\sqrt{1-\|w\|^2}\,N,
$$
$N$ 表示积分中再抽的独立私有噪声。$Q_w$ 的边际标准差是 $d_u(w)$。对 $s>0$ 定义
$$
 D_s(Y_\perp)=\int\mathbb E_N e^{s Q_w^2}\,d\mu(w).
$$
存在固定 $s_0>0$，使 [691 式 (2)](691-close-unit-pair.md) 的事件上 $D_{s_0}\le d^{1/8}$。事实上 $Q_w^2\le2Z_w^2+2X^2$，$e^{Z_w^2/2}\le1/P_w$。对 $0<\lambda\le1/4$，用 $\nu([0,p])\le\min(1,C\sqrt{dp})$，在 $1/d$ 分段积分有 $\int p^{-\lambda}\,d\nu(p)\le C' d^\lambda$。于是 $D_s\le C' d^{4s+2s C_2^2}$，其中 $C_2$ 来自该篇式 (2)。选 $s_0$ 使指数严格小于 $1/8$ 且 $4s_0\le1/4$ 即可。

还可以要求
$$
 \int_{\{d_u(w)\le\sigma^2\}}
   \Pr_N\{|Q_w|>C_3\sigma^2\sqrt d\}\,d\mu(w)\le e^{-d}. \tag{2}
$$
其左边的无条件均值至多 $2e^{-C_3^2 d/2}$，由 Markov 不等式取充分大 $C_3$，违反 (2) 的概率至多 [691 式 (2)](691-close-unit-pair.md) 的概率下界的一半。去掉对 $X$ 和 $B$ 的限制后得到一组只依赖 $Y_\perp$ 的事件 $\mathcal G$，满足
$$
 \Pr(\mathcal G)\ge e^{-C_4d},\quad
 c_2 h_0/\sigma\le |W|\le C_2\sqrt d,\quad
 D_{s_0}\le d^{1/8},\quad\text{以及 (2)} .
$$

## 2　让残差适度缩小

取固定大整数 $k\ge4$，$\theta=1/\sqrt k$。给定 $\mathcal G$ 中一个输入，设
$\widetilde Y_\perp=\theta Y_\perp+\sqrt{1-\theta^2}Y'_\perp$，其中撇号是独立副本。输出 $Q_w$ 中的私有噪声也可写为 $\theta N+\sqrt{1-\theta^2}N'$，因为最后总对它取平均。以下只在单个方向积分时做这个替换。关于无限序列的等式可在各投影的均方极限中解释，再由 Fubini 对 $\mu$ 几乎处处使用。

由一维正态积分，取 $3\theta^2/2\le s_0$ 时
$$
 \mathbb E[D_{3/8}(\widetilde Y_\perp)\mid Y_\perp]
       \le 2 D_{s_0}(Y_\perp)\le 2d^{1/8}. \tag{3}
$$
另抽独立标准正态 $\widetilde X$ 和独立均匀 $U\in[1,2]$。限制到 $\mathcal H$，要求 $W'$ 与 $W$ 同号且 $|W'|\le2$，$\widetilde X$ 与 $W$ 异号且 $1\le|\widetilde X|\le3/2$。这个事件的条件概率为绝对常数 $\pi_0>0$。此时
$$
 \theta c_2 h_0\le \sigma|\widetilde W|
       \le \sigma(C_2\sqrt d+2)=o(1).
$$
因此输出的两个 p 值中较小者为 $\widetilde p=G(|\widetilde X|)$，二者之差至少 $2\phi(3/2)\theta c_2 h_0$。取 $\delta=b_0 h_0$，固定 $0<b_0<\phi(3/2)\theta c_2$，令 $t=G(|\widetilde X|)+\delta U$。在 $\mathcal H$ 上，$t$ 落入两者之间且在固定紧子区间内。

## 3　输出测度的两个积分

用 [677](../676-689/677-offset-interval.md) 的 $L_-,L_+(t)$，此处均针对输出数据。在 $1\le|\widetilde X|\le3/2$ 上，
$L_-\le C D_{3/8}(\widetilde Y_\perp)$，因为 $G(|a+z|)^{-1/2}\le C e^{3z^2/8}$ 对 $|a|\le3/2$ 成立。由 (3)，在 $\mathcal H$ 上不满足 $L_-\le C d^{1/4}$ 的条件概率趋零。

对于 $L_+(t)$，限制 $1\le|\widetilde X|\le3/2$，估计时去掉 $\mathcal H$ 的其他限制。分三段对 $w$ 积分。

* $d_u(w)>K/d$ 时，给定输入、$\widetilde X,U$ 后，输出该方向的正态标准差至少 $\sqrt{1-\theta^2}\,d_u(w)$。同 [677 第 2 节](../676-689/677-offset-interval.md)，该组条件期望至多 $C\sqrt{d/K}$。
* $\sigma^2<d_u(w)\le K/d$ 时，仅用 $U$ 平均，贡献至多 $2m_K/\sqrt\delta$。
* $d_u(w)\le\sigma^2$ 时，只要输出残差绝对值至多 $\delta/2$，该方向的 p 值就小于 $t$。因为 $1-|\langle u,w\rangle|\le\sigma^4$ 且 $G$ 的 Lipschitz 常数小于 1。又 $\sigma^2\sqrt d=o(\delta)$，由 $d\le C_0'/\sigma$ 直接得到。故使用 (2) 和新增残差的正态尾界，输出残差超过 $\delta/2$ 的条件概率对该组积分至多
$e^{-d}+2e^{-c_3\delta^2/\sigma^4}$。再用 $U$ 平均，贡献至多这个上界乘 $2/\sqrt\delta$，趋于零。

因此由 Markov 不等式，给定任意上述输入，在输出上至少有固定的 $\pi_1>0$ 的概率同时有 $\mathcal H$ 和
$$
 L_-\le C d^{1/4},\qquad
 L_+(t)\le C(1+\sqrt{d/K}+m_K/\sqrt\delta).
$$
可取 $\pi_1=\pi_0/2$，不依赖 $k,K$。把 $\mathcal H$ 放宽为 $1\le|\widetilde X|\le3/2$、$\widetilde p=G(|\widetilde X|)<t<\widetilde q$，使成功事件只用输出和 $U$ 判定。

## 4　放大概率

沿用 [642 第 4 节](../636-649/642-atom-comparison.md) 的正交变换。取 $k$ 个独立残差序列，第一列全为 $\theta$ 的正交矩阵作用于这些副本。输出各自另配独立的 $\widetilde X,U$。不加条件时 $k$ 个输出相互独立且分布正确。给定第一个输入属于 $\mathcal G$ 的具体取值，各输出分别有上述条件分布。成功个数的条件期望至少为 $k\pi_1$，所以至少 $k\pi_1/2$ 个成功的条件概率不小于 $\pi_1/2$。若单次无条件成功概率为 $p_*$，则
$$
 2^k p_*^{k\pi_1/2}\ge (\pi_1/2)e^{-C_4d}.
$$
先固定足够大的 $k$ 使 $2C_4/(k\pi_1)<1/8$ 并满足 (3) 的要求，然后取充分小的 $\sigma$，得 $p_*\ge e^{-d/8}$。

最后给定输出数据时，切点在长度 $\delta$ 的区间上均匀。在成功事件上用 [677 第 3 节](../676-689/677-offset-interval.md) 的 $K_\nu$ 下界。由 $I(u,v)\ge\delta\,\mathbb E[\mathbf1_{\{\text{成功}\}} K_\nu(t)]$，并将固定 $b_0$ 的影响计入 $C_0$，得到 (1)。
