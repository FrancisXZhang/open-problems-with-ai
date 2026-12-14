# 402　高斯混合分布的重叠与可从相关矩阵计算的判据

2026-12-14。局部解析证明草稿，待独立复核。接 [401](401-retained-squares.md)。仍要求 $m\to\infty$，$T=\log m$，第 [399 篇](399-subset-gain.md) 的 $\log M=o(T)$，显著性水平在 $(0,1)$ 内的固定闭区间。令 $n\to\infty,\ n\le T$。以下所有平均均按原权重 $w_i=1/m$ 计算，允许只选某些下标。

## 1　一个统计推论

取确定性下标集 $I$，总质量 $\omega=\sum_{i\in I}w_i$ 有固定正下界。比较底层空间中的两个分布。$P$ 为标准高斯。$Q$ 的抽样先按 $w_i/\omega$ 从 $I$ 选 $i$，再独立等概率选符号，将标准高斯沿 $a_i$ 平移 $\pm\sqrt n$。于是
$$
 L_i=e^{-n/2}\cosh(\sqrt n Z_i),\qquad
 L_I=\sum_{i\in I} w_i L_i,\qquad
 \frac{dQ}{dP}=\frac{L_I}{\omega}.
$$
假设有半正定矩阵 $D$，$\operatorname{tr}(D^2)=1$，对固定 $c_0>0$ 满足
$$
 n a_i^\top D a_i\ge c_0\quad(i\in I).\tag{1}
$$
若 $F_R(\alpha)/\alpha\to1$，则必有
$$
 \boxed{\qquad 1-\|P-Q\|_{\rm TV}
 =\mathbb E_P\min(1,L_I/\omega)\longrightarrow0 .\qquad}\tag{2}
$$
这里全变差取事件概率差的绝对值上确界，等式可在两密度的大小分界上直接积分。因而若两分布的重叠有正下界，则原 Simes 拒绝概率在整个固定水平区间中有严格的相对余量。

**证明。** 取 $s=n/8$，对 $i\in I$ 设
$$
 f_i=L_i\mathbf1_{\{|Z_i|\ge z(s)\}},\qquad
 d_i=f_i\min(1,\omega/L_I).
$$
其余项取零，按 [398](398-retained-labels.md) 取 $K=1$。因 $z(s)\le\sqrt n/2$，在平移后删去的单项质量至多 $\Phi(-\sqrt n/2)=o(1)$。故 $\beta=\sum_i\lambda_i\ge\omega(1-\|P-Q\|_{\rm TV})-o(1)$。由 (1) 及矩阵 Cauchy 不等式，
$$
 c_0\beta\le n\sum_i\lambda_i a_i^\top D a_i
 \le n\left(\sum_{i,j}\lambda_i\lambda_j R_{ij}^2\right)^{1/2}=o(1)
$$
最后用 401 式 (1)，得到 (2)。这一推论没有使用混合似然比的二阶矩上界。

## 2　按各行的指数平均降低权重

这次可取任意 $I$，也无需预先指定 $D$。记
$$
 A_i=\sum_{j\in I}w_j\cosh(nR_{ij})\quad(i\in I),\qquad
 U_I(n)= n^2\sum_{i,j\in I}
       \frac{w_iw_j R_{ij}^2}{(1+A_i)(1+A_j)} .
$$
若 $F_R(\alpha)/\alpha\to1$，则
$$
 \boxed{\qquad U_I(n)\to0 .\qquad}\tag{3}
$$
该式必须对一切确定性选取的 $I,n$ 成立。取第 1 节的 $f_i$，改用 $d_i=f_i/(1+L_I)$。此时 $\sum_i w_i d_i\le1$。由正态矩母函数，$\mathbb E L_i L_j=\cosh(nR_{ij})$，包括 $i=j$。因此
$$
 \frac{\lambda_i}{w_i}=\mathbb E\frac{f_i}{1+L_I}
 \ge\frac{(\mathbb E f_i)^2}{\mathbb E[f_i(1+L_I)]}
 \ge\frac{1}{4(1+A_i)}
$$
对充分大的 $n$ 成立。代入 401 式 (1) 即得 (3)。

## 3　只在部分行上控制指数矩

一个容易使用的充分条件为，对固定 $C_0,c_0>0$，
$$
 \sum_{i,j\in I} w_iw_j e^{n r_{ij}}\le C_0,\qquad
 n^2\sum_{i,j\in I}w_iw_j R_{ij}^2\ge c_0,\qquad r_{ij}=|R_{ij}| .
 \tag{4}
$$
在这些条件下存在固定 $c>0$，对序列中充分靠后的系统，$F_R(\alpha)\le (1-c)\alpha$ 在整个给定的水平区间中成立。

事实上取固定 $J>0$，删去 $A_i>J$ 的下标，它们在 $I$ 中的总权重至多 $C_0/J$。由 $x^4\le24 e^x$ 对 $x\ge0$ 成立，第二个和中涉及被删行或列的部分至多为
$$
 (2C_0/J)^{1/2}(24C_0)^{1/2}.
$$
故可先取固定 $J$ 使留下的部分至少为 $c_0/2$，此时 $U_I(n)\ge c_0/(2(1+J)^2)$。这与 (3) 矛盾。结合 [394](../390-397/394-uniform-ratio.md) 的一致上界即得到固定余量。

与 [395 式 (1)](../390-397/395-strict-ratio.md) 相比，(4) 只需在某一批检验上检查。对其余各项以及它们与 $I$ 的交叉相关，仍然需要全体的 $\log M=o(T)$，不能任意去掉。
