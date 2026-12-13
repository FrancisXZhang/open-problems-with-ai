# 110　从相关高斯检验转到随机扰动的均匀密度

2026-12-13。证明草稿。以下构造给出有符号的比较测度。除文中特别说明外，不把可能有负值的函数当概率密度。使用 [103](103-symmetric-hermite.md)、[107](107-spectrum-audit.md)、[108](108-poisson-ballot.md)、[109](109-separated-coefficients.md)。

## 1　命题

固定 $0<r<1$。对任意 $m$ 维相关阵 $R$，$\|R-I\|_{\rm op}\le r$，设
$$
\tau_j=\frac1m\sum_{i\ne l}R_{il}^{2j},\qquad
a_j(p)=h_{2j}(\Phi^{-1}(1-p/2)),\qquad
G(p)=\sum_{j\ge1}\sqrt{\tau_j}\,\xi_j a_j(p).
$$
$\xi_j$ 为独立标准正态。因每行非对角平方和至多 $r^2$，$\tau_j\le r^{2j}$。该级数以概率 1 在 $L^2(0,1)$ 中收敛，积分为零。取接受事件 $A=\{p_{(j)}>j\alpha/m,\ j=1,\ldots,m\}$，$\delta=1-\alpha$。令
$$
\mathcal T_{m,\alpha}(g)=
\delta^{-1}\int_A\prod_{i=1}^m(1+g(p_i)/\sqrt m)\,d\boldsymbol p .
$$
则有
$$
\boxed{\quad
\frac{1-F_R(\alpha)}{\delta}=E\,\mathcal T_{m,\alpha}(G)+o_r(1)
\quad(m\to\infty),\quad}\tag{1}
$$
误差在 $1/2\le\alpha<1$ 和上述全部 $R$ 上一致。$G$ 和 $\tau_j$ 可随 $m$ 变化，没有抽取矩阵极限。这个误差暂未保留 $\tau_1$，当 $\tau_1$ 很小时另用 109。

## 2　比较测度的系数

令 $M(\boldsymbol p)=E\prod_i(1+G(p_i)/\sqrt m)$。有
$$
\|M\|_2\le E(1+\|G\|_2^2/m)^{m/2}
\le E e^{\|G\|_2^2/2}
=\prod_{j\ge1}(1-\tau_j)^{-1/2}\le C_r.
$$
因此积分可交换。对任意分拆 $\boldsymbol k$ 用 103 的记号，
$$
\langle M,P_{\boldsymbol k}\rangle=
\sqrt{N_{\boldsymbol k}}\,m^{-k/2}
\prod_j\left(\tau_j^{k_j/2} E[\xi_j^{k_j}]\right).
$$
右边表示各个 $j$ 的因子连乘。奇数矩为零，偶数矩不超过 $\sqrt{k_j!}$，故模至多 $r^d$。由 107 式 (2)，原高斯系数模至多 $C_r r^d\exp(C\sqrt d\log(2+d))$。结合 108 式 (5)，两边乘接受投影再除以 $\delta$，分拆求和后都有一致可和的上界。常数项相同。故只须证明每个固定分拆下两个系数之差一致趋零。

## 3　固定次数的高斯乘积

固定 $J$ 和有界复数 $z_1,\dots,z_J$，令
$$
f(x)=1+m^{-1/2}\sum_{j=1}^J z_j h_{2j}(x),\qquad
D=R-I,\quad R_u=I+uD,\qquad
L(u)=E_{R_u}\prod_i f(Z_i).
$$
下文 $O$ 常数可依赖 $J$ 和复变量的统一上界。$\|f\|_2^2=1+O(m^{-1})$。$f-1$、前三阶导数和下式的 $g,g'$ 的二阶范数均为 $O(m^{-1/2})$，
$$
g=m^{-1/2}\sum_{j=1}^J z_j\sqrt{2j/(2j-1)}h_{2j-2}.
$$
重复 109 第 3 节的分部积分。这里给出尺度以核对一致性。不同邻居项在每行需估计
$$
[w^2]\,E_{R_u}\left[g(Z_i)\prod_{l\ne i}
 \{f(Z_l)+wD_{il} f'(Z_l)\}\right].
$$
在 $|w|=\sqrt m$ 时，乘积中各位置二阶范数之积为 $O(1)$（不含 $g$），因为奇偶正交且 $\sum_l D_{il}^2\le1$。故每行 $O(m^{-3/2})$。重复邻居项中，把两项与外部分离，和 109 第 3 节相同，每个期望的插值误差为 $O(m^{-3/2})$，因其含 $g'f''$ 或 $g f'''$ 两个因子及一个 $|w|=\sqrt m$ 的一次系数界。总乘数 $\sum D_{il}^2\le m$。分离后把外部乘积的期望换为 $L(u)$ 的代价为 $O(m^{-1/2})$，由逐个补回 $f-1$ 及 103 高斯乘积界得到，再乘 $E_{R_u}g(Z_i) f''(Z_l)=O(1/m)$。

所以
$$
L'(u)=\frac u2\sum_{i\ne l}D_{il}^2
 E_{R_u}[g(Z_i) f''(Z_l)]\,L(u)+O(m^{-1/2}).
$$
二元 Hermite 正交给出
$$
E_{R_u}[g(Z_i) f''(Z_l)]
=\frac1m\sum_{j=1}^J 2j\, z_j^2(uD_{il})^{2j-2}.
$$
令 $H(u)=\frac12\sum_{j=1}^J\tau_j u^{2j} z_j^2$，即 $L'=H'L+O(m^{-1/2})$。因 $L(0)=1$ 且 $H$ 一致有界，乘回 $e^{-H}$ 积分得
$$
L(1)=e^{H(1)}+O(m^{-1/2}).\tag{2}
$$

## 4　提取系数

对 $M$ 作同一乘积积分，由单变量正交得到
$$
E\left(1+\frac1m\sum_{j=1}^J z_j\sqrt{\tau_j}\xi_j\right)^m .
$$
对每个固定单项式，其次数若为 $k$，系数恰为 $e^{H(1)}$ 同一系数乘 $(m)_k/m^k$，其中 $(m)_k=m!/(m-k)!$。因为把括号的幂换成指数后，期望就是高斯矩母函数，逐项取矩即可。对 (2) 在固定复圆上取系数，得到两种生成式的每个固定系数差为 $O(m^{-1/2})$。它们是对应 $P_{\boldsymbol k}$ 系数乘 $\sqrt{N_{\boldsymbol k}}m^{-k/2}$，对固定分拆此因子有正极限。由第 2 节的可和上界即得 (1)。

**局限。** 主项比较测度 $M$ 不是按定义非负。接下来的 [111](111-binned-score.md) 将截断成有限网格，处理可能有负值的样本，并用二元条件单调性给出接受概率下界。
