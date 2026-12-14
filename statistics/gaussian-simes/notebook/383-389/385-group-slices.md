# 385　一组条件截面不能同时过于接近零

2026-12-14。局部证明草稿，待独立复核。用 [338](../331-339/338-saturation.md) 的复变量插值，只检查当前一组内的相关系数。截面对应的凸集可以由全部组共同决定。

## 1　要证明的估计

用 [384](384-group-tails.md) 的参数。在达到最小尺度 $n$ 的组中固定一组 $G_0$，记 $\beta=\beta_{G_0}$，$\pi_i=w_i/\beta$ 为其组内权重。设
$$
 n^{-q}\le a\le1/64,\qquad
 L=64n\sqrt{\log(1/a)},\quad \eta=a^{24P}.
$$
足够大的 $n$ 下，
$$
 U_{G_0}<L<2L\le T_{G_0},\qquad 342L\le n\sqrt{\log n} .
$$
这用到 $128\sqrt q\le c$ 及 $342\cdot64\sqrt q\le1$。将 $L,2L$ 插入该组网格。

令 $D$ 为底层高斯空间的中心对称开凸集，$\Pr(D)\ge2a/5$。仍用本组的 $X_i=b_{G_0}Z_i+\sigma_{G_0}N_i$。对每个 $0\le x\le2\sqrt L$，
$$
 \boxed{\quad
 \sum_{\{i\in G_0:\ \Pr(D\mid X_i=x)<\eta\}}\pi_i<1/4 .
 \quad}\tag{1}
$$
这里不需要把不同时间的例外下标取并。下面证明对每一个确定的 $D,x$ 的界，常数一致。

## 2　实轴和复圆盘

记左侧的下标集合为 $I$。设其权重至少为 $1/4$。取额外独立标准正态 $N_i'$，令 $V_i=X_i/2+\sqrt3 N_i'/2$，定义
$$
 H_0(z)=\sum_{i\in I}\pi_i\Pr(D\mid V_i=z\sqrt L),\qquad z\in\mathbb R.
$$
给定 $V_i=v$ 后，$X_i$ 为 $N(v/2,3/4)$，给定 $X_i$ 后 $V_i$ 不再提供关于 $Y$ 的信息。因为 $\Pr(D\mid X_i=x)$ 随 $|x|$ 不增，
$$
 H_0(0)\ge a/10,\qquad
 0\le H_0(z)\le\eta+e^{-L/2}\quad(6\le z\le7).
$$
前式在条件 $V_i=0$ 下缩小了 $X_i$ 的方差。后式用到了条件均值至少为 $3\sqrt L$。

写 $c'=b_{G_0}/2,\ \tau^2=1-(c')^2,\ v=z\sqrt L$。用条件密度比将 $H_0$ 延拓为整函数，
$$
 H_0(z)=\mathbb E\left[\mathbf1_D
     \sum_{i\in I}\pi_i\frac{\phi_\tau(v-c'Z_i)}{\phi(v)}\right],
$$
其中 $\phi_\tau$ 为标准差 $\tau$ 的正态密度。每个紧圆盘上被积函数有常数包络。对括号中的和用 Cauchy，展开平方模。由 [338 式 (4)](../331-339/338-saturation.md)，对 $d=(c')^2\langle a_i,a_j\rangle$，两密度比（第二个取共轭）的乘积期望为
$$
 (1-d^2)^{-1/2}\exp\left(
 \frac{d|v|^2-d^2\operatorname{Re}(v^2)}{1-d^2}\right)
 \le 2 e^{r_{ij}|v|^2/3}.
$$
这里即使 $i=j$ 也可对同一底层投影使用两份独立噪声。故在 $|z|\le32$ 上，由 384 式 (1)，
$$
 |H_0(z)|\le\sqrt{2\mathcal A_{G_0}(342L)}
 \le\sqrt{2C}\,a^{-C(342\cdot64)^2/2}\le a^{-P}.
$$
最后一步用 $P=10^9 C,\ C\ge2,\ a\le1/64$。

## 3　插值回零点

令 $N=\lceil4P\log(1/a)\rceil$，在 $6+j/N$（$0\le j\le N$）上作 Lagrange 插值。零点处基函数绝对值之和至多 $(14e)^N$。在 $[0,7]$ 上用半径 25 的圆作 Cauchy 导数估计，余项绝对值至多 $a^{-P}(7/25)^{N+1}$。于是
$$
 H_0(0)\le e^{4N}(\eta+e^{-L/2})+a^{-P}2^{-N}
 \le 2e^4 a^{8P}+a^P<a/10 .
$$
其中 $e^{-L/2}\le a^{24P}$ 由 $\log(1/a)\le q\log n$ 最终一致成立，且 $4\log2>2$。这给出矛盾，故有 (1)。

## 4　持续一段时间的增量

使用 [383](383-group-stopping.md) 的检查过程。假设到 $2L$ 为止的每个剩余区域 $D$ 都满足 $\Pr(D)\ge2a/5$，且 $G_0$ 在这段中未删去。记 $K_L$ 为 $L$ 档检查后剩余的区域。若
$$
 \mathbb E[\mathbf1_{K_L}B_{G_0}(L)]<\beta a/8 ,\tag{2}
$$
则 $G_0$ 从 $L$ 到 $2L$ 的更新所贡献的 $J_{jg}$ 之和至少为
$$
 c_1\beta a\eta ,\qquad c_1>0\text{ 为绝对常数}.\tag{3}
$$
事实上由 (2)，组内权重至少一半的下标有 $a_i(L;K_L)\ge1-a/4$，这里用 383 式 (2) 的记号。在本组这段每一次更新中固定更新前的 $D$，对该小段中每个 $v$ 有 $a_i(v;D)\ge1-a/4$ 对上述下标成立。由 $z(v)\le2\sqrt L$ 和 (1)，至少 $1/4$ 的组内权重还同时满足 $1-q_i(z(v);D)\ge\eta$。

对这些下标用 [379 第 2 节](../377-382/379-passage-gain.md) 的单截面比较，将上端点换为 $2L$。由 $\partial_v a_i=a_i-q_i(z(v);D)$，得到
$$
 \partial_v a_i(v;D)\ge(c_2\eta/L)
 \big(a_i(v;D)-\partial_v a_i(v;D)-\Pr(D^c)\big).
$$
而 $a_i(v;D)-\Pr(D^c)\ge 3a/20$，移项得导数至少为 $c_3\eta a/L$。其余导数非负。先对下标平均，再在总长度 $L$ 上积分，即得 (3)。这里允许取得导数下界的下标随 $v$ 改变。
