# 380　用高斯二次型控制所有更小的 p 值

2026-12-13。局部解析证明草稿，待独立复核。把 [379](379-passage-gain.md) 接到一个不依赖检验数的尾部估计。全篇允许正权重，相关符号与秩任意。

## 1　任意凸集上的尾部

沿用 [377](377-free-horizon.md) 的 $Y,Z_i,a_i,H(t),h$。对 $V\ge1$ 及任意中心对称开凸集 $K$，有
$$
 D_h(V)=h\Pr(\exists t\ge V:H(t)\ge h)
 \le h\Pr(K^c)+e\,\mathbb E[\mathbf1_K H(V-1)].\tag{1}
$$
这是 [306 第 3 节](../305-309/306-smoothed-maximal.md) 的斜坡比较加上起点条件。令 $W_i=-\log G(|Z_i|)$，$S(t)=\sum_i w_i e^t (W_i-t)_+$。由于 $-\log G$ 递增且凸，$S(t)$ 是 $Y$ 的偶凸函数。每项的期望为 1。对任意中心对称开凸集 $B$，
$$
 \mathbb E[\mathbf1_B S(t)]
 =\int_0^\infty e^{-u}\mathbb E[\mathbf1_B H(t+u)]\,du .
$$
这里对正部积分即可。由高斯截面的单调性，$\mathbb E[\mathbf1_B H(t)]$ 随 $t$ 不增。故左侧也不增，且不超过 $\mathbb E[\mathbf1_B H(t)]$。

若 $H(t)\ge h$，则 $S(t-1)\ge h/e$。对 $[V-1,\infty)$ 中任意以 $V-1$ 开始的有限网格，先限制在 $K$，再将尚未过线的样本从一档更新到下一档。更新区域为 $K$ 与各先前严格下水平集的交，仍是中心对称开凸集，所以期望不增。用任一 $0<l<h/e$ 作门槛，网格内过线且在 $K$ 的概率乘 $l$ 不超过 $\mathbb E[\mathbf1_K S(V-1)]$。加密网格至可数稠密集再令 $l\uparrow h/e$，用 $S$ 的连续性得到 (1)。

## 2　如何选择凸集

设 $D$ 半正定，$\operatorname{tr}(D^2)=1$，记 $\nu=\|D\|_{\rm op}\le1$。若除总权重 $\omega$ 的下标外，
$$
 d_i=\langle a_i,D a_i\rangle\ge\kappa>0 ,
$$
则对充分大的 $V$，有绝对常数起点使
$$
 \boxed{\quad D_h(V)\le
 8h\exp\left[-\frac1{256}\min\{(\kappa V)^2,\kappa V/\nu\}\right]+e\omega .
 \quad}\tag{2}
$$
令 $u=\kappa V$，取 $K=\{Y^\top D Y-\operatorname{tr} D<u/4\}$。对 $0\le s\le1/(4\nu)$，对角化后由 $-x-\log(1-x)\le x^2$（$0\le x\le1/2$）得到
$$
 \log\mathbb E e^{s(Y^\top D Y-\operatorname{tr}D)}
 \le 2s^2.
$$
取 $s=\min(u/16,1/(4\nu))$，得 $\Pr(K^c)\le e^{-\min(u^2,u/\nu)/128}$。

给定 $Z_i=x$，写 $Y=xa_i+W$，其中 $W$ 为正交补上的标准正态，$\Pi$ 为该补空间的正交投影。置 $B=\Pi D\Pi$。有
$$
 Y^\top D Y-\operatorname{tr}D
 =(x^2-1)d_i+(W^\top B W-\operatorname{tr} B)+2x\langle W,D a_i\rangle .
$$
由 Mills 界，$z(V-1)^2\ge V$ 对充分大 $V$ 成立。若 $|x|\ge z(V-1)$，且 $d_i\ge\kappa$，则 $(x^2-1)d_i-u/4\ge x^2d_i/2$。此时落入 $K$ 要求后两项至少一项小于 $-x^2d_i/4$。

* 二次项由 $\log\mathbb E e^{-s(W^\top B W-\operatorname{tr} B)}\le s^2$（$s\ge0$）给出概率上界 $\exp(-(x^2d_i)^2/64)$。这是因为 $\operatorname{tr}(B^2)\le1$ 且 $y-\log(1+y)\le y^2/2$ 对 $y\ge0$ 成立。
* 线性项方差至多 $4x^2\nu d_i$，因为 $D^2\preceq\nu D$。所以相应概率至多 $\exp(-x^2 d_i/(128\nu))$，方差为零时亦然。

对条件尾分布积分，各例外下标直接用 1。代入 (1) 得到 (2)。线性项和二次项之间未用独立性。

## 3　一个只由相关阵决定的尺度

若所有向量在 $d$ 维空间中，可以取 $D=I_d/\sqrt d$，于是 $\kappa=\nu=1/\sqrt d,\ \omega=0$。若有秩为 $d$ 的投影 $P$ 满足 $\|Pa_i\|^2\ge b$，可取 $D=P/\sqrt d$，$\kappa=b/\sqrt d$。也可以在每个例外行之外检查这个条件。

另一个选择取概率单纯形上的最小值
$$
 n^{-2}=\min_{\pi_i\ge0,\ \sum_i\pi_i=1}
           \sum_{i,j}\pi_i\pi_j r_{ij}^2 .
$$
记一组实现最小值的权重为 $\pi$，令 $A=\sum_i\pi_i a_i a_i^\top$。目标函数就是 $\operatorname{tr}(A^2)$，有 $\operatorname{tr}A=1$，故 $1\le n\le\sqrt{\operatorname{rank}R}$，这里 $R$ 是原相关矩阵。向第 $i$ 个顶点作单侧导数，得 $a_i^\top A a_i\ge\operatorname{tr}(A^2)$。所以 $D=nA$ 可以取 $\kappa=1/n$，无例外行。反过来，对任何 $\operatorname{tr}(D^2)=1$ 的半正定 $D$，
$$
 \min_i a_i^\top D a_i\le\operatorname{tr}(AD)\le1/n .
$$
这就给出了该类二次型中最好的共同下界。最优 $\kappa$ 未必同时使 (2) 的第二个指数最大。

## 4　与计数比较合并

考虑一系列有限系统。设每个系统都可选 $D$ 使 $\operatorname{tr}(D^2)=1,\ a_i^\top D a_i\ge1/n$ 对所有行成立，其中尺度 $n\to\infty$。只要求对于每个固定 $b>0$ 有固定有限常数 $C_b$，
$$
 \mathcal A(bn)=\sum_{i,j} w_iw_j e^{bn r_{ij}}\le C_b .\tag{3}
$$
则对任意 $0<\alpha_-\le\alpha_+<1$，存在 $c_*>0$，使充分靠后的系统都有
$$
 \boxed{\quad F(\alpha)\le(1-c_*)\alpha\qquad
                   (\alpha_-\le\alpha\le\alpha_+).\quad}\tag{4}
$$
常数可依赖水平区间和 (3) 的上界。事实上在 (2) 中仅用 $\nu\le1$。先取固定 $A\ge1$ 充分大，使 $L=An$ 给 $D_h(L)\le\gamma/256$。此时 $M_L\le C_{96A}$。于是 379 式 (1) 的减项至少为一个固定正数 $c_1$。再取固定 $B>A$ 足够大，使 $T=Bn$ 给 $D_h(T)\le c_1/4$。由 (3) 有 $M_T\le C_{96B}\le T^{1/10}$ 最终成立，且 $T^{4/5}\le L$，$\gamma$ 有固定正下界。取 $n$ 大使 379 的正误差至多 $c_1/4$ 即得 (4)。两个尺度的选择顺序很重要，$c_1$ 不需要用较晚终点的指数平均估计。

对角没有删去，故 (3) 不是任意相关阵自动具有的条件。下一篇处理等权、只对非对角项施加条件的情形。
