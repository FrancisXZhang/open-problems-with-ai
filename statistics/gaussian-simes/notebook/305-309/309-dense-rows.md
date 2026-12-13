# 309　稠密相关下的双侧高斯 Simes 不等式

2026-12-13。局部解析证明草稿。一般猜想仍未解决。相关矩阵可以奇异，允许任意符号。定理中的小常数未数值化，推导尚待独立复核，不主张优先权。

## 1　陈述

令 $Z$ 为任意有限个联合中心高斯变量，每个方差为 1，相关阵为 $(\rho_{ij})$。取双侧 p 值 $p_i=2\bar\Phi(|Z_i|)$，正权重 $w_i$ 合计 1。定义
$$
 F(\alpha)=\Pr\{\exists u\in(0,1]:\ \sum_{i:p_i\le u}w_i\ge u/\alpha\},\quad
 L_i=\sum_j w_j\rho_{ij}^2,\quad
 \zeta_b=\sum_{i,j}w_i w_j\mathbf1_{\{|\rho_{ij}|>b^2\}}.
$$
$L_i$ 和 $\zeta_b$ 均含对角，特别是 $L_i\ge w_i>0$。等权时事件等价于存在 $k$ 使 $p_{(k)}\le k\alpha/m$。

**结论 A。** 固定 $J\ge1$。存在仅依赖 $J$ 的 $\eta>0$，使
$$
 \boxed{\quad
 \sum_i\frac{w_i}{L_i}\le J,\qquad
 \sum_{i,j:\ |\rho_{ij}|>1/2}w_i w_j\le\eta
 \quad\Longrightarrow\quad
 F(\alpha)<\alpha\quad(0<\alpha\le1/4).
 \quad} \tag{1}
$$
若只考虑固定区间 $0<\alpha_0\le\alpha\le1/4$，可以取依赖 $J,\alpha_0$ 的 $\eta,\Delta>0$，使 $F(\alpha)\le\alpha-\Delta$。这一部分包括固定 5%，证明只需 [305](305-tangent.md) 至 [308](308-dense-levels.md)。把区间向下延伸到所有正水平需要第 4 节引用的早期引理，不保留固定的 $\Delta$。

**结论 B。** 固定任意 $0<\alpha_1<1$，取 $h_0=1/\alpha_1,\ a=G^{-1}(\alpha_1)$，按 305 第 1 节第二组参数固定一个 $b$。把 (1) 的 $1/2$ 门槛换成 $b^2$，则有同样结论至 $\alpha_1$，允许 $\eta$ 依赖 $J,\alpha_1,b$。当 $\alpha_1$ 接近 1 时这个门槛可能很小。不能由此删除相关条件或断言同一个 $\eta$ 适用所有水平。

**等权的读法。** 若每行 $m^{-1}\sum_j\rho_{ij}^2\ge c>0$，可用 $J=1/c$。若又有所有非对角 $|\rho_{ij}|\le1/2$，则第二项恰为 $1/m$。因此对充分大的 $m$，整个 $0<\alpha\le1/4$ 区间成立。对角质量也说明 (1) 中的未知 $\eta$ 隐含了维数限制。平均倒数的条件允许少量很弱的行。例如添加固定个完全独立的指标，每个在 $\sum w_i/L_i$ 中贡献 1。

## 2　一个奇异且符号混合的例子

取 $m=6n$。用三个与水平轴夹角为 $0^\circ,60^\circ,120^\circ$ 的单位方向 $v_g$，二维标准正态 $Y$，另取 $3n$ 个独立于 $Y$ 且彼此独立的标准正态 $E_{gj}$。取
$$
 Z_{gj,\pm}=\frac{\langle v_g,Y\rangle\pm E_{gj}}{\sqrt2},
 \qquad 1\le g\le3,\quad 1\le j\le n .
$$
同一对内相关为 0，同组不同对之间为 $1/2$，异组为 $\pm1/4$。分别取三个组中的一项，其三条边的相关符号乘积为负。秩至多 $3n+2<6n$。每行都有
$$
 L_i=\frac{1+(2n-2)/4+4n/16}{6n}=\frac18+\frac1{12n}.
$$
可取 $J=8$，而 $\zeta_{1/\sqrt2}=1/m$。故充分大的 $n$ 满足 (1)。每个指标与除自身和同对伙伴以外的全部指标保持固定强度相关。绝对相关行和随 $m$ 线性增长，因而 [304 式 (2)](../301-304/304-free-augmentation.md) 的行条件对任一固定 $\beta>0$ 都不成立。

## 3　水平远离零的证明

用 $h=1/\alpha$，$G(s)=2\bar\Phi(s)$，$N_s=\sum_i w_i\mathbf1_{\{|Z_i|\ge s\}}$。从 $N_s\ge h G(s)$ 表述过线。先限制 $h_0\le h\le H$，其中 $H$ 为任意固定有限上界，结论 A 取 305 的第一组参数。

[305](305-tangent.md) 把单个条件过线概率比延长成凸函数，再按共同门槛 $h$ 修正均值。[306](306-smoothed-maximal.md) 用对称凸集切片给条件平均过线质量一个带余量的极大不等式。这一步只涉及各项给定共同因素后的边际概率。[307](307-factor-cut.md) 的两次谱截断及 [308](308-dense-levels.md) 的两段门槛将它转回实际过线事件。

这里要核对 308 对低 $L_i$ 行的要求。对任意 $c>0$，$\xi_c=\sum_{i:L_i<c}w_i\le Jc$。在 308 的第一次尾界中，先取 $c$ 足够小，使 $2e\,Jc/h_0\le1/(8H)$，此处 $e$ 为自然常数。再用 307 式 (2) 选有限的 $U$。由此固定 $e_U=\epsilon G(U/\sigma)/(2G(U))>0$ 和 $\theta=e_U/(32H^2)$。在第二次尾界中，另取更小的 $c'$ 使 $2e\,Jc'/h_0\le\theta/2$，再用 307 式 (2) 选 $S>U$。两次使用的谱空间可以不同。307 式 (3) 的有限门槛逼近只需 $\zeta_b$ 足够小。故 308 第 3 节给出 $\Delta=e_U/(16H^2)>0$。这样选取参数没有用到 $\xi_c$ 和 $U$ 之间的循环假设。

## 4　水平趋零时接入另一条估计

以下取 $\zeta_b\le1/(4J)$，$b^2\le1/2$。若条件本身为空，结论自动成立。令 $a=G^{-1}(\alpha)$，本节的 $a$ 随 $\alpha$ 变化，另置 $P=1+\log(1/\alpha)$。令
$$
 r_*=(2J)^{-1/2},\quad \omega_*=(1-r_*)/(1+r_*),\quad
 \beta_i(d)=\sum_{j:|\rho_{ij}|\ge d} w_j .
$$
由 Cauchy 不等式，$\sum_i w_i L_i\ge1/J$。绝对相关小于 $r_*$ 的有序对对该和的贡献至多 $1/(2J)$，绝对相关超过 $b^2$ 的贡献至多 $1/(4J)$。所以 $[r_*,b^2]$ 中的有序对总权重至少为 $1/(4J)$。

把拒绝指示按最大成功集 $S$ 中各项权重的比例分配，写 $H_i=\alpha^{-1}\mathbb E[\mathbf1_{\{i\in S\}}/w(S)]$，空集合时取零，故 $F/\alpha=\sum_i w_i H_i$。以下使用 [206](../182-216/206-row-scales.md) 的第 2 至 5 节，明确分出极弱行，避免对所有行的对数代价作不一致的估计。记
$$
 I=\{i:\beta_i(a^{-2})\ge\alpha\},\qquad
 \Psi_a(r)=\sqrt{1-r^2}\exp[-a^2(1-r)/(2(1+r))].
$$

* 对 $i\in I$，由 206 式 (3)、(4) 及 [176 式 (1)](../142-181/176-band.md)，$H_i\le 1+C\alpha a^{14}-c_1 a^{-75}\sum_{j:|\rho_{ij}|\ge a^{-2}} w_j\Psi_a(|\rho_{ij}|)$。这部分依赖 [202](../182-216/202-moving-tilt.md) 的随机方向平移和 [205](../182-216/205-common-end.md) 的额外份额估计。对充分小的 $\alpha$，$a^{-2}\le r_*$。所有 $i\notin I$ 发出的绝对相关至少为 $r_*$ 的边合计质量小于等于 $\alpha$。所以来自 $I$、落在上述区间的质量至少为 $1/(8J)$，且区间内 $\Psi_a(r)\ge(\sqrt3/2)e^{-\omega_* a^2/2}$。
* 对 $i\notin I,\ L_i\ge\alpha$，用 $d_i^2=L_i/2$，则 $\beta_i(d_i)\ge L_i/2$。代入 206 第 2 节（该篇的 $L_i$ 是另一量），有 $H_i\le1+C\alpha P^2/L_i$。加权后额外代价至多为 $CJ\alpha P^2$。
* 余下的 $i\notin I,\ L_i<\alpha$ 合成一批 $B$，权重 $v\le J\alpha$。令 $M_B=\sup_{s\ge0}\sum_{i\in B}w_i\mathbf1_{\{|Z_i|\ge s\}}/G(s)$。该批实际得到的总份额至多为 $\min(1,\alpha M_B)$，因为成功门槛为 $\alpha w(S)$。用 306 式 (4) 并积分尾概率，$\sum_{i\in B}w_i H_i\le e v[1+\log(1/(e\alpha v))]\le C_J\alpha P$，其中 $e\alpha v\le1$ 且右侧关于 $v$ 的原表达式在此范围不减。空批的贡献取零。

综上，充分小的 $\alpha$ 下，
$$
 F/\alpha\le 1+C_J\alpha(a^{14}+P^2)-c_J a^{-75}e^{-\omega_*a^2/2}<1 .
$$
因为 $\omega_*<1$，且 $\alpha=G(a)\le e^{-a^2/2},\ P=O(a^2)$。因此存在只依赖 $J$ 的 $\alpha_*>0$ 覆盖这个小水平区间。将第 3 节的 $H$ 取为 $\max(h_0,1/\alpha_*)$，以两部分要求的 $\zeta_b$ 上限中较小者为 $\eta$，即得结论 A、B。

## 5　复核范围

[区间代码](../checks/audit_tangent.py)通过 305 式 (8) 独立求值，见[输出](../results/tangent-checks.txt)。[十项局部实代数检查](../tangent.smt2)及[结果](../results/tangent-algebra.txt)另核对若干常数、网格与概率合并步骤和第 2 节算例。检查没有形式化 Prékopa 切片、谱逼近、连续区间上的单调性或 206 的小水平论证。为单独复核固定 5%，可在第 3 节取 $H=20$，无需第 4 节。
