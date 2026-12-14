# 436　矩阵判据与跨越许多权重尺度的严格例子

2026-12-14。解析推导，待独立复核。采用 [428 式 (1)](428-weight-clocks.md) 且 $P\to\infty$。显著性水平在 $(0,1)$ 的一个固定闭区间中变化。

## 1　仅使用相关矩阵与权重

任取确定性下标集 $I$ 和参数 $n\to\infty$。定义
$$
 A_i=\sum_{j\in I}w_j\cosh(n R_{ij}),\qquad
 U_I(n)=n^2\sum_{i,j\in I}
    \frac{w_iw_j R_{ij}^2}{(1+A_i)(1+A_j)} .
$$
如果 $F(\alpha)/\alpha\to1$，则 $U_I(n)\to0$。因此，若某个选择满足 $\liminf U_I(n)>0$，就有固定的严格余量。

这是 [402 第 2 节](../398-405/402-shift-overlap.md) 的权重版本。写 $L_i=e^{-n/2}\cosh(\sqrt n Z_i),\ L_I=\sum_{i\in I}w_i L_i$。在 [435 第 1 节](435-weight-necessity.md) 中取 $s=n/8,\ K_0=1$，对 $i\in I$ 取
$$
 f_i=L_i\mathbf1_{\{|Z_i|\ge z(s)\}},\qquad d_i=f_i/(1+L_I)
$$
其余取零。这里 $\mathbb E L_i=1$，对应正负两个平移的平均。因 $z(s)\le\sqrt n/2$，一致有 $\mathbb E f_i\ge1/2$。由 $\mathbb E L_iL_j=\cosh(nR_{ij})$ 和 Cauchy 不等式，
$$
 \lambda_i/w_i=\mathbb E d_i\ge
 \frac{(\mathbb E f_i)^2}{\mathbb E[f_i(1+L_I)]}
 \ge \frac1{4(1+A_i)} .
$$
代入 435 式 (1) 即得结论。

一个更简单的充分条件是
$$
 \sum_{i,j\in I}w_iw_j e^{n r_{ij}}\le C_0,\qquad
 n^2\sum_{i,j\in I}w_iw_j r_{ij}^2\ge c_0>0 .\tag{1}
$$
确实去掉 $A_i>B$ 的行和列，它们的下标总质量至多 $C_0/B$，损失的第二项至多 $\sqrt{(2C_0/B)24C_0}$，由 $x^4\le24 e^x$ 和 Cauchy 不等式得到。取 $B$ 为充分大的固定数即有 $U_I(n)\ge c_0/(2(1+B)^2)$。所以 (1) 也给出固定的严格余量，只需在某一部分检验上验证。

## 2　一个等权高斯系统

令 $N\to\infty$，取 $N$ 个层次 $j=1,\ldots,N$。第 $j$ 层有 $N 2^j$ 个不同的检验，每个重复 $2^{N-j}$ 次。总项数及合并后的权重为
$$
 m=N^2 2^N,\qquad
 w_{j,k}=\frac{1}{N^2 2^j},\qquad
 1\le k\le N2^j.
$$
每层总重 $1/N$，最大与最小权重相差 $2^{N-1}$ 倍。取平面上夹角互为 $120^\circ$ 的三个单位向量 $u_1,u_2,u_3$，依次循环选取 $v_{j,k}=u_{1+((k-1)\bmod 3)}$。取独立的二维标准高斯 $Y$ 和各自独立的一维标准高斯 $E_{j,k}$，定义
$$
 Z_{j,k}=\sqrt{q}\langle v_{j,k},Y\rangle
           +\sqrt{1-q}\,E_{j,k},\qquad q=1/\log N .
$$
各个副本使用同一个 $Z_{j,k}$。原矩阵奇异，三种不同方向产生三条负相关边，不能全部调成正相关。合并后不同项的绝对相关在 $q/2$ 与 $q$ 之间，最大权重趋零。因此满足 [434 第 1 节](434-weight-applications.md) 中给出的 428 条件。

对合并后的系统选 $I$ 为全体，$n=\log N$。有 $\sum_i w_i^2=(1-2^{-N})/N^3$，故 (1) 第一项至多 $e+N^{-2}$，第二项至少为 $(1-N^{-3})/4$。于是存在 $c>0$，使充分大的 $N$ 在整个给定水平区间内有
$$
 \boxed{\quad F(\alpha)\le(1-c)\alpha .\quad}
$$
这里没有给出 $c$ 或 $N$ 的数值起点。

## 3　为何不能直接使用共同末段

按原等权系统计算，[394](../390-397/394-uniform-ratio.md) 的 $M$ 仅用重复项就至少是
$$
 m\sum_i w_i^2=(2^N-1)/N .
$$
所以 $\log M/\log m\to1$。即使删去总重 $o(1)$ 的原始项，仍然如此。确实，对固定 $0<\xi<1$，头 $\lfloor\xi N\rfloor$ 层至少留下 $\xi/2$ 质量，而不同检验数至多 $2N\,2^{\xi N}$。由 Cauchy 不等式，留下的重复项对 $M$ 的贡献至少为 $m(\xi/2)^2/(2N\,2^{\xi N})$，最后令 $\xi\downarrow0$。计算使用原权重，重新归一化不改变对数比极限。

合并后也无法用统一的非对角相关上限 $C/\log m$，因为 $q\log m\to\infty$。式 (1) 的严格余量是由较早的共同波动得到的。这个例子只说明上述共同末段条件不足以推出所需结论，没有排除其他方法也能处理它。
