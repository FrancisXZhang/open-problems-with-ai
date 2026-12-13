# 120　先限制高斯向量的长度，再比较随机密度

2026-12-13。证明草稿。接 [119](119-conditional-spectrum.md) 的子列和符号，另假定 $m\delta^2\le B_0$，$B_0$ 固定。证明
$$
\boxed{\quad
\liminf_m \frac{1-F_R(\alpha)}{\delta}
\ge 1+c_{\ell,L,B_0}\,\tau_1 .\quad}\tag{1}
$$
这里 $\tau_1=\lim_m m^{-1}\sum_{i\ne j}R_{ij}^2$，可以大于 1。使用 [111](111-binned-score.md) 的二元核和份额公式，但不对任意大方差的高斯扰动直接使用二次指数矩。

## 1　接受积分的极限

对积分为零的实函数 $g$ 写
$$
B(g)=\|g\|_2+\int_0^1 |g(p)|\,p^{-1/2}dp+
\operatorname*{ess\,sup}_{p\ge1/2}|g(p)|,\qquad
T_m(g)=\delta^{-1}\int_A\prod_{i=1}^m(1+g(p_i)/\sqrt m)d\boldsymbol p.
$$
令 $\mathcal B$ 为 $a_j$（见 110）及全部偶数等分网格上的零均值阶梯函数线性张成后在 $B$ 范数下的闭包。它可分。由 111 式 (3) 的复函数界及单位复圆的导数界，$T_m$ 在每个 $B$ 有界集上一致有界且有共同的 Lipschitz 常数。沿 119 的子列必要时再抽子列，先在可数稠密集取极限，再用共同连续性得对全部 $g\in\mathcal B$ 同时有 $T_m(g)\to T(g)$。为证明下极限结论，可以从实现下极限的子列开始。

实函数的极限满足
$$
0\le T(g)\le C e^{C B(g)} .\tag{2}
$$
先考虑有界的 $g$，则充分大 $m$ 后 $f=1+g/\sqrt m$ 是非负概率密度。重做 [108 第 3 节](108-poisson-ballot.md)，此时 $\int f=1$，泊松化的前因子至多 $C\sqrt m$，没有 $\|g\|_2^2$ 的指数。两个漂移和由 $C(1+B(g))$ 控制，中间区间泊松均值在 $m$ 充分大后至少 $m/4$，右端初始均值至多 $m\delta(1+B(g)/\sqrt m)$。即得 (2)。有界零均值阶梯函数在 $\mathcal B$ 中稠密，因为每个 $a_j$ 皆可由其等分平均逼近，见 111 第 1 节。由连续性即得一般实函数结论。

对 $g=\sum_{j=1}^J x_j a_j$，直接展开有限乘积并按 103 的正交归一化得到
$$
T_m(g)=
\sum_{\boldsymbol k:\,k\le m,\ k_j=0\ (j>J)}
 b_{\boldsymbol k}^{(m)}\sqrt{(m)_k/m^k}
 \prod_{j\le J}\frac{x_j^{k_j}}{\sqrt{k_j!}}.
$$
若某个 $q<1$ 使 $\sum_j q^{-2j}|x_j|^2<\infty$，极限为
$$
T(g)=\sum_{\boldsymbol k} b_{\boldsymbol k}
\prod_{j}\frac{x_j^{k_j}}{\sqrt{k_j!}}.\tag{3}
$$
确实，右侧绝对值和用 Cauchy 不等式，第一因子平方 $\sum |b_{\boldsymbol k}|^2 q^{2d}<\infty$，第二因子平方为 $\exp(\sum q^{-2j}|x_j|^2)$，同一上界对 $b_{\boldsymbol k}^{(m)}$ 一致成立，故可按次数截断。对无限和先近似有限项，因 $B(a_j)\le C\sqrt j$，在 $B$ 范数下也收敛。取 $x_j=\sqrt{\tau_j}\xi_j$，$a<q<1$ 时假设几乎处处成立。令 $G=\sum_j\sqrt{\tau_j}\xi_j a_j$，则由 119 式 (5)
$$
\liminf_m (1-F_R(\alpha))/\delta \ge E T(G).
$$

## 2　有限网格的比较核

取偶数 $b$，$G_b=P_bG$ 表示各等长网格内的均值。由 (2)、$B(P_b g)\le2B(g)$、$B(G)\le C_D\sum_j a^j\sqrt j\,|\xi_j|$，有
$$
E T(G_b)\longrightarrow E T(G).
$$
最后一个和有任意线性指数矩，且 $B(G_b-G)\to0$ 几乎处处。

记 $K_b(p,q)=E[G_b(p)G_b(q)]$，$L_b(u,v)=\int_0^u\int_0^v K_b$，
$D_b(u,v)=L_b(u,v)/u-L_b(v,v)/v$。则沿 119 所取子列，对所有 $b$ 有
$$
D_b(u,v)\ge0\qquad(0<u\le v\le1)
$$
且对 $b$ 充分大，$1/16\le v\le1/3,\ v/3\le u\le2v/3$ 时
$$
D_b(u,v)\ge c_{\ell}\tau_1 .\tag{4}
$$
这是 111 第 2 节的极限版本。对每个 $m$ 用 $\tau_j^{[m]}=m^{-1}\sum_{i\ne l}R_{il}^{2j}$ 构成的二重积分核是二元协方差函数之和。所有两两绝对相关至多 $1-\ell$（二阶主子阵），因而那里关于凹性、下界和插值误差的证明完全适用。$\tau_j^{[m]}\le D^2a^{2j}$，所以先逐项取极限对整个核的二重积分一致有效。固定网格上可再线性插值。由 [108 式 (2)](108-poisson-ballot.md) 同样有
$$
\int_0^1 K_b(p,p)dp\le C_{\ell,L},\qquad
\sup_{p\ge1/48}K_b(p,p)\le C_{\ell,L}
$$
对充分大的 $b$ 一致。

## 3　截球分部积分

固定 $b$，用有限维标准正态 $Y\in\mathbb R^b$ 表示 $G_b(p)=c(p)^\top Y$，$c$ 分段常值，$\int c=0$，$c(p)^\top c(q)=K_b(p,q)$。可取协方差的平方根，即使它退化也可表示。设 $H>0$，取
$$
I_H=\mathbf1_{\{\|Y\|\le H\}},\qquad
W_H=I_H(1-e^{(\|Y\|^2-H^2)/2}).
$$
任意多项式 $f$ 满足
$$
E[I_H Y_i f(Y)]=E[W_H\partial_i f(Y)].\tag{5}
$$
证明是在半径 $H$ 的球内，对标准正态密度减去其在球面上的常值作分部积分。差在球面为零，导数为 $-Y_i$ 乘原密度。这个权重与坐标无关，且 $0\le W_H\le I_H$。

对固定 $b,H$，$m$ 充分大时在该球上 $f_m(p)=1+G_b(p)/\sqrt m\ge1/2$。按 [111 第 3 节](111-binned-score.md) 的直接份额积分，仅将高斯分部积分改为 (5)，得到
$$
\delta\, E[I_H(T_m(G_b)-1)]
=(m-1)t\int D_b(U,V)\,
 E\left[W_H\prod_{\rm 外部} f_m(p_i)\right]d\boldsymbol p_{\rm 外部}.\tag{6}
$$
其中 $U=Q_t,\ V=Q_{2t}$，按 105 使用 $m-2$ 个独立外部坐标。左边减去的是 $P(\|Y\|\le H)$ 乘 $\delta$，而右边带的是 $W_H$，两者不能互换。因为 (5) 不需要先对高斯方向求和，再分部积分时只会产生同一个非负权，核仍是 $K_b$。

取 $H$ 大到 $E W_H\ge1/2$，允许依赖 $b$。由球内翻号对称、$\log(1+x)\ge x-2x^2$ 和 Jensen，
$$
E\left[W_H\prod_{\rm 外部} f_m(p_i)\right]
\ge \tfrac12\exp\left(-\frac4m\sum_{\rm 外部} K_b(p_i,p_i)\right).
$$
依据 111 第 5 节，只取 $m/8\le V/t\le m/4,\ V/3\le U\le2V/3$，概率至少 $c_{B_0}\delta$，并且在每档中上式右边平均至少为 $c_{\ell,L}>0$。具体地，首段 $[0,U]$ 中的点在给定档和标签后均匀，$U\ge1/48$，用对角平均。其他点用远离零的对角上界，最后再用 Jensen。这些常数不依赖 $b,H$。由 (4) 和非负性，(6) 除以 $\delta$ 得
$$
E[I_H(T_m(G_b)-1)]\ge c_{\ell,L,B_0}\tau_1 .
$$

球上 $B(G_b)$ 有界，先令 $m\to\infty$ 用第 1 节的一致有界性得到同样的 $T$ 不等式。然后 $H\to\infty$，再 $b\to\infty$，由第 2 节得到 $E T(G)\ge 1+c_{\ell,L,B_0}\tau_1$，即 (1)。这里若把 $m\to\infty$ 和球半径趋于无穷的顺序互换，可能失去球上非负性。

**范围。** (1) 给出绝对尺度为 $\delta$ 的单侧极限。若 $\tau_1>0$ 则可推出最终严格性。若 $\tau_1=0$，下极限不小于 1 尚不能排除每个有限 $m$ 有趋零的超出量。
