# 488　只检查一部分相关结构，就能得到严格余量

2026-12-14。解析证明草稿，待独立复核。采用 [478](478-late-crossings.md) 的记号，令 $v\to0$。以下把 [436 第 1 节](../428-438/436-many-scales.md) 的构造用于 [487](487-necessary-overlap.md)，去掉对其余相关结构的附加限制。

## 1　一个固定 5% 的例子

取 $2N$ 项等权双侧检验，$N\ge3$。前 $N$ 项取
$$
 Z_i=\frac{\varepsilon_i U+\sqrt{\log N-1}\,E_i}{\sqrt{\log N}},
 \qquad 1\le i\le N ,
$$
其中 $U,E_1,\ldots,E_N$ 独立标准正态，$\varepsilon_i\in\{-1,1\}$ 任意。前半组任意两项之间的绝对相关系数为 $1/\log N$。后 $N$ 项可取联合系统中的任何标准正态投影，唯一额外要求是它们内部的相关阵 $R_2$ 满足
$$
 \operatorname{tr}(R_2^2)/N^2\to0.
$$
两半之间可以任意相关，只要整个系统联合高斯。允许后半组直接复制前半组，或有越来越多的独立块、每块内部取完全相同的投影，只需最大块的大小为 $o(N)$。

**结论。** 存在 $c>0$，使充分大的 $N$ 满足
$$
 \Pr\left\{\exists k:\ p_{(k)}\le\frac{0.05\,k}{2N}\right\}
 \le (1-c)\,0.05 .
$$
也可将 $0.05$ 换为 $(0,1)$ 内任意预先固定的闭区间中的 $\alpha$，在该区间共用一个 $c$。这里没有算出 $c$ 或起始项数。若后半组内部也有不衰减的公共因素，上述假设可能失效。

为验证，分别记两半组的平均外积为 $M_1,M_2$，即 $M_j=N^{-1}\sum_{i\text{ 在第 }j\text{ 组}} a_i a_i^\top$。则
$$
 \sqrt v=\|(M_1+M_2)/2\|_{\rm F}
 \le\frac12\left(\sqrt{N^{-1}+(1-1/N)/\log^2 N}
          +\frac{\sqrt{\operatorname{tr}(R_2^2)}}N\right)\to0 .
$$
对第一组 $I$ 取 $n=\log N$，包括对角，有
$$
 \sum_{i,j\in I}w_iw_j e^{n r_{ij}}
 =\frac{1+(1-1/N)e}{4},\qquad
 \sum_{i,j\in I}w_iw_j(n r_{ij})^2
 =\frac{1-1/N+\log^2N/N}{4}.
$$
所以以下判据适用。

## 2　判据

设 $v\to0$。若存在确定性子集 $I$ 与 $n\to\infty$，使
$$
 \sum_{i,j\in I} w_iw_j e^{n r_{ij}}\le C_0,\qquad
 \sum_{i,j\in I} w_iw_j(n r_{ij})^2\ge c_0>0, \tag{1}
$$
则 $F(\alpha)\le(1-c)\alpha$ 在任一固定闭区间 $[\alpha_-,\alpha_+]\subset(0,1)$ 上对充分靠后的系统一致成立。这里 $I,n$ 均可随系统变化。

假如不能取得严格余量，478 式 (2) 给出一条子列和区间内的水平，使 $F(\alpha)/\alpha\to1$。置
$$
 L_i=e^{-n/2}\cosh(\sqrt n Z_i),\quad
 L_I=\sum_{i\in I}w_i L_i,\qquad
 A_i=\sum_{j\in I}w_j\cosh(nr_{ij}).
$$
在 487 第 1 节取 $s=n/8,K_0=1$，对 $i\in I$ 取 $f_i=L_i\mathbf1_{\{|Z_i|\ge z(s)\}}$ 和 $d_i=f_i/(1+L_I)$，其余取零。确有 $\sum w_i d_i\le1$。正负两种正态平移的平均给出 $\mathbb E L_i=1,\ \mathbb E f_i\ge1/2$，因为 $z(s)\le\sqrt n/2$。又 $\mathbb E L_iL_j=\cosh(nr_{ij})$，由柯西不等式
$$
 \lambda_i=w_i\mathbb E d_i
 \ge\frac{w_i(\mathbb E f_i)^2}{\mathbb E[f_i(1+L_I)]}
 \ge \frac{w_i}{4(1+A_i)}.
$$
删去 $A_i>B$ 的行和列，其下标的总权重至多为 $C_0/B$。用 $x^4\le24 e^x$ 和 (1)，损失的第二个和至多为 $\sqrt{(2C_0/B)24C_0}$。固定 $B$ 足够大，留下的和至少为 $c_0/2$。于是
$$
 s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2
 \ge\frac{c_0}{2048(1+B)^2}>0 ,
$$
与 487 式 (1) 矛盾。这个例子用到了逼近等号时的额外必要条件。单独一个 $1+o(1)$ 上界不能推出这个严格结论。

## 3　有限系统的量词

固定 $c_0,C_0$ 和显著性水平闭区间。存在只依赖它们的 $\delta_0,c>0$，使**任一有限系统**只要 $v\le\delta_0$，并且存在 $n>0$ 和 $I$ 满足 (1)，就在整个区间上有 $F(\alpha)\le(1-c)\alpha$。

否则对每个正整数 $j$ 取 $\delta_0=c=1/j$ 选出一个失败系统及一个失败水平。由 (1) 有 $n^2v\ge c_0$，故所选的 $n$ 必然趋于无穷。于是这条序列满足第 2 节的假设，却不能有任何固定正余量，矛盾。

特别地，第 1 节可以取 $C_0=1,\ c_0=1/8$。由该节的范数上界，存在固定的 $\delta_2>0$ 和 $N_0$，使对所有 $N\ge N_0$，只需后半组满足 $\operatorname{tr}(R_2^2)/N^2\le\delta_2$。这个版本不再要求后半组的平均平方相关继续趋零。$\delta_2,N_0$ 仍未数值化。
