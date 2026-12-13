# 139　不限制秩与最大特征值的弱相关结果，以及误报概率的首项

2026-12-13。**局部证明草稿，未经独立审查或形式验证。** 与 [137](137-weaker-projection.md) 的路线独立。主要依赖 [138](138-low-rank-cutoff.md)、[105 第 2 节](105-independent-pair.md)、[107 第 1 节](107-spectrum-audit.md) 和独立时的圆周公式。这一路线不需要 119 至 137 的条件展开。

## 1　两个结论

固定任意 $0<a<1$。设 $0<\alpha\le a$，$R$ 是 $m$ 维任意半正定相关阵，$Z\sim N(0,R),\ p_i=2\Phi(-|Z_i|)$，
$$
F_R=P\{\exists k:p_{(k)}\le k\alpha/m\},\qquad
t=\alpha/m,\quad \Lambda=\log(1/t),\quad
S_2=\sum_{i<j} R_{ij}^2,\quad r=\max_{i<j}|R_{ij}|.
$$

**首项。** 对任意 $m\to\infty,\ 0<\alpha\le a,\ S_2>0$ 且 $r\Lambda^2\to0$ 的序列，
$$
\boxed{\quad
\alpha-F_R=(4 B(\alpha)+o(1))\,t^2\Lambda S_2 .
\quad}\tag{1}
$$
$B$ 在 $[0,a]$ 连续且有严格正下界，见第 2 节。最大特征值可随维数发散，零特征值个数也无上限。

**精确不等式。** 存在仅依赖 $a$ 的 $c_a,c'_a>0$ 和 $M_a<\infty$，对所有 $m\ge M_a$ 有
$$
\boxed{\quad
r\le\frac{c_a}{(\log m)^2}
\quad\Longrightarrow\quad
\alpha-F_R\ge c'_a (\alpha/m)^2 S_2,\quad 0<\alpha\le a.
\quad}\tag{2}
$$
此处相关条件中没有 $\alpha$。门槛和常数尚未数值化。不能令 $a=1$，也未处理一般强相关。

## 2　只有一对相关时的二次系数

固定一对，记这对的相关为 $\rho$，其余项独立。二元接受增量中 $\rho^2$ 的系数记为 $b_m(\alpha)$。取其余 $m-2$ 个独立均匀点，沿用 105 的 $U=Q_t,\ W=Q_{2t}$，令 $L=W/t,\ A=U/t$。这里 $A$ 是整数，不表示接受事件。由 [107 式 (1)](107-spectrum-audit.md)，只留该对相关时的增量精确为
$$
2t E\left[C_\rho(U,W)/U-C_\rho(W,W)/W\right],
$$
$C_\rho$ 是两个双侧 p 值的联合分布函数。在零相关处，该函数的二次项为 $\rho^2 H(u)H(v)$，其中
$$
H(u)=\int_0^u h_2(\Phi^{-1}(1-p/2))\,dp
=\sqrt 2\, z_u\phi(z_u),\quad z_u=\Phi^{-1}(1-u/2).
$$
可将二元高斯密度比在零点展开，二次系数为 $(x^2-1)(y^2-1)/2$，再积分。邻域内各固定阶导数由可积的高斯包络控制。令 $g(u)=H(u)/u$，则
$$
b_m(\alpha)=2t^2 E\big[L\, g(Lt)\{g(At)-g(Lt)\}\big].
\tag{3}
$$

记 $s=\log(1/u)$，$M(z)=\phi(z)/\bar\Phi(z)$ 为逆 Mills 比。对 $u<1$，
$$
g(u)=z_u M(z_u)/\sqrt 2,\qquad
\frac{d}{ds}g(e^{-s})=
[1+z_u(M(z_u)-z_u)]/\sqrt 2 .
$$
因为 $dz_u/ds=1/M(z_u)$。当 $z>0$，由尾积分分部积分有 $z<M(z)<z+1/z$，再分部积分一次得 $M(z)=z+1/z+O(z^{-3})$。具体地 $\bar\Phi(z)=\phi(z)(z^{-1}-z^{-3})+3\int_z^\infty\phi(x)x^{-4}dx$，末项为 $O(\phi(z)z^{-5})$。所以导数介于 $1/\sqrt2$ 与 $\sqrt2$ 之间且趋于 $\sqrt2$，并有 $g(1)=0$。于是固定整数 $l\ge2,\ 1\le j<l$ 时
$$
g(lt)/\Lambda\longrightarrow\sqrt2,\qquad
g(jt)-g(lt)\longrightarrow\sqrt2\log(l/j).
$$
(3) 中括号内的乘积连同 $L$ 除以 $\Lambda$，一致至多 $2L\log L$，并且非负。

由 [105 式 (2)、(3)](105-independent-pair.md)，对固定 $l$，$P(L=l)$ 与下式 $\pi_\alpha(l)$ 的差在 $0<\alpha\le a$ 上一致趋零，给定 $L=l$ 后 $A=j$ 的概率精确为 $q_l(j)$，
$$
\pi_\alpha(l)=(1-\alpha)e^{-\alpha l}
\frac{(\alpha l)^{l-2}}{(l-2)!},\quad
q_l(j)=\binom{l-2}{j-1}
\left(\frac jl\right)^{j-1}
\left(1-\frac jl\right)^{l-1-j}\frac1{l-j}.
$$
第一式由有限二项式概率趋于泊松概率得到，直接展开 $(1-\alpha l/m)^{m-l-1}$ 也可。取 $\alpha=0$ 时约定 $\pi_0(2)=1$，其余为零。若 $L=l$，至少有 $l-2$ 个外部点不超过 $lt$。对二项计数用参数 $\theta>0$ 使 $\theta-a(e^\theta-1)>0$，可得 $P(L=l)\le C_a e^{-c_a l}$，其极限也同样。故 $\sum_l\pi_\alpha(l)=1$，且
$$
B(\alpha)=\sum_{l=2}^\infty \pi_\alpha(l)\,
 l\sum_{j=1}^{l-1}q_l(j)\log(l/j),\qquad
\frac{b_m(\alpha)}{t^2\Lambda}=4B(\alpha)+o(1)
\tag{4}
$$
对所有 $0<\alpha\le a$ 一致成立。验证一致性只要先按指数尾界去掉大 $l$，再对固定有限个 $l,j$ 使用上面的导数极限。$B$ 连续，$l=2$ 一项已给出下界 $2(1-a)e^{-2a}\log2$。

## 3　极近独立时不损失 $S_2$

若 $0<S_2<t^8$，可直接估计整个密度的三次以上余项。令 $D=R-I$，$\|D\|_F^2=2S_2$。复参数 $z$ 满足 $|z|=1/(2\sqrt{2S_2})$ 时，$I+z D$ 处的高斯密度比 $W_z$ 在独立标准正态下满足
$$
E_I|W_z|^2=\prod_i(1-|z|^2\lambda_i^2)^{-1/2}\le C,
$$
$\lambda_i$ 为 $D$ 的特征值。正交对角化后每个实轴上的二次指数积分得到该乘积，因 $\sum |z|^2\lambda_i^2=1/4$ 有统一界。积分解析性可用稍大的圆内的可积包络。接受事件的积分为偶坐标事件的概率延拓。按翻号不变性，一次项为零，二次项只可能重复命中同一条边，系数恰为 $b_m S_2$。由 Cauchy 系数界后三次以上在 $z=1$ 的总和至多 $C S_2^{3/2}=o(S_2 t^2\Lambda)$。这里没有假设 $S_2$ 有任何正下界，也没有要求 $r\Lambda^2\to0$。

## 4　合计三元及以上支撑

现在设 $r\Lambda^2\to0$ 且 $S_2\ge t^8$。用 [138 式 (4)](138-low-rank-cutoff.md) 取 $N_0=14$，把二元项换成完整排名的贡献。对 $k=2$ 用该篇第 5 节二次以上的余项，得
$$
\left|\sum_{i<j}D_{\{i,j\}}(f)-b_m S_2\right|
\le C_a t^2\Lambda^4\sum_{i<j}|R_{ij}|^4
\le C_a t^2 S_2\Lambda^4 r^2=o(t^2 S_2\Lambda).
$$
对 $3\le k\le K$，记 $r_I$ 如 138。由 $r_I^k\le r^{k-2}\sum_{i<j\in I}R_{ij}^2$，每对被计入 $\binom{m-2}{k-2}$ 次，得到
$$
\begin{aligned}
\sum_{|I|=k}|D_I(f_{J_0})|
&\le (C_a k^2 t\Lambda)^k r^{k-2}
       \frac{m^{k-2}}{(k-2)!}S_2\\
&\le C'_a S_2 t^2\Lambda^2 k^4(C'_a k r\Lambda)^{k-2}.
\end{aligned}
$$
用 $(k-2)!\ge(k/e)^k/k^2$ 和 $(mt)^{k-2}\le1$。由于 $K=O_a(\log m)$，$K r\Lambda\to0$，从最后因子取出一次 $C'_a k r\Lambda$ 后，其余至多 $2^{-(k-3)}$。合计至多 $C''_a S_2 t^2 r\Lambda^3=o(S_2 t^2\Lambda)$。最后 $t^{14}=o(S_2 t^2\Lambda)$。由 (4) 得 (1)。

## 5　把相关条件中的水平去掉

为证明 (2)，若失败可令 $c_a=c'_a=1/j,\ M_a=j$ 取反例序列。因此 $r(\log m)^2\to0$，$S_2>0$，且 $(\alpha-F_R)/(t^2 S_2)$ 的上极限不超过零。若 $\alpha\ge m^{-10}$ 在无穷多个位置成立，则 $\Lambda\le11\log m$，在该子列用 (1) 排除。若 $S_2<t^8$ 则用第 3 节和 (4) 排除。只需考虑 $\alpha<m^{-10}$ 且 $S_2\ge t^8$。

这次取固定 $K=24$，$b=\alpha$，直接用完整排名的接受事件。所有至多 $K$ 个位置的联合命中概率至多 $(2\alpha^{9/10})^k$，由 138 式 (2) 取 $\varepsilon=1/20$，因为 $K r\to0$。在 138 式 (1) 用 $v=2\alpha^{9/10}$，$m\le\alpha^{-1/10}$，得到总截断误差 $O(\alpha^{(4/5)K})=o(t^{10})$，这里 $t\ge\alpha^{11/10}$。

对固定 $3\le k\le24$，在 $|z|=1/(20k r_I)$ 的圆上，138 式 (2) 可用。每个位置按 $[0,\alpha]$ 与其余一个符号合并，变差积分至多 $C\alpha^{9/10}$。同篇第 5 节零点阶数至少为 $k$，故
$$
\sum_{|I|=k}|D_I(f)|\le C_K \alpha^{9k/10}m^{k-2} S_2.
$$
圆半径最终大于 2，取回系数时用 $r_I^k\le\sum_{i<j\in I}R_{ij}^2$。上界除以 $t^2 S_2$ 至多 $C_K\alpha^{4k/5-2}\to0$。此处没有把 $\alpha$ 代入 $\log m$ 量级的估计。最后每对的实际接受增量至少 $c t^2 R_{ij}^2$，因 $r\le1/2$，用 [118 第 3 节](118-spectral-all-levels.md) 的单档积分即可。具体为 $U=t,W=2t$ 的概率 $\delta(1-2t)^{m-3}$ 有正常数下界，由 [109 第 2 节](109-separated-coefficients.md) 对该档的密度差估计得此结论。合计二元项再次矛盾。这证明 (2)。

## 6　5% 水平的例子

给 $m$ 个独立标准正态各自减去同一个样本均值，再分别除以 $\sqrt{1-1/m}$。此时总和恒等于零，$r=1/(m-1)$，$S_2=m/[2(m-1)]$。对固定 $\alpha=1/20$，(1) 给出
$$
\lim_{m\to\infty}\frac{m^2}{\log m}\big(0.05-F_R(0.05)\big)
=2(0.05)^2 B(0.05).
$$
[区间脚本](../checks/certify_weak_pair.py) 以 320 位实球运算和有理数条件概率核对右侧。由 [输出](../results/weak-pair-checks.txt)，该常数在
$$
(0.00734594991657543296752784199704,\
 0.00734594991657543296752784199705)
$$
之间。脚本按 $l=2,\ldots,68$ 求和，$l\ge4$ 有 $\pi_\alpha(l)\le(2e\alpha)^{l-2}\le(6\alpha)^{l-2}$，用 $(l-2)!\ge((l-2)/e)^{l-2}$。故剩余各项以 $l^2(6\alpha)^{l-2}$ 上界，再按从第 69 项起的最大连续比求几何和。该区间只认证级数常数。首项公式来自上述推导，不能凭区间运算确定任何给定有限 $m$ 的实际误报概率。
