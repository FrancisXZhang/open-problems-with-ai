# 656　右二阶导数与单组模型中的两次不连续

2026-12-14。解析证明草稿，待独立复核。续 [655](655-gaussian-boundary.md)。本篇仅改变一个实际 p 值的参数。所有 $c>0$。

## 1　从二阶展开到右二阶导数

沿用 [650](../650-652/650-one-point-increment.md) 的 $\omega_P$、$R_P(h)$。对 $P=P_x$，令
$$
 L_P(s)=s^{-1}\mathbb E[\mathbf1_D\mathbf1_{\{m(P)\le s\}} k_c(y-s)],
 \qquad s>0.
$$
按 [655](655-gaussian-boundary.md)，$L_P$ 有界且在零点右极限为 $\ell_x$。在 $s\ge1$ 时 $L_P(s)=0$。因此 $d\omega_P$ 对 $s$ 的边际密度为 $L_P(s)/\sqrt{2\pi s}$。每个 $h>0$ 下可以对 $R_P$ 在积分内求导。令 $s=h^2 u$，
$$
 \begin{aligned}
 R_P'(h)&=\int_0^\infty L_P(h^2 u)
   \frac{e^{-1/(2u)}}{\sqrt{2\pi}\,u^{3/2}}\,du,\\
 h R_P''(h)&=\int_0^\infty L_P(h^2 u)
   (1-u^{-1})\frac{e^{-1/(2u)}}{\sqrt{2\pi}\,u^{3/2}}\,du .
 \end{aligned}
$$
右侧两个核绝对可积，积分分别为 1 和 0，令 $v=1/\sqrt u$ 即得。所以 $R_P'(h)\to\ell_x$、$hR_P''(h)\to0$。由 [650 式 (2)](../650-652/650-one-point-increment.md)，在 $h=0$ 处的右二阶导数存在，且为正半轴内二阶导数的极限，
$$
 \partial_{hh}Q_{P_x}^+(0+,c)
 = Q''(c)+2Q'(c)/c-2H N_{P_x}+2\ell_x . \tag{1}
$$
这一步对每个试探方向分别成立，没有使用关于方向的一致收敛。

## 2　单组模型

原表只含一个公共标准正态 $X$，$p=G(|X|)$，$\nu=\delta_p$。试探项为 $P=G(|rX+\sqrt{1-r^2}N|)$，$0\le r\le1$，$N$ 独立标准正态。此时 $Q(c)=1$。给定 $p$ 和试探位置 $q>0$，原质量 $v$ 的密度为 $f_A$，原表通过等价于 $v<p$。若 $q\le p$，对充分小的 $s<q$，通过且 $m(q)\le s$ 恰要求 $p-s\le v<p$。若 $q>p$，$m(q)=q-v>q-p$，对充分小的 $s$ 不可能成立。因此 [654 式 (3)](654-conditional-boundary.md) 的条件边界系数为
$\mathbf1_{\{q\le p\}} f_A(p) k_c(1-p)$。由 [655 式 (1)](655-gaussian-boundary.md)，
$$
 \ell(r)=\mathbf1_{\{r=0\}}+
 \int_0^1 h_r(p) f_A(p) k_c(1-p)\,dp . \tag{2}
$$
其中 $h_r(p)=\Pr(P\le p\mid G(|X|)=p)$。记 $z_p=G^{-1}(p)$，则
$$
 h_r(p)=\bar\Phi\!\left(z_p\sqrt{\frac{1-r}{1+r}}\right)
       +\bar\Phi\!\left(z_p\sqrt{\frac{1+r}{1-r}}\right)
       \quad(0\le r<1),\qquad h_1(p)=1 .
$$
由卷积公式 $\int_0^1 f_A(p)k_c(1-p)\,dp=H/c$。另有
$\int_0^1 p f_A(p)k_c(1-p)\,dp=A/c$，用 $p f_A(p)=A g_A(p)$ 及 [615 式 (3)](../615-629/615-critical-density.md)。对 $p\in(0,1)$，$h_0(p)=p$，而 $h_r(p)\to1/2$ 当 $r\uparrow1$。所以
$$
 \boxed{\qquad
 \ell(0)=H/c,\quad \lim_{r\downarrow0}\ell(r)=A/c,\qquad
 \lim_{r\uparrow1}\ell(r)=H/(2c),\quad \ell(1)=H/c .
 \qquad} \tag{3}
$$

## 3　两处极限不能交换

两个端点都满足 $J(P)=0$。$r=0$ 时试探项独立，$r=1$ 时增加原组仍然只有一组。由 [636](../636-649/636-contact-time.md) 知 $J$ 对 $r$ 连续，而 $N_P=1/c+J(P)$。于是 (1) 的右二阶导数在两个端点都为零，但从开区间内向 0 和 1 趋近时的极限分别为 $-2$ 和 $-H/c$。

对固定 $h>0$，二阶导数本身随 $r$ 连续。这可直接在原质量 $v$ 和新增质量 $s$ 的联合密度下求导。两个 p 值可用同一对正态逐点耦合，判定变化的边界包含在 $v=p$、$s=P$、$v+s=\max(p,P)$ 的并内，给定数据后概率为零。新增密度对 $h$ 的前两阶导数在 $h$ 的紧正区间和 $0<s\le1$ 上有共同上界，余量权重同样有界。故可用支配收敛。这样对二阶导数先取 $h\downarrow0$ 再取方向极限，和交换次序给出的值不同。

这个单组例子同时核对了独立时的起点项和完全重合时保留等号的必要性。负二阶导数并不表示归一化接受概率小于 1，还要考虑一阶项以及展开有效的范围。
