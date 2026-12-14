# 431　一批检验的末段与以前的未拒绝事件

2026-12-14。解析推导，待独立复核。这里把 [331](../331-339/331-terminal-window.md) 的记录比较改成能在任意多批检验中逐次使用的形式。条件与记号见 [428](428-weight-clocks.md) 至 [430](430-frozen-scores.md)。

## 1　每一批的两个侧面

设
$$
 \epsilon=P^{-1/8},\quad \eta=P^{-1/4},\quad
 1+10\epsilon\le h\le P,\qquad l=(1-4\epsilon)h,\quad k=(1-5\epsilon)h .
$$
另取一个与高斯无关、在 $[(1-3\epsilon)h,(1-2\epsilon)h]$ 上均匀的随机变量 $u$。所有批共用这一个 $u$。

对左端点 $a\ge P^8$，令 $J$ 为本段要结束的下标集，$R$ 为此后仍需检查的下标集，二者不交。写 $\beta=\sum_{i\in J}w_i$，$C=C_{R,a}$，采用 430 的凸函数。给定任意有限个不同的 $t_n\in[a,a+W]$，按递增排列，$z_n=z(t_n)$。写
$$
 f_n(x)=\exp(-R(z_n)(z_n-x)_+/\eta),\qquad
 S_n=e^{t_n}\sum_{i\in J}w_i f_n(|Z_i|),\qquad
 A_*=\{\max_n(S_n+C)\ge u\}.
$$
$R(z_n)$ 表示正态风险率。令 $U(u)$ 为任意多个此前各段同形式的得分全部小于 $u$ 的事件，包括空交。先前各段必须使用相同的 $\eta$，各自的固定凸得分均按 430 第 1 节构造。另给定与 $u$ 无关的任意中心对称开凸集 $D_0\subseteq\{C<k\}$。设
$$
 \Omega=\{\mathcal M\le hP^{1/2}\},\qquad
 L_J=\sum_{i\in J} w_i e^a\sum_{j\in R:r_{ij}>\rho}w_j,
 \quad \rho=P^{-16}.
$$
要在 [432](432-reverse-step.md) 中证明
$$
 \boxed{\quad
 \Pr(U(u),D_0,\Omega,A_*)\le
 \mathbb E\!\left[\mathbf1_{U(u)}\mathbf1_{D_0}
       \frac{B_{J,a}}{l-C}\right]
 +\frac{C_0}{h}\big(\beta\epsilon+P^4 L_J\big).
 \quad}\tag{1}
$$
分式只在 $D_0$ 上取值，$C_0$ 为绝对常数。左侧限制 $\Omega$，右侧不再限制。后面用首次成功的互斥性，使 $\Omega^c$ 的代价只出现一次。

## 2　沿一个方向分配得分

固定 $u$。将另一个高度在 $[u-\eta h,u]$ 上均匀平均，以第一个达到该高度的 $S_n+C$ 为选中的档，未达到就不选择。令
$$
 P_n=\min\{\eta h,(S_n+C-u+\eta h)_+\},\quad
 A_n=(P_n-\max_{j<n}P_j)_+,\quad a_n=A_n/(\eta h)
$$
空最大值取零。于是 $\sum_n a_n=1$ 在 $A_*$ 上成立，且有贡献的档都满足 $S_n\ge l-C$。因此在 $D_0$ 上
$$
 \mathbf1_{A_*}\le\sum_{i\in J}w_i\sum_n
        \frac{a_n e^{t_n} f_n(|Z_i|)}{l-C}.\tag{2}
$$

固定一个 $i$，用整体变号将 $Z_i$ 翻正，底层输入写成 $Y_x=V+x a_i$，$V$ 为正交补上的标准高斯，$x$ 有正半正态分布，二者独立。所有事件对整体变号不变。对每项换元 $y=-\log G(x)-t_n$，$x_n=z(t_n+y)$，未定义时略过。由于 $-\log G$ 凸，各项的积分权重至多
$$
 b_\eta(y)=e^{-y-(-y)_+/\eta}.
$$
所以 (2) 乘 $U(u),D_0,\Omega$ 的指示后，第 $i$ 项除去权重 $w_i$ 的期望至多
$$
 \int_{\mathbb R} b_\eta(y)
 \mathbb E_{V,u}\sum_n a_n(Y_{x_n})
 \frac{\mathbf1_{\{Y_{x_n}\in U(u)\cap D_0\cap\Omega\}}}{l-C(Y_{x_n})}\,dy.\tag{3}
$$
未定义的 $x_n$ 对应项在求和时为零，计算其他 $a_n$ 时仍保留所有较早的档。

## 3　同一条直线上的下降量

对给定 $V$，写 $M_0=\mathcal M(V)$。因各投影的残差方差至多 1，放大到单位方差并使用 306 式 (4)，得到 $\Pr(M_0>v)\le\min(1,e/v)$。设
$$
 I_0=1+\log_+(2M_0/h).
$$
按 331 第 3 节，在 $S_n(Y_x)\le h$ 时有
$$
 (-\partial_x S_n(Y_x))_+\le h I_0/(\eta x) .\tag{4}
$$
简述其理由。将其他坐标逐项翻号使斜率 $r_{ij}\ge0$。能使得分下降的项其投影为负。再要求 $r_{ij} R(z_n)x\ge v$，这些项的得分合计至多 $2M_0 e^{-v}$，由 $f_n$ 用指数变量表示及正态尾的对数凹性得到。对 $\min(h,2M_0e^{-v})$ 从 0 到无穷积分即得 (4)。

若 $C'$ 为任一段使用的固定凸得分，则 $0\le C'(V)\le 2M_0$，由 430 式 (1) 及紧随其后的逐点比较。凸性给出 $(-\partial_x C'(Y_x))_+\le 2M_0/x$。对每个早期得分先与 $h$ 取较小值，再取所有早期得分的最大值 $Q$，空集取零。对 $0<r\le x$，
$$
 Q(Y_r)-Q(Y_x)\le(h I_0/\eta+2M_0)\log(x/r).\tag{5}
$$
因为在截断以下每个非凸部分都不超过 $h$。估计与先前档数无关，且 $U(u)$ 恰为 $\{Q<u\}$。

## 4　记录增量之和

对 $y\ge-a/2$，记 $r_0=z(a+y),\ v_0=z(a+W+y)$。有 $\log(v_0/r_0)\le C_1 W/a$，由 $z'\le1/z$ 和 $z(t)^2\ge t$ 得出。仅把 $a_n(Y_{x_n})>0$ 的下标依次连接。按 [188 式 (3)](../182-216/188-records.md)，这些量之和至多为 1 加上各相邻位置间较早记录 $P_n$ 的下降量除以 $\eta h$。位置区间内部互不相交。在截断变化处有 $S_n\le h,\ C\le h$。$S_n$ 的下降用 (4)。$C$ 对所有档相同，在 $[0,h]$ 内总下降量至多为 $h$，因为一元凸函数先不增后不减。故
$$
 \sum_n a_n(Y_{x_n})\le1+\Delta(V),\quad
 \Delta(V)=C_2\frac{W I_0}{a\eta^2}
       +\min\left\{\frac1\eta,\frac{C_2 W M_0}{a\eta h}\right\}.
$$
特别地 $\mathbb E\Delta\le C_3 P^{-3/4}$，第一项用 $\mathbb E I_0\le C_4$，第二项在 $M_0\le P$ 与其补集分别估计。

在 (3) 中，$y<-a/2$ 部分可回到换元前处理。由凸性 $e^{t_n}f_n(x)\le\exp(a+W-a/(2\eta))$，且固定 $x$ 时 $\sum_n a_n\le1$。该部分至多为 $e^{-a}/(\epsilon h)$。对于 $y\ge-a/2$ 且 $|y|>P$，用上述记录和、分母至少 $\epsilon h$ 和 $b_\eta$ 的两侧指数尾，得到 $O(e^{-P}/(\epsilon h))$。
