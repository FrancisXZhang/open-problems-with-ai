# 81　按未过末门槛的成员重新分配，控制接近重合时的抵消

2026-12-13。全水平恒等式和高水平估计的证明草稿，接 [79](79-boundary-shares.md)、[80](80-incoming.md)，与 [31](../001-050/31-acceptance.md) 的接受份额直接相连。固定有限项数 $m$。不要求权重有正下界，不要求相关阵可逆。先合并完全相同或反号的项。

## 1　两个不同的分解能用同一张矩阵连接

令 $w_i=t_i/\alpha,\ a=z_\alpha,\ \delta=1-\alpha$，$A$ 为不拒绝事件。用 79、80 的记号
$$
C_j=\sum_{i\ne j}t_i R_{ij}B_{ij},\quad
F=P(A^c),\qquad \sum_j C_j=\alpha-F.
$$
另令
$$
E_l=\{p_l>\alpha\}=\{|Z_l|<a\},\quad
q=\sum_l w_l\mathbf1_{E_l},\quad
\lambda_l=\frac{w_l\mathbf1_{E_l}}q\quad(q>0),
$$
$q=0$ 时所有 $\lambda_l=0$。$A$ 蕴含 $q>0$。记
$$
L_l=E[\mathbf1_A\lambda_l]-\delta w_l,\qquad \sum_l L_l=\alpha-F.
$$
$L_l$ 相当于 31 式 (1) 中的 $\delta w_l(B_l-1)$，和这里有两个下标的 $B_{ij}$ 含义不同。这里不要求 $C_j,L_l$ 有固定符号。

下面构造一个有正负号的矩阵 $P$，满足
$$
\boxed{\sum_l P_{jl}=C_j,\qquad \sum_j P_{jl}=L_l.}\tag{1}
$$
当 $a\le1$，它的非对角元可控制为
$$
|P_{jl}|\le 2^{m+2}m\,\frac{\delta}{\sqrt{1-R_{jl}^2}}\qquad(j\ne l). \tag{2}
$$
因此，若 $S$ 为任意下标集合，跨越 $S,S^c$ 的所有相关满足 $\sqrt{1-R_{jl}^2}\ge\kappa>0$，则
$$
\left|\sum_{j\in S} C_j\right|\le
(m+1)\delta+2^{m+3}m |S|\,|S^c|\,\delta/\kappa . \tag{3}
$$
这与组内的最小夹角无关，常数很粗。尤其在 80 的例子中，$C_0\to-1/18$，但应用于 $S=\{0,1\}$ 得 $C_0+C_1=O(1-\alpha)$，故 $C_1\to1/18$。这里证明的是**整组的绝对量级**，还没有证明整组的符号。

## 2　一个有界函数和它在坐标门槛上的跳跃

用 $Q_i$ 表示将第 $i$ 项 p 值强制为零后的最大成功质量。它只依赖其他坐标。写 $A_v(x)=\min(1,G(x)/v)$，$g=2\phi$。定义
$$
K_i(Z)=\frac{\operatorname{sign}(Z_i)}{g(|Z_i|)}
\left[A_{Q_i}(|Z_i|)-A_\alpha(|Z_i|)\right].
$$
有以下事实。

- $K_i$ 在 $E_i$ 上以及 $q=0$ 时都等于零。前者因为两项均为 1，后者因为强制第 $i$ 项时所有项可达，故 $Q_i=\alpha$。因此 $K_i\lambda_i=0$，$\sum_l K_i\lambda_l=K_i$。
- $|K_i|\le\sqrt{\pi/2}/t_i$，由 $G(x)/g(x)\le G(0)/g(0)$ 和 $Q_i\ge t_i$。这个负幂在定义 $P$ 时会抵消。
- 固定其余坐标，关于 $Z_i$ 连续、分段可微，几乎处处有
$$
\partial_i K_i-Z_iK_i=
\frac{\mathbf1_{\{p_i\le\alpha\}}}{\alpha}-
\frac{\mathbf1_{\{p_i\le Q_i\}}}{Q_i}
=:D_i^* .
$$
确实 $\partial_x(1/g(|x|))=x/g(|x|)$，再用 $A_v'$ 即得。对同一个坐标，$K_i\lambda_l$ 仍连续，因 $\lambda_l$ 的潜在跳跃只在 $|Z_i|=a$，此时 $K_i=0$。故 $(\partial_i-Z_i)(K_i\lambda_l)=D_i^*\lambda_l$，没有额外边界项。
- 对 $j\ne i$，$K_i\lambda_l$ 是关于 $Z_j$ 的分段常数函数。全部可能的跳跃只在 $Z_j=\pm z_{t(U)}$，$U$ 遍历非空子集。包含全集的末门槛。写
$$
\mathcal J_j(f)=\sum_{y}\phi(y) E[f(y+,Z_{-j})-f(y-,Z_{-j})\mid Z_j=y],
$$
按所有**不同**的带符号门槛求和，$y\pm$ 表示在第 $j$ 坐标上取左右极限。公式中 $f(y+,Z_{-j})$ 按原坐标次序填入。这就是分布导数 $\partial_j f$ 的高斯积分。

由 80 式 (1) 有
$$
-\mathcal J_j(K_i)=B_{ij}\quad(j\ne i). \tag{4}
$$
事实上固定除 $i,j$ 外的坐标，$Q_i$ 在 $|Z_j|=z_W$ 从 $U$ 改成 $W$。正门槛的跳跃为 $-\operatorname{sign}(Z_i)(A_U-A_W)/g(|Z_i|)$，取负门槛并将全部变量反号后积分相同。两次合并把 $g$ 换成 $\phi$，即得 (4)。

## 3　分部积分与矩阵的列和

定义
$$
P_{jl}=-\sum_{i\ne j}t_i R_{ij}\,\mathcal J_j(K_i\lambda_l).
$$
行和由 (4) 及 $\sum_l K_i\lambda_l=K_i$ 得到。对正定模型，高斯分部积分逐格给出
$$
E[Z_iK_i\lambda_l]=E[\partial_i(K_i\lambda_l)]
+\sum_{j\ne i}R_{ij}\,\mathcal J_j(K_i\lambda_l).
$$
这是对密度恒等式 $Z_i\phi_R=-\sum_j R_{ij}\partial_j\phi_R$ 逐坐标积分，$i$ 方向用上节的连续性，其他方向取跳跃。故
$$
\sum_j P_{jl}=\sum_i t_i E[D_i^*\lambda_l].
$$
最大成功集的份额相加为拒绝指示量，所以
$$
\sum_i t_i D_i^*=(1-q)-\mathbf1_{A^c}=\mathbf1_A-q.
$$
乘 $\lambda_l$ 后取期望，并用 $q\lambda_l=w_l\mathbf1_{E_l}$，恰为 $L_l$。在奇异极限，只要没有完全共线的方向，给定 $Z_j=y$ 后其他每一项仍有正边际条件方差，故不会刚好落在跳跃网格。各跳跃的条件期望由有界性和高斯耦合连续收敛。于是 (1) 也适用于奇异阵。

## 4　跨组代价

若 $j\ne l$，则 $\mathcal J_j(K_i\lambda_l)$ 的跳跃非零要求 $E_l$。给定 $Z_j=y$，第 $l$ 项的条件标准差为 $\sigma_{jl}=\sqrt{1-R_{jl}^2}$。对 $a\le1$，
$$
P(E_l\mid Z_j=y)\le 2a\phi(0)/\sigma_{jl}
\le 2\delta/\sigma_{jl},
$$
因为 $\delta\ge2a\phi(1)$。跳跃绝对值至多 $2\sqrt{\pi/2}/t_i$，乘 $\phi(y)$ 至多 $1/t_i$。带符号门槛数小于 $2^{m+1}$，乘 $t_i|R_{ij}|$ 再求和得 (2)。

在 $\sum_{j\in S} C_j-\sum_{l\in S} L_l$ 中，$S\times S$ 内部各项精确抵消，只剩两批跨组项。又因 $P(A)\le\sum_l P(E_l)=m\delta$，所以 $|\sum_{l\in S}L_l|\le(m+1)\delta$。用 (2) 得 (3)。

**范围。** 矩阵恒等式对所有水平成立，(2)、(3) 只在 $a\le1$ 给出。它们没有对 $P_{jj}$ 或 $L_l$ 作非负假设。此证明解释了接近重合的方向为什么会出现相互抵消，不提供全局非负性。
