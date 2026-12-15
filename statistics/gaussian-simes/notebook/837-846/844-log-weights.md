# 844　任意正权重的一个显式全水平条件

2026-12-15。解析证明草稿，待独立复核。与 [106](../101-141/106-uniform-all-levels.md) 的等权算子范数判据不同，这里允许任意正权重，代价是对数加权后的 Frobenius 范数条件。没有证明一般猜想。

## 1　陈述

任意有限 $m$，正权重 $w_i$ 的和为 1，$Z\sim N_m(0,R)$，$R$ 是相关阵。对 $p_i=2\bar\Phi(|Z_i|)$，记 $F$ 为存在非空 $S$ 使所有成员都满足 $p_i\le\alpha\sum_{j\in S}w_j$ 的概率。置
$$
 \begin{aligned}
 L_i&=\log(e/w_i),\\
 E^2&=\sum_{i\ne j}R_{ij}^2 L_i L_j,\qquad
 Q=\sum_{i\ne j}R_{ij}^2 w_iw_j\max(L_i,L_j).
 \end{aligned}
$$
两个和都按有序对。则
$$
 \boxed{\quad E\le 2^{-40}\quad\Longrightarrow\quad F\le\alpha
 \qquad(0<\alpha<1).\quad} \tag{1}
$$
等号当且仅当 $R=I$。若 $0<\alpha\le1/100$，则还有
$$
 \alpha-F\ge 2^{-10}\alpha^2 Q . \tag{2}
$$
这里的条件很保守。特别地，等权时并不改进 [90](../051-100/90-explicit-all-levels.md)。后续 [845](845-shared-contrasts.md) 把它用于从若干对近重合方向中各选一个代表的情况。

## 2　水平至少为百分之一

记 $A=R-I$。$E$ 是 $\operatorname{diag}(\sqrt{L_i}) A\operatorname{diag}(\sqrt{L_i})$ 的 Frobenius 范数，也是其算子范数的上界。于是
$$
 \operatorname{diag}(1-E/L_i)\preceq R\preceq\operatorname{diag}(1+E/L_i).
$$
$R$ 正定，且给定任一坐标后其余坐标的条件协方差仍有余下位置的同一对角界。下界对给定坐标取二次型的最小值，上界直接由主子阵得到。取 $\ell_j=1-E/L_j$，$h_j=1+E/L_j$。对 $i\ne j$，
$$
 (h_j-\ell_j)\{\ell_j+2\log[1/(\alpha(w_i+w_j))]\}
 \le 26 E\le\ell_j^2 .
$$
由 [87 第 1、3 节](../051-100/87-regression-simes.md) 的逐坐标 Mills 界，这保证该篇式 (1)，故由 [86](../051-100/86-truncated-regression.md) 和 87 得所述结论，包括严格性。单项时直接取等号。

## 3　小水平的展开

以下 $\alpha\le1/100$。若 $E=0$，独立下由 [39](../001-050/39-independent.md) 得等号。设 $E>0$。用 [103 第 4 节](../101-141/103-symmetric-hermite.md) 的 Hermite 展开，但不作排列平均。$R$ 的特征值在 $(0,2)$ 内，密度比平方可积。拒绝事件逐坐标为偶函数，故只需偶次数。支撑恰为 $\{i,j\}$ 的全部次数合在一起就是 $F^{ij}-\alpha$，其中 $F^{ij}$ 只保留该对相关。由 [842 式 (3)](842-weighted-pair.md) 得
$$
 \alpha-F=\sum_{i<j}(\alpha-F^{ij})-\mathcal R,\qquad
 \sum_{i<j}(\alpha-F^{ij})\ge 2^{-9}\alpha^2 Q. \tag{3}
$$
$\mathcal R$ 是支撑大小至少为 3 的项之和。

展开生成函数 $\exp(\sum_{i<j}A_{ij}x_i x_j)$。对无自环的多重图，记边重 $a_{ij}\ge0$，边数 $n=\sum_{i<j}a_{ij}$，顶点度数 $d_i=\sum_{j\ne i}a_{ij}$，其中 $a_{ji}=a_{ij}$。对应项为
$$
 \left(\prod_i\sqrt{d_i!}\right)
 \left(\prod_{i<j}\frac{A_{ij}^{a_{ij}}}{a_{ij}!}\right)
 \mathbb E_I\left[I_t\prod_i h_{d_i}(X_i)\right]. \tag{4}
$$
这里 $I_t$ 为拒绝指示，$t_i=\alpha w_i$，$X$ 是独立标准正态，$h_0=1$。对固定度数只有有限张图。后面给出 $\mathcal R$ 的绝对可和上界。

令 $B,C$ 的对角为零，非对角为
$$
 B_{ij}=|A_{ij}|\sqrt{L_iL_j},\qquad
 C_{ij}=|A_{ij}|\sqrt{w_iw_j\max(L_i,L_j)} .
$$
对 $n\ge3$ 按元素置 $K_{ij}=C_{ij}^{2/n}B_{ij}^{1-2/n}$。由 Hölder，
$$
 \|K\|_F^n\le Q E^{n-2}. \tag{5}
$$

## 4　三条边

这时只有三角形。用未经归一化的 $H_2(x)=x^2-1$，(4) 就是三个相关的乘积乘以三个 $H_2$ 的拒绝事件积分。设顶点是 $i,j,k$。该积分的绝对值至多
$$
 2^{18}\alpha^2 (w_iw_jw_k)^{2/3}. \tag{6}
$$
为核对常数，先删去独立填充项，用 [843 式 (3)](843-three-derivatives.md) 的 13 个有序分拆，三个因子均取 $u(x)=z_x g(z_x)$。对 $0<x\le1/100$ 和 $0\le q\le3$，
$$
 |u^{(q)}(x)|\le5x^{2/3-q}.
$$
由 $u\le 4x\log(1/x)$、$u'=z_x^2-1$、$u''=-2z_x/g(z_x)$、$u'''=2(1+z_x^2)/g(z_x)^2$ 和 $x^{1/3}\log(1/x)\le3/e$ 得到。按 843 第 4 节对三个质量各求导一次，前缀抵消后至多为 $13\cdot27\cdot5^3\prod_{l=i,j,k}s_l^{-1/3}$，乘积指标在此指这三个顶点。积分回到随机质量 $T$，再用 [842 式 (1)、(2)](842-weighted-pair.md) 及 Jensen，
$$
 \mathbb E(T_i T_j T_k)^{2/3}\le(100/99)^2\alpha^2(w_iw_jw_k)^{2/3}.
$$
常数 $13\cdot27\cdot5^3 (3/2)^3(100/99)^2<2^{18}$，得到 (6)。

由 $L_i\ge1$，相关乘积乘 (6) 至多为 $2^{18}\alpha^2 K_{ij}K_{jk}K_{ki}$。对三角形求和，使用 $\operatorname{tr}(K^3)\le\|K\|_F^3$ 及 (5)，得总绝对贡献至多 $2^{18}\alpha^2 Q E$。

## 5　至少四条边

固定图，所有度数为偶数，支撑至少为 3。对每一条边的两个端点用 [843 式 (1)](843-three-derivatives.md)，按重数取这 $n$ 个上界的几何平均。得到 (4) 最后一个因子绝对值至多为
$$
 2^{14n}\alpha^2\prod_{i:d_i>0} w_i^{d_i/n}L_i^{d_i^2/(2n)} .
$$
这些权重与对数连同边的绝对相关均可放进 $\prod_{i<j}K_{ij}^{a_{ij}}$。确实，每条边 $ij$ 的权重为 $(w_iw_j)^{1/n}$。分给端点 $i$ 的所需对数幂是 $d_i/(2n)$，而 $B_{ij}^{1-2/n}$ 已提供 $(n-2)/(2n)$。只要
$$
 (d_i-n+2)_++(d_j-n+2)_+\le2
$$
就可从 $\max(L_i,L_j)^{1/n}$ 中补足。因 $d_i,d_j\le n$ 且至少还有一个度数不小于 2 的顶点，$d_i+d_j\le2n-2$，故此式成立。这也处理了所有边都经过同一个顶点的情形。

还需对图计数。任意非负对称零对角矩阵 $K$，记 $b=\|K\|_F>0$。有
$$
 \sum_{\substack{\sum a_{ij}=n\\\text{所有度数偶}}}
 \prod_i\sqrt{d_i!}\prod_{i<j}\frac{K_{ij}^{a_{ij}}}{a_{ij}!}
 \le 3(4b)^n . \tag{7}
$$
这里边只计 $i<j$。因 $\sqrt{(2a)!}\le2^a(2a-1)!!$，零度数取 1，左边至多为 $2^n$ 乘
$$
 [z^n]\,\mathbb E_I e^{z X^\top K X/2}
 =[z^n]\det(I-zK)^{-1/2}
$$
中的系数。各阶系数非负。取 $z=1/(2b)$，由 $\operatorname{tr}K=0$ 与 $|\operatorname{tr}(K^l)|\le b^l$ 对 $l\ge2$ 成立，右侧生成函数的对数至多 $\sum_{l\ge2}2^{-l}/(2l)<1$。这证明 (7)。$K=0$ 时直接成立。

合计 (5) 至 (7) 得
$$
 |\mathcal R|\le \alpha^2 Q
 \left(2^{18}E+3\sum_{n\ge4}2^{16n}E^{n-2}\right)
 \le 2^{-10}\alpha^2 Q .
$$
最后在 $E=2^{-40}$ 取上界，括号至多为 $2^{-22}+3\cdot2^{-16}/(1-2^{-24})$。与 (3) 合并得 (2)。
