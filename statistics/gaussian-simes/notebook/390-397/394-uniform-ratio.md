# 394　所有显著性水平上的相对误差

2026-12-14。局部解析证明草稿，待独立复核。主估计由 [390](390-count-energy.md) 至 [393](393-moving-noise.md) 推出。上界仍有正误差。严格版本的附加条件见 [395](395-strict-ratio.md)。

## 1　结论

设 $Z\sim N_m(0,R)$，允许奇异及任意相关符号。令 $p_i=2\Phi(-|Z_i|)$，
$$
 F_R(\alpha)=\Pr(\exists\, k:p_{(k)}\le k\alpha/m),\quad
 T=\log m,\quad r_{ij}=|R_{ij}|,\quad g(r)=2r/(1+r),\quad
 M=\frac1{m^2}\sum_{i,j} m^{g(r_{ij})} .
$$
计入真实对角，因而 $M\ge1$。对所有 $m\ge2$，存在绝对常数 $C$ 使
$$
 \boxed{\quad
 \sup_{0<\alpha<1}\frac{F_R(\alpha)}{\alpha}
 \le1+C\left(\frac{\log M+\log(2+T)}{T}\right)^{1/8} .
 \quad}\tag{1}
$$
特别地，若 $m\to\infty$ 且 $\log M=o(\log m)$，则
$$
 \sup_{0<\alpha<1}\left(\frac{F_R(\alpha)}{\alpha}-1\right)_+\longrightarrow0 .
$$
这里 $\alpha$ 可以随 $m$ 任意趋向 0 或 1。即使比值在每个维数都略大于 1，也可能满足这一极限，因此 (1) 没有解决原猜想。

## 2　允许删掉部分检验的表述

在 [390](390-count-energy.md) 的模型中，给定正权重和 $\omega\le1$，任取 $T\ge\log 2$ 使 $\min_i w_i\ge e^{-T}$。规定
$$
 M_T=\sum_{i,j}w_iw_j e^{T g(r_{ij})},\qquad
 D=\left(\frac{\log^+ M_T+\log(2+T)}{T}\right)^{1/8},\quad
 \log^+ x=\max(\log x,0).
$$
对任意中心对称开凸集 $K$ 和 $h\ge1$，有
$$
 h\Pr(K,\exists t\ge0:H_t\ge h)\le\omega\Pr(K)+C D .\tag{2}
$$
取 $B=T+\log h$。若 $H_t\ge h$ 在 $t>B$ 发生，至少有一个 $W_i\ge t>B$，该项在 $B$ 处已经贡献至少 $e^B e^{-T}=h$。所以只须控制 $[0,B]$。由 $0\le g\le1$，有 $M_B/h\le M_T$。

取 $d=2D$。当 $d$ 足够小时 $T\ge100$，且 $B d^8\ge100\log(1+B)$，用了 $\log(1+x)/x$ 递减。又 $B d^8/2\ge\log^+ M_T$，故 [392 式 (1)](392-rotation.md) 满足。[393 式 (1)](393-moving-noise.md) 即给出 (2)。当 $d$ 不够小时，把 [306 式 (4)](../305-309/306-smoothed-maximal.md) 的粗界 $h\Pr(\sup H_t\ge h)\le e\omega$ 纳入常数即可。

取等权 $w_i=1/m$、$T=\log m$、$K$ 为全空间和 $h=1/\alpha$，得 (1)。确实若有 $k$ 项通过 $k\alpha/m$，在 $t=\log(mh/k)$ 处即过线。反过来，在过线时数出 $k$ 项，便有 $p_{(k)}\le e^{-t}\le k\alpha/m$。

## 3　如何从相关系数看条件

* 若 $\delta_m=\max_{i\ne j}r_{ij}\to0$，则 $M\le1+m^{2\delta_m}$。所以 (1) 的相对误差为 $O((\delta_m+\log(2+T)/T)^{1/8})$。无须规定 $\delta_m$ 和 $1/\log m$ 的相对大小，也无须给独立噪声方差设正下界。
* 更一般地，$\log M=o(T)$ 等价于对每个固定 $0<r\le1$ 有
$$
 \#\{(i,j):r_{ij}\ge r\}\le m^{2-g(r)+o(1)} .
$$
必要性由单个门槛得到。反向对 $g(r_{ij})$ 用间距 $1/k$ 的有限分层，首层用总对数 $m^2$，其余层用左端对应的计数。得到 $\limsup(\log M)/T\le1/k$，最后让整数 $k\to\infty$。这里 $2-g(r)=2/(1+r)$。
* 若删去 $o(m)$ 项后剩余子阵满足上述渐近条件，仍有 (1) 的极限结论。具体地，在原权重下令被删部分质量为 $\zeta$，保留部分质量为 $1-\zeta$。原系统在 $h$ 过线，必有保留部分在 $(1-\sqrt\zeta)h$ 过线或被删部分在 $\sqrt\zeta h$ 过线。前者由 (2) 处理，门槛小于 1 时直接用概率不超过 1。后者由 306 式 (4) 处理，概率乘 $h$ 至多为 $e\sqrt\zeta$。保留部分用 $T=\log m$ 仍满足 $\log^+ M_T=o(T)$，因为剩余项数与 $m$ 之比趋于 1。

## 4　范围与对照

[Wei 的预印本，推论 2.2](https://arxiv.org/pdf/2611.40273#page=4) 给出不限制相关矩阵与水平的 $e\alpha$ 上界。[333](../331-339/333-window-bound.md) 的前段比较对一个相关指数平均施加了对数幂限制。这里 $M$ 可以按 $m$ 的任意趋零指数增长。若所有检验完全相同，则 $M=m$，(1) 不给出趋零的误差，尽管这种情形直接有 $F_R(\alpha)=\alpha$。尚未核定文献优先权。
