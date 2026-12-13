# 91　大排名的计数界和一对检验提供的余量

2026-12-13。接 [90](90-explicit-all-levels.md)。本篇和 [92](92-uniform-spectrum.md) 在小谱偏差下给出不含项数的显式常数。沿用 [71](71-energy-shares.md)、[72](72-energy-derivative.md) 的二次插值思路。这里不需要条件于低阶边界后的协方差退化极限，全部常数另行核算。

## 1　所需参数

设 $m\ge2$，等权，标准高斯的相关阵 $R$ 满足 $\|R-I\|_{\rm op}\le0.001$。令
$$
\begin{gathered}
0<\alpha<1,\quad \delta=1-\alpha,\quad t=\alpha/m,\quad L=\log(1/t),\\
L\ge500,\qquad \delta\ge t^{0.01},\\
b=z_t,\qquad K=\lceil100 L/\delta^2\rceil,\qquad a=z_{Kt}.
\end{gathered}\tag{1}
$$
$G(v)=2\bar\Phi(v),\ g=2\phi,\ z_s=G^{-1}(s)$。允许 $K\ge m$。几条后面一直使用的界是
$$
K\le101L e^{0.02L}\le t^{-0.043},\quad
b\le\sqrt{2L}\le t^{-0.01},\quad
a^2\ge L,\quad a^2\ge b^2/2. \tag{2}
$$
前两条在 500 处核对再比较对数导数。用 $G(\sqrt L)\ge g(\sqrt L)/(2\sqrt L)\ge e^{-L/2}/(3\sqrt L)>e^{-0.957L}\ge Kt$ 得后两条。

## 2　一个高斯乘积上界

若标准高斯 $Z_l$ 的联合相关阵算子范数至多 $h\ge1$，对有界非负阶梯函数有
$$
E\prod_l f_l(Z_l)\le \prod_l(E f_l(N)^h)^{1/h}, \tag{3}
$$
$N$ 标准正态。这是高斯 Hölder 不等式。这里给出所需证明。先取光滑、有正下界且前两阶导数有界的有界函数。把 $Z_l$ 写成独立标准高斯向量在单位向量 $v_l$ 上的投影。写 $P_s f(y)=E f(y+\sqrt{s}N)$，令
$$
U(s,x)=\prod_l[P_s(f_l^h)(v_l^\top x)]^{1/h}.
$$
对第 $l$ 个因子的对数取标量空间导数，记为 $d_l$。热方程和链式法则给
$$
2(\partial_s-\Delta_x/2)U/U
=h\sum_l d_l^2-\left\|\sum_l d_l v_l\right\|^2\ge0.
$$
故 $P_{1-s}^{\rm vec} U(s,\cdot)(0)$ 随 $s$ 不减，$P^{\rm vec}$ 为相同的多元热半群。比较 0 和 1，即得 (3)。加正数及平滑逼近可去除正则性，阶梯跳点均无正态原子。

## 3　允许额外强制两项

取任意主子系统，或一般地取至多 $m$ 项、谱上界 $h=1.001$ 的标准高斯模型。定义 $N(u)=\#\{l:p_l\le u\}$。对整数 $K<j\le m$，用 (3)，
$$
E e^{\lambda N(jt)}
\le (1+jt(e^{h\lambda}-1))^{m/h}
\le \exp(\alpha j(e^{h\lambda}-1)/h).
$$
取 $\lambda=\delta/(2h)$。因 $e^x\le1+x+x^2$ 在 $0\le x\le1/2$ 有效，故
$$
P\{N(jt)\ge j-2\}\le
\exp((-\delta^2 j/4+\delta)/h)\le e^{-\delta^2 j/9}.
$$
后一步用 $j\delta^2\ge100 L$。对至多 $m\le e^L$ 个排名求和，
$$
\boxed{\quad P\{\exists K<j\le m:\ N(jt)\ge j-2\}\le t^{10}.\quad} \tag{4}
$$
若 $K\ge m$，左侧为零。特别地，把强制入选的两项放在原本的 $m-2$ 项以外也可使用 (4)。

## 4　把一对与其他项分离

记 $H_i$ 为最大成功集包含 $i$ 时的集合大小的倒数，否则为零。每个样本上 $\sum_i H_i$ 等于拒绝指示。记 $d_{i|j}=t-E^\perp H_i$，其中 $E^\perp$ 保留 $i,j$ 的相关 $r=R_{ij}$ 及余下项的完整边际分布，但这一对与余下项独立。令 $\gamma=0.001^2/(1-0.001^2)$。有
$$
\boxed{\quad d_{i|j}\ge 0.1 r^2 b^2 t^{2+2\gamma} .\quad} \tag{5}
$$
证明如下。仅用外部项，令 $Q_s=s+\max\{t|T|:p_l\le s+t|T|\text{ 对所有 }l\in T\}$，允许空集，写 $U=Q_t,W=Q_{2t}$。则 $W\ge U+t$，且 (4) 给出 $P(W>Kt)\le t^{10}$。强制 $i$ 的 p 值为零时，成功质量在 $p_j\le W$ 时为 $W$，否则为 $U$。这是因为包含两项的最大可能质量是 $W$，若 $p_j>W$ 则所有含 $j$ 的集合都失败。

条件于外部数据后，只需一个二元计算。写 $C_q(x)=\min(1,G(\sqrt{2x})/q)$，$A=z_W^2/2$。照 90 第 2、3 节的分部积分，条件余量除以 $t$ 等于
$$
r^2\int_A^\infty(C_U-C_W)(x) f_x(A)\,dx\ge0.
$$
其中 $f_x$ 是 90 第 3 节中的非中心 Gamma 密度。单独在 $W\le Kt$ 上，取 $x\ge B=z_U^2/2$，则
$$
f_x(A)\ge z_W g(z_W)e^{-\gamma(x+A)}\ge W a^2 e^{-\gamma(x+A)},
\qquad C_U-C_W\ge G(\sqrt{2x})\,t/(U W).
$$
写 $y=\log(U/G(\sqrt{2x}))$，有 $dx/dy\ge a^2/(1+a^2)$，$x+A\le 2L+y$。故条件余量至少为
$$
r^2 t^{2+2\gamma} a^2\,\frac{a^2}{1+a^2}\,\frac1{1+\gamma}.
$$
再乘概率至少 $1/2$，由 (2) 得 (5)。这里避免了对 $W$ 使用固定倍数 $t$ 的限制，故也能让 $\alpha$ 随 $m$ 趋近于 1。

## 5　只在导数中截断排名

对任一同样谱范围的矩阵 $R'$，令 $H_i^{(K)}$ 为把所有大于 $Kt$ 的 p 值改为 1 后的份额，$K\ge m$ 时保留原份额。若原最大成功质量至多 $Kt$，份额不变。故 (4) 保证改动概率至多 $t^{10}$。若 $\phi_{R'}$ 是联合密度，对任意四个坐标导数（允许重复），
$$
\left|\int(H_i-H_i^{(K)})\partial_{j_1}\partial_{j_2}
\partial_{j_3}\partial_{j_4}\phi_{R'}\right|\le100 t^5. \tag{6}
$$
这是 Cauchy–Schwarz。导数除以密度是四个线性得分的乘积，减去六个一对收缩项，再加三个两对收缩项。可对 $\phi_{R'}(z+u)/\phi_{R'}(z)=\exp(-u^\top (R')^{-1}z-u^\top(R')^{-1}u/2)$ 比系数。每个得分方差和每个收缩的绝对值都小于 $1.01$。由正态八阶矩 105、四阶矩 3 及 Hölder，不论重复方式，二范数都至多 $1.01^2(\sqrt{105}+6\sqrt3+3)<100$。这样截断误差保留在带相关系数乘子的导数内，即使总相关平方和任意小也可比较。
