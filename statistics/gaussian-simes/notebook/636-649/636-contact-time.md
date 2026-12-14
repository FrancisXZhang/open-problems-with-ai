# 636　最后接触时刻的加权分布与单位球边界

2026-12-14。解析证明草稿，待独立复核。固定 $A,c>0$，$H=A+c$。考虑 [633](../630-635/633-bridge-variation.md) 的导数权重与最后实现点。这里采用 [635 第 2 节](../630-635/635-uniform-active.md) 的零漂移版本。用 $Y$ 表示决定原障碍 $R(t)=A\nu([0,t])$ 的随机变量，它与辅助布朗运动独立。

## 1　短区间估计

选 $b\in(A+c/3,A+2c/3)$，按 [633 第 3 节](../630-635/633-bridge-variation.md) 避开例外停止高度。对二进 $h\in(0,1)$，记
$$
 \Lambda_h(I)=\mathbb E[w_h\mathbf1_{\{t_h\in I\}}\mid Y],\qquad
 K=\frac{300}{c^3}e^{H^2/2}.
$$
则对几乎所有 $Y$ 及 $0<u\le v\le1$ 有
$$
 \boxed{\qquad
 \Lambda_h([u,v])\le K\min\left(\frac{\sqrt{v-u}}{u},\frac{6}{\sqrt u}\right).
 \qquad} \tag{1}
$$
尤其在任意固定正时刻都没有原子，即使障碍在那里跳跃也一样。这个结论指给定障碍后的加权分布。

证明。先设 $u\ge h$。在时刻 $h$ 揭示回落距离 $l=M_h-X_h$ 和其后增量，余下标量为 $m=M_h$。写 $G_h(t)=M_t-m$、$m_0=\max_{h\le t\le1}(R(t)-G_h(t))$。$G_h$ 由已揭示量决定。权重 $w_h$ 等于
$$
 W_b(m_0,l,G_h)\, j_h(m_0,l)/p_h(l).
$$
这里 $j_h,p_h$ 为零漂移下的联合和边际密度，$W_b$ 是 [635 式 (2)](../630-635/635-uniform-active.md) 的停止权重。在 $m=m_0$ 处，若权重非零，路径在 1 以前达到 $b>A$。于是 $t_h<1$。又在 $t_h$ 处路径必等于当时的运行最大值。否则因连续性，最大值在右侧一小段仍不变，而 $R$ 不减，这与最后实现点矛盾。这一条件只涉及从 $h$ 起的增量和 $l$，与 $m$ 无关。$W_b\le K$，因为 $H-b\ge c/3$ 且 $r^{-3/2}e^{-(H-b)^2/(2r)}$ 的最大值至多 $(27/c^2)^{3/2}$。

给定 $Y$，若 $w_h>0$ 且 $t_h\in[u,v]$，将 $m$ 取在 $[m_0,m_0+\epsilon]$，则
$$
 0\le\min_{u\le t\le v}(M_t-R(t))\le\epsilon,\qquad
 X_z=M_z\quad\text{对某个 }z\in[u,v].
$$
对实际布朗运动记此联合事件为 $B_\epsilon$。由对 $m$ 的条件密度积分和右侧连续性，或 Fatou 不等式，
$$
 \Lambda_h([u,v])\le K\liminf_{\epsilon\downarrow0}
   \Pr(B_\epsilon\mid Y)/\epsilon .
$$
在时刻 $u$ 再作一次相同的分解。给定回落距离 $d=M_u-X_u$ 和未来增量，最小差条件将 $M_u$ 限制在长度 $\epsilon$ 的区间内。由 [630 式 (2)](../630-635/630-bridge-stability.md) 给出 $6\epsilon/\sqrt u$ 的界。另外，记录条件要求
$$
 d\le\max_{u\le t\le v}(X_t-X_u).
$$
零漂移下 $\sup_{m,d}j_u(m,d)\le1/u$，直接用其密度公式。于是两个条件一起的概率至多 $\epsilon\sqrt{v-u}/u$，因为零漂移布朗运动在长度 $v-u$ 上的最大值期望为 $\sqrt{2(v-u)/\pi}$。这给出 (1)。若 $u<h$，把左端点改为 $h$ 或直接取空集。先对可数个有理端点证明再由外侧逼近，即得同时成立的版本。

## 2　对试探方向的连续性

沿用 [634](../630-635/634-active-directions.md)，写
$$
 Z_x=\langle x,Y\rangle+\sqrt{1-\|x\|^2}\,N,\qquad P_x=G(|Z_x|),\quad G=2\bar\Phi.
$$
$\|x\|\le1$。对 $x,x'$ 使用同一个 $N$，记
$$
 d(x,x')=\big(\|x-x'\|^2+
      (\sqrt{1-\|x\|^2}-\sqrt{1-\|x'\|^2})^2\big)^{1/2}.
$$
有绝对常数 $C$ 使
$$
 |J(x)-J(x')|\le C K\, d(x,x')^{1/2}. \tag{2}
$$
给定 $Y,N$，令 $p=\min(P_x,P_{x'})$、$q=\max(P_x,P_{x'})$。由 (1)，$J_h$ 的期望之差的绝对值至多
$$
 K\mathbb E\min\{\sqrt{q-p}/p,6/\sqrt p\}.
$$
设 $g=2\phi$、$z_t=G^{-1}(t)$。在 $0<t\le1$ 有 $g(z_t)\le C t^{3/4}$，可用 $G(z)\ge2\phi(z+1)$ 比较指数。若 $q\le2p$，则 $q-p\le C p^{3/4}|Z_x-Z_{x'}|$。若 $q>2p$，同一估计用在 $[p,2p]$ 给出 $p\le C p^{3/4}|Z_x-Z_{x'}|$。故两种情形的最小值都至多
$C p^{-5/8}|Z_x-Z_{x'}|^{1/2}$。用 Hölder 指数 $4/3,4$，有 $\mathbb E p^{-5/6}\le12$，且 $\mathbb E|Z_x-Z_{x'}|^2=d(x,x')^2$。令 $h\downarrow0$ 得 (2)。

以 $x'=r x$ 取 $r\uparrow1$，得
$$
 \sup_{\|x\|\le1}|J(x)-J(rx)|\le C K (1-r)^{1/4}. \tag{3}
$$
因为 $d(x,rx)^2\le 2(1-r)$。由 [634 第 2 节](../630-635/634-active-directions.md) 的内部弱连续性，每个 $J(r\,\cdot)$ 在整个弱单位球上连续。故 $J$ 在闭球上也弱连续，改进了此前边界的上半连续性。

[下一篇](637-score-series.md)用 (1) 证明开球内的幂级数和可逐项求导性。
