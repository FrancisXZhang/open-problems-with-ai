# 101　绝对值网格事件下的多维密度与两阶导数

2026-12-13。证明草稿。目标是 [102](102-shared-sums.md) 中多条组合共用原始观测的情形。与 [96](../051-100/96-sign-fourier.md) 相比，系数要求更小，输出维数可以增长。全部估计对网格事件一致，包括概率任意小的事件。这里用无条件概率加权的密度。没有假定给定全部绝对值后仍有密度。

## 1　命题

设 $1\le h\le m,\ B=h+\log m$，向量范数均为欧氏范数。$X_j$ 是至多 $m$ 个独立标准正态，$N$ 是独立于它们的 $h$ 维中心高斯，协方差 $V\ge0$。设
$$
W=N+\sum_j r_j X_j,\qquad
V+\sum_j r_j r_j^\top=\Sigma-b b^\top,\qquad
\|\Sigma-I\|_{\rm op}\le 1/B,\qquad
\|b\|,\ \max_j\|r_j\|\le\lambda\le B^{-5/2}.
$$
允许 $V=0$。每个 $|X_j|$ 划至多 $m+1$ 个区间，$C$ 为任意直积单元之并。通常 $\eta=1$。若 $C$ 要求至少一个 $|X_j|<d$，其中 $0<d\le5\sqrt B$ 为网格端点，可取 $\eta=P(|X_1|<d)$。空事件直接取零。

记 $\phi_\Sigma$ 为协方差 $\Sigma$ 的中心正态密度，$\varphi_h=\phi_{I_h}$。给定任意常数 $K>0$，对充分大的 $m$，测度 $P(W\in dy,C)$ 有全局偶函数密度 $f_C$，二阶连续可微。对 $0\le l\le2$，$D=\partial_{v_1}\cdots\partial_{v_l}$，任意单位方向 $v_k$，有
$$
\boxed{
|D(f_C-P(C)\phi_\Sigma)(y)|
\le c_K\lambda B^{3/2}P(C)\varphi_h(y)
  \prod_{k=1}^l(1+|v_k^\top y|)
 +\eta\exp(-KB-\sqrt B\|y\|).}\tag{1}
$$
$c_K$ 与充分大门槛只依赖 $K$。这里“偶”仅指 $f_C(-y)=f_C(y)$，没有假定每个坐标可以分别翻号。

## 2　中高频统一控制

写 $\Psi_C(z)=E[\mathbf1_C e^{z^\top W}]$，$z=s+i\xi$，$s,\xi$ 为实向量，$z^\top$ 无共轭。若使用较小的 $\eta$，按第一个 $|X_j|<d$ 的坐标分成至多 $m$ 件，称此坐标为指定坐标。估计单件时保留指定条件，其他限制可以在取绝对值后放宽。普通情形只有一件，没有指定坐标。总有 $P(C)\le m\eta$。

对任意固定 $A,M>0$，在 $\|s\|\le A\sqrt B$ 上一致地有某个常数 $T=T(A,M)$ 使
$$
(2\pi)^{-h}\int_{\|\xi\|>T\sqrt B}
 (1+\|s\|+\|\xi\|)^2|\Psi_C(s+i\xi)|\,d\xi\le\eta e^{-MB}.\tag{2}
$$
以下常数下标表示可依赖的参数，并允许在各式间改变。单个指定坐标的指数权不超过 $\exp(5A\lambda B)\le2$。给定绝对值后，非指定坐标各自的符号独立，平均并取模后用
$$
E|\cosh((a+ic)X_j)|
\le\sqrt{(e^{2a^2}+e^{-2c^2})/2}
\le \exp(a^2-0.2\min(c^2,1)).
$$
这里 $a=s^\top r_j,\ c=\xi^\top r_j$。最后一步把括号中 $e^{2a^2}$ 提出后用 $1-e^{-2u}\ge(1-e^{-2})\min(u,1)$。记 $\rho=\|\xi\|,\ e=\xi/\rho$。沿 $e$，去掉指定坐标后含噪声的方差至少 $0.9$，且
$\min(c^2,1)\ge(e^\top r_j)^2\min(\rho^2,B^5)$。所以
$$
|\Psi_C(s+i\xi)|\le 2m\eta\,e^{2A^2 B-0.18\min(\rho^2,B^5)} .\tag{3}
$$
在 $T\sqrt B<\rho\le B^{5/2}$ 保留 $e^{-0.09\rho^2}$ 积分，乘二次权重的代价至多 $\exp(O_A(B))$，另有 $e^{-0.09T^2 B}$。在 $B^{5/2}<\rho\le m^4$，带权体积至多 $\exp(O_A(B^2))$，被 $e^{-0.18 B^5}$ 控制。

当 $\rho>m^4$，若 $e^\top Ve\ge1/4$，单用噪声就能保留 $e^{-\rho^2/8}$。否则非指定坐标中有至少 $\lfloor c B^5\rfloor$ 个满足 $|e^\top r_j|\ge1/(2\sqrt m)$，$c>0$ 为绝对常数。因为更小投影的方差和至多 $1/4$，每个投影平方至多 $B^{-5}$。选取 $J=\lceil C_{A,M} B\rceil$ 个，选择可随 $\xi$ 改变。每个入选坐标在实轴划出的至多 $2m+2$ 段上分别用
$$
\left|\int_I \phi(x)e^{(a+ic')x}dx\right|
\le 4 e^{a^2/2}/|c'|,\qquad c'=\xi^\top r_j .
$$
配方后对平移正态密度分部积分即得。各单元先取绝对值再扩大成直积求和，指定坐标只积指定区间，未选坐标用指数绝对积分。得
$$
|\Psi_C(s+i\xi)|\le 2m\eta\, e^{A^2 B}(40m^{3/2}/\rho)^J .
$$
在 $2^k m^4<\rho\le2^{k+1}m^4$，带权体积可用 $(C_A 2^k m^4)^{h+2}$，额外因子至多 $(2^{-k}m^{-2})^J$。取 $C_{A,M}$ 充分大后求和即得 (2)。噪声方向的高斯界也满足这个积分要求。以上处理的每一段都可先要求比 (2) 多一个 $e^{-B}$ 的余量。

这也证明指数加权的测度可以反演并对密度求两阶导数。由 (3) 对低频积分也有 $\eta\exp(O_A(B))$ 的界，做法与第一段高斯积分相同。因此
$$
|D f_C(y)|\le\eta\exp(C_A B-s^\top y),\qquad \|s\|\le A\sqrt B .\tag{4}
$$
反演时固定 $s$，对 $e^{-(s+i\xi)^\top y}$ 求导产生各个线性因子。不同 $s$ 所得连续密度相同。联合翻号对称性给出偶性。

## 3　低频的协方差集中

固定 $A,T$。对任意固定 $M'>0$ 可选 $H>5$，使好配置
$$
\max_j |X_j|\le H\sqrt B,\qquad
\left\|\sum_j r_j r_j^\top (X_j^2-1)\right\|_{\rm op}
\le H\lambda\sqrt B\tag{5}
$$
满足 $P(C,\text{非好配置})\le\eta e^{-M'B}$。第一项用正态尾界及并集界。第二项先去掉指定坐标，它的贡献至多 $(25B+1)\lambda^2=o(\lambda\sqrt B)$。在固定单位方向 $u$ 上令 $a_j=(u^\top r_j)^2$，有 $\max a_j\le\lambda^2,\ \sum a_j^2\le2\lambda^2$。若 $|v|\lambda^2\le1/4$，
$$
\log E\exp\left(v\sum_{\rm 非指定}a_j(X_j^2-1)\right)
\le4 v^2\lambda^2
$$
由 $-x-\frac12\log(1-2x)\le2x^2$ 得到。取 $v=\pm H\sqrt B/(32\lambda)$，控制超过 $H\lambda\sqrt B/4$ 的两侧概率至多 $2e^{-H^2 B/256}$。单位球面有至多 $9^h$ 个点的 $1/4$ 网，用极大分离点集的半径 $1/8$ 球体积比较即可。对称矩阵的算子范数至多是网上二次型绝对值上界的两倍。因其余坐标独立于指定条件，乘 $\eta$ 再加至多 $m$ 件给出 (5) 的例外界。$\lambda=0$ 时命题直接成立。

给定绝对值后令
$$
M_X(z)=\exp(z^\top Vz/2)\prod_j\cosh((z^\top r_j)|X_j|).
$$
若 $\|s\|\le A\sqrt B,\ \|\xi\|\le T\sqrt B$，在好配置上每个双曲余弦的自变量模至多 $(A+T)H\lambda B=o(1)$，它们的模平方和至多 $O_{A,T}(B)$，由 (5) 和原协方差上界得到。使用 0 邻域的解析展开 $\log\cosh w=w^2/2+O(|w|^4)$，
$$
M_X(z)=e^{z^\top\Sigma z/2}
\left(1+O_{A,T,H}(\lambda B^{3/2})\right).\tag{6}
$$
二次项误差为 $O_{A,T,H}(\lambda B^{3/2}+\lambda^2B)$，四次及以后合计 $O_{A,T,H}(\lambda^2 B^3)$，且 $\lambda B^{3/2}\le B^{-1}$。坏配置上无需取对数。由指定区间的指数权界和高斯矩母函数，
$$
E[\mathbf1_C |M_X(z)|^2]\le E[\mathbf1_C e^{2s^\top W}]
\le m\eta\, e^{O_A(B)}.
$$
Cauchy 不等式与 (5) 使坏配置贡献至多 $\eta\exp(-M'B/2+O_A(B))$，保留了 $\eta$ 的一次方。将 (6) 中好配置概率换成 $P(C)$ 的代价也满足该界。

## 4　统一反演

先用 (4) 取 $A=2,\ s=2\sqrt B\,y/\|y\|$。对 $\|y\|>A_0\sqrt B$，$A_0$ 依赖 $K$ 并取得足够大，(4) 即至多 $\eta e^{-KB-\sqrt B\|y\|}/2$。同一区域 $P(C)D\phi_\Sigma$ 满足同样界，因为 $P(C)\le m\eta$ 且其余部分有 $O((1+\|y\|^2)e^{-\|y\|^2/3})$ 上界。这里 $\det(\Sigma)^{-1/2}=O(1)$ 依赖 $h\le B$。

对 $\|y\|\le A_0\sqrt B$，固定 $s=y$ 作指数倾斜反演，先取 $M>K+A_0+3$，再按 (2) 取 $T$，最后按第 3 节取足够大的 $M'$ 和 $H$。普通正态项 $P(C)e^{z^\top\Sigma z/2}$ 的高频也满足 (2)，必要时放大 $T$。低频球上含导数权的体积至多 $\exp(O_{T,A_0}(B))$，可在球上乘 $e^{T^2B-\|\xi\|^2}\ge1$ 后积分。因此坏配置和两个高频误差之和至多 (1) 的最后一项。

对 (6) 的相对误差，乘回 $e^{-s^\top y}$ 后，所需积分由下式控制，
$$
\begin{aligned}
&(2\pi)^{-h} e^{-s^\top y+s^\top\Sigma s/2}
\int e^{-\xi^\top\Sigma\xi/2}
\prod_k (|v_k^\top y|+|v_k^\top\xi|)\,d\xi\\
&\qquad\le c_{A_0}\varphi_h(y)\prod_k(1+|v_k^\top y|).
\end{aligned}
$$
确实，$\|\Sigma-I\|_{\rm op}\|y\|^2\le A_0^2$，归一化后各投影的二阶矩至多 2，至多有两个方向。故 (1) 成立。此处不能把各坐标的常数分别放大后相乘，否则维数增长会破坏主项的相对误差。
