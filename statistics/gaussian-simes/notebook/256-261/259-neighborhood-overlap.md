# 259　合并前后的单组重叠与极小概率事件

2026-12-13。解析证明草稿，待独立复核。沿用 [257](257-neighborhood-groups.md)、[258](258-neighborhood-count.md)。以 $i$ 标组及其代表，$X_k$ 为实际投影，$Z_i$ 是代表投影，组内先统一调号。记 $p_i=G(|Z_i|)$，组总重 $W_i$，$A_i,B_i$ 是真实和代表的单组成功事件，$I,I^0$ 是两个系统的拒绝指示。设
$$
 n_A=\sum_i\mathbf1_{A_i},\quad n_B=\sum_i\mathbf1_{B_i},\quad
 H= I-I^0-n_A+n_B .
$$
本文与下一篇的目标为 $\mathbb EH\le o(\alpha^{1+1/1000} S+D)$。通过减去单组之差保留 258 式 (1) 的余量。以下只考虑 $S=\sum_i W_iR_i>0$。

## 1　一个组外事件

对固定 $i$，设 $O_i$ 是存在非空的其他代表集合 $J$，使得
$$
 p_j\le 2\alpha(W_i+W(J))\quad(j\in J),\qquad W(J)=\sum_{j\in J}W_j .
$$
对 $||Z_i|-z(W_i)|\le 1/a$，有一致的条件概率上界
$$
 \Pr(O_i\mid |Z_i|)\le\alpha^{1/15-3\delta-o(1)} . \tag{1}
$$
这是 [235 第 3 节](../235-nine-tenths.md) 的加权尾界，用 258 式 (5) 的计数。具体而言，把 $x=x_i,\ y=x_j,\ r=r_{ij}$ 分格。若 $W(J)\le W_i$，至少一个伙伴过 $4\alpha W_i$ 的门槛。单个条件尾概率至多 $\alpha^{x\lambda(r)-o(1)}$。强边格内数量至多 $\alpha^{2-J(x,y,r)-o(1)}$，而 $J(x,y,r)\le\max(x,y)+\lambda(r)\min(x,y)$，故指数差至少 $2-\max(x,y)\ge1/15$。弱边用 $\sum W_j\le1$ 或 $n\le\alpha^{-\gamma}$。在这一情形对弱边用 $x\lambda(\delta)-\gamma\ge1/15-2\delta$。

若 $Q/2<W(J)\le Q$ 且 $W(J)>W_i$，取二进制尺度 $Q$，令 $u=1+\log Q/\log\alpha\le x$。有 $\sum_{j\ne i}\min(1,2W_j/Q)\mathbf1_{\{p_j\le4\alpha Q\}}\ge1$。单项期望的幂次至少为
$$
 (\sqrt u-r\sqrt x)_+^2/(1-r^2)+(y-u)_+-o(1)\ge J(x,y,r)-x-o(1).
$$
末步见 235 式 (3)。强边仍得 $2-x$ 的差。弱边用 $n\le\alpha^{-\gamma}$，差至少 $(1-\delta\sqrt U)^2-\gamma\ge1/15-3\delta$。合计以上两种情形，本文统一使用
$$
 \Pr(O_i\mid |Z_i|)\le\alpha^{0.06} . \tag{2}
$$

## 2　确定的偏差界及一个逐样本不等式

用 [256](256-trimmed-radius.md) 的 $L_i$，向量分量为本组的 $a(X_k-Z_i)$，归一化质量 $w_k/W_i$。令
$$
 d_i=a^2R_i,\quad d=\sum_i W_id_i=a^2 S,\qquad
 \mathcal G=\{L_i\le d_i\text{ 对全部组成立}\}.
$$
由 258 式 (2)，$d\le\alpha^{199/200-o(1)}$，且 $d_i\le d/W_i\le\alpha^{199/200-\gamma-o(1)}$。称满足 $|X_k-Z_i|\le d_i/a$ 的组员为保留成员。在 $\mathcal G$ 上每组未保留总重至多为 $W_i d_i$。若 $B_i$ 发生而 $A_i$ 不发生，则
$$
 z(W_i)\le|Z_i|\le z(W_i)+3d_i/a. \tag{3}
$$
否则所有保留成员都达到 $z((1-d_i)W_i)$，因为该门槛提高至多 $2d_i/a$。故由 (2) 及 $g(z(W_i))\le C a\alpha W_i$，
$$
 \sum_i\Pr(\mathcal G,\ B_i\setminus A_i,\ O_i)
 \le C\alpha^{1+0.06}d=o(\alpha^{1+1/1000} S). \tag{4}
$$

若真实系统成功，取最大成功集的质量 $q$ 并令 $z=z(q)$。这时全部 $|X_k|\ge z$ 的坐标都已入选，否则可以加入。记 $\mathcal J$ 为其中至少有一个保留成员入选的组。在 $\mathcal G$ 上有 $q\le W(\mathcal J)+d$。对 $\mathcal J$ 非空的情形，各 $i\in\mathcal J$ 有
$$
 p_i\le(1+C d_i)\alpha(W(\mathcal J)+d)\le 2\alpha W(\mathcal J) . \tag{5}
$$
用 $z\ge z(W(\mathcal J)+d)$，右端分位数至多 $1.4a$，在长 $d_i/a$ 的区间内积分风险率即可。当 $W(\mathcal J)+d>1$ 时仍用 $G^{-1}(\alpha(W(\mathcal J)+d))$。

对 $\mathcal G$ 上的样本，有
$$
\begin{aligned}
 H\le{}& \sum_i\mathbf1_{B_i\setminus A_i}\mathbf1_{O_i}\\
 &+\mathbf1_{\{I=1,n_A=0,\ |\mathcal J|\le1\}}\\
 &+\mathbf1_{\{I=1,n_A=0,\ I^0=0,\ |\mathcal J|\ge2\}} . \tag{6}
\end{aligned}
$$
若 $n_B\ge2$，每个 $B_i$ 都伴有 $O_i$，且 $H\le n_B-n_A$。若 $n_B\le1$ 且 $n_A\ge1$，有 $H\le0$。其余只需看 $I=1,n_A=0$。当 $n_B=1,|\mathcal J|\ge2$，取 $\mathcal J$ 中除该唯一代表外的全部组，(5) 保证 $O_i$。当 $n_B=0,I^0=1$ 时 $H=0$。余下由两项指示覆盖。

## 3　偏差特别大的成员

置 $b=0.015a$，$B$ 表示 $|X_k-Z_{i(k)}|>b$ 的总权重。对任意一个代表 $i$，给定其余正交残差后，让该代表的投影在 $[-2a,2a]$ 中变化。令 $B_i^*$ 为在此范围内**可能**偏差大于 $b$ 的所有组员的总权重，各成员可在不同位置取到。则
$$
 \mathbb EB,\ \mathbb E B_i^*\le\alpha^{200} S . \tag{7}
$$
事实上记 $\sigma$ 为成员至本组代表的距离，$\sigma\le2.1\cdot10^{-4}$。偏差的投影向量长度至多 $\sqrt2\sigma$，沿参考投影的贡献绝对值至多 $2\sqrt2 a\sigma<b/2$，其余残差的标准差至多 $\sqrt2\sigma$。因此单个成员的概率至多 $2\exp(-b^2/(16\sigma^2))\le\alpha^{201}\sigma$，对 $\sigma=0$ 取零。最后一步可在最大 $\sigma$ 处比较，因为 $e^{-b^2/(16s^2)}/s$ 在所用区间递增。用 256 式 (5) 按权重求和即得 (7)。

在 $I=1,n_A=0$ 时，除去概率 $O(\alpha^{150}S)$ 的事件后，可以同时假定
$$
 B\le\alpha^{30},\quad |Z_i|\le 2a\ \text{对所有 }i,\qquad z\le4a . \tag{8}
$$
第一项由 (7) 和 Markov 不等式。若某个代表超过 $2a$，该组除去偏差大于 $b$ 的成员就足以单组成功，违反 $n_A=0$。对于 $z>4a$，所有入选成员偏差至少 $z/2$。按 $z_n^2=16a^2+n$、$z_n\le z<z_{n+1}$ 分段。每段需要至少 $G(z_{n+1})/\alpha$ 的质量偏差达到 $z_n/2$。每个成员的概率至多 $2\exp(-z_n^2/(16\sigma^2))\le\sigma e^{-100z_n^2}$。由 256 式 (5) 的加权距离界和 $G(z_{n+1})\ge e^{-z_{n+1}^2}$，段概率之和至多 $C S\sum_n e^{-99z_n^2}=O(\alpha^{150} S)$。

## 4　极小的总偏差也保留一次因子

有
$$
 \mathbb E[H_+\mathbf1_{\mathcal G^c}]=o(\alpha^{1+1/1000}S). \tag{9}
$$
若 $S\ge\alpha^{60}$，由 256 式 (3)、$n\le\alpha^{-\gamma}$ 和 $H_+\le1+n$ 可直接得到。以下设 $0<S<\alpha^{60}$。令 $T=\sum_i L_i$。由 256 式 (3) 的高斯矩界，$\|T\|_2\le C\sum R_i\le C\alpha^{-\gamma}S$，故
$$
 \Pr(T>\alpha^{20})\le C \alpha^{-40-2\gamma} S^2\le C \alpha^{18}S .
$$
可舍去此事件及 (8) 的例外，计入 $1+n$ 倍后仍足够。

若 $H>0$，要么某个 $B_i$ 发生而 $A_i$ 不发生，要么 $I=1,n_A=0,I^0=0$。第一种对 (3) 用 $L_i$ 代替 $d_i$，有 $0\le \alpha W_i-p_i\le C\alpha T$，$|Z_i|\le2a$。第二种用 $q=G(z)/\alpha\ge G(4a)/\alpha\ge\alpha^{16}$。所有 $|Z_j|\ge z-T/a$ 的组质量至少 $q-T>0$，因为各组内偏差超过 $L_j/a$ 的总质量至多 $T$。取这些组中 $|Z_i|$ 最小者。令
$$
 Q_i(x)=\sum_j W_j\mathbf1_{\{|Z_j|\ge x\}},\qquad x=|Z_i|,
$$
此处包括自身。则 $Q_i(x)\ge q-T$，且 $0<p_i-\alpha Q_i(x)\le C\alpha T$，用 $I^0=0$ 和 $G(z-T/a)\le G(z)+C\alpha T$。

以该 $i$ 的正交残差为条件，逐组用 256 第 1 节的 $L_j^*$，令 $T_i^*=\sum_j L_j^*$。则 $T\le T_i^*$ 在 $|Z_i|\le2a$ 上成立，$\|T_i^*\|_2\le Ca\alpha^{-\gamma}S$。此范围出现 $\mathcal G^c$ 要求某个 $L_j^*>d_j$，其并的概率至多 $Cn e^{-c a^4}$。如 [254 第 2 节](../251-255/254-block-integral.md)，固定投影符号和残差后，$Q_i(x)$ 至多取 $n$ 个值。两种情形中 $p_i$ 都落在至多 $n+1$ 个长度 $C\alpha T_i^*$ 的区间内。该 p 值在条件下仍均匀，故概率至多为
$$
 C\alpha(n+1)\sum_i \|T_i^*\|_2 (Cn e^{-c a^4})^{1/2}.
$$
此处只对残差用了 Cauchy 不等式。再乘 $1+n$ 即得 (9)。这一步允许 $S$ 以任意速度趋零。
