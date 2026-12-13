# 102　同一批原始变量和多条正交组合，同时检验

2026-12-13。证明草稿，未独立审查。以 [79](../051-100/79-boundary-shares.md) 的有向边界公式、[99](../051-100/99-small-group.md) 的小水平结果和 [101](101-vector-fourier.md) 为基础。以下常数不依赖维数、权重或水平，尚未数值化。

## 1　结论与一个零噪声例子

令 $X=(X_i)_{i=1}^n$ 为独立标准正态，另有 $h$ 个统计量
$$
Y=\sum_i r_i X_i+N,\qquad r_i\in\mathbb R^h,\quad
N\perp X,\qquad \operatorname{Cov}(N)=I_h-\sum_i r_i r_i^\top\ge0 .\tag{1}
$$
这里 $N$ 为中心高斯。所有 $Y_a$ 边际上相互独立，但不同组合可使用相同的 $X_i$。每个 $X_i$ 可按各自的正整数次数复制，所有 $Y_a$ 的复制次数相同，合计 $m$ 个检验。任一副本可以翻号。记
$$
B=h+\log m,\qquad \lambda=\max_i\|r_i\| .
$$
存在绝对常数 $c_0>0,m_0$，当 $m\ge m_0,\ \lambda B^2\sqrt h\le c_0$ 且 $\lambda\le B^{-5/2}$ 时，全部 $0<\alpha<1$ 满足双侧 Simes，不全独立时严格。这里独立性指合并副本后。特别地，沿任何 $m\to\infty$ 且 $\lambda B^{5/2}\to0$ 的序列，最终对所有水平同时成立。

例如 $n=2^d$，以 $d$ 位二进制串标记原始变量，取 $h$ 个不同二进制串 $a$，
$$
Y_a=n^{-1/2}\sum_j (-1)^{a\cdot j}X_j.
$$
检验这 $n+h$ 个统计量各一次。不同两行的符号乘积在一个比特上成对抵消，故 (1) 中 $N=0$。每条组合都用到全部原始变量。$\lambda=\sqrt{h/n}$，因此 $h=o(n^{1/6})$ 即可，包括随 $n$ 趋于无穷的 $h$。这些组合之间独立，整体相关矩阵却有 $h$ 个零特征值。[98](../051-100/98-independent-stars.md) 要求不同组合所用变量互不相交，此例超出了该条件。

## 2　给两种有向对确定共同的比较量

合并副本，$t=\alpha/m$，每个变量质量为复制数乘 $t$。任意 $X_i,Y_a$ 分别记质量为 $t_i,t_Y$。$G(x)=2\bar\Phi(x),\ z_p=G^{-1}(p),\ \delta=1-\alpha$。若 $\alpha\le m^{-10}$，因 $\lambda\le0.001$ 对充分大 $m$ 成立，直接用 99。以下
$$
t\ge m^{-11},\qquad z_t\le5\sqrt B.
$$
先假定噪声正定。对一对 $X_i,Y_a$，两个顺序各算一次。用其余所有变量定义
$$
Q_s=s+\max\{t(S): p_j\le s+t(S)\ \forall j\in S\},\qquad
U=Q_{t_{\rm 起点}},\qquad V=Q_{t_i+t_Y}.
$$
允许空集。固定其余 $h-1$ 个 $Y$ 的值为 $y$，嵌入 $\mathbb R^h$ 时令 $y_a=0$。此时 $C(y)=\{U=u,V=w\}$ 只约束其余 $X_j$ 所在的绝对值网格。**用独立的 $X_j$ 算 $P(C(y))$，不根据 $Y$ 的值改变 $X$ 的分布。** $t\le u\le w-t,\ w\le\alpha$。至多 $m^2$ 档。每个 $y$ 下，所有档组成一个划分。

记 $z=z_w,\ J(x)=\min(1,G(x)/u)-\min(1,G(x)/w)$，两种顺序用下表，
 
| 起点 | $H(x)$ | $q$ | $p$ |
|---|---|---|---|
| $X_i$ | $J(x)$ | $z$ | $x$ |
| $Y_a$ | $J(x)\phi(z)/\phi(x)$ | $x$ | $z$ |

两行都有 $pq=xz,\ H\phi(q)=J\phi(z)$。各自定义
$$
M_i^{\rm 顺序}=\sum_{u,w}\int_0^\infty J(x)\phi(z)xz\,dx
  \int_{\mathbb R^{h-1}}\varphi_{h-1}(y)P(C(y))\,dy.\tag{2}
$$
这里 $\varphi_k$ 为 $k$ 维独立标准正态密度，零维积分按单点处理。这个数恰好只用完全独立的外部变量。对固定 $i$ 和顺序，因每个 $Y$ 质量相同，**与 $a$ 无关**。两种顺序的数可以不同。取 $u/8\le G(x)\le u/4$，该区间长至少 $t/8$，其中 $1\le x\le5\sqrt{\log m}$，$z\ge1-w\ge\delta$，$J(x)\ge t/8$，$\phi(z)\ge m^{-12}$（用 $e^{-z^2/2}\ge w$）。故对充分大的 $m$，
$$
M_i^{\rm 顺序}\ge\delta m^{-35}.\tag{3}
$$

写 $r=r_i,\ r_a=e_a^\top r$。$f_{C(y)}$ 为 [101](101-vector-fourier.md) 中 $W=Y-rX_i$ 与事件 $C(y)$ 的联合次概率密度，此处 $\Sigma=I,\ b=r$。用 79 的 $B_{ij}$，将这里指定顺序的值记为 $\mathcal B_{ia}$。则
$$
\mathcal B_{ia}=\sum_{u,w}\int_0^\infty H(x)\int_{\mathbb R^{h-1}}
 [f_{C(y)}(y+qe_a-pr)-f_{C(y)}(y-qe_a-pr)]\,dy\,dx .\tag{4}
$$
第一行固定 $X_i=x$ 后直接得出。第二行固定 $Y_a=x,\ X_i=\pm z$，联合密度除以 $\phi(x)$ 留下权重中的密度比。负号项使 $y\mapsto-y$ 并用全局偶性即为 (4)。网格内事件固定，因正定噪声可直接用连续密度计算各断面。

## 3　保留 $1-\alpha$ 的积分估计

在 (4) 中对每个 $C(y)$ 应用 101。若 $w=\alpha$，取 $\eta(y)=1$。若 $w<\alpha$，必有某个外部 p 值超过 $\alpha$，否则全体都加入 $V$。此时令
$$
d=z_\alpha,\qquad
\eta(y)=
\begin{cases}
1 &\text{若某个 }l\ne a\text{ 满足 }|y_l|<d,\\
\delta &\text{其余情形}.
\end{cases}
$$
第二种情况迫使某个外部 $X_j$ 满足 $|X_j|<d$，正是 101 的指定条件。始终有 $P(C(y))\le m\eta(y)$。若 $\alpha\le1/2$，$d\le5\sqrt B\le10\delta\sqrt B$，否则由 $2\phi$ 在 $[0,z_{1/2}]$ 的下界也得 $d\le10\delta\sqrt B$。

下面记录一个方便的积分上界。对任意平移 $l\in\mathbb R^{h-1}$ 及 $1/16\le c\le1$，
$$
z\int \eta(y)\left[e^{-c\|y-l\|^2}+e^{-c\sqrt B\|y-l\|}\right]dy
\le \delta e^{C B} .\tag{5}
$$
实际可取 $C=20$。第二个指数可按 $\sqrt B\|v\|\ge\|v\|_1$ 分坐标。每个一维积分不超过 32，在指定的 $|y_j|<d$ 上至多 $2d$。对 $w<\alpha$ 按至多 $h-1$ 个区间取并集再加 $\delta$ 倍的全空间积分。$w=\alpha$ 直接由 $z=d$ 得出。该估计允许平移与 $x$ 及积分路径参数有关，但不能随 $y$ 改变。

## 4　两次对称差分

设 $\Delta f$ 为 (4) 中的方括号再与其在 $-y$ 的值平均。$C(-y)=C(y)$，对全局偶函数 $f=f_{C(y)}$ 得
$$
\Delta f=\frac12\sum_{\epsilon,\tau=\pm1}(-\epsilon\tau)
 f(y+\epsilon q e_a+\tau p r).\tag{6}
$$
对 (4) 中的积分此替代完全等价。故 $r=0$ 时为零。$r\ne0$ 时，沿 $v=r/\|r\|$ 作一次差分，或再沿 $e_a$ 作一次差分，分别有
$$
|\Delta f|\le 2p\|r\|\sup|\partial_v f|,\qquad
|\Delta f|\le 2pq\|r\|\sup|\partial_v\partial_a f|.\tag{7}
$$
第一式沿 $y\pm q e_a+\theta p r$，第二式沿 $y+\beta q e_a+\theta p r$，路径参数都在 $[-1,1]$。下文若平移随参数变化，先用原积分平均形式再对 $y$ 积分。两式均不对事件 $C(y)$ 求导。

令 $A=200$，先在 $x\le A\sqrt B,\ \|y\|\le A\sqrt B$ 上比较。记 $g=f-P(C(y))\varphi_h$。当 $q\ge1$ 用 (7) 第一式，当 $q<1$ 用第二式。在这些路径上，标准密度至多 $3\varphi_{h-1}(y)\phi(q)$。事实上平移 $pr$ 改变对数密度至多 $O_A(B\lambda)=o(1)$，且 $q<1$ 时 $q$ 缩小到零也至多损失 $e^{1/2}$。方向 $v$ 的导数权至多 $O_A(\sqrt B)$，用第二式时 $a$ 方向的导数权至多 3。由 101 式 (1) 取 $K=1000$ 得
$$
|\Delta g|\le C_A xz\|r\|
 \left[\lambda B^2 P(C(y))\varphi_{h-1}(y)\phi(q)
 +\eta(y)e^{-1000 B-\sqrt B\|y\|/2}\right].\tag{8}
$$
最后一项用了 $\sqrt B\,p\lambda=o(1)$。第一式中为保留 $xz$ 用了 $q\ge1$。

对标准正态部分可直接算
$$
\Delta\varphi_h=
2\varphi_{h-1}(y)\phi(q)\,e^{-p^2\|r\|^2/2}
 \cosh(p\,y^\top r)\sinh(pq r_a).
$$
因 $p\|y\|\lambda,pq\lambda=O_A(B\lambda)=o(1)$，主项为
$2\varphi_{h-1}(y)\phi(q)xz r_a$，相对误差为 $O_A(B^2\lambda^2)$，$r_a=0$ 时两项都为零。由 (2)、(5)、$H\le m^{11}$ 及至多 $m^2$ 档，在中心区域主项以外的误差积分绝对值至多
$$
C\lambda B^2\|r\| M_i^{\rm 顺序}+
 \|r\|\delta e^{-200 B} .\tag{9}
$$
这里 $H\le m^{11}$ 用 $J\le G(x)/t$ 和 $G(x)\le e^{-x^2/2}$。选定 $A,K$ 后 $C$ 为绝对常数。

## 5　去掉中心区域限制

由 101 式 (1) 和 $P(C(y))\le m\eta(y)$，任意一阶、二阶单位方向导数在点 $u'$ 的绝对值都至多
$$
C m\eta(y)\{e^{-\|u'\|^2/4}+e^{-1000B-\sqrt B\|u'\|}\}.\tag{10}
$$
同样上界可用于 $P(C(y))\varphi_h$。下面估计 (4) 的外部区域，同时估计 (2) 所用线性主项在该区域的积分。线性主项只需将 (10) 用在未平移的 $y+qe_a$，另乘 $2xz\|r\|$。

- 若 $x\le A\sqrt B,\ \|y\|>A\sqrt B$，用 (7) 第二式。始终有 $\|u'\|\ge\|y\|-p\lambda\ge0.9\|y\|$。第一指数可提出 $e^{-A^2B/10}$，剩余 $e^{-\|y\|^2/16}$。第二指数保留 $e^{-\sqrt B\|y\|/2}$。由 (5) 吸收 $z$。
- 若 $x>A\sqrt B$ 且起点为 $X_i$，用 (7) 第二式并保留 $H\le m^{11} e^{-x^2/2}$。忽略 $u'$ 的第 $a$ 坐标，其他坐标是 $y$ 的平移，按参数积分的每一点应用 (5)。剩余 $\int_{A\sqrt B}^\infty x e^{-x^2/2}dx=e^{-A^2B/2}$。
- 若 $x>A\sqrt B$ 且起点为 $Y_a$，用 (7) 第一式。$p=z,\ q=x$，端点处 $|u'_a|\ge x-p\lambda\ge0.9x$。由 $\|u'\|\ge(|u'_a|+\|u'_{-a}\|)/2$ 及 (5)，提出的关于 $x$ 的因子至多 $e^{-x^2/8}+e^{-1000B-0.4\sqrt Bx}$。额外乘 $x$ 也可积。

三部分计入 (5)、$m^{11}$、$m^2$ 档、(10) 的 $m$ 及中心区的多项式长度，总共至多 $\|r\|\delta e^{-200 B}$。因此 (3)、(9) 给出两种顺序各自的估计
$$
\boxed{\quad
|\mathcal B_{ia}-2r_a M_i^{\rm 顺序}|
 \le C(\lambda B^2+e^{-100 B})\,\|r_i\| M_i^{\rm 顺序}.\quad}\tag{11}
$$
保留了任意小的 $\|r_i\|$。没有宣称误差一定比单个 $|r_a|$ 小。

## 6　按原始变量求和

设 $M_i^\to$ 使用起点 $X_i$，$M_i^\leftarrow$ 使用起点 $Y_a$。由 79 式 (1)，只有跨两组的有向对有贡献。代入 (11)，使用 (2) 与 $a$ 无关，以及 $\sum_a|r_a|\le\sqrt h\|r_i\|$，得到
$$
\begin{aligned}
S&=\sum_i(t_i M_i^\to+t_Y M_i^\leftarrow)\|r_i\|^2,\\
|\alpha-F-2S|&\le C\sqrt h\,(\lambda B^2+e^{-100 B})S.
\end{aligned}\tag{12}
$$
取 $c_0$ 足够小，$m_0$ 足够大，右边至多 $S$。这既给出不等式，也在有非零系数时由 (3) 给出严格性。若噪声奇异，将 $r_i$ 同时乘 $\sqrt{1-\epsilon^2}$，$N$ 换成 $\sqrt{1-\epsilon^2}N+\epsilon N_0$，$N_0$ 是独立标准高斯向量。该扰动满足相同上界，$S$ 变为 $(1-\epsilon^2)S$。每个边际在所有门槛上无原子，所以 $\epsilon\downarrow0$ 后 (12) 保留。

**仍有限制。** 多条组合可共享变量，要求它们自身相互独立，且按列计算的系数范数小。第 4 至 5 节依赖于余项仍保留 $1-\alpha$。第 6 节用到所有 $Y$ 的复制次数相同。一般相关阵不满足这些条件。
