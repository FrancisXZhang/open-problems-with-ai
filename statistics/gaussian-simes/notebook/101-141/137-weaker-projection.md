# 137　约束只需分散到超过对数尺度，正交补上有固定谱下界

2026-12-13。**局部证明草稿。** 本篇放宽 [135](135-flat-kernel.md) 的投影对角条件，依赖 [136](136-ridge.md)。尚未独立审查或形式验证。一般有限维和任意谱的猜想仍未解决。

## 1　结论

固定 $0<\ell<1<L<\infty$ 及正整数 $h$。存在 $c_0,c_1>0,\ M<\infty$，只依赖 $\ell,L,h$，使对所有 $m\ge M$，当相关阵 $R$ 和正交投影 $P$ 满足
$$
\ell (I-P)\preceq R\preceq L I,\qquad
\operatorname{rank}P\le h,\qquad
\omega=\max_i P_{ii}\le c_0/\log m
\tag{1}
$$
时，对所有 $0<\alpha<1$，
$$
\boxed{\quad
\alpha-F_R(\alpha)\ge
c_1\left(\frac1m\sum_{i<j} R_{ij}^2\right)
\frac{\alpha^2(1-\alpha)}{1+m(1-\alpha)^2}.
\quad}\tag{2}
$$
$F_R$ 为等权双侧高斯 Simes 拒绝概率。这里的 $\log$ 为自然对数。$c_0$ 和项数门槛均未数值化。

例如令 $n=\lceil(\log m)^2\rceil$，仅将前 $n$ 个独立标准正态减去它们的组内均值，再除以 $\sqrt{1-1/n}$，剩余 $m-n$ 项独立且不变。取 $P$ 为前 $n$ 项的常数方向的正交投影，则 $\omega=1/n$，任意大 $m$ 时 $m\omega$ 无界，[135](135-flat-kernel.md) 的投影要求不再满足。现在有 $\omega\log m\to0$，结论仍覆盖全部水平。一般模型无需分成独立组，谱条件必须保留。集中在固定几个标签上的精确约束尚未由本篇处理。

## 2　只需检查一类序列

若结论失败，则对每个 $j$ 取 $M=j,\ c_0=c_1=1/j$，得到 $m\to\infty$、$\omega\log m\to0$、$\mu>0$ 且
$$
\limsup\frac{\alpha-F_R}{\mu\alpha^2\delta/(1+m\delta^2)}\le0,
\qquad\delta=1-\alpha,\quad \mu=m^{-1}\sum_{i<j}R_{ij}^2 .
$$
独立时是等号。抽子列固定投影秩，秩零用 [129](129-bounded-spectrum.md)。以下把固定正秩记为 $h$。若 $\|R-I\|_{\rm op}\le1/2$ 在无穷子列成立，用 [118](118-spectral-all-levels.md)，故可设 $\mu\ge1/(8m)$。

下文只以 $\omega\log m\to0$ 为假设，逐步替换 [131](131-projected-noise.md) 至 [135](135-flat-kernel.md) 使用 $P_{ii}\le B^2/m$ 的步骤。写 $P=UU^\top$，$r_i^\top$ 是 $U$ 的行，令 $\pi_i=P_{ii}=\|r_i\|^2$。于是 $\sum\pi_i=h$。取与 131 相同的 $c,a,\gamma,Q,S,S_0,s_i,X,W$ 和频率 $y$，$b_i=r_i^\top y,\ \rho=\|y\|$，有
$$
0\le s_i-1\le C\pi_i,\qquad
\sum_i b_i^2=\rho^2,\qquad b_i^2\le\pi_i\rho^2 .
$$
以下常数只依赖固定参数或文中明确预先固定的截点。球 $\rho\le T_0\sqrt{\log m}$ 上 $\max_i |b_i|\to0$ 对每个固定 $T_0$ 成立。

## 3　傅里叶积分尾部

[131](131-projected-noise.md) 第 2 节中需要剔除 $|X_i|>M_0$ 的位置。现在只要求
$$
\sum_i\pi_i\mathbf1_{\{|X_i|>M_0\}}\le1/4.
$$
对充分大的固定 $M_0$，例外概率至多 $e^{-c'/\omega}$。证明如下。边际方差有界，取 $M_0$ 使各位置的尾概率均至多 $p$，对任意预定小 $p>0$ 均可做到。标准化后的 $W$ 有固定谱上界 $D$。由 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积界，
$$
E\exp\left(\sum_i\frac{\pi_i}{\omega}\mathbf1_{\{|X_i|>M_0\}}\right)
\le\exp\left(\frac pD\sum_i(e^{D\pi_i/\omega}-1)\right)
\le \exp\left(\frac{p(e^D-1)h}{D\omega}\right).
$$
先选 $p$ 使分子系数小于 $1/8$，再用指数 Markov 界。对任意固定幂 $N$ 有 $e^{-c'/\omega}=o(m^{-N})$。

对每个单位方向，去掉上述位置和一个指定标签后的投影平方和至少 $1/2$。于是 131 式 (5) 中的 $\min(\rho^2,m)$ 改为 $\min(\rho^2,1/\omega)$，坏集概率用刚才的新界。积分到 $m^4$ 时仍压住任意固定幂体积。$\rho>m^4$ 时，去掉指定标签后至少 $c'/\omega$ 个位置有 $|b_i|\ge\rho/(2\sqrt m)$，足以选出任意固定个数。131 式 (3) 及反演仍成立。对固定 $K$，$\|P_{II}\|\le K\omega\to0$，有限支撑尾积分只须将 $e^{KB^2\rho^2/(2m)}$ 换成 $e^{K\omega\rho^2/2}$，最终仍至多 $e^{\rho^2/4}$。故 131 式 (6) 也成立。

## 4　频率球内的一致估计

[132 式 (1)](132-complex-features.md) 的包络继续成立，因为证明只要求 $\max_i(s_i-1)\to0$，以便在 $b/(1+b)$ 和 $\nu$ 间保留正间隔。沿用 $V(x),D(x)$，把 132 式 (2) 换成
$$
\begin{aligned}
\|V_i(y)-V(W_i)\|&\le C(\pi_i+|b_i|)D(W_i),\\
\|V_i(y)-V(W_i)-i_{\rm c}\gamma b_i V'(W_i)\|
&\le C(\pi_i+b_i^2)D(W_i).
\end{aligned}\tag{3}
$$
导数版本同样按第一行。异常标签 $E$ 和普通标签 $G$ 的定义保持不变，$D(W_i)\le m^{1/2-\epsilon}$ 在普通标签上成立。故各普通行变化的范数平方平均至多 $C m^{-2\epsilon}(h+\rho^2)$。由未移动时的二阶矩界及 Cauchy，(132.4) 第一行仍成立。第二行的 Taylor 余项除以 $\sqrt m$ 后至多 $C m^{-\epsilon}(h+\rho^2)$。线性项的逐个坐标集中，改用门槛 $(j+1)m^{1/2-\epsilon/2}$。乘 $U_{ik}$ 后有界项的模至多 $C m^{1/2-\epsilon}$，方差和至多常数，故 Bernstein 指数至少 $c'(j+1)m^{\epsilon/2}$，可取 $\epsilon<1/4$。乘回衰减并求和，线性项除以 $\sqrt m$ 后至多 $C\rho m^{-\epsilon/2}$，失败概率仍比任意固定负幂小。因此 [132 式 (5)](132-complex-features.md) 全部保留，常数不依赖 $T_0$。

固定分拆的极限中，$S$ 的非对角乘 $a$ 后与 $R$ 的差是 $cP$ 的非对角，二阶范数有界。各行标准化改动相对比例至多 $C\omega=o(1)$，所以总差的二阶范数为 $o(\sqrt m)$，足以得到原来的固定幂极限。形式对数的一次、二次及以上系数分别由刚才的均值变化、平方平均变化和统一的单点多项式矩控制。于是 132 第 3 节关于 $\mu$ 正极限的结论也成立。此处没有给 $R$ 加独立噪声。

## 5　小相关情形的条件估计

仅本节暂取 $\widetilde R=(1-m^{-24})R+m^{-24}I$。它仍满足谱条件，前两节的傅里叶论证均适用。由 [136 第 3 节](136-ridge.md) 得到 [133 式 (1)](133-singular-centering.md) 的分解。沿用 133 第 2 节 $D_i^0,D^0,H_0,w_i$ 等记号。令
$$
J_i=E_x e^{\nu w_i^2},\qquad
J^+=m^{-1}\sum_i(J_i-C_0)_+,\qquad
J_\pi=m^{-1}\sum_i\pi_i J_i .
$$
由 133 式 (2) 的逐行论证，$\|J^+\|_{1+\lambda}\le C\mu$，$E J_\pi=C_0 h/m$，且
$$
J_\pi\le C_0 h/m+\omega J^+.
$$
注意这里限制的是各行正部之和。用 (3) 替换 133 式 (3) 得到
$$
\bar D(y)\le C(D^0+(1+\rho^2)J_\pi),\qquad
H(y)\le H_0+C\rho\sqrt{D^0}+C(1+\rho^2)\sqrt{h J_\pi}.
$$
后一式用 $\sum_i\pi_i\sqrt{J_i}\le\sqrt{h m J_\pi}$。由 $1/m\le8\mu$，133 式 (4) 仍成立。好事件改为 $\{D^0\le\eta,\ H_0\le1,\ J^+\le1\}$，例外概率仍至多 $C_\eta\mu^{1+\lambda}$。由于 $(1+\rho^2)(1/m+\omega)=o(1)$ 在球上一致成立，$\bar D$ 可按需要变小，且
$$
H(y)^2\le C+C\eta\rho^2+o(1)(1+\rho^2).
$$
先选 $\eta$ 小再取 $m$ 大，就有 133 式 (5) 的同一个可积上界。

133 第 4 节的实参数插值中，边际方差偏差至多 $C\pi_i$。单项的均值界改为 $(C\pi_i)^j$，生成函数中的各位置均值误差之和至多 $C\sqrt{k/m}\sum_i\pi_i$，有界，故该篇式 (6) 仍成立。[134 第 2 节](134-singular-small.md) 的单位置全 $X$ 平均，现用
$$
m^{-1/2}\sum_i(\gamma^2\pi_i)^d
\le m^{-1/2}h\gamma^2(\gamma^2\omega)^{d-1}.
$$
乘上球外根概率及该篇的次数因子后仍可求和。给定 $Y$ 后的实高斯协方差上界改为 $c+(5/4)a(1+C\omega)<2$。134 余下的推导完全保留，缩放矩阵的下界只需 $1/m\le C\widetilde\mu$。最后用 [136 式 (1)、(2)](136-ridge.md) 同时比较真实余量和二元项，误差 $O(\delta m^{-7})$ 可吸收。因此 134 式 (1) 对原始 $R$ 也成立。

## 6　合并全部水平

第 4、5 节按 134 第 4 节排除 $m\delta^2$ 有界的子列。余下 $w=\alpha/(m\delta^2)\to0$ 时，[135 第 2 节](135-flat-kernel.md) 所需的固定支撑谱下界由 $K\omega\to0$ 得到。极小水平和 $\mu\le w^A$ 的处理不变。135 第 3 节改用本篇第 3、4 节的傅里叶和系数界。对每个异常标签的差测度总变差，球上仍有 $1+e^{\omega\rho^2/2}\le3$。固定 $K$ 后再选频率截点，原来的所有误差量级成立。故余下序列均与反证矛盾，得到 (2)。

**限制。** 若坏方向数无上界，第 3 节的体积、异常行的权重和第 5 节的迹代价都可能不再受控。若某个坏方向长期集中在固定坐标上，本篇也不适用。即便对固定秩的约束满足 (1)，仍然需要 $m\ge M$。这是一个范围更广的局部草稿。
