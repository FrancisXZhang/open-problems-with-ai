# 416　直接从低维积分得到显式的渐近余量

2026-12-14。局部解析证明草稿，待独立复核。第 1 至 3 节是独立的有限维不等式，只要求确定性的权重随门槛不增。第 4 节把结果用于 [414](414-block-formula.md)。这给出一条复核 [409](409-finite-mesh.md)、[410](410-block-deficit.md) 结论的路径，并给出渐近余量的数值表达式。

## 1　平移积分

令 $Y$ 为任意有限维标准高斯。设 $\|b_i\|\le B$，$B\ge1$，$c_i(x)$ 是 $[0,1]$ 上连续非负非增函数，$\sum_i c_i(0)\le1$，下标集有限。写
$$
 \begin{aligned}
 L_i(x)&=e^{-x\|b_i\|^2}\cosh(\sqrt{2x}\langle b_i,Y\rangle),\\
 A(x)&=\sum_i c_i(x)L_i(x),\qquad M=\max_{0\le x\le1} A(x),\\
 a&=\sum_i c_i(1),\quad
 w=\sum_{i,j}c_i(0)c_j(0)\langle b_i,b_j\rangle^2 .
 \end{aligned}
$$
固定 $h>1$，置 $p_*=1-1/h$，$r=e^{-B^2}p_*$，$s_0=\sqrt2-1$。定义连续非减函数
$$
 G_*(u)=\min\left\{\frac{r u}{8B^4},\
 2s_0 r\,\bar\Phi\left(\sqrt{\frac{4B^2 e^{B^2/2}(h+1)}{u}}\right)\right\}
 \quad (u>0),\qquad G_*(0)=0 .
$$
则
$$
 \boxed{\quad h\Pr(M\ge h)+\mathbb E[\mathbf1_{\{M<h\}}A(1)]
 \le 1-\tfrac12 r(1-a)-G_*(w).\quad}\tag{1}
$$

## 2　每步减去的两部分

先取含 $0,1/2,1$ 的有限网格 $x_j$，按时间顺序在首次 $A(x_j)\ge h$ 时停下。剩余集合 $D_j$ 为前缀各个 $\{A(x_k)<h\}$ 的交，是中心对称开凸集。对任一固定这样的 $D$ 写 $p=\Pr(D)$，$z=\sqrt{2x}$，
$$
 q_i(z)=\Pr(Y+z b_i\in D)=\mathbb E[\mathbf1_D L_i(x)].
$$
用中心对称性得到等式，故 $q_i(z)\ge e^{-B^2}p$。由 [306 第 1 节](../305-309/306-smoothed-maximal.md) 所用的 Prékopa 边际定理，$q_i$ 偶且对数凹，在 $z\ge0$ 不增。将积分从 $x_j$ 更新到 $x_{j+1}$，固定 $D=D_j$，写 $z_j=\sqrt{2x_j}$。减项正好是
$$
 \sum_i(c_i(x_j)-c_i(x_{j+1}))q_i(z_{j+1})
 +\sum_i c_i(x_j)(q_i(z_j)-q_i(z_{j+1})).
 \tag{2}
$$
两项均非负。每个首次过线点至少保留得分 $h$，初值至多 1，所以每个 $D_j$ 都有 $p\ge p_*$。第一项求和再加最初未用的 $1-\sum_i c_i(0)$，至少为 $r(1-a)$。

置
$$
 U=\sum_i c_i(1)L_i(1/2),\qquad \xi_1=\mathbb E(U-h)_+ .
$$
对任意 $x_j\ge1/2$，因 $U\le A(1/2)$，有 $D_j\subset\{U<h\}$。用 [Royen 的高斯相关不等式](https://arxiv.org/pdf/1512.08776#page=1) 对 $D_j$ 和 $U$ 的下水平集积分，得
$$
 \mathbb E[\mathbf1_D U]=\mathbb E[\mathbf1_D\min(U,h)]\le p\,\mathbb E\min(U,h),
 \qquad
 \sum_i c_i(1)(p-q_i(1))\ge p\xi_1 .
$$
这里预先使用最终权重 $c_i(1)$，它们是 (2) 第二项中每一步权重的下界。

对 $1\le z\le\sqrt2$，平移高斯积分可微，由 $\log q_i$ 的凹性，
$$
 -q_i'(z)\ge (q_i(z)/z)\log(p/q_i(z))
 \ge e^{-B^2}(p-q_i(1)).
$$
最后一步若只用 $q_i(z)\le q_i(1)$ 会损失 $1/z$。这里用割线斜率在 1 处的界 $-(\log q_i)'(z)\ge\log(p/q_i(1))$，再用 $q_i(z)\ge e^{-B^2}p$ 和 $-\log t\ge1-t$。对每段在 $z$ 上积分并求和，(2) 第二项在后半段一共至少为 $s_0 r\xi_1$。因此以网格最大值代替 $M$ 时，(1) 左侧至多 $1-r(1-a)-s_0 r\xi_1$。

## 3　显式化并转到连续门槛

若 $1-a\ge w/(4B^4)$，保留第一部分的一半即有 (1)。若 $1-a<w/(4B^4)$，令 $Q=\sum_i c_i(1)b_i b_i^\top$。则
$$
 \operatorname{tr}(Q^2)\ge w-2B^4(1-a)>w/2,\qquad
 \operatorname{tr} Q\le B^2 .
$$
所以最大特征值至少为 $w/(2B^2)$。沿该方向的标准正态坐标记为 $N$。利用 $\cosh z\ge z^2/2$，
$$
 \sum_i c_i(1)L_i(1/2)\ge \tfrac12 e^{-B^2/2}Y^\top Q Y
 \ge \frac{e^{-B^2/2}w}{4B^2} N^2 .
$$
右侧达到 $h+1$ 的概率即 $G_*$ 定义中正态尾因子，故 $s_0 r \xi_1\ge G_*(w)$。这就证明离散形式。

取门槛 $h'\in(1,h)$，用包含上述三点且逐次加密的网格。网格越界事件的递增并记为 $E_{h'}$。路径连续给 $\{M\ge h\}\subset E_{h'}\subseteq\{M\ge h'\}$。先对固定 $h'$ 取网格极限，再令 $h'\uparrow h$，事件递减到 $\{M\ge h\}$，用 $A(1)$ 可积和各常数连续性得 (1)。没有对最大值的原子作假设。

## 4　用于多组检验

在 [413 式 (1)](413-projected-counts.md) 中取 $x=t/T$，$c_i(x)=a_{g(i)}(Tx)/m$，$B=2\sqrt{C_0}$。此时 $a=\theta$，且 $w=v+o(1)$。后者用 [412 式 (1)](412-spectral-truncation.md) 及其置零说明，结合组内对比例至多 $e^{-\min L_g}$ 和 $a_g(0)\to1$ 一致成立。

本篇的 $M$ 取到 $T$，第 414 篇只取到 $V$。两者之差依概率趋零，因为 $[V,T]$ 上 $a_g$ 变化量至多 $C'\log T/(\sigma_g\sqrt T)$，而 $\ell_i$ 在 $\sqrt{x}$ 坐标上的导数有一致可积的上界，如 413 第 4 节。第 414 篇第 1 节所需的窄区间估计也可直接由本篇 (1) 的粗界 $\Pr(M\ge h)\le1/h$ 和相同的凹割线论证推出，无需依赖第 409 篇。故两种越界事件的对称差概率趋零，积分项用 $A_T$ 的一致二阶矩界即可。于是得到
$$
 \boxed{\quad F_R(\alpha)/\alpha\le
 1-\tfrac12r(1-\theta)-G_*(v)+o(1).\quad}
$$
这给出第 406 篇严格余量的一种显式渐近下界。数值可能很小，且没有定量控制剩余 $o(1)$。它不能据此给出有限维数起点，亦未排除 $v+1-\theta\to0$ 时的微小正超出。
