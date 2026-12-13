# 119　最大特征值可以超过 2 时，先保留一部分独立噪声

2026-12-13。证明草稿。这篇走向比 [118](118-spectral-all-levels.md) 更宽的谱区间。只假定固定常数 $0<\ell<1<L<\infty$ 和
$$
\ell I\preceq R\preceq L I .
$$
$L$ 无须小于 2。取 $a=1-\ell/2$，表示
$$
Z=\sqrt a\,X+\sqrt{1-a}\,N,\qquad
X\sim N(0,S),\qquad S=(R-(1-a)I)/a ,
$$
$N$ 为独立的标准正态向量。$S$ 为相关阵，$\|S\|_{\rm op}\le D=L/a$。使用 [103](103-symmetric-hermite.md) 的偶 Hermite 基和对称多项式 $P_{\boldsymbol k}$。本篇不对 $N(0,R)$ 本身作平方可积密度比假设。

## 1　条件接受概率的展开

设 $A=\{p_{(i)}>i\alpha/m\text{ 对所有 }i\}$，$1/2\le\alpha<1,\ \delta=1-\alpha$。记
$$
b_{\boldsymbol k}^{(m)}=\delta^{-1}E_I[\mathbf1_A P_{\boldsymbol k}],\quad
d=\sum_{j\ge1} j k_j,\quad k=\sum_j k_j .
$$
空指标的系数为 1。按 [108 式 (5)](108-poisson-ballot.md)，$|b_{\boldsymbol k}^{(m)}|\le \exp(Cd^{3/4})$。则
$$
Y_m(X):=\delta^{-1}P(A\mid X)
=\sum_{\boldsymbol k} b_{\boldsymbol k}^{(m)}a^d P_{\boldsymbol k}(X).\tag{1}
$$
对固定的 $m$ 和每个 $X$ 的取值，给定后是独立方差 $1-a$ 的平移正态，密度比平方可积。$E[h_{2j}(Z_i)\mid X]=a^j h_{2j}(X_i)$ 由生成函数得到，故条件展开成立。

我们将证明 (1) 可在概率意义下一致按次数截断。准确地，$m\to\infty$，对任意 $\epsilon>0$，
$$
\lim_{J\to\infty}\limsup_{m\to\infty}
P\left(\sum_{d>J}|b_{\boldsymbol k}^{(m)}a^d P_{\boldsymbol k}(X)|>\epsilon\right)=0,\tag{2}
$$
这里及以下按 $d>J$ 求和表示遍历相应全部分拆。这个结论还不保证尾部的期望很小。

## 2　经验二阶矩的算子上界

固定 $a<q<1$，令
$$
V_i=(q^j h_{2j}(X_i))_{j\ge1},\qquad
\bar V=m^{-1}\sum_i V_i,\qquad
M=m^{-1}\sum_i V_i V_i^\top .
$$
在平方可和的序列空间中，有
$$
\sqrt m\,\|\bar V\|=O_P(1),\qquad
\|M-\operatorname{diag}(q^{2j})\|_{\rm op}\to0\quad\text{依概率}.\tag{3}
$$
第一式因 $E m\|\bar V\|^2=\sum_{j\ge1}q^{2j}m^{-1}\sum_{i,l}S_{il}^{2j}\le D^2\sum_j q^{2j}$。对每个固定有限阶的主子阵，$M$ 各元素依概率趋于相应期望。事实上对于任一固定中心化的偶多项式 $f$，
$$
|\operatorname{Cov}(f(X_i),f(X_l))|\le S_{il}^2 E f(N_1)^2
$$
由单变量正交展开即得，故平均的方差是 $O_f(1/m)$。对余下部分，右下方尾块迹的均值是 $\sum_{j>J}q^{2j}$，整个算子的迹均值有界。由于 $M\ge0$，非对角矩形块的算子范数至多为两个对角块迹之积的平方根。先取有限主块再让 $J\to\infty$ 得 (3)。

## 3　同时控制所有分拆

给定 $\eta>0$，存在 $H$ 使充分大的 $m$ 下以概率至少 $1-\eta$ 有
$$
\sqrt m\,\|\bar V\|\le H,\qquad \|M\|_{\rm op}\le 1-\gamma,\qquad
\gamma=(1-q^2)/2>0.
$$
在此事件上，对任意有限支撑的复向量 $(z_0,z)$，$|z_0|^2+\|z\|^2=1$，
$$
\begin{aligned}
\left|\prod_i(z_0+z^\top V_i)\right|
&\le \left(m^{-1}\sum_i |z_0+z^\top V_i|^2\right)^{m/2}\\
&\le \left(1-\gamma\|z\|^2+2H\|z\|/\sqrt m\right)^{m/2}
\le e^{H^2/(2\gamma)}.
\end{aligned}
$$
取 $k_0=m-k,\ |z_j|=\sqrt{k_j/m}$，Cauchy 取系数并使用 [107 第 2 节](107-spectrum-audit.md) 的阶乘因子得
$$
q^d|P_{\boldsymbol k}(X)|\le
\exp(H^2/(2\gamma)+C\sqrt d\log(2+d)).
$$
因为 $a/q<1$，结合第 1 节的 $b_{\boldsymbol k}^{(m)}$ 界和分拆计数即得 (2)。关键是该事件同时控制全部 $d$，没有对无穷多个坏事件逐项付出概率。

## 4　固定次数的联合极限

沿任意 $m\to\infty$ 的序列，可先取子列使
$$
\sigma_j^{(m)}=m^{-1}\sum_{i\ne l} S_{il}^{2j}\ \to\ \sigma_j\in[0,D^2],\qquad
b_{\boldsymbol k}^{(m)}\to b_{\boldsymbol k}
$$
对每个固定 $j$ 和分拆同时成立。有限个
$$
T_j=m^{-1/2}\sum_i h_{2j}(X_i)
$$
联合趋于独立的 $T_j^\infty\sim N(0,1+\sigma_j)$。以下验证这个中心极限定理以免额外假设相关图稀疏。

对任意有限个坐标的光滑有界函数 $F$，取有界一阶导数。用高斯分部积分和 $x h_{n-1}(x)-h'_{n-1}(x)=\sqrt n h_n(x)$，
$$
E[T_j F(T)]=\sum_l E[\Gamma_{jl}\partial_l F(T)],\qquad
\Gamma_{jl}=\frac1m\sqrt{\frac lj}\sum_{i,h} S_{ih}h_{2j-1}(X_i)h_{2l-1}(X_h).
$$
有 $E\Gamma_{jl}=\mathbf1_{j=l}(1+\sigma_j^{(m)})$。还需 $\operatorname{Var}\Gamma_{jl}=o(1)$。对固定 $j,l$ 写 $U_i=h_{2j-1}(X_i),\ W_i=h_{2l-1}(X_i)$，撇号表示逐坐标多项式导数。高斯 Poincaré 界给出
$$
\operatorname{Var}\Gamma_{jl}
\le D E\|\nabla_X\Gamma_{jl}\|^2
\le \frac{C_{j,l,D}}{m^2}
E\big[\max_i |U'_i|^2\,\|W\|^2+\max_h|W'_h|^2\,\|U\|^2\big]
=O_{j,l,D}(m^{-1/2}).
$$
最后一步用 $E\max |U'_i|^4\le C_j m$ 和 $E\|W\|^4\le C_l m^2$ 后 Cauchy。这里所需的 Poincaré 界对多项式直接将 $X=S^{1/2}N'$ 写成独立正态的线性像，独立正态正交多项式中每个非常数单项对梯度平方积分的贡献是方差贡献乘总次数，再用链式法则。对固定实向量 $u$，取 $F(T)=e^{is u^\top T}$，特征函数沿 $0\le s\le1$ 的导数为 $-s\sum_j u_j^2(1+\sigma_j^{(m)})$ 乘原函数加一致的 $o(1)$，初值为 1。积分即得所述联合收敛。

最后取固定 $J$，考虑多项式
$$
\prod_{i=1}^m\left(1+m^{-1/2}\sum_{j=1}^J z_j h_{2j}(X_i)\right).
$$
其形式对数的一次项为 $\sum z_j T_j$，二次项由第 2 节同一方差论证趋于 $-\sum z_j^2/2$。每个固定的 $p\ge3$ 次系数为 $O_{P,J,p}(m^{1-p/2})$，因为单点所有固定阶矩有界。按任意有限次数取回指数，只需有限次代数运算。比较 $z_1^{k_1}\cdots z_J^{k_J}$ 的系数，左侧归一化因子 $\sqrt{N_{\boldsymbol k}}m^{-k/2}\to1/\sqrt{\prod_j k_j!}$。因此有限个分拆联合满足
$$
P_{\boldsymbol k}(X)\ \Longrightarrow\ \prod_{j\ge1}h_{k_j}(T_j^\infty).\tag{4}
$$
注意这里右侧的次数是 $k_j$，不再是 $2j$。$T_j^\infty$ 的方差也未强制改成 1。

## 5　只向需要的方向传递期望

写 $T_j^\infty=Y_j+\sqrt{\sigma_j}\xi_j$，其中 $Y_j,\xi_j$ 全部为独立标准正态。沿第 4 节的子列，
$$
Y_m(X)\ \Longrightarrow\
Y_\infty=\sum_{\boldsymbol k}
 b_{\boldsymbol k}a^d\prod_j h_{k_j}(Y_j+\sqrt{\sigma_j}\xi_j).
$$
事实上 (2) 与 (4) 已经给出按有限截断的逼近。对极限级数，固定 $\xi$，令 $v_j=\sqrt{\sigma_j}\xi_j$。给定 $v$ 后
$$
\|h_n(Y+v_j)\|_{L^2(Y)}
\le\sum_{l=0}^n\frac{\sqrt{n!/(n-l)!}}{l!}|v_j|^l
\le e^{\sqrt n|v_j|}.
$$
这是 Hermite 多项式的平移公式与三角不等式。几乎必然存在 $C_\xi<\infty$ 使 $|v_j|\le C_\xi\sqrt{\log(2+j)}$ 对全部 $j$ 成立，由正态尾界与求和得到。因此
$$
\sum_{j:k_j>0}\sqrt{k_j}|v_j|
\le\sqrt d\left(\sum_{j\le d} v_j^2/j\right)^{1/2}
\le C'_\xi\sqrt d\log(2+d).
$$
用 $a<1$ 即知给定几乎每个 $\xi$ 后，极限级数的各项 $L^2(Y)$ 范数可和，故也绝对收敛几乎处处。结合有限截断的联合收敛和 (2) 得所述分布收敛，例如先对有界 Lipschitz 检验函数分开截断与余项。

因 $Y_m(X)\ge0$，$Y_\infty\ge0$ 几乎处处，且
$$
\liminf_m\frac{1-F_R(\alpha)}{\delta}
\ge E Y_\infty
=E_\xi\sum_{\boldsymbol k} b_{\boldsymbol k}
 \prod_j\frac{(\sqrt{\tau_j}\xi_j)^{k_j}}{\sqrt{k_j!}},
\qquad \tau_j=a^{2j}\sigma_j
=\lim_m\frac1m\sum_{i\ne l}R_{il}^{2j} .\tag{5}
$$
不等号先对 $Y_m\wedge M$ 使用分布收敛再令 $M\to\infty$。等式先给定 $\xi$，用上面的条件绝对可积性与 $E h_n(Y+v)=v^n/\sqrt{n!}$，最后对非负的条件期望积分。**没有断言对 $\xi$ 平均后级数仍逐项绝对可积**，也没有将左侧的下极限换成等号。

下一篇 [120](120-real-mixture.md) 在有限网格、有限半径下直接比较右侧的平均。其目标是让 $\tau_1$ 即便超过 1 也能处理。
