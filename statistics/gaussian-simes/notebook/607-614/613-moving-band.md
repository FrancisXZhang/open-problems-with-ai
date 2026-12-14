# 613　将多对高斯投影的增益相加

2026-12-14。解析证明草稿，待独立复核。把 [176](../142-181/176-band.md) 的首次入选法和 [202](../182-216/202-moving-tilt.md) 的高斯平移法用于 [608](608-secondary-mass.md) 的误差估计。下面重写所需步骤。所有质量和相关阵在本篇固定。

## 1　命题

设 $p_i$ 为联合标准高斯的双侧 p 值，质量 $v_i>0$，$T=\sum v_i<1$，$B=(1-F)/(1-T)$。令 $H_2$ 为 [608](608-secondary-mass.md) 中删去最大一项后的带对数质量和。用
$$
 r_{ij}=|\rho_{ij}|,\quad \lambda_{ij}=\frac{1-r_{ij}}{1+r_{ij}},\quad
 G=2\bar\Phi,\quad z_u=G^{-1}(u),\quad a=z_T.
$$
假设 $a\ge2$。取充分大的实数 $A\ge a$，令 $\mathcal P$ 为以下有序对的集合
$$
 i\ne j,\qquad z_{v_i}\le A,\qquad
 r_{ij}\ge(1+a^2)^{-1}.
$$
则有绝对常数 $c,C>0$ 使
$$
 \boxed{\quad B-1\ge
 \frac{c}{T A^{23}}\sum_{(i,j)\in\mathcal P}
 v_i v_j\sqrt{1-r_{ij}^2}\, e^{-\lambda_{ij}a^2/2} - C T H_2.\quad} \tag{1}
$$
$\mathcal P$ 可换成其任意子集。这里不限制项数、权重比例和秩。

## 2　首次入选的波动

固定第 $i$ 行，记 $d=(1+z_{v_i}^2)^{-1}$，$\omega_j=v_j/T$。按 [608 第 1 节](608-secondary-mass.md) 的回归与调号，在给定独立标准高斯残差向量 $W$ 后，正向投影写成
$$
 Y_j(x)=r_{ij}x+\sigma_j U_j(W),\quad
 \sigma_j=\sqrt{1-r_{ij}^2},\quad U_j(W)=\langle u_j,W\rangle,
$$
其中 $x=|Z_i|$，$\sigma_j>0$ 时 $u_j$ 是单位向量。局部规则只允许 $r_{ij}\ge d$，只看正向投影。记 $X$ 为首次选中 $i$ 的位置，$Q(x)$ 为局部最大成功集的 $\omega$ 总重，若 $i$ 未入选记零。令 $q(x)=G(x)/T$，$p=q(X)$。有 $a\le X\le z_{v_i}$，$Q(x)\ge p$ 对 $x\ge X$ 成立。写 $g=2\phi$，
$$
 \Delta=1-\int_X^\infty\frac{g(x)}{TQ(x)}\,dx,\qquad D=\mathbb E\Delta .
$$
于是
$$
 \Delta\ge \frac{G(y)}{G(X)}\left(1-\frac p{Q(y)}\right)\ge0
 \qquad (y\ge X), \tag{2}
$$
因为 $Q$ 不减。与 [608](608-secondary-mass.md) 相比，首次入选后的平均份额上界可以从 $v_i$ 降到 $v_i(1-D)$。首次入选前的代价不变。

取 $X$ 的一个中位数 $b$。需要
$$
 \mathbb E|X-b|\le C D/d. \tag{3}
$$
为完整起见，记 $K(s)=\Pr(X\le s)$。因为 $Q(z_{Tv})\ge v$ 等价于 $X\le z_{Tv}$，将 $1/p-1/Q(x)$ 写成 $\int_p^{Q(x)}v^{-2}dv$，再换元 $u=q(x)$，得到
$$
 D=\int_0^1\frac{dv}{v^2}\int_0^v
 \big[\Pr\{Q(z_{Tu})\ge v\}-K(z_{Tv})\big]\,du .
$$
固定 $s=z_{Tv}$。若 $z_{Tu}\ge s+1/s$，第一个事件包含 $\{X\le s\}$ 在残差空间内半径 $d/s$ 的开邻域。确实，每个已入选正投影随 $x$ 提高至少 $d/s$，足以抵消残差的移动。

高斯测度为 $l$ 的闭集，其半径 $0<\epsilon\le1$ 的开邻域至少增加 $c\epsilon\min(l,1-l)$ 的测度。此处只需有限多个多面体的并。取 $f=(1-\operatorname{dist}(\cdot,E)/\epsilon)_+$。若增量小于 $(1-l)/2$，对独立的 $W,W'$ 有 $\mathbb E|f(W)-f(W')|\ge l(1-l)$。沿 $W\cos s+W'\sin s$ 从 0 积到 $\pi/2$，每一位置与速度独立且均为标准高斯，故该期望至多 $\sqrt{\pi/2}\,\mathbb E\|\nabla f(W)\|$。梯度范数仅在增加部分非零且至多 $1/\epsilon$，这就证明了所用下界。空集或全空间直接处理。

满足 $z_{Tu}\ge s+1/s$ 的 $u$ 区间长度至少是 $v$ 的绝对常数倍，由正态风险率上界得出。代入积分并用 $|dv|/v\ge s\,ds$ 得
$D\ge c d\int_a^\infty\min(K(s),1-K(s))ds$，即 (3)。

## 3　沿同一随机方向平移

本节和第 4 节只对本行属于 $\mathcal P$ 且 $\lambda_j=\lambda_{ij}\ge A^{-2}$ 的伙伴求和，写
$$
 S=\sum_j\omega_j e^{-\lambda_j a^2/2},\qquad h=A^{-3},\qquad
 M_x=\sum_j\omega_j
  \mathbf1_{\{-4h\le U_j(W)-x\sqrt{\lambda_j}\le-3h\}} .
$$
若 $S=0$ 无需处理。否则 $a\le b\le A$，以下二者至少一个成立
$$
 \begin{aligned}
 &\exists x\in[a,b]\quad\Pr\{M_x\ge2q(x)\}\ge c A^{-19} S,\\
 &\mathbb E\min(1,M_b/q(b))\ge c A^{-11} S .
 \end{aligned} \tag{4}
$$

证明沿用 [202](../182-216/202-moving-tilt.md)，这里的网格由 $A$ 确定。取包含两端、间距至多 $1/A$、至多 $2A^2$ 点的网格。独立抽伙伴 $J$，概率 $\pi_j=\omega_j e^{-\lambda_j a^2/2}/S$。置 $d_j=\sqrt{\lambda_j}u_j$，$W_x=W+xd_J$，则在每个确定位置 $x$，$W_x$ 对标准高斯的密度为
$$
 L_x(z)=\sum_j\pi_j e^{g_j(x,z)},\qquad
 g_j(x,z)=x\langle d_j,z\rangle-x^2\lambda_j/2 .
$$
事件 $-4h\le U_J(W)\le-3h$ 的概率至少为 $c h$。这等价于 $J$ 被 $M_x(W_x)$ 计入，且对所有网格点同时如此。在每个网格点上，该事件发生而给定 $W_x$ 的条件概率小于 $A^{-6}$ 的概率至多 $A^{-6}$。去掉这些情形，保留的路径概率仍至少为 $c A^{-3}$。

在这些路径上，被计入各项的 $\pi_j e^{g_j(x,W_x)}$ 之和至少为 $A^{-6}L_x(W_x)$。对被计入者 $g_j(x,W_x)\le x^2\lambda_j/2$，且 $q(x)\le e^{-(x^2-a^2)/2}$，所以
$$
 M_x(W_x)/q(x)\ge A^{-6}S L_x(W_x),\qquad L_a(W_a)\le A^6/S .
$$
若 $y<x$ 相邻，对于 $x$ 处被计入的每项，
$$
 g_j(x,W_x)-g_j(y,W_y)\le(x-y)(x+y)\le2 ,
$$
用 $\langle d_j,W_x\rangle\le x\lambda_j$ 和 $\|d_j\|,\|d_J\|\le1$ 即可。故 $L_x(W_x)\le e^2 A^6 L_y(W_y)$。

若至少一半保留路径达到密度 $A^8/S$，按首次达到的网格点分组，存在某个确定点 $x$ 的分组概率至少为 $c A^{-5}$。该组满足 $M_x(W_x)\ge2q(x)$ 且 $L_x(W_x)\le e^2 A^{14}/S$。在这个确定点换回标准高斯，得到 (4) 第一行。否则在末点对 $\min(1,M_b/q(b))$ 乘倒密度。在未达到的保留路径上所得值至少 $S/A^8$，于是得到第二行。

## 4　从带内质量回到份额

若 (4) 第一行成立，取 $x'=x-4A^{-2}$。因为 $\sqrt{\lambda_j}\ge1/A$，带内项满足 $U_j\ge\sqrt{\lambda_j}x'$，即 $Y_j(x')\ge x'$。这些项都在局部规则内。对充分大的 $A$，由风险率上界 $G(x')\le2G(x)$，故它们和 $i$ 一起成功。于是 $\Pr\{X\le b-4A^{-2}\}\ge c A^{-19}S$。用 (3) 及 $d\ge1/(1+A^2)$ 得 $D\ge c A^{-23} S$。

若 (4) 第二行成立，先去掉 $|X-b|>A^{-4}$，其概率至多 $C A^6D$。余下样本中，$p\le2q(b)$，且对每一位带内伙伴
$$
 X-5A^{-3}\le Y_j(X)\le X-2A^{-4}.
$$
这用到 $\sigma_j\ge1/A$ 及 $\sigma_j\sqrt{\lambda_j}=1-r_{ij}$。若带内有人已入选，$Q(X)\ge G(X-2A^{-4})/T$，由 (2) 有 $\Delta\ge c A^{-4}$。若都未入选，将 $X$ 提到 $y=X+10/A$，带内所有伙伴的投影都达到 $X$，因为 $r_{ij}\ge d\ge1/(1+A^2)$。原集合与它们的并成功，$Q(y)\ge p+M_b$。又 $G(y)/G(X)$ 有正的绝对下界，故 (2) 给出 $\Delta\ge c\min(1,M_b/q(b))$。合计
$$
 \mathbb E\min(1,M_b/q(b))\le C A^6D,
$$
得到 $D\ge c A^{-17} S$。

两种情形都给出 $D\ge c A^{-23}S$。

## 5　接近重合的伙伴

现取 $0<\lambda_j<A^{-2}$ 的其余伙伴。$\sigma_j=0$ 的项对 (1) 没有贡献。沿用 $h=A^{-3}$，记
$$
 E_j=\{-4h\le U_j(W)-b\sqrt{\lambda_j}\le-3h\}.
$$
因 $b\sqrt{\lambda_j}\le1$，有 $\Pr(E_j)\ge c h$。在 $E_j$ 且 $|X-b|\le\sigma_j h$ 上有
$$
 X-5\sigma_j h\le Y_j(X)\le X-2\sigma_j h .
$$
若此项已经入选，则 (2) 给出 $\Delta\ge c\sigma_j h$。故对满足这些条件的已入选项，$\omega_j\sigma_j h$ 的和至多为 $C\Delta$。对满足条件的未入选项，同样把 $X$ 提到 $X+10/A$，可以同时加进这些伙伴，故它们的总权重至多 $C\Delta$。遗漏的 $E_j$ 上有 $\sigma_j h<|X-b|$，因此
$$
 c h^2\sum_j\omega_j\sigma_j
 \le \sum_j\omega_j\sigma_j h\,\Pr(E_j)
 \le C D+\mathbb E|X-b|\le C A^2 D .
$$
于是 $D\ge c A^{-8}\sum_j\omega_j\sigma_j$。与第 4 节对另一批伙伴的下界取平均即可。

按 [608 第 3 节](608-secondary-mass.md) 求和，首次入选前的总误差至多 $CTH_2$。每行首次入选后比原估计减少 $v_iD$，代入上式并用 $1-T$ 有绝对正下界，得到 (1)。[下一篇](614-all-level-sparse.md)将使用同一个 $A$ 控制许多张不同的随机质量表。
