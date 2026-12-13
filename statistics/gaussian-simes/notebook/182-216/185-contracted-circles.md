# 185　只压缩一部分高斯方向，高水平时不再要求总秩有界

2026-12-13。局部证明草稿，未独立核验。把 [145](../142-181/145-random-circles.md) 的圆弧覆盖用在两个独立的高斯样本上。这里的低维条件只约束一部分投影。正交补可以有任意多维，甚至每个检验都可以有单独的噪声。

## 1　命题

沿用 [174](../142-181/174-core.md) 的模型。$u_i$ 是任意有限维空间中的单位向量，正权重合计 1。对标准高斯向量 $Y$，拒绝即存在 $x\ge a=G^{-1}(\alpha)$ 使
$$
G(x)\le \alpha\sum_{i:\ |u_i^\top Y|\ge x} w_i,\qquad G(x)=2\bar\Phi(x).
$$
记拒绝概率 $F$，接受事件 $A$。写 $\sigma_{ij}=\sqrt{1-\langle u_i,u_j\rangle^2}$，定义
$$
D_B(z)=\sum_{i,j\in B}w_i w_j\min(1,z/\sigma_{ij})
$$
且 $\sigma_{ij}=0$ 时取 1 作为最小值。

固定 $0<q\le1,\ 0\le b<1/e$。存在只依赖 $q,b$ 的 $\tau,\epsilon,c>0$。取任意 $d$ 维子空间 $L$，正交投影记为 $P$。若
$$
C=\{i:\|(I-P)u_i\|\le\tau\},\qquad w(C)\ge1-b,\qquad
B\subseteq C,\quad w(B)\ge q ,
$$
则当 $0<a\le\epsilon\tau$ 时
$$
\boxed{\quad \frac{1-F}{1-\alpha}\ge
\frac{c\,\tau^{d-1}}{D_B(a/\tau)} .\quad} \tag{1}
$$
$e$ 来自一般上界 $F(\beta)\le e\beta$，在 [12](../001-050/12-ramps.md) 有自含推导。对任意有限实权重用有理数逼近，有理权重按比例复制。对权重取极限时有限个子集的门槛各自没有边际原子。

特别地，沿固定 $d$、$a\to0$ 的序列，若 $D_B(a/\tau)\to0$，接受概率除以 $1-\alpha$ 趋于无穷大。这里并不要求 $C$ 中的其余质量也没有集中现象。

## 2　选常数和改变测度

取 $0<\epsilon<1/8$ 充分小，再取 $K\ge4$ 充分大，使
$$
\frac{e b}{(1-\epsilon)G(\epsilon)}\le1-3\epsilon,\qquad
e\,e^{-K^2/8}/\epsilon\le\epsilon,\qquad
2e^{-K^2/8}\le\epsilon/4.
$$
置
$$
h=\epsilon/4,\quad \lambda=q h\epsilon/(8\pi),\quad
v=\lambda/8,\quad \tau=v/K,\quad \ell=ha/(4K).
$$
先以 $\widetilde Y=(\tau P+I-P)Y$ 代替 $Y$，记此测度为 $\widetilde P$，相应的期望记作 $\widetilde E$。新密度对原密度之比为
$\tau^{-d}\exp(-(\tau^{-2}-1)\|P y\|^2/2)$，故 $P_{\rm orig}(A)\ge\tau^d\widetilde P(A)$。下文 $X_i=u_i^\top\widetilde Y$，标准差记作 $s_i$。总有 $\tau\le s_i\le1$，对 $i\in C$ 还满足 $s_i\le\sqrt2\tau$。

令 $M=\sum_{i\in B}w_i\mathbf1_{\{|X_i|<\ell\}}$。由于 $\ell\le\tau$，在中心区间用密度的最小值和最大值，得到
$$
\widetilde E M\ge \frac{q\ell}{4\tau},\qquad
\widetilde E M^2\le\frac{\ell}{\tau}D_B(a/\tau). \tag{2}
$$
后者用到条件标准差至少为 $\tau\sigma_{ij}$。因为条件方差是 $\min_t\|(\tau P+I-P)(u_j-tu_i)\|^2$，下界由最小奇异值给出。条件分布有密度时用区间长度乘最大密度，退化时直接用 1。

## 3　排除较大的越线门槛

记 $H$ 为有某个 $x\ge v$ 成功。固定 $i\in B$，给定 $X_i=y$ 且 $|y|<\ell$。由正态回归，可在条件分布下用联合标准正态边际 $W_j$ 表示
$$
X_j=s_j\big(\rho_j y/s_i+\sqrt{1-\rho_j^2}\, W_j\big),
\qquad |X_j|\le s_j\sqrt{\epsilon^2+W_j^2},
$$
其中 $\rho_j$ 是压缩后的相关，零条件方差的项可任意添独立标准正态作 $W_j$。写 $p'_j=G(|W_j|)$。对 $|X_j|\ge x\ge v$ 有
$$
p'_j\le
\begin{cases}
e^{-K^2/8}G(x),& j\in C,\\
G(x)/G(\epsilon),& j\notin C .
\end{cases} \tag{3}
$$
第一行用 $W_j^2-x^2\ge x^2(1/(2\tau^2)-1)-\epsilon^2\ge K^2/4$ 和正态风险率 $R(t)\ge t$。第二行用
$G(\sqrt{u^2+z^2})\ge G(u)G(z)$。确实 $-\log G(\sqrt t)$ 在非负轴凹且在零点取零，因为 $R(x)/x$ 递减，这由 $R'=R(R-x)$ 和 $R(x)<x+1/x$ 得到。于是在自变量相加时该函数次可加。

若 $x$ 成功，全部达标项的质量记为 $p$。若其中 $C$ 的质量至少为 $\epsilon p$，(3) 使 $C$ 上的残差检验以水平至多 $e^{-K^2/8}/\epsilon$ 成功。这里把组内权重除以组总重，使用 $G(x)\le\alpha p$，并放宽 $\alpha$ 和组总重为 1。否则外组的质量大于 $(1-\epsilon)p$，相同论证给出外组残差检验水平至多 $b/((1-\epsilon)G(\epsilon))$。空组直接忽略。两种情况各用一次一般上界得
$$
\widetilde P(H\mid X_i=y)\le1-2\epsilon,\qquad
\widetilde E[M\mathbf1_{H^c}]\ge2\epsilon\widetilde E M . \tag{4}
$$
同一个残差向量处理全部可能门槛，没有按门槛个数相加。

## 4　较小门槛和独立双样本

取压缩后的两个独立样本 $U,V$，独立均匀角 $\theta\in[0,2\pi)$，用 $\widetilde Y=U\cos\theta+V\sin\theta$。给定两样本，写
$$
|X_i|=L_i|\sin(\theta-\zeta_i)|,\qquad
L_i=\sqrt{(u_i^\top U)^2+(u_i^\top V)^2}.
$$
零点在长为 $\pi$ 的圆上，角度按模 $\pi$ 处理。若 $L_i=0$，任选零点。给定固定角度时，
$X'_i=u_i^\top(-U\sin\theta+V\cos\theta)$ 独立于 $X_i$ 且同为 $N(0,s_i^2)$，有 $L_i^2=X_i^2+(X'_i)^2$。于是对 $i\in B$，条件于 $|X_i|<\ell$，
$$
\widetilde P(L_i<h\tau\mid |X_i|<\ell)\le h,\qquad
\widetilde P(L_i>v\mid |X_i|<\ell)\le 2e^{-K^2/8}.
$$
第一项用 $\tau\le s_i$，第二项用 $s_i\le\sqrt2\tau$ 及 $v^2-\ell^2\ge v^2/2$。这两类共损失至多 $(\epsilon/2)\widetilde E M$。

在 $j\in C,L_j\le v$ 的零点上放原质量，得测度 $\nu$。称这些零点中的一个是好点，若每个 $0<t\le1$ 都有 $\nu(I(\zeta_j,t))\ge\lambda t$，其中 $I$ 是开弧，$t$ 为半径。坏点的总质量至多 $\pi\lambda$。对各坏点选一条失败的弧，按半径递减，若圆心已被选中弧覆盖就跳过。所选弧覆盖所有坏点，重叠度至多 2，因为含同一点的三条弧中至少两个中心从该点看在同侧，半径较大者会覆盖另一个中心。故所选半径总和至多 $\pi$。

固定 $U,V$，对 $L_i\ge h\tau$，角度使 $|X_i|<\ell$ 的比例至多 $\ell/(h\tau)$，用 $2\arcsin(t)/\pi\le t$。因此坏点至多再损失 $\pi\lambda\ell/(h\tau)\le(\epsilon/2)\widetilde E M$。

若剩下一个计入 $M$ 的好点 $i$，则
$$
\operatorname{dist}(\theta,\zeta_i)<\pi\ell/(2h\tau)<a/(2v).
$$
对任何 $a\le x\le v$，取 $t=x/(2v)$。被 $\nu$ 计入且零点距 $\zeta_i$ 小于 $t$ 的每一项都有 $|X_j|<x$，它们质量至少为 $\lambda t=4x$。于是 $\alpha\sum_{|X_j|\ge x}w_j\le 1-4x<G(x)$。故这些小门槛一律不能成功。

从 (4) 中扣除两种损失即有 $\widetilde E[M\mathbf1_A]\ge\epsilon\widetilde E M$。由柯西不等式和 (2)，
$$
1-F\ge \tau^d\frac{(\epsilon\widetilde E M)^2}{\widetilde E M^2}
\ge \tau^{d-1}\frac{\epsilon^2 q^2 \ell}{16 D_B(a/\tau)} .
$$
代入 $\ell$ 并用 $1-\alpha\le a$ 得 (1)，其中 $c=\epsilon^2 q^2 h/(64K)$。条件 $b<1/e$ 只用于 (4)。这条界在 $D_B$ 不够小时可能远低于 1。
