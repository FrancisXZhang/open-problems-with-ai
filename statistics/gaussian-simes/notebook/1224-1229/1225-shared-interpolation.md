# 1225　两对内部的相关不同时，如何控制连续区间

2026-12-15。解析证明草稿，待独立复核。使用 [1224](1224-shared-direction.md) 的模型和记号。本篇给出按 $r$ 插值时每个系数及尾部平方和的误差界。两个参数分别计算，不必对整个四维高斯分布求导。

## 1　带 Hermite 多项式的变尺度高斯密度

令 $\phi$ 是标准正态密度，$\phi_v$ 表示方差为 $v$ 的中心高斯密度。在 $|v-1|<1$ 内取从 $v=1$ 延拓的平方根。对 $n\ge0$，有
$$
 \frac{\phi_v(y)h_n(y/\sqrt v)}{\phi(y)}
 =v^{n/2}\sum_{j\ge0}
 \left(\frac{v-1}{2}\right)^j\frac{\sqrt{(n+2j)!/n!}}{j!}\,h_{n+2j}(y). \tag{1}
$$
右侧在带权空间 $L^2(\phi(y)\,dy)$ 中局部一致收敛。事实上，系数绝对值的平方和为
$$
 |v|^n\sum_{j\ge0}\binom{n+2j}{2j}\binom{2j}j4^{-j}|v-1|^{2j}
 \le |v|^n(1-|v-1|)^{-n-1}.                                           \tag{2}
$$
对正实数 $0<v<2$，左侧平方可积。与 $\exp(ty-t^2/2)$ 作内积即得 $(\sqrt v\,t)^n\exp((v-1)t^2/2)/\sqrt{n!}$，比较系数得 (1)。等式延拓到上面的复圆盘，因为 $\operatorname{Re}(1/v)>1/2$ 在每个紧子集上有严格余量。也可直接用右端定义解析延拓。特别地，若 $|v-1|\le1/2$，范数至多 $\sqrt{2\cdot3^n}$。

## 2　单对系数的解析延拓

固定实数 $r_0\in(-1,1)$ 和水平 $\alpha$，取 $d=1-|r_0|$。在 $|r-r_0|\le d/2$ 内，有
$$
 \left|\frac{1-r}{1-r_0}-1\right|\le\tfrac12,\qquad
 \left|\frac{1+r}{1+r_0}-1\right|\le\tfrac12 .
$$
对 [1224 式 (3)](1224-shared-direction.md) 中任何一个分量 $Y_r$，有 $Y_r(S)=\mathbb E_T f(a_r S,b_r T)$，其中 $0\le f\le1$ 是与 $r$ 无关的标签函数。因此
$$
 \begin{split}
 m_h(r)&=\mathbb E h_{2h}(S)f(a_rS,b_rT),\\
 U(r)&=\mathbb E Y_r(S)^2
      =\mathbb E f(a_r S,b_rT)f(a_r S,b_r\widetilde T),
 \end{split}
$$
$\widetilde T$ 是独立的新标准正态。用 $a_{r_0},b_{r_0}$ 作尺度，固定 $f$ 的输入映射，把与 $r$ 有关的变化全部移到密度。第一行使用 (1) 的阶数 $2h,0$，第二行用 $0,0,0$，各尺度比的平方即上述两个方差比。独立乘积的范数相乘。由 Cauchy–Schwarz，实轴上的两个函数在该圆盘有解析延拓，且
$$
 |m_h(r)|\le2\cdot3^h,\qquad |U(r)|\le2\sqrt2 .
$$
这一步不要求单个固定 $S$ 下的 $Y_r(S)$ 随 $r$ 光滑。对整数 $H\ge1$，尾部平方和的延拓取普通平方，
$$
 V(r)=U(r)-\sum_{h=0}^H m_h(r)^2,\qquad
 |V(r)|\le 2\sqrt2+4\sum_{h=0}^H9^h\le5\cdot9^H.                         \tag{3}
$$
非负性只在实轴上使用。这个导数估计也适用于一般有界标签函数及其它有限分档。

## 3　插值与误差

取区间 $[l,u]$，令 $d_*=1-\max(|l|,|u|)$，要求 $0<u-l\le d_*/3$。对 $m_0,\ldots,m_H,V$ 各取仿射移来的 $N$ 个 Chebyshev 零点作次数小于 $N$ 的插值。由上一节与 Cauchy 估计，每个函数的 $N$ 阶导数绝对值除以 $N!$ 至多 $5\cdot9^H(2/d_*)^N$。首一节点多项式的最大绝对值为 $2((u-l)/4)^N$。实插值余项因此至多
$$
 10\cdot9^H\left(\frac{u-l}{2d_*}\right)^N\le10\cdot9^H 6^{-N}.          \tag{4}
$$
[程序](../checks/check_shared_pairs.py) 取使右端不超过 $10^{-13}$ 的最小正整数 $N$。每一侧的分点依次为 $0,0.240,0.425,0.565,0.670,0.750$，另一侧作镜像。区间长度条件逐段核验。

## 4　如何处理尾部开方

在上述区间的每一个半段，把插值多项式转成次数 $N-1$ 的 Bernstein 基。其非负基函数记作 $b_i(x)$，合计 1。对任一真实函数值，可在每个控制系数上同时加上该点的插值误差，从而仍按 $b_i(x)$ 线性组合。故逐系数向两端各扩 $10^{-13}$ 即可。节点的积分误差另由区间矩阵运算传递。

尾项的插值多项式或控制系数可以为负。对每个半段和每个分量，取一个共同的 $\lambda>0$。在该半段真实 $V\ge0$，故
$$
 \sqrt{V(x)}\le \tfrac12\big(V(x)/\lambda+\lambda\big)
 \le\sum_i b_i(x)\max\big(0,(\overline V_i/\lambda+\lambda)/2\big),
$$
其中 $\overline V_i$ 是扩张过的控制系数上界。于是 [1224 式 (5)](1224-shared-direction.md) 的尾项 $L$ 也能由左右控制系数的非负乘积和从上方控制。这个处理保留了同一对上各函数共同的 Bernstein 权重。没有对插值系数直接取平方根。
