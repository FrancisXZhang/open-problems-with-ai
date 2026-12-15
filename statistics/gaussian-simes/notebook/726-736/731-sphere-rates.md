# 731　球面均匀方向的三种小高度渐近式

2026-12-15。解析证明草稿待独立复核。令 $\omega_d$ 为 $\mathbb R^d$ 单位球面上的均匀概率测度，$L_d(A,c)=Q_{\omega_d}(A,c)$。本篇的 $d$ 是公共高斯空间的维数，不限制检验数。记 $Z_A=z_{A^2}$，$z_t=G^{-1}(t)$。由正态尾界，$Z_A\sim2\sqrt{\log(1/A)}$。

## 1　常数与渐近式

取 $d\ge2$，定义
$$
 a_d=\frac{2\Gamma(d/2)}{\sqrt\pi\,\Gamma((d-1)/2)},\qquad
 K_d=\frac{a_d}{4\pi}\int_0^\infty u^{d-2}b(u)\,du,
$$
其中 $b$ 见 [730 式 (4)](730-near-parallel.md)。$K_d$ 有限且严格正。由于 $a_3=1$，由 [730 第 3 节](730-near-parallel.md) 的精确积分，$K_3=1$。对两个独立的均匀单位方向，记其内积绝对值为 $r$。固定 $c>0$，有
$$
 \boxed{\quad
 \frac{L_d(A,c)-1}{A^2}\ \sim\
 \begin{cases}
 K_2 Z_A,&d=2,\\
 K_3\log Z_A,&d=3,\\
 M_d(c):=\tfrac12\mathbb E J_{c,0}(r),&d\ge4
 \end{cases}
 \qquad (A\downarrow0).\quad} \tag{1}
$$
右侧各项均严格正且在每个充分小的正 $A$ 处有限。对 $d\ge4$ 另有
$$
 \boxed{\quad M_d(c)\sim \frac{K_d}{d-3}\,z_{c^{-2}}^{\,3-d}
 \qquad(c\to\infty).\quad} \tag{2}
$$
这是先让 $A$ 趋于零得到系数，再考察系数随 $c$ 的变化。

## 2　对夹角积分

旋转对称性允许固定第一个方向。用独立正态向量除以自身长度得到第二个方向，首坐标平方为自由度 $1$ 和 $d-1$ 的两个独立卡方变量中第一个与两者之和的比，故 $r$ 的密度为 $a_d(1-r^2)^{(d-3)/2}$。从而 $\sigma=\sqrt{1-r^2}$ 的密度为
$$
 a_d\sigma^{d-2}/\sqrt{1-\sigma^2},\qquad 0<\sigma<1 .
$$
从 [730 式 (3)、(4)](730-near-parallel.md) 得到
$$
 \mathbb E B(r,z)\sim4\pi K_d\,z^{1-d}\qquad(z\to\infty).
$$
具体地，$\sigma>1/2$ 段指数衰减，其余部分换元 $u=\sigma z$，乘 $z^{d-1}$ 后以 $C_d u^{d-2}e^{-u^2/8}$ 支配即可。因此
$$
 W_d(z):=\frac1{4\pi}\frac{g(z)}{G(z)}\,\mathbb E B(r,z)
 \sim K_d z^{2-d} . \tag{3}
$$
函数 $W_d$ 在零点附近有界。下文所有被积函数均非负。

## 3　固定空余参数

由 [730 式 (6)](730-near-parallel.md) 和 $\sigma$ 的密度，$d\ge4$ 时极限系数有限，直接得到 (1) 的第三种情形。对 $d=2,3$，合用 [729 式 (2)](729-small-height.md) 中 $h=A^2$ 和 [730 第 1 节](730-near-parallel.md) 的截断比较，
$$
 \frac{L_d(A,c)-1}{A^2}=
 \int_0^{Z_A} W_d(z)D_c(1-G(z))\,dz+O_c(1).
$$
第一项的被积函数由 (3) 等价于 $K_d z^{2-d}$。在固定下限以上积分，分别得线性增长和对数增长，误差 $O_c(1)$ 不影响主项。这证明 (1)。

## 4　再增大空余参数

设 $d\ge4$，$R=z_{c^{-2}}$，$c$ 充分大。记 $t=G(z)$。由 $-\log(1-t)\le t/(1-t)$，有
$$
 D_c(1-t)\le\exp(-(c^2-3)t/(2(1-t)))\le e^{-c^2t/4}.
$$
对 $z\le R/2$，$c^2 G(z)\ge G(R/2)/G(R)\ge e^{3R^2/8}$，最后一步用 $g(x)/G(x)\ge x$ 积分。故此段对 $M_d(c)=\int_0^\infty W_d(z)D_c(1-G(z))\,dz$ 的贡献比任意负幂的 $R$ 都小。

在其余部分令 $z=Rx$。对 $1/2\le x<1$，$G(Rx)/G(R)\to\infty$，于是 $D_c\to0$。对 $x>1$，该比值趋零，$D_c\to1$。乘 $R^{d-3}$ 后，由 (3) 得可积支配 $C_d x^{2-d}$。极限积分为 $K_d\int_1^\infty x^{2-d}dx=K_d/(d-3)$，得 (2)。

## 5　任意无原子方向分布的一条下界

在 $d\ge2$ 维的单位球面上，若概率测度 $\mu$ 无原子，则两次独立抽样有
$$
 \Pr(0<\sigma\le\epsilon)\ge b_d\epsilon^{d-1},\quad 0<\epsilon\le1/2
$$
其中 $b_d>0$ 与 $\mu$ 无关。事实上用至多 $C_d\epsilon^{1-d}$ 个直径不超过 $\epsilon$ 的集合分割球面。可以先取极大 $\epsilon/2$ 分离集，用互不相交的半径 $\epsilon/4$ 球冠按面积计数，再按最近点分组。球冠面积下界由第 2 节的坐标密度积分得到。落入同一组的概率至少为组数倒数，且两抽次平行的概率为零。

对 $d=2,3$，由尾积分即得 $\mathbb E\sigma^{-2}=\infty$，所以 [730 式 (6)](730-near-parallel.md) 的极限一定为无穷大。对任意 $d\ge4$ 和充分大的 $c$，有
$$
 \tfrac12\mathbb E J_{c,0}(r)\ge b'_d\,R^{3-d}.
$$
确实，当 $0<\sigma\le1/R$ 时，在 [730 式 (1)](730-near-parallel.md) 中只积 $1\le\sigma z\le2$。此时 $D_c(1-G(z))$ 有绝对正下界，因为 $G(z)\le c^{-2}$。[730 式 (4)](730-near-parallel.md) 的一致收敛给出 $B$ 的正下界。由 $g/G\ge z$，这段积分至少为常数乘 $\sigma^{-2}\ge R^2$。乘前述概率下界即得。故在无原子分布中，(2) 的幂次不能改进。此结论不适用于集中在正交直线上的离散分布。
