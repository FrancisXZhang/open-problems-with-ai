# 866　星形检验只要求相关平方和很小

2026-12-15。解析证明草稿，待独立复核。用 [864](864-two-negative-parts.md) 和 [865](865-star-positive.md) 两个方向的估计。设有一个中心 $Y$，其余均为独立标准正态 $X_i$，所有变量联合高斯，$Y$ 也是标准正态。取 $r_i=|\operatorname{Cov}(X_i,Y)|$，$w_0$ 为中心权重，各权重为正且和为 1。允许有 $r_i=0$ 的位置。假设
$$
 w_0\le w_i\quad(r_i>0),\qquad
 \left(\sum_i r_i^2\right)^{1/2}\le2^{-16}(1-\alpha)^2 ,
 \qquad 0<\alpha<1 . \tag{1}
$$
若 $F_\star$ 为全表加权双侧 Simes 拒绝率，则
$$
 \boxed{\quad
 \alpha-F_\star\ge 2^{-16}\delta^3\alpha^{2+\beta}
     \sum_i r_i^2 w_0w_i(w_0+w_i)^\beta,
 \qquad\delta=1-\alpha,\quad\beta=1/16.
 \quad} \tag{2}
$$
这不要求 $\sum_i r_i$ 有界，允许它随项数发散。与 [791](../788-797/791-all-level-groups.md) 比较，(1) 要求中心在每条非零边上不比另一端重，允许的平方和界还依赖水平。

## 1　从两个方向合成一条边

方差正且不超过 1 的条件噪声存在，因为系数平方和小于 1。调号后取 $Y=\sum_i r_i X_i+\tau N$，$N$ 为独立标准正态，$\tau^2=1-\sum_i r_i^2$。独立时由 [39](../001-050/39-independent.md) 取等号。对每条非零边取 $s=\alpha w_0$、$t=\alpha w_i$、$r=r_i$，并在 864 中取 $\epsilon=2^{-16}\delta^2$。其他符号逐边使用该篇定义。

由 [790 式 (1)](../788-797/790-weighted-boundary.md) 对起点求和，$\alpha-F_\star$ 恰为所有非零边的 $\mathcal P-\mathcal N$ 之和。这一步使用的仅是有向边界等式，不需要在给定外部数据时各个方向的贡献非负。864 通过对称化后取负部，865 取同一个对称化表达式的正部。

由 $L=\delta/(512\epsilon^2)$，
$$
 e^{-L\delta^2/2}\le e^{-2^{22}/\delta}
 \le 21!\,2^{-462}\delta^{21}\le 2^{-72}\delta^{21}.
$$
故由 864 式 (1) 及 865 式 (1) 第二行，
$$
 \mathcal N\le 2^{-28} s t r^2 \delta^3 B^3 H\le \mathcal P/4 .
$$
再用 865 式 (1) 第一行，
$$
 \mathcal P-\mathcal N\ge\tfrac12\mathcal P
 \ge 2^{-16}s t r^2\delta^3(s+t)^\beta .
$$
对所有非零边相加得 (2)。

## 2　哪些条件仍有作用

独立叶子在 [862](862-tilted-threshold.md) 的平移后路径递推和 [863](863-threshold-moments.md) 的矩公式中都用到了。$s\le t$ 在 [865](865-star-positive.md) 的门槛比较中使用。依赖水平的常数控制大偏移下的负部。如果叶子之间也相关，不能直接把 (2) 用到各中心后相加。[858](../853-861/858-star-reduction.md) 的余项正是这种替换所需另行控制的量。
