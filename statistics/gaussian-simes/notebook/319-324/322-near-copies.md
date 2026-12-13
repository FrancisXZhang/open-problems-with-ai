# 322　组数增长、组内相关趋近 1 的奇异例子

2026-12-13。局部证明草稿，待独立复核。先给 [321](321-dispersed.md) 的一个显式例子，再对一类模型说明如何从固定区间接到任意小的正水平。第 1 节不依赖后两节。

## 1　有限参数，整个 5% 至 25% 区间

取 $g\ge3$ 个等大组，$u_1,\ldots,u_g$ 为 $\mathbb R^{g-1}$ 中正单纯形的单位顶点。不同顶点内积 $-1/(g-1)$，$\sum_\ell u_\ell u_\ell^\top=gI/(g-1)$，可用 $\mathbb R^g$ 中的坐标向量减去重心再归一化得到。每组有 $n$ 对，取
$$
 Z_{\ell j,\pm}=b\langle u_\ell,Y\rangle\pm\sqrt{1-b^2}\,N_{\ell j},
 \qquad m=2gn ,
$$
其中 $Y$ 为标准正态向量，$N_{\ell j}$ 为相互独立、独立于 $Y$ 的标准正态。取等权。不同组相关为 $-b^2/(g-1)$，同组不同对相关为 $b^2$，同一对内相关为 $2b^2-1$。秩至多为 $g-1+gn<m$。

令 $3/4\le b<1$。依 [321](321-dispersed.md) 的记号，
$$
 w=1/g,\qquad\beta_i=w,\qquad \xi=0,\qquad
 D=b^2/(g-1),\qquad L=2/m .
$$
具体取
$$
 b=0.90,\qquad g=10^{64},\qquad m=2(100g)^{132}.
$$
$m/(2g)$ 为整数。$\delta=0.10$，$a^2=(80/3)\log80$，$x_0^2=2\log(20g)>a^2$。有 $D+L<10^{-63}$，而 $G(a)^2/x_0^4>10^{-60}$。对所有 $0.05\le\alpha\le0.25$，$L\le(\alpha/(5g))^{132}$。因此
$$
 \boxed{\quad F(\alpha)\le\alpha\left[1-\frac12\left(\frac{\alpha}{5g}\right)^6\right]<\alpha .\quad}
$$
同组不同对的相关为 $0.81$。这些数量只用来核对充分条件可以同时成立。这个例子的检验数为 $2\times10^{8712}$，其严格余量也极小。

## 2　对一类模型同时覆盖 $0<\alpha\le1/4$

以下沿用 321 的一般模型。存在绝对常数 $w_*>0$，对任意 $0<w\le w_*$，若
$$
 \beta_i\ge w\ \text{对每一行成立},\qquad
 x_0\ge a,\qquad D+L\le G(a)^2/x_0^4,\qquad
 L\le(w^3/5)^{132}, \tag{1}
$$
则 $F(\alpha)<\alpha$ 对所有 $0<\alpha\le1/4$ 成立。这里的 $\delta$ 可以随 $w$ 变化。$w_*$ 未数值化，第 1 节具体的 $g$ 不能直接用于本节。

当 $\alpha\ge w^2$ 时，(1) 给出 321 式 (1)。下面单独考虑 $\alpha<w^2$，写 $z=G^{-1}(\alpha)$ 和 $\rho_{ij}=\operatorname{Corr}(Z_i,Z_j)$。取 $w_*$ 足够小，使 $z$ 一致充分大。由于 $S$ 是单位向量 $r_i$ 的 Gram 矩阵，
$$
 \sum_j w_j S_{ij}^2
 =\left\langle r_i,\left(\sum_j w_j r_jr_j^\top\right)r_i\right\rangle\le L .
$$
每行中 $|S_{ij}|>0.1$ 的权重至多为 $100L$。因此至少有 $w/2$ 的权重同时满足 $|\langle v_i,v_j\rangle|\ge1/2$ 和 $|S_{ij}|\le0.1$。对这样的边，
$$
 0.4\le|\rho_{ij}|\le1-0.9\sigma^2,\qquad \sigma^2=1-b^2 .
$$
上界来自 $\|v_i\|\|v_j\|+s_i s_j\le1$ 和 $s_i s_j\ge\sigma^2$，其中 $s_i=\sqrt{1-\|v_i\|^2}$。故 [206](../182-216/206-row-scales.md) 的集合 $I$ 包含所有行，因为 $z^{-2}\le0.4$、$w/2\ge\alpha$。在上述边上，
$$
 \Psi_z(|\rho_{ij}|)\ge0.9\sigma e^{-3z^2/14}.
$$
由该篇式 (1) 得到绝对常数 $C,c>0$ 使
$$
 F/\alpha\le1+C\alpha z^{14}-c z^{-75}w\sigma e^{-3z^2/14}.
$$
由 $\sigma a>4$，$a\le x_0$，$w>\sqrt\alpha$，有 $\sigma\ge4/x_0\ge c'/z$。最后一步用 $x_0^2\le2\log20+\log(1/\alpha)$ 及 Mills 下界。正误差与减项之比至多
$$
 C' z^{90}\sqrt\alpha\,e^{3z^2/14}\le C'z^{90}e^{-z^2/28}\to0 .
$$
故可选统一的 $w_*$。这部分依赖 206 的小水平估计，独立审查时需连同其引用的引理一起核对。

## 3　趋近 1 的例子

回到第 1 节的组模型。固定 $c>8/3$，对充分大的整数 $g$ 取
$$
 \delta_g=c\,\frac{\log\log g}{\log g},\quad b_g=1-\delta_g,\quad
 m=2(5g^3)^{132} .
$$
此时 $n=m/(2g)$ 为整数。由 $a^2=(8/(3c)+o(1))\log g$ 及 Mills 界，
$$
 G(a)^2/x_0^4=g^{-8/(3c)+o(1)},\qquad
 D+L=O(1/g),\qquad x_0^2=2\log(20g).
$$
因此 (1) 对充分大 $g$ 成立。每个这样的有限系统都满足整个 $0<\alpha\le1/4$ 的严格不等式，同时 $b_g^2\to1$，$2b_g^2-1\to1$。这里没有固定的组数起点，也没有覆盖允许任意速度趋近 1 的矩阵。

[区间核验](../checks/certify_close_times.py)与[结果](../results/close-times-checks.txt)检查常数和第 1 节的有限算例。[实代数核验](../close-times.smt2)及[记录](../results/close-times-algebra.txt)只检查若干局部蕴含。均未形式化全部概率证明。
