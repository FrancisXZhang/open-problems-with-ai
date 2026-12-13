# 134　分散约束下的二元主项与小相关误差

2026-12-13。证明草稿。相同记号见 [131](131-projected-noise.md) 至 [133](133-singular-centering.md)。设 (131.1) 成立，$\|R-I\|_{\rm op}>1/2$，因而 $\mu\ge1/(8m)$。取 $\alpha\ge1/2$。下面证明存在只依赖固定参数的 $\lambda_0>0,C$，当 $m$ 充分大、$\mu$ 充分小时，
$$
\boxed{\quad
\alpha-F_R\ge D_2-C\delta\mu^{1+\lambda_0},
\qquad D_2=\sum_{i<l}(\alpha-F_{il}).
\quad}\tag{1}
$$
$F_{il}$ 只留一对相关，其余检验仍保留为独立标准正态。估计不要求 $m\delta^2$ 有界。

## 1　只在真实接受概率上使用非负性

在 133 的表示 $W_i=Y_i+\sqrt{d_i}T_i$ 下，令 $\mathcal E$ 为该篇第 3 节的好事件。用 [131 式 (3)](131-projected-noise.md) 取 $D=4$，球 $\mathcal B_m=\{\rho\le T_0\sqrt{\log m}\}$，增大 $T_0$ 保证 $\Phi_h(\mathcal B_m^c)\le C m^{-8}$。按 119 的归一化定义 $b_{\boldsymbol k}^{(m)}=\delta^{-1}E_I[\mathbf1_A P_{\boldsymbol k}]$。则
$$
\frac{\alpha-F_R}{\delta}
\ \ge\
-P(\mathcal E^c)-C m^{-4}
+\int_{\mathcal B_m}E_Y\!\left[\mathbf1_{\mathcal E}
\sum_{d\ge1} b_{\boldsymbol k}^{(m)} a^d
 E_T P_{\boldsymbol k}(z(y))\right]\,\Phi_h(dy).
\tag{2}
$$
按 $d$ 求和包括全部对应分拆。积分整体为实数，也可以取实部。先用 $P(A)\ge E[\mathbf1_{\mathcal E} P(A\mid X,Y)]$，因独立噪声 $N$ 独立于全部 $(X,Y,T)$，内层概率是 131 中的真实条件概率。然后才用 (131.3) 及其绝对误差均值估计，球内常数项为 $P(\mathcal E)\Phi_h(\mathcal B_m)$。这给出 (2) 中的前两项。没有在复测度上丢弃坏事件。

给定 $Y,y$，先对 $T$ 平均。未乘相位时的高斯协方差为
$$
a\,\operatorname{diag}(s_i)\Sigma\operatorname{diag}(s_i)+c I,
$$
$\Sigma$ 见 133 第 1 节。其谱在 $[c,\ c+(5/4)a(1+C/m)]\subset(0,2)$ 内。乘相位使测度的模至多为此高斯测度乘 $e^{\rho^2/2}$，所以每一固定参数下相对于独立标准正态的密度比平方可积。正交展开，按 [131 式 (2)](131-projected-noise.md) 积分每个多项式，得到 (2) 中的系数。后面两节同时给出在球上取期望和求和的依据。

## 2　单位置必须单列

$k=1$ 时 $P_{\boldsymbol k}(z)=m^{-1/2}\sum_i h_{2d}(z_i)$。先对整个 $X$ 平均。由边际方差 $1+\gamma^2\|r_i\|^2$ 和生成函数
$$
E_X h_{2d}(z_i(y))
=(-1)^d(\gamma\|r_i\|)^{2d}
 h_{2d}(r_i^\top y/\|r_i\|),
$$
$r_i=0$ 时右边按零理解。对 $y$ 全空间平均为零，且
$$
\left\|E_X P_{\boldsymbol k}(z(y))\right\|_{L^2(y)}
\le \sqrt m (C/m)^d .
$$
所以全 $X$ 平均后只积球内的误差至多 $\Phi_h(\mathcal B_m^c)^{1/2}\sqrt m (C/m)^d$。由 [108 式 (5)](108-poisson-ballot.md) 乘 $a^d e^{C d^{3/4}}$ 后对所有 $d\ge1$ 求和为 $O(m^{-4})$。

在球内扣除 $Y$ 的坏事件时用 [133 式 (4)](133-singular-centering.md)。每个 $q^d|E_T P_{\boldsymbol k}(z(y))|$ 至多 $H(y)$，其球内联合二阶矩至多 $C\mu$。用 Cauchy，所有单位置项合计误差至多
$$
C\sqrt{\mu P(\mathcal E^c)}\sum_{d\ge1}(a/q)^d e^{C d^{3/4}}
\le C\mu^{1+\lambda/2},
$$
其中 $\lambda$ 为 133 式 (2) 的参数，可减小至不超过 1。这也说明球上单位置项的绝对积分可和。

## 3　至少两个位置

给定整数 $J\ge2$。由 133 式 (4)、(5) 及分拆计数，(2) 中 $k\ge2,d>J$ 的积分绝对值和至多
$$
C\mu\sum_{d>J}(a/q)^d e^{C d^{3/4}}\le C'\mu e^{-c'J} .
$$
右侧对 $J$ 一致。对 $k\ge2,d\le J$，先补回 $\mathcal E^c$ 及球外，按 133 式 (6) 和 Hölder，取固定 $p$ 使 $(1+\lambda)(1-1/p)\ge1+\lambda/2$，合计误差
$$
\le C_1^J(P(\mathcal E^c)+\Phi_h(\mathcal B_m^c))^{1-1/p}
\le C_2^J\mu^{1+\lambda/2}.
$$
最后用了 $m^{-1}\le8\mu$。补回后有准确恒等式
$$
a^d E_{X,y}P_{\boldsymbol k}(z(y))=E_R P_{\boldsymbol k}(Z).
\tag{3}
$$
对任意实向量 $v$，因 $X,y$ 独立，
$$
E\exp\left(\sqrt a\,v^\top z(y)-a v^\top v/2\right)
=\exp(v^\top(R-I)v/2),
$$
由 $aS-cP=R-cI$ 得到。按总次数 $2d$ 比较系数即得 (3)，即使 $R$ 奇异也成立。

至此可以按 [125 第 1 节](125-two-small-regimes.md) 处理无条件的低次数。具体为

- $k\ge3$ 的 $d\le J$ 项，先按 $c_0=\max(1,\|R-I\|_{\rm op})$ 缩放。在 $I+u(R-I)/c_0$ 上作 [109 式 (2)](109-separated-coefficients.md) 的系数估计，再乘回 $c_0^d$，合计至多 $C_3^J\mu(\mu+m^{-1/2})$。只使用多项式恒等式和谱上界，不对原高斯分布作密度展开。
- $k=2$ 项仅用单对模型。由 $|R_{il}|\le1-\ell/2$，按 [123 第 2 节](123-bounded-critical.md) 的单对尾界，补回 $d>J$ 的误差至多 $C\mu e^{-c'J}$。合计的完整二元项是 $D_2/\delta$。

用 $m^{-1/2}\le\sqrt{8\mu}$，令 $J=\lfloor c_4\log(1/\mu)\rfloor$，取固定 $c_4>0$ 使 $c_4\log(\max(2,C_2,C_3))<\lambda/4$。综合各项给出 (1)，例如可取 $\lambda_0=\min(\lambda/4,c' c_4)$，$c'$ 取两处尾界的较小值。

## 4　靠近水平 1 的合并

对任何固定 $B_0>0$，存在 $c_5>0$ 和项数门槛，使在 131 式 (1) 下，$m\delta^2\le B_0$ 时有
$$
\alpha-F_R\ge c_5\delta\mu
$$
对门槛以上全部项数与全部该范围内的水平成立。若谱偏差至多 $1/2$，用 [123](123-bounded-critical.md)，此时有统一的整阵谱下界。否则 [109 第 2 节](109-separated-coefficients.md) 的单对下界给 $D_2\ge c'\delta\mu/(1+B_0)$，由 (1) 排除 $\mu\to0$ 时任何趋零或负的相对余量。在 $\mu$ 有正极限的子列用 [132 式 (6)](132-complex-features.md)。由于 $\mu\le L^2/2$，两种子列已经足够，和 [123 第 3 节](123-bounded-critical.md) 的反证相同。这里的常数可以依赖 $h,B$，没有断言可让它们随 $m$ 增长。
