# 187　靠近固定子空间的均匀方向分布，任意总秩和全部显著性水平

2026-12-13。局部定理草稿，未独立复核，未主张文献首创。依赖 [185](185-contracted-circles.md)、[186](186-two-direction.md)，小水平部分依赖 [176](../142-181/176-band.md)。与 [146](../142-181/146-spherical.md) 的区别在于允许加上任意多维高斯噪声，甚至允许少量权重落在离指定子空间较远的位置。这里没有给出允许扰动量的数值。

## 1　陈述

固定整数 $d\ge2$ 和实数 $0<\kappa\le1$。在任意有限维欧氏空间内取 $d$ 维子空间 $L$，投影算子记为 $P$。对单位向量 $u_i$ 与正权重 $w_i$，$\sum_i w_i=1$，写
$$
h_i=\|Pu_i\|,\quad v_i=Pu_i/h_i,\quad
s_i=\|(I-P)u_i\|,\qquad
\omega=\sum_i w_i s_i^2 .
$$
以下要求每个 $h_i\ge\kappa$。对 $L$ 中均匀球面方向 $\Theta$，固定单位向量 $e\in L$，记 $D_d(t)=P(|\langle e,\Theta\rangle|\ge t)$。该函数在实轴连续，在 $t\le0$ 时为 1，$t\ge1$ 时为零。定义
$$
\Delta=\sup_{\|e\|=1,\,e\in L,\ 0\le t\le1}
\left|\sum_i w_i\mathbf1_{\{|\langle e,v_i\rangle|\ge t\}}-D_d(t)\right|.
$$

**命题。** 存在只依赖 $d,\kappa$ 的 $\delta>0$，使得
$$
\min_i h_i\ge\kappa,\qquad \omega+\Delta\le\delta
\quad\Longrightarrow\quad F(\alpha)<\alpha\quad(0<\alpha<1). \tag{1}
$$
这里 $Y$ 是全空间的标准高斯向量，$F$ 是 $p_i=G(|u_i^\top Y|)$ 的双侧加权 Simes 拒绝概率，定义如 [185](185-contracted-circles.md)。项数、总秩和正交补上各个噪声的相互关系任意。只要正交分解如上就无需另加独立性条件。

反证时，若不存在这样的 $\delta$，便可取一列 $\omega+\Delta\to0$，$\min_i h_i\ge\kappa$，以及 $F(\alpha)\ge\alpha$。过子列后 $\alpha\to\alpha_*\in[0,1]$。以下单独排除三种极限。

## 2　水平趋零

对每个 $i$，在 $L$ 内取垂直于 $v_i$ 的单位向量 $e_i$。它也垂直于 $u_i$。令
$$
z_i=\frac{h_i v_i+e_i}{\sqrt{1+h_i^2}},\qquad
\eta=(\sqrt{1+\kappa^2}-1)/4.
$$
若 $|\langle v_j,z_i\rangle|\ge1-\eta$ 且 $s_j\le\eta/2$，则
$$
|\langle u_j,u_i+e_i\rangle|
\ge (1-\eta)\sqrt{1+\kappa^2}-\sqrt2\,\|u_j-v_j\|
\ge (1-\eta)(1+4\eta)-\eta\ge1+\eta .
$$
这里 $\|u_j-v_j\|^2=2(1-h_j)\le2s_j^2$，且 $0<\eta<1/4$。相应的质量至少为 $D_d(1-\eta)-\Delta-4\omega/\eta^2$。充分靠后时，不论 $i$ 为何，这都大于 $\beta=D_d(1-\eta)/2>0$。由 [186](186-two-direction.md) 得到矛盾。只有这一部分使用每个投影长度的统一正下界。

## 3　水平趋一

在 [185](185-contracted-circles.md) 取 $q=1/2,\ b=1/10$，得固定的 $\tau>0$。令 $B=C=\{i:s_i\le\tau\}$。其质量至少为 $1-\omega/\tau^2$，最终超过 $0.9$。设 $a=G^{-1}(\alpha)\to0$，下面证明 $D_B(a/\tau)\to0$。

取任意 $0<r<1/4$。独立按原权重抽取两个下标。若 $\sigma_{ij}=\sqrt{1-\langle u_i,u_j\rangle^2}\le r$ 且 $s_i,s_j\le r$，用无向距离的三角不等式，$v_i,v_j$ 的无向距离至多 $3r$。这是因为 $u_i$ 与 $v_i$ 的无向距离恰为 $s_i$，该距离等于直线投影算子差的算子范数。故
$$
D_B(a/\tau)\le \frac{a}{\tau r}+\frac{2\omega}{r^2}
+D_d(\sqrt{1-9r^2})+\Delta .
$$
先沿序列取上极限再令 $r\downarrow0$，由 $D_d(1)=0$ 即得。185 式 (1) 给出 $(1-F)/(1-\alpha)\to\infty$，矛盾。

## 4　极限在内部

记 $R=\|PY\|$，取 $r>0$ 使 $P(R\ge r)=\alpha_*$。对任意 $0\le t<\infty$ 有
$$
G(t)=E D_d(t/R)>\alpha_* D_d(t/r).
$$
等号用半径和角度独立。$0<t<r$ 时只取 $R>r$，被积函数严格更大。$t=0$ 直接用 $\alpha_*<1$，$t\ge r$ 时右侧为零。取 $T=r+2$。在 $[0,T]$ 上由连续性有一致正间距。因而可以取固定 $0<\gamma<1,\ 0<\xi<1$，使序列充分靠后时
$$
G(t)>\alpha\left[D_d\left(\frac{t-\xi}{r+\gamma}\right)+\Delta+\xi\right]
\quad(0\le t\le T). \tag{2}
$$

写 $u_i^\top Y=h_i v_i^\top PY+s_i W_i$，其中 $W_i$ 是联合标准正态边际，$s_i=0$ 时可以添独立变量。$s_i|W_i|>\xi$ 的质量期望至多 $\omega/\xi^2$。以趋于 1 的概率，该质量至多为 $\xi$。此时若 $R\le r+\gamma$，在门槛 $t\le T$ 处的达标质量至多为 (2) 右侧括号。因为未删掉的项只要达标，就有 $|v_i^\top PY|\ge t-\xi$。故此范围内无拒绝。

还须防止极少量的项在大门槛单独成功。固定 $0<\zeta<1/4$，分出 $s_i>\zeta$ 的外组，质量至多 $\omega/\zeta^2$。若 $R\le r+\gamma$ 且 $|u_i^\top Y|\ge t>T$，则
$$
G(|W_i|)\le
\begin{cases}
e^{-1/(4\zeta^2)}G(t),&s_i\le\zeta,\\
G(t)/G(r+\gamma),&s_i>\zeta .
\end{cases} \tag{3}
$$
第一行只需取 $\zeta$ 充分小，依赖 $T$。确实 $|W_i|\ge(t-r-\gamma)/\zeta\ge t/(T\zeta)$，从而 $W_i^2-t^2\ge 1/\zeta^2-T^2\ge1/(2\zeta^2)$，用风险率大于自变量。第二行用 $|u_i^\top Y|\le\sqrt{R^2+W_i^2}$ 和 185 式 (3) 下的正态尾乘积界。

若 $t$ 处成功，两组至少有一组贡献了达标质量的一半。依 [185 第 3 节](185-contracted-circles.md) 的组内归一化和 [12](../001-050/12-ramps.md) 的一般上界，这种大门槛成功且 $R\le r+\gamma$ 的概率至多
$$
2e\left(e^{-1/(4\zeta^2)}+\frac{\omega}{\zeta^2G(r+\gamma)}\right).
$$
先对固定 $\zeta$ 取上极限，再令 $\zeta\downarrow0$。结合 (2)，$\limsup F\le P(R>r+\gamma)<\alpha_*$，矛盾。由此完成 (1) 的论证。

## 5　两个直接应用

- [184](184-cone-last.md) 中取 $L$ 为 $W$ 的二维平面，$h_i=\sqrt{1-16/m^2}$，$\omega=16/m^2$。投影后是 $m/2$ 条等权等距的无向直线，$\Delta\le2/m$。故充分大的偶数 $m$ 下原检验在全部水平都有严格余量。这里没有证明 $m=1024$ 已足够，184 的这个数字只用于某一步反向。
- 取任意单位向量 $a_i\in L^\perp$，$v_i$ 在平面内等角均匀，$u_i=\sqrt{1-\lambda^2}\,v_i+\lambda a_i$。等权时，对充分小的固定 $\lambda>0$ 和充分大的项数有全部水平的结论。若 $a_i$ 两两正交，则相关矩阵正定且总秩等于项数。即使改用任意相关的 $a_i$，同一个定性结论仍成立。

这一命题没有给一般高斯 Simes 的证明。点态投影下界、加权平方误差和球冠偏差是三个不同要求，不能只给出一个小的平均误差就套用 (1)。
