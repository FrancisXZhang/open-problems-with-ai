# 913　用前两道门槛的间距处理剩余水平

2026-12-15。解析证明草稿，待独立复核。使用 [911](911-singular-star.md)、[912](912-singular-cutoff.md) 的记号。所有有限小数均为有理数。有理数比较见[程序](../checks/audit_singular_star.py)与[记录](../results/singular-star-audit.txt)。

## 1　命题及起点误差

本篇证明当 $d>\alpha_*$ 时，只要
$$
                       v-u\ge 0.00009, \tag{1}
$$
911 式 (1) 右侧仍严格为正。令 $g_0=g(0)$，则 $0<z<z_*<0.086$，$d=G(z)>0.93$，$0.79<g_0<0.8$。记
$$
 M(z)=h(z)-3T(z)/G(z)>0,\qquad m(z)=0.185-1.75z.
$$
先证 $M(z)\le g_0 z m(z)$。由 912 的导数公式，
$$
 (GM)'(s)=g(s)\left\{G(s)[5-2L+2L(1-e^{-Ls^2})]
                      -4[G(s)-G(Ls)]\right\}.
$$
在 $0\le s\le z$，有 $0<5-2L<0.172$，$2L^2s<1.01$，且 $g(Ls)>0.978g_0$。所以
$$
 G(s)-G(Ls)\ \ge\ (L-1)s\,g(Ls)\ge 1.09s .
$$
由 $1-e^{-Ls^2}\le Ls^2$ 和 $0.99g_0\le g(s)\le g_0$，
$$
 (GM)'(s)\le g_0(0.172-0.99\cdot3.35s).
$$
从零积分，$M(0)=0$。用 $G(z)>0.93$ 及积分上界为正，
$$
 M(z)\le \frac{g_0z}{0.93}
       (0.172-0.99\cdot3.35z/2)\le g_0 z m(z).
$$

## 2　只有 $y<1.2z$ 才可能需要补偿

写 $\mu=\langle H\rangle_z$。当 $z\le x\le1.2z$ 时，$x<Rz$，所以 $H'(x)=-2g(x+Rz)\le-1.94g_0$。结合上节，
$$
               H(x)-\mu\le g_0[z m(z)-1.94(x-z)]. \tag{2}
$$
对 $[z,1.2z]$ 积分，正项用 $g(x)\le g_0$，负项用 $g(x)\ge0.99g_0$。因为 $0.185<0.99\cdot1.94\cdot0.1$，得到
$$
                  \int_z^{1.2z} (H(x)-\mu)g(x)\,dx<0 .
$$
$H$ 在此段严格递减，之后最多再转折一次，并最终严格递增到 $3>\mu$。从 $z$ 开始的积分在无穷远处等于零，故上限取任何有限 $y\ge1.2z$ 时仍为负，亦即 $\langle H\rangle_y>\langle H\rangle_z$。这部分无需 (1)。

以下设 $z<y<1.2z$，故 $y<0.104$，$v=G(y)>0.91$。只对 (2) 右边的正部积分，得到
$$
 \langle H\rangle_z-\langle H\rangle_y
 =\frac1v\int_z^y (H(x)-\mu)g(x)\,dx
 \le\frac{(g_0z)^2 m(z)^2}{2\cdot1.94\cdot0.91}. \tag{3}
$$

## 3　另两个门槛带来的增益

记 $A=1-G$。当 $y\le x\le y+0.1z$ 时，$x<1.3z<Rz$，且 $0.314y<Ry-x<z$。此时 [911 第 3 节](911-singular-star.md) 的条件事件给出
$$
                       3-K(x)=A(y)+2A(Ry-x). \tag{4}
$$
具体说来，给定 $X=x$，失败恰好要求 $-y<Y<Ry-x$，边界可略去。负的 $Y$ 在 $(-y,0)$ 全部失败，正的 $Y$ 低于 $z$ 时只有 $Y<Ry-x$ 才失败。给定 $Y=x$ 的结果相同。给定 $W=x$，失败恰好要求 $|V|<Ry-x$。三者相加即得 (4)。于是
$$
 3-K(x)\ge0.99(1+2\cdot0.314)g_0 y>1.61g_0 y,\qquad
 3-K(y)\le(1+2(R-1))g_0 y<1.83g_0 y.
$$

$K$ 在 $[y,\infty)$ 不减，且 $x\ge Ry+z$ 时 $K(x)=3$。对叶子，若 $|Y|<z$ 有 $x+Y\ge Ry$，若 $z\le|Y|<y$ 则 $x+Y\ge (R-1)y+z\ge Rz$。对 $W$，较大绝对值自动至少为 $y$。因此
$$
 3-\langle K\rangle_y
 \le 1.83g_0 y\frac{g_0((R-1)y+z)}v
 \le 1.83 g_0 y\frac{0.8\cdot1.415\cdot0.104}{0.91}
 <0.24 g_0 y .
$$
在 (4) 的区间内，$\langle K\rangle_y-K(x)>1.35g_0 y$。令 $b'=\min(b,y+0.1z)$。用 $G(b')\le1$，并利用尾部平均随起点不减，得到
$$
 \begin{aligned}
 \langle K\rangle_b-\langle K\rangle_y
 &\ge \frac1{G(b')}\int_y^{b'}(\langle K\rangle_y-K(x))g(x)\,dx\\
 &\ge 1.35g_0 z\min(v-u,\ 0.098g_0 z).
 \end{aligned} \tag{5}
$$
最后一项用 $x\le1.3z<0.112$ 时 $g(x)>0.98g_0$。

## 4　常数比较

要使 (5) 严格超过 (3)，只需
$$
      \min(v-u,0.098g_0 z)>\frac{g_0 z m(z)^2}{C},
      \quad C=2\cdot1.94\cdot0.91\cdot1.35 .
$$
右侧小于 $0.098g_0 z$，因为 $0.185^2/C<0.098$。又在 $0\le z\le A_0/B_0$，$z(A_0-B_0z)^2$ 的最大值为 $4A_0^3/(27B_0)$，对正 $A_0,B_0$ 可直接求导。故右侧小于
$$
                \frac{0.8\cdot4\cdot0.185^3}{27\cdot1.75\cdot C}
                     <0.00009 .
$$
由 (1) 即得严格不等式。特别地，若组内每项权重至少为 $1/10000$，那么在需要补偿的 $d>\alpha_*$ 情形，$v-u\ge a\ge\alpha/10000\ge d/10000>0.000093$。这已满足 (1)。此处没有优化常数。
