# 202　沿随机方向平移高斯样本，寻找接近门槛的质量

2026-12-13。自含的概率引理草稿，待独立复核。在 [203](203-pair-margin.md) 中用于改进 [199](199-pair-density.md) 的相关范围。关键是对同一个高斯样本和同一个随机方向使用一列平移，最后只在确定的位置换测度。

## 1　两种可能

设 $v_j$ 为有限多个单位向量，正权重 $w_j$ 的和至多为 1。$W$ 为同维标准高斯，$U_j(W)=\langle v_j,W\rangle$。令
$$
G(x)=2\bar\Phi(x),\qquad
a\le b\le8a,\quad 0<\lambda_j\le1,\quad h=a^{-3},\quad q(x)=G(x)/G(a).
$$
取 $a$ 充分大。定义带内质量与加权和
$$
A_x(W)=\sum_j w_j\mathbf1_{\{-4h\le U_j(W)-x\sqrt{\lambda_j}\le-3h\}},
\qquad
S=\sum_j w_j\exp(-\lambda_j a^2/2).
$$
使用一个包含 $a,b$ 的确定网格 $\mathcal X$，间距至多 $1/a$，点数至多 $9a^2$。例如在 $b>a$ 时等分为 $\lceil a(b-a)\rceil$ 段，否则只用一个点。下面两条至少有一条成立，其中 $k>0$ 为绝对常数。

- 存在一个确定的 $x\in\mathcal X$ 使
$$
P(A_x(W)\ge2q(x))\ge k a^{-19}S . \tag{1}
$$
- 在末点 $b$ 有
$$
\mathbb E\min\{1,A_b(W)/q(b)\}\ge k a^{-11}S . \tag{2}
$$

如果 $S=0$ 则立即成立。以下设 $S>0$。对任意相关、重复方向及不相等的 $\lambda_j$ 都可使用。这里出现 $\lambda_j a^2$，而在 $b$ 直接计算单项的带内概率会出现 $\lambda_j b^2$。

## 2　让所选方向沿整条路径留在带内

取独立于 $W$ 的随机下标 $J$，令
$$
\pi_j=P(J=j)=w_j e^{-\lambda_j a^2/2}/S,\qquad
d_j=\sqrt{\lambda_j}v_j,\qquad W_x=W+x d_J .
$$
对每个固定 $x$，$W_x$ 相对于标准高斯测度 $\gamma$ 的密度为
$$
L_x(z)=\sum_j\pi_j e^{g_j(x,z)},\qquad
g_j(x,z)=x\langle d_j,z\rangle-x^2\lambda_j/2.
$$
给定 $W_x=z$ 后下标 $J=j$ 的条件概率为 $\pi_j e^{g_j(x,z)}/L_x(z)$，由各平移密度直接相除。记 $I_x(z)$ 为在 $A_x(z)$ 中被计入的下标集，记
$$
P_x(z)=\sum_{j\in I_x(z)}\pi_j e^{g_j(x,z)}/L_x(z).
$$
以下 $\mathbb P_*$ 表示按 $W,J$ 同时抽样的概率。事件 $E=\{-4h\le U_J(W)\le-3h\}$ 有 $\mathbb P_*(E)\ge k_0 a^{-3}$。对每个 $x$，都有 $E=\{J\in I_x(W_x)\}$，因为平移对这个投影恰好增加 $x\sqrt{\lambda_J}$。从而
$$
\mathbb P_*(E,\ P_x(W_x)<a^{-6})=
\mathbb E_*[\mathbf1_{\{P_x(W_x)<a^{-6}\}}P_x(W_x)]\le a^{-6}.
$$
对全部网格点取并集界，得到事件
$$
E_* = E\cap\bigcap_{x\in\mathcal X}\{P_x(W_x)\ge a^{-6}\},
\qquad \mathbb P_*(E_*)\ge k_1 a^{-3},
$$
因为总损失至多 $9a^{-4}$。这里用到了同一个 $J$，没有假设各网格事件独立。

## 3　路径上密度能增大多少

在 $j\in I_x(z)$ 上，$g_j(x,z)\le x^2\lambda_j/2$。故在 $E_*$ 上逐点有
$$
a^{-6} L_x(W_x)\le \sum_{j\in I_x(W_x)}\pi_j e^{g_j(x,W_x)}
\le S^{-1} e^{(x^2-a^2)/2} A_x(W_x).
$$
因 $G(x)/G(a)\le e^{-(x^2-a^2)/2}$，得到
$$
A_x(W_x)/q(x)\ \ge\ a^{-6} S L_x(W_x),\qquad
L_a(W_a)\le a^6/S. \tag{3}
$$

设 $y<x$ 为相邻网格点。对 $j\in I_x(W_x)$，由 $W_y=W_x-(x-y)d_J$ 可得
$$
\begin{aligned}
g_j(x,W_x)-g_j(y,W_y)
&=(x-y)\langle d_j,W_x\rangle
+y(x-y)\langle d_j,d_J\rangle-(x^2-y^2)\lambda_j/2\\
&\le (x-y)(x+y)\le16 .
\end{aligned}
$$
第一项用 $\langle d_j,W_x\rangle\le x\lambda_j$，第二项用 $\|d_j\|,\|d_J\|\le1$。于是只用 $I_x(W_x)$ 中的项给 $L_y$ 作下界，可知在 $E_*$ 上
$$
L_x(W_x)\le e^{16}a^6 L_y(W_y). \tag{4}
$$
这里不要求 $I_x(W_x)$ 和 $I_y(W_y)$ 重合。

## 4　在确定的网格点换回标准高斯

令 $H=a^8/S$。若 $E_*$ 中有至少一半的概率在某个点满足 $L_x(W_x)\ge H$，将这些路径按首次达到的位置划分。由 (3) 首点 $a$ 不可能达到。存在一个确定的 $x$，使这一部分路径的概率至少为 $k_2 a^{-5}$。由 (3)、(4)，这些路径都满足
$$
A_x(W_x)\ge a^2 q(x),\qquad L_x(W_x)\le e^{16}a^{14}/S .
$$
右边两条限制只涉及 $W_x$。用它们构成的集合 $D_x$ 包含该部分路径在位置 $x$ 的全部取值，故
$$
k_2 a^{-5}\le\mathbb P_*(W_x\in D_x)=\int_{D_x}L_x\,d\gamma
\le e^{16}a^{14}P(A_x(W)\ge2q(x))/S.
$$
这给出 (1)。没有用固定点的似然公式计算随机首点的分布。

否则，在概率至少为 $k_1 a^{-3}/2$ 的路径上，末点满足 $L_b(W_b)<H$ 和 (3)。对 $f(z)=\min(1,A_b(z)/q(b))$，
$$
\mathbb E f(W)=\mathbb E_*\frac{f(W_b)}{L_b(W_b)}
\ge (k_1 a^{-3}/2)\min(H^{-1},a^{-6}S).
$$
这给出 (2)。这个证明在每个位置只用了标准高斯的平移密度、条件期望和一维正态尾函数的简单比较。
