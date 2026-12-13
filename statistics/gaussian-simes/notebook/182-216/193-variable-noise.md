# 193　由数据选择高斯混合系数时的两个比较

2026-12-13。为 [194](194-transfer.md) 准备。这里给出自含推导，使用高斯卷积、柯西不等式和有限步条件期望。它们本身没有证明 Simes 猜想。记 $W,\xi$ 为独立的同维标准高斯，$\gamma$ 为其分布。维数任意有限，零维时下述结论直接成立。写
$$
P_c f(w)=E f(cw+\sqrt{1-c^2}\xi),\qquad 0\le c\le1.
$$
有 $P_c P_d=P_{cd}$，且 $\gamma$ 为不变分布。

## 1　有限个混合系数上的极大值

对任意有限非空集合 $J\subset[0,1]$ 及 $f\in L^2(\gamma)$，
$$
\left\|\max_{c\in J}|P_c f|\right\|_2\le 2\|f\|_2. \tag{1}
$$
证明。把 $c_k\in J$ 递减排列。以 $W_0=W$ 开始，依次加入独立标准高斯噪声构造 $W_k$。第 1 步的相关系数为 $\sqrt{c_1}$，以后为 $\sqrt{c_k/c_{k-1}}$，所以 $(W_0,W_k)$ 每一坐标的相关为 $\sqrt{c_k}$。若有零值必在最后一步。由这条马尔可夫链的条件独立性和联合高斯对称性，
$$
M_k=E[f(W_0)\mid W_k,\ldots,W_n]
=P_{\sqrt{c_k}}f(W_k),\qquad
E[M_k\mid W_0]=P_{c_k}f(W_0).
$$
按倒序揭示这些变量，$M_k$ 是条件期望鞅。对 $M^*=\max_k|M_k|$，按首次超过 $t$ 的位置分组及条件 Jensen 得
$tP(M^*>t)\le E[|f(W_0)|\mathbf1_{M^*>t}]$。对 $t$ 积分后用柯西不等式得 $\|M^*\|_2\le2\|f\|_2$。再条件于 $W_0$，即得 (1)。

## 2　固定系数时两个事件的下界

对可测集 $A,K$ 以及 $0\le c\le1/4$，
$$
E[\mathbf1_A(W) P_c\mathbf1_K(W)]\ \ge\
\gamma(A)^{8/7}\gamma(K)^2 . \tag{2}
$$
与 [27](../001-050/27-groups.md) 的上界使用同一个热方程计算，但指数小于 1。取 $p=7/8,q=1/2$，$c^2\le(1-p)(1-q)$。记 $H_t$ 为与协方差 $tI$ 的中心高斯卷积。先对光滑有界、严格正且有正下界、导数有界的 $f,g$ 计算。令
$$
u(t,x)=(H_{1-t} f^p(x))^{1/p},\qquad
v(t,y)=(H_{1-t} g^q(y))^{1/q}.
$$
由链式法则
$(\partial_t+\Delta/2)u=(1-p)|\nabla u|^2/(2u)$，$v$ 同理。令 $W'=cW+\sqrt{1-c^2}\xi$。对 $E[u(t,\sqrt t W)v(t,\sqrt t W')]$ 求导，联合高斯卷积给出被积函数
$$
uv\left(\frac{1-p}{2}|\nabla\log u|^2
+\frac{1-q}{2}|\nabla\log v|^2
+c\langle\nabla\log u,\nabla\log v\rangle\right)\ge0 .
$$
比较 $t=0,1$ 得相应的函数不等式。对两个指示函数用光滑有界函数在高斯 $L^1$ 下逼近，取值在 $[0,1]$，先加正数再令它趋零。两边由有界性和连续性取极限，得 (2)。

## 3　系数允许随样本变化

设 $k=\gamma(K)>0$，$J\subset[0,1/4]$ 有限非空。对任意事件 $A$，
$$
\boxed{\quad
E\left[\mathbf1_A(W)\min_{c\in J}P_c\mathbf1_K(W)\right]
\ge \frac14\,k^2\gamma(A)^{3/2} .\quad} \tag{3}
$$
确实，令 $g=P_{1/4}\mathbf1_K$，把 $\{g\le y\}$ 代入 (2)，得到
$$
P(g\le y)\le\min(1,(y/k^2)^7).
$$
积分给出 $\|1/g\|_2^2\le(1+2/5)k^{-4}$。对每个 $c$ 有 $P_c\mathbf1_K=P_{4c}g$，由 Jensen 得倒数至多 $P_{4c}(1/g)$。用 (1)，若 $Q=\min_{c\in J}P_c\mathbf1_K$，则 $\|1/Q\|_2\le4k^{-2}$。在 $A$ 上用柯西不等式两次，
$$
\gamma(A)^2\le E[\mathbf1_A Q]\,E[\mathbf1_A/Q]
\le E[\mathbf1_A Q]\sqrt{\gamma(A)}\,4k^{-2}.
$$
这给出 (3)。把自变量换为 $-W$ 时也适用，只需把 $A$ 同时反射。后续会先按样本选一个高斯门槛，再把混合系数取为该门槛的函数。直接把固定 $c$ 的 (2) 代入这种随机选择没有依据，故需 (3)。
