# 855　对避开最小权重位置的边求两次导数

2026-12-15。解析证明草稿，待独立复核。用 [853](853-analytic-split.md) 的记号及 $L_i=\log(e/w_i)$，设
$$
 A=R-I,\qquad D=\operatorname{diag}(\sqrt{L_i}),\qquad
 B=D A D,\qquad 0<\epsilon=\|B\|_{\rm op}\le1/4.
$$
这里 $B$ 保留相关的原符号，与 [851](../847-852/851-weighted-operator.md) 中取绝对值的矩阵不同。记 $Q_{ij}=A_{ij}^2 w_iw_j\max(L_i,L_j)$，$Q=\sum_{i\ne j}Q_{ij}$。本篇始终取 $0<\alpha\le1/100$。

固定 $n\ge3$。考虑 $d$ 全偶、次数和 $2n$、支撑 $J=S(d)$ 大小 $k\ge3$ 的 Hermite 项 $P_d c_d(A)$，定义见 [853](853-analytic-split.md)、[854](854-random-submatrix.md)。令 $h$ 为 $J$ 内权重最小的位置，并列取首个。本篇证明
$$
 \boxed{\quad
 \sum_{d:\,d_h\le n-2}|P_dc_d(A)|
 \le 2^{60n}\alpha^2 Q\epsilon^{n-2}.
 \quad} \tag{1}
$$
和还受上述次数与支撑限制。关键是在固定 $d$ 后先合计同一系数内的图，保留其符号。

## 1　两个指定位置

记 $x_l=\min(1,k w_l)$。对 $e=\{i,j\}\subset J\setminus\{h\}$，
$$
 \boxed{\quad
 |P_d|\left(\prod_{l\in J}L_l^{-d_l/2}\right) B_{ij}^2
 \le 2^{42n}\alpha^2 Q_{ij}
          \prod_{l\in J\setminus e}x_l^{3/4}.
 \quad} \tag{2}
$$
在 853 式 (1) 中对 $l\in e$ 取 $\theta_l=1/(4L_l)$，其余取 $1/8$。所有数值系数与 $\prod\theta_l^{-d_l/2-1}$ 中的数值因子合计至多 $2^{26n}8^{n+k}\le2^{32n}$。对 $l\in e$，
$$
 \min(1,k t_l)^{1-\theta_l}
 \le k e^{1/4}w_l\alpha^{3/4}.
$$
由于 $k w_h\le1$，第 $h$ 项给出 $\alpha^{7/8}x_h^{7/8}$。其余位置各自至多给出 $x_l^{7/8}$。两个端点和 $h$ 合计已给出不低于 2 的 $\alpha$ 指数。除去右侧的 $Q_{ij}$ 后，余下对数因子至多
$$
 (L_i L_j)^2/\max(L_i,L_j)\le L_h^3 .
$$
这里用到归一化中的 $L_l^{-d_l/2}$，以及 $B_{ij}^2=A_{ij}^2 L_i L_j$。最后，
$$
 x_h^{1/8}L_h^3=k^{1/8}e^{(1-L_h)/8}L_h^3\le 2^{15} k^{1/8},
$$
由 $y^3e^{-y/8}$ 在 $y=24$ 最大。连同端点上的 $k^2 e^{1/2}$，至多再乘 $2^{10n}$，得 (2)。

## 2　两条边

对任意对称零对角矩阵 $H$，由生成函数定义多项式
$$
 c_d(H)=\sqrt{\prod_i d_i!}\ [z^d]\exp\left(\sum_{i<j} H_{ij} z_i z_j\right).
$$
若 $I+H$ 是相关阵，这与 854 中的期望一致。总次数为 $n$，每个单项式按端点计入的次数为 $d_i$。所以
$$
 c_d(A)=c_d(B)\prod_{l\in J}L_l^{-d_l/2}.
$$
没有单项式时系数为零。记 $E$ 为 $J\setminus\{h\}$ 中所有无序对，$B_e$ 表示一条边的单一变量。每个单项式中，经过 $h$ 的边有 $d_h$ 条，故关于 $E$ 的变量总次数恰为 $q=n-d_h\ge2$。把这些变量同时乘一个标量，求两次导数，得
$$
 q(q-1)c_d(B)=\sum_{e,f\in E} B_e B_f\partial_e\partial_f c_d(B).
$$
矩阵仅用互异的无序对作变量。由生成函数 $\partial_{\{i,j\}}c_d=\sqrt{d_i d_j}\,c_{d-\mathbf1_{\{i,j\}}}$，二阶导的系数至多 $(2n)^2$。用 $2|B_eB_f|\le B_e^2+B_f^2$ 和对称性，令 $M=B/(4\epsilon)$，得到
$$
 |c_d(B)|\le(2n)^2(4\epsilon)^{n-2}
    \sum_{e\in E} B_e^2 \sum_{f\in E}|c_{d-\mathbf1_e-\mathbf1_f}(M)|.
$$
导数可以落在同一条边上。这里取绝对值时，已经把其余 $n-2$ 条边的贡献合计到一个高斯系数里。

## 3　求和

代入 (2)，固定 $k,e$，对剩下的非负项可解除 $h$ 和 $d_h$ 的限制，再用 [854 式 (2)](854-random-submatrix.md)。此时 $\|M\|_{\rm op}=1/4$。合计至多
$$
 (2n)^2(4\epsilon)^{n-2}2^{42n}\alpha^2
        \left(\sum_{i<j}Q_{ij}\right)n\,2^{6n}
 \le 2^{60n}\alpha^2 Q\epsilon^{n-2}.
$$
其中 $n$ 来自支撑大小的可能值。这就证明了 (1)。
