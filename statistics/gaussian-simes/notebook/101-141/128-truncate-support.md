# 128　舍弃大支撑时的单侧误差，允许任意固定有界谱

2026-12-13。证明草稿。使用 [124](124-physical-projection.md)、[126](126-exceptional-rows.md)、[127](127-fixed-outsiders.md)。固定 $0<\ell<1<L<\infty$，$\ell I\preceq R\preceq L I$。取任意固定 $P_0,D_0>0$，令
$$
m\to\infty,\quad w=\alpha/(m\delta^2)\to0,\quad
w\ge m^{-(P_0+1)},\qquad \delta=1-\alpha.
$$
证明存在只依赖上述固定参数的支撑截点 $K\ge4$，使
$$
\boxed{\quad
\alpha-F_R\ge\sum_{1\le |I|<K}D_I-C\delta w^{D_0}.
\quad}\tag{1}
$$
$D_I$ 是 124 式 (1) 的有符号贡献。这里仅给单侧误差。关键是对极端条件事件上的原始接受概率只使用非负性，对被保留的有限支撑项则须另作双侧控制。

## 1　条件于一批相关标准正态

用 126 的 $a<q<b<1$ 和 $Z_i=\sqrt a X_i+\sqrt{1-a}N_i$。在固定 $X$ 下，各 p 值独立，分布记为 $Q_i$，均匀测度记为 $U$，写 $\nu_i=Q_i-U$。对给定标签子集 $I$ 记
$$
d_I(X)=\int_A \prod_{i\in I}\nu_i(dp_i)\prod_{i\notin I}U(dp_i).
$$
因总变差 $\|\nu_i\|\le2$，对固定 $m$ 操作都是有限的，且 $E d_I=D_I$，$d_\varnothing=\delta$。给定 $X$ 后用 126 的异常集合，以下记为 $E_X$，大小 $h$，其余标签集 $G$ 大小为 $n=m-h$。集合会随 $X$ 改变，必须在最终补回有限支撑项时消除此依赖。

先固定异常点 p 值为 $\boldsymbol p$，普通点上取全部恰用 $k$ 个 $\nu_i$ 的贡献之和，记为 $H_k(X;\boldsymbol p)$。在普通位置的独立均匀基中，该和精确等于
$$
H_k(X;\boldsymbol p)=\sum_{\boldsymbol k:\,\sum k_j=k}
 b_{\boldsymbol k}(\boldsymbol p)\,a^d\,P_{\boldsymbol k,n}(X_G).
\tag{2}
$$
事实上固定 $X$ 后，$Q_i$ 的密度比平方可积（一维条件方差 $1-a<1$，折叠取条件平均不增范数）。它的非零次数系数是 $a^j h_{2j}(X_i)$，改用 $\nu_i$ 仅消去常数项。对全部 $k$ 个标签的选择求和，再按排列归组，得到 (2)。$k=0$ 时仅留下常数项。没有假设给定异常集合以后 $X_G$ 还服从原来的边际高斯模型。

## 2　两个事件及参数顺序

记 $\mathcal C,T$ 为 126 第 3、2 节的基础事件及均值范数。取固定整数 $J$ 和 $B>0$ 足够大，定义
$$
\mathcal E=\mathcal C\cap\{h\le J\}\cap\{T\le B\sqrt{\log(1/w)}\}.
$$
由 126 式 (1)、(2)，可先选 $J,B$ 使
$$
P(\mathcal E^c)\le C w^{2D_0+2}.\tag{3}
$$
具体地 $P(\mathcal C^c)$ 小于任意固定负幂的 $m$，$P(h>J)\le C m^{-c(J+1)}$，取 $c(J+1)>(P_0+1)(2D_0+2)$ 即可。又 $\log(1/w)\le(P_0+1)\log m$，故 $B\sqrt{\log(1/w)}< m^\epsilon$ 对充分大 $m$ 成立，可用 126 的平方指数段。后面选的支撑截点 $K$ 可以大于 $J$。式 (3) 的选取不依赖 $K$。

## 3　好事件上按普通位置截断

在 $\mathcal E$ 上，由 126 式 (3)，
$$
a^d|P_{\boldsymbol k,n}(X_G)|
\le (a/q)^d e^{C\sqrt d\log(2+d)}\, w^{-C B^2}.
$$
记 $B_1$ 为一个固定的指数，使 $w^{-CB^2}\le w^{-B_1}$。取 $s\in(a/q,1)$ 固定，$\beta=e(s)>0$。按 127 式 (2)，当 $k_0\le k\le w^{-\beta/16}$ 时，控制 (2) 中 $b_{\boldsymbol k}$ 的因子
$$
(C_{J,s} k)^{2k}w^{k\beta/2}\le w^{k\beta/4}.
$$
选固定 $k_0\ge4$ 使 $k_0\beta/4\ge D_0+B_1+1$。因 $a/(qs)<1$，乘回 126 的界再按全部分拆求和，得到这些项之和至多 $C\delta w^{D_0}$。当 $k>w^{-\beta/16}$，用 127 式 (1) 和 $h\le J$，再用 $d\ge k$ 和 $a/q<1$ 得同样上界。故
$$
\sup_{\boldsymbol p}\sum_{k\ge k_0}|H_k(X;\boldsymbol p)|
\le C\delta w^{D_0}\quad(X\in\mathcal E).
$$

令 $K=k_0+J$。原来所有支撑大小至少 $K$ 的项，按其中异常标签子集 $E'\subseteq E_X$ 分组后，普通位置至少有 $K-|E'|\ge k_0$ 个。对这组按 $E'$ 中的 $\nu_i$ 和其余异常标签的 $U$ 积分，总变差合计至多 $\sum_{E'}2^{|E'|}=3^h\le3^J$。因此
$$
\left|P(A\mid X)-\sum_{|I|<K}d_I(X)\right|\le C\delta w^{D_0}
\qquad(X\in\mathcal E).\tag{4}
$$

## 4　好事件之外补回有限支撑

在 $\mathcal C$ 上先只用 $h\le m/4$，不要求 $h\le J$。对固定 $0\le k<K$，由 126 式 (3) 的第二种选择及 127 式 (1)，按 $d$ 的指数衰减给出
$$
\sup_{\boldsymbol p}|H_k(X;\boldsymbol p)|
\le C_K (1+h)\delta\,e^{C_K T}.
$$
即使 $k=0$ 也成立。每个异常子集 $E'$ 的积分代价为 $2^{|E'|}$，此时只需 $|E'|<K$，所以
$$
\left|\sum_{|I|<K}d_I(X)\right|
\le C_K (1+h)^{K+1}\delta e^{C_K T}\qquad(X\in\mathcal C).
$$
由 126 式 (1)、(2)，除去 $\delta$ 后右边有一致二阶矩上界。先用 Cauchy 控制 $(1+h)^{2K+2}e^{2C_KT}$ 的均值，分别用 $h$ 的固定高阶矩及 $T$ 的固定线性指数矩。再按 (3) 得
$$
E\left[\mathbf1_{\mathcal C\setminus\mathcal E}
\left|\sum_{|I|<K}d_I(X)\right|\right]\le C_K\delta w^{D_0+1}.
$$
对 $\mathcal C^c$ 直接用 $\sum_{|I|<K}2^{|I|}\le C_K m^K$。其概率比任意固定负幂小，且 $\delta\ge c/\sqrt m,\ w\ge m^{-(P_0+1)}$，故贡献为 $o(\delta w^{D_0})$。这里使用的是有限支撑的**和**的矩，不能在 $\mathcal C\setminus\mathcal E$ 上也粗略乘 $m^K$，否则选择 $J$ 时就会出现循环依赖。

最后
$$
P(A)\ge E[\mathbf1_{\mathcal E}P(A\mid X)]
\ge E\sum_{|I|<K}d_I(X)-C\delta w^{D_0}.
$$
用固定全部标签的 $E d_I=D_I$，去掉空集的 $\delta$ 即得 (1)。异常标签是按条件变量选的，最终无条件求和时没有留下任何这种选择。
