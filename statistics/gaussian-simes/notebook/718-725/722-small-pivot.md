# 722　控制最后一个前缀增量很小的边界贡献

2026-12-15。解析证明草稿待独立复核。延续 [721](721-projection-cancellation.md) 的有限表。写 $r=k+1\ge4$，$p_i=G(|X_i|)$ 为随机投影后尚未标准化的 p 值，原单位直线的间隔满足
$$
 \sqrt{1-\langle u_i,u_j\rangle^2}\ge\sigma>0\quad(i\ne j),\qquad \sigma\le1 .
$$
若只有一条直线可取 $\sigma=1$。以下常数只依赖 $A$ 的上界、$c$ 的正下界和有限上界。特别地，不依赖条数、单个参数下界或相关矩阵的最小特征值。

按 [714 第 1 节](../705-717/714-tie-derivative.md)，$U_j(p)$ 是将第 $j$ 项所在的前缀质量固定为 $p_j$ 后的积分。只保留这一面上第 $j$ 项自身的质量 $v_j\le\delta$ 的部分，记作 $U_j^{\le\delta}(p)$。下面证明
$$
 \boxed{\quad
 \mathbb E\sum_j |X_j|g(|X_j|)\,U_j^{\le\delta}(p)
       \le C\sigma^{-1}\delta^{1/48},\qquad 0<\delta\le1 .
 \quad} \tag{1}
$$
这限制的是积分变量 $v_j$，并未要求高度参数 $a_j$ 很小。

## 1　两个和三个投影同时接近

取 $0<b<1$，$0<h\le l\le b/2$。对不同下标有
$$
 \begin{aligned}
 \Pr(p_j\ge b,\ |p_j-p_i|\le h)&\le C h/(\sigma b),\\
 \Pr(p_j\ge b,\ |p_j-p_i|\le h,\ |p_j-p_m|\le l)
   &\le C h l/(\sigma^3 b^2).
 \end{aligned} \tag{2}
$$
按 [720 第 2 节](720-radial-flux.md) 写 $Y'$ 的边际为 $B Y$，$B$ 与标准高斯 $Y$ 独立。$B^2$ 的 Beta 密度给出
$\mathbb E B^{-2}=(k-1)/(k-2)\le2$。因 $g(x)\ge g(0)G(x)$ 对 $x\ge0$ 成立，相关的绝对投影差至多为 $Ch/b$ 和 $Cl/b$。所用尾比界也可由 $G(x)/g(x)=\int_0^\infty e^{-xu-u^2/2}\,du$ 看到。

对绝对值分别选符号。每个差向量 $u_j\mp u_i$ 的长度至少为 $\sigma$。两个差向量构成的平行四边形面积至少为 $\sigma^3/2$。事实上这三个调号的单位向量是球面上不同的点，不共线。它们所在平面与球面相交的圆半径至多 1，三边均至少为 $\sigma$。由三角形面积公式，平行四边形面积为三边之积除以两倍外接圆半径。给定 $B$，用一维和二维正态的最大密度后对 $B$ 平均得到 (2)。这个论证允许三个原方向线性相关。

## 2　从一个指定起点选出最小余量

给定互异的 $p$，取独立到达时间 $V_i$，密度为 [615](../615-629/615-critical-density.md) 的 $f_{a_i}$。写
$$
 S_j=\sum_{l:p_l\le p_j}V_l,\quad
 D=\{S_j<p_j\ \forall j\},\quad y=1-\sum_i V_i .
$$
对每个下标 $i$ 令
$$
 m_i=\min_{j:p_j\ge p_i}(p_j-S_j),\qquad
 J(i)=\mathop{\rm argmin}_{j:p_j\ge p_i}(p_j-S_j).
$$
由于增量有密度，最小点几乎必然唯一。它仅在给定 $p$ 和时间后确定。若 $k_c(z)=e^{H^2/2} z^{-3/2}e^{-c^2/(2z)}$ 对非正 $z$ 补零，则对任意非负函数 $F_j$ 有
$$
 \begin{aligned}
 &\sum_j p_j F_j\, U_j^{\le\delta}(p)\\
 &\quad=\sum_i\frac{a_i}{\sqrt{2\pi}}\,
  \mathbb E_V\left[\mathbf1_D
  \frac{k_c(y-m_i)}{\sqrt{m_i}}\,
  F_{J(i)}\,
  \mathbf1_{\{V_{J(i)}+m_i\mathbf1_{\{J(i)=i\}}\le\delta\}}\right].
 \end{aligned}\tag{3}
$$
在 $D$ 外整个被积式置零。这里 $F_j$ 可以依赖 $p$，不能依赖时间。

在第 $j$ 个面上把 $p_j$ 写成所有不晚于它的 $v_i$ 之和。对其中的 $i$ 使用 [653 式 (1)](../653-670/653-weighted-time.md) 的卷积 $v_i f_{a_i}(v_i)=a_i(f_{a_i}*g_0)(v_i)$，其中 $g_0(z)=1/\sqrt{2\pi z}$。将新增时间记为 $z$。固定其余全部原时间后，由面条件要取 $z=p_j-S_j>0$，Jacobian 为 1。早于 $i$ 的前缀必须已经通过，从 $i$ 开始的其他前缀必须有更大余量，恰得 $D$ 和 $J(i)=j$。因此 $z=m_i$，仅当 $j=i$ 时这段时间也要计入被截断的最后一项。可直接用面上除 $v_i$ 以外的坐标积分，再对卷积中的原 $V_i$ 积分，无须使用广义函数。

## 3　最小点由小时间决定的概率

对任意固定 $i$ 和充分小的 $h>0$，假设 $2\sqrt h\le b/2$。则
$$
 \Pr\{J(i)\ne i,\ p_{J(i)}\ge b,\ h/2<V_{J(i)}\le h\}
 \le C \sigma^{-3} b^{-2} h^{1/4}. \tag{4}
$$
本节不要求 $D$。固定候选 $j\ne i$，必须有 $p_j>p_i$。对 $l>0$，写
$$
 W_l=\sum_{m: p_j-2l<p_m<p_j} V_m,\qquad
 M_l=\sum_{m: p_j-2l<p_m<p_j} a_m .
$$
如果 $p_j-p_i\ge2l$，则在 $p_j-2l$ 处的余量至少为 $p_j-S_j$，因为从 $p_i$ 起，两个相邻位置之间余量只增不减。因此 $W_l+V_j\ge2l$。给定 p 值，$W_l$ 与 $V_j$ 独立，且反射式给出 $\Pr_V(W_l\ge z)\le C M_l/\sqrt z$。区间差的总时间也服从相应的界。

下面三种情况均先提出独立因子 $\Pr(h/2<V_j\le h)\le C a_j/\sqrt h$。写 $l=\sqrt h$。

* 若 $0<p_j-p_i<2h$，由 (2) 其余概率至多 $C h/(\sigma b)$。
* 若 $2h\le p_j-p_i<2l$，要求 $W_h\ge h$。用 $C M_h/\sqrt h$ 放大，$M_h$ 中不含 $i,j$，因而可用 (2) 的三项界。平均后至多 $C A h l/(\sigma^3 b^2\sqrt h)$。
* 若 $p_j-p_i\ge2l$，则需同时有 $W_h\ge h,\ W_l\ge l$。或者 $W_h\ge l/2$，或者 $W_h\ge h$ 且 $W_l-W_h\ge l/2$。后一对要求涉及不交区间，条件独立。因此其余概率至多为以下两项在 $p_j\ge b$ 上的平均，
$$
 C M_h/\sqrt l,\qquad
 C M_h(M_l-M_h)/\sqrt{hl}.
$$
由 (2)，第一项的平均至多 $C A h/(\sigma b\sqrt l)$，第二项至多 $C A^2 h l/(\sigma^3 b^2\sqrt{h l})$，两项的 $h$ 幂次都是 $3/4$。

乘回独立因子，再按 $j$ 求和，使用 $\sum_j a_j=A$，得 (4)。在最后一种情况下，先把两个时间范围分成不交区间很重要，否则两个质量和的乘积会带入重复下标。

## 4　带回面上的权重

由 [654 式 (1)](../653-670/654-conditional-boundary.md) 的第一界和 $p_i$ 边际比均匀变量随机大，
$$
 \Pr(D,\ m_i\le s)\le\mathbb E\min(1,128s/p_i)
 \le C s^{3/4}\qquad(0<s\le1).
$$
因此对任意事件 $E$，
$$
 \mathbb E[\mathbf1_D\mathbf1_E m_i^{-1/2}]\le C\Pr(E)^{1/3}.
$$
事实上按水平集积分 $\min(\Pr(E),C x^{-3/2})$ 即可。

取 $b=\delta^{1/16}$，先设 $\delta$ 充分小。对 $p_{J(i)}\ge b$，(3) 中截断事件与 $D$ 的交概率至多 $C\sigma^{-3} b^{-2}\delta^{1/4}$。若 $J(i)\ne i$，按 $h=\delta,\delta/2,\ldots$ 对 (4) 求和；若 $J(i)=i$，必有 $m_i\le\delta$，直接用前一概率界。因 $|X_j|g(|X_j|)/p_j\le C(1+\log(1/b))$ 在 $p_j\ge b$ 上成立，(3) 和水平集估计给出这部分贡献至多
$$
 C (1+\log(1/b))\sigma^{-1} b^{-2/3}\delta^{1/12}
 = C (1+\log(1/b))\sigma^{-1}\delta^{1/24}.
$$
对 $p_j<b$ 使用 [720 第 1 节](720-radial-flux.md) 的二进求和，原论证只用 p 值边际随机大，故至多 $C\sqrt b(1+\log(1/b))^2$。相加并放大常数得 (1)。对其余 $\delta$ 由 [721 式 (2)](721-projection-cancellation.md) 的总量界补齐。
