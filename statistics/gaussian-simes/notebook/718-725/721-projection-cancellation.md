# 721　丢掉一维的平均变化与标准化的起点导数

2026-12-15。解析证明草稿待独立复核。对 [720](720-radial-flux.md) 中任意有限表取 $r\ge2$，写 $k=r-1$。令 $e$ 独立均匀分布于单位球面，$Y'=(I-ee^\top)Y$，$b_i=\langle u_i,e\rangle$，$X_i=\langle u_i,Y'\rangle$，并设
$$
 N(t)=\mathbb E_{Y,e} U\left(
  \left(G\left(\frac{|X_i|}{\sqrt{1-t b_i^2}}\right)\right)_i\right),
 \qquad 0\le t\le1 .
$$
端点 $N(0)$ 只做正交投影，$N(1)$ 还将每条投影标准化。零长度投影的零概率事件可任意规定。令 $Q=Q(1)$ 是丢掉一维以前的比值，$K_*$ 见 [720](720-radial-flux.md)。存在绝对常数 $C$，使
$$
 \boxed{\quad
 |N(0)+N'(0)-Q|\le C A K_* k^{-3/2}.
 \quad} \tag{1}
$$
这控制了起点切线在 $t=1$ 处的值。实际 $N(1)$ 还含一个余项，下面不预设它的符号。估计对任意方向数、允许奇异的相关矩阵成立，重复直线先合并。

## 1　一个与方向数无关的矩界

对 $y\in\mathbb R^r$ 写 $x_i=|\langle u_i,y\rangle|$，$p_i=G(x_i)$，
$$
 T_i(y)=x_i g(x_i) U_i(p),\quad T(y)=\sum_i T_i(y),\quad
 T_2(y)=\sum_i x_i^2 T_i(y).
$$
并列处可置为零，其余点用 [714](../705-717/714-tie-derivative.md) 的导数。这里 $T_i(y)$ 是逐样本量。对 $0<s\le1$ 一致有
$$
 \|T(sY)\|_{4/3}+\|T_2(sY)\|_{4/3}\le C A K_*. \tag{2}
$$
确实在 [720 式 (2)](720-radial-flux.md) 右端，每个 $(p\vee p_i)^{-1}$ 的 $4/3$ 范数至多 $C p^{-1/4}$，用 $p_i\ge G(|Z_i|)$ 和均匀分布积分即可。在 $2^{-j-1}\le p_i<2^{-j}$ 上有 $(1+x_i^2)x_i g(x_i)\le C 2^{-j}(1+j)^2$。对指标求和按该篇式 (2) 在 $p=2^{-j-1}$ 处放大，再对 $j$ 用三角不等式，只需 $\sum_{j\ge0} 2^{-j/4}(1+j)^2<\infty$。

记 $\mathcal T(s)=\mathbb E T(sY)$。在高斯密度上对 $\log s$ 求导，得到
$$
 \left|\frac{d\mathcal T(s)}{d\log s}\right|
 =\left|\mathbb E[(\|Y\|^2-r)T(sY)]\right|\le C A K_*\sqrt r .
 \tag{3}
$$
求导时使用变量 $y=sY$，无须对分片的 $U_i$ 求导。固定表时 $T(y)$ 有界，局部支配由高斯密度得到。最后一步用 (2)、Hölder 不等式和 $\mathbb E(\|Y\|^2-r)^4=12r^2+48r$。

## 2　投影造成的增加

用 [720 第 2 节](720-radial-flux.md) 的独立 $B$，则 $Y'$ 与 $BY$ 同分布。写 $L=-\log B$。该篇的 Beta 比较给出
$$
 \mathbb E L^2\le2/k^2,\qquad
 \mathbb E L=1/(2k)+O(k^{-2}).
$$
后者由 $0\le L-(1-e^{-2L})/2\le L^2$ 及 $\mathbb E(1-B^2)=1/(k+1)$。用 (3) 两次，
$$
 \begin{aligned}
 N(0)-Q&=\mathbb E\int_0^L \mathcal T(\exp(-v))\,dv
       =\frac{\mathcal T(1)}{2k}+O(AK_* k^{-3/2}),\\
 |\mathbb E T(Y')-\mathcal T(1)|&\le C AK_* k^{-1/2}.
 \end{aligned} \tag{4}
$$


## 3　逐项标准化的起点导数

给定 $Y'$，方向 $e$ 在其正交补的单位球面上均匀。可先按均匀正交标架抽 $e$ 和 $Y'/\|Y'\|$，再独立乘以长度 $\chi_k$。于是
$$
 \mathbb E[b_i^2\mid Y']=\frac1k\left(1-\frac{X_i^2}{\|Y'\|^2}\right).
$$
在 $t=0$ 附近，分母有正下界，固定表的 Lipschitz 常数和 $\|Y'\|$ 可控制差商。$Y'$ 边际的角度均匀，故此处几乎必然没有并列。得到
$$
 N'(0)=-\frac1{2k}\left(\mathbb E T(Y')
               -\mathbb E\frac{T_2(Y')}{\|Y'\|^2}\right).
$$
在 $\|Y'\|^2\ge k/2$ 时，最后一项的期望贡献由 (2) 和独立缩放表示控制在 $C A K_*/k$。在另一事件上，分式至多 $T(Y')$，事件概率至多 $\exp[-k(\log 2-1/2)/2]$，用 $\mathbb E e^{-\|Y'\|^2/2}=2^{-k/2}$。再用 (2) 和 Hölder 不等式，同样不超过 $C A K_*/k$。与 (4) 相加即得 (1)。

## 4　留下的比较

定义
$$
 \mathcal R=N(1)-N(0)-N'(0).
$$
若原表是 [719](719-rank-minima.md) 维数 $r$ 的最小元，则标准化后所得每一份表都在维数 $r-1$ 的允许族内，且线性代价不变。因此
$$
 0\le m_{r-1}-m_r\le \mathcal R+C A K_* (r-1)^{-3/2}.
$$
若选的是未加线性代价的 $Q$ 首次可能低于 1 的维数，且原表确有 $Q<1$，则同理左端的差可换成 $1-Q$。这里只控制了切线误差；$N$ 随 $t$ 不增本身不足以控制 $\mathcal R$。
