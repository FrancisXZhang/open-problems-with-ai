# 21　沿共同方向平移，降低正相关下界

2026-12-13。依赖 [20](20-uniform.md) 的单坐标份额与混合事件上界。以下为待复核的解析证明草稿。这里不追求可用于通常显著性水平的常数。具体的 5% 结论仍以 19、20 为准。

**命题。** 给定 $1/3<c<1$。假设可给各坐标分别选正负号，使变号后的每对相关 $\rho_{ij}\ge c$。则存在仅依赖 $c$ 的 $\alpha_0>0$，对所有 $0<\alpha\le\alpha_0$ 有 $F\le\alpha$，且除所有直线重合外严格。不限制检验数、秩或各项复制比例。更一般地，若有单位向量 $e$ 使定向后的全部 $r_i=u_i^\top e\ge r>0$，只需
$$
c>0,\qquad 2r^2>1-c. \tag{1}
$$
此时 $\alpha_0$ 可依赖 $c,r$。可以令 $r<1$。由 20 第 3.1 节的凸包论证，总可取 $r=\sqrt c$，所以第一条包含在第二条内。$c\le1/2$ 时需要显式假设可以同时定向，单纯的绝对值下界不够。

## 1　需要改进的是哪一项

用 20 的 $F,F_+,E,G,z_p,a,w_i$，令
$$
\sigma_{ij}=\sqrt{1-\rho_{ij}^2},\qquad
U=\sum_{i<j}w_iw_j\sigma_{ij}^2.
$$
20 第 3 节仍然适用。取 $\kappa=(1/r-1)\log 2$，$\lambda=c/(1-c)>0$，在 $a^2>\kappa+2$ 时所有用过的导数符号和积分估计仍成立。由 20 式 (3)，
$$
P(E)\le C(c,r)a^{-1}e^{-a^2/(1-c)} U . \tag{2}
$$
这里 $J=U/(1-c^2)$，常数吸收了 $1/(1-c^2)$ 等固定因子。

本文证明，对任意固定 $\eta>0$，令 $H=(1+\eta)/r$，在 $a$ 足够大时有
$$
\alpha-2F_+\ \ge\ C_1(c,r,\eta)a^{-1}
\exp(-H^2a^2/2-C_2(c,r,\eta)a)\, U,\qquad C_1>0. \tag{3}
$$
由 (1) 可选 $\eta$ 使 $H^2/2<1/(1-c)$，届时 (3) 大于 (2) 的右端（$U>0$ 时）。这就给出命题。相较 20 中的 $1/(2c^2)$，本次指数系数可以任意接近 $1/(2r^2)$。

## 2　用入选前后的两个质量控制余量

固定 $i$，使用 20 第 2 节的 $W_i,x_0,p_0,J_i$，略去 $i$ 下标写
$$
Z_j(x;W)=\rho x+u_j^\top W,\quad \rho=\rho_{ij},\quad \sigma=\sigma_{ij}.
$$
选常数 $0<\varepsilon,\beta<1$（下文再确定），$b=z_{\alpha\beta}$。记
$$
f_j=\min\{1,\varepsilon(e^{a\sigma}-1)\},\quad
D(W)=\sum_j w_j f_j\mathbf1_{\{Z_j(a+\sigma;W)<a\}},
\qquad L(W,X)=\sum_j w_j \mathbf1_{\{Z_j(X;W)<b\}}.
$$
每个指示量都用该项自己的 $\rho,\sigma$。对 $X\ge b$，令
$$
P(W,X)=\left(\frac{D(W)}{1+\varepsilon}-\frac{L(W,X)}{1-\beta}\right)_+ .
$$
则
$$
\alpha(1-J_i(W))\ge G(X)P(W,X). \tag{4}
$$
事实上，若 $j$ 在 $x_0$ 已入选却在 $a+\sigma$ 时未过 $a$，则 $x_0>a+\sigma$，从而 $1/p_0\ge e^{a\sigma}$，$f_j\le\varepsilon(1/p_0-1)$。这部分对 $D$ 的贡献**不能**直接用 $p_0$ 乘此上界，因为入选总质量 $Q_0$ 可超过 $p_0$。应将两部分合算。记 $h=\min(1,\varepsilon(1/p_0-1))$，则
$$
D(W)\le 1-Q_0+Q_0 h\le 1-p_0+p_0h\le(1+\varepsilon)(1-p_0).
$$
由 20 式 (2) 和 $J_i\le1$ 得到 (4)。另外
$$
0\le P(W,X)\le V_i:=\sum_j w_j f_j,\qquad
f_j\ge\varepsilon\sigma_{ij}^2\quad(a\ge1). \tag{5}
$$
这使后续平移的截断损失能够相对于同一几何量控制。

## 3　有限步平移，逐对抵消

取正整数 $N$ 大到 $H/N<c\eta/2$。设 $p_*=\Phi(-1)>0$。现在选 $\beta,\varepsilon$ 充分小，使
$$
N\left(\frac1{1-\beta}-\frac1{1+\varepsilon}\right)<p_*/8,
\qquad \frac{1}{1+\varepsilon}>3/4 .
$$
这些参数至此全部固定，与 $a$、维数、向量和质量无关。定义
$$
T_n=naH/N,\quad h_n=T_n(e-r_i u_i),\quad
X_n=\max\{(1+\eta)a,r_iT_n\},\qquad n=0,\ldots,N.
$$
$h_n\perp u_i$，且
$$
X_n^2+\|h_n\|^2\le H^2a^2 . \tag{6}
$$
当 $X_n=r_i T_n$ 时左端为 $T_n^2$，否则利用 $1-r_i^2\le1-r^2$ 即可。注意 $0<b-a\le\log(1/\beta)/a$，故对充分大的 $a$ 总有 $X_n\ge b$。

记 $W$ 仍服从正交补上的标准高斯分布。对每个 $j$，写 $d_j=r_j-\rho r_i$，$|d_j|\le\sigma$（这是 $e$ 与 $u_j-\rho u_i$ 的内积）。于是
$$
Z_j(x;W+h_n)=\rho x+d_jT_n+u_j^\top W.
$$
定义早、晚两次未过门槛的概率
$$
A_{jn}=P\{Z_j(a+\sigma;W+h_n)<a\},\quad
B_{jn}=P\{Z_j(X_n;W+h_n)<b\}.
$$
此处以及下文的概率符号 $P\{\cdot\}$ 与两变量函数 $P(W,X)$ 由括号区别。若 $\sigma>0$，
$$
A_{j0}=\Phi\left(\frac{(1-\rho)a}{\sigma}-\rho\right)\ge p_*.
$$
我们的目标是逐对证明
$$
\sum_{n=0}^N\left(\frac{f_j A_{jn}}{1+\varepsilon}-\frac{B_{jn}}{1-\beta}\right)\ge (p_*/2) f_j. \tag{7}
$$

**当 $f_j=1$。** 对 $0\le n<N$，早一次取平移 $n+1$，晚一次取平移 $n$。两次用同一个 $W$，有
$$
Z_j(X_n;W+h_n)-Z_j(a+\sigma;W+h_{n+1})
=\rho(X_n-a-\sigma)-d_j aH/N
\ge c(\eta a-1)-aH/N\ge b-a
$$
（$a$ 充分大）。所以 $B_{jn}\le A_{j,n+1}$。最后一步有 $\rho X_N+d_j T_N\ge r_jT_N\ge(1+\eta)a$，得到 $B_{jN}\le\Phi(-\eta a/2)$。保留首项 $A_{j0}$，将其余 $N$ 项抵消，(7) 的左端至少为
$$
\frac{p_*}{1+\varepsilon}
-N\left(\frac1{1-\beta}-\frac1{1+\varepsilon}\right)
-\frac{\Phi(-\eta a/2)}{1-\beta}\ge p_*/2
$$
对充分大的 $a$ 成立。

**当 $0<f_j<1$。** 此时 $\sigma<\log(1+1/\varepsilon)/a$。对所有 $n$，
$$
\rho X_n+d_jT_n\ge (1-\sigma^2)(1+\eta)a-\sigma H a
\ge b+\eta a/2
$$
在 $a$ 充分大时一致成立。因此 $B_{jn}\le \Phi(-\eta a/(2\sigma))\le4\sigma^2/(\eta a)^2$，最后一步只用二阶矩。由 (5)，$B_{jn}/f_j$ 一致趋于零。只需保留 $A_{j0}$ 就得到 (7)。若 $\sigma=0$ 则 $f_j=B_{jn}=0$，亦成立。

将 (7) 乘 $w_j$ 后求和，利用正部至少为原值，得
$$
\sum_{n=0}^N E P(W+h_n,X_n)\ge(p_*/2)V_i. \tag{8}
$$
比较过程中没有要求不同 $j$ 的残差独立。

## 4　换回原分布

取定 $K>0$ 使 $(N+1)\overline\Phi(K)<p_*/4$。在第 $n$ 个期望中只保留 $W^\top h_n\le K\|h_n\|$ 的部分。根据 (5)，删去的总量至多为 $(p_*/4)V_i$，包括 $h_n=0$ 时没有删去任何项的情形。

令 $\gamma_i$ 为正交补上的标准高斯测度。平移的密度公式和 (4) 给出
$$
\begin{aligned}
\alpha E(1-J_i(W))
&\ge G(X_n)\int P(w+h_n,X_n)
e^{-\|h_n\|^2/2-w^\top h_n}\,d\gamma_i(w)\\
&\ge \frac{\phi(0)}{Ha}e^{-H^2a^2/2-KHa}
 E\big[P(W+h_n,X_n)\mathbf1_{\{W^\top h_n\le K\|h_n\|\}}\big].
\end{aligned}
$$
最后一步用到 $G(X_n)\ge \phi(X_n)/X_n$（$X_n\ge1$）、$X_n\le Ha$ 和 (6)。对 $n$ 求平均后由 (8) 得
$$
\alpha E(1-J_i(W))\ge
\frac{\phi(0)p_*}{4(N+1)Ha}\,e^{-H^2a^2/2-KHa} V_i.
$$
最后乘 $w_i$ 求和，利用 $\sum_iw_i V_i\ge 2\varepsilon U$ 即得 (3)。各处的“充分大”只涉及固定的 $c,r,\eta,N,\varepsilon,\beta,K$。根据 (1) 可依次选定这些常数。若 $U=0$，双侧 p 值完全相同，直接得到等号。

## 5　范围核对

例如相关均至少为 $0.4$，可取 $r=\sqrt{0.4}$，正号余量的指数系数可以接近 $1.25$，异号上界的指数系数是 $1/0.6$。这给出不依赖维数的小水平结论。对于 $c=1/3$ 只知道 $r\ge\sqrt c$ 时，两个系数无法严格拉开。这里只是当前估计的限制，没有给出猜想在临界点失败的证据。

另一个限制是符号。三条两两内积 $-1/2$ 的单位向量不能通过逐项变号使内积同时为正，因为三条边的内积之积为负，变号保持该乘积。此例在本文条件以外。绝对相关下界本身不能代替同时定向。
