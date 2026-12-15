# 916　一组奇异三元组和任意多的独立单项，全部水平

2026-12-15。解析证明草稿，待独立复核。通过 [915](915-scaling.md) 的积分换元，在一种组外分布下去掉 [914](914-singular-groups.md) 的项数限制。下文先证明一般的组内总份额界。

## 1　组外条件

取 [911](911-singular-star.md) 的一组 $X,Y,(X+Y)/\sqrt2$，其中 $X,Y$ 为独立标准正态，三项的公共权重为 $w>0$。组外是与本组独立的标准高斯边际向量，相关矩阵 $R$ 正定，记 $P=R^{-1}$，不限制相关符号。组外检验的权重记为 $w_j>0$，全部权重和为 1。若无组外检验，直接用 [914](914-singular-groups.md)。

充分条件为下列两项中任一项。
$$
 w\operatorname{tr}P\le31/20, \tag{A}
$$
$$
 wP_{jj}\le(5/3) w_j\quad(j\in I_{\mathrm{out}}). \tag{B}
$$
则对每个 $0<\alpha<1$，令 $a=\alpha w$，用 [911](911-singular-star.md) 的最大成功集份额，有
$$
             \boxed{\quad\sum_{i=1}^3\mathbb E S_i<3a.\quad} \tag{1}
$$
这里已经对组外数据取平均。只对本组的份额作结论，对组外的总份额还要另行判断。

## 2　只需处理一个短区间

固定组外 p 值向量 $p$，记 $u=Q(a)=G(b),\ v=Q(2a)=G(y),\ d=Q(3a)=G(z)$。对 [911 式 (1)](911-singular-star.md) 定义
$$
 J(p)=\langle K\rangle_b-\langle K\rangle_y\ge0,\qquad
 L(p)=\langle H\rangle_z-\langle H\rangle_y .
$$
所需严格不等式等价于 $\mathbb E J>\mathbb E L$。

若 $a\ge0.00009$，由 $v-u\ge a$ 及 [912](912-singular-cutoff.md)、[913](913-singular-gap.md) 逐点得 $J>L$。以下设 $a<0.00009$。令
$$
 B=\{d>\alpha_*,\ y<1.2z\},\quad
 A=g(0)z,\quad C=0.098 A,\quad \delta=d-v\ge a .
$$
在 $B$ 外，由 911 第 2 节及 913 第 2 节有 $L<0$。在 $B$ 上，
$$
              L\ \le\ 0.204 A\min(\delta,C). \tag{2}
$$
一方面，用 913 式 (2) 的上界 $H(x)-\langle H\rangle_z\le0.185A$ 在 $[z,y]$ 上积分，再除以 $v>0.91$，得 $L\le0.185 A\delta/0.91$。另一方面，913 式 (3) 给出
$$
                  L\le\frac{0.185^2 A^2}{2\cdot1.94\cdot0.91}
                     <0.204 AC .
$$
两个上界合并即得 (2)。

## 3　比较相邻两段门槛差

对 $p\in B$，令 $p'=\Psi p$ 为 [915](915-scaling.md) 的变换。由该篇式 (2)，$d'=d,\ v'=d-a\ge v$，所以 $z'=z,\ y'\le y$ 且 $p'\in B$。由 913 式 (5) 有
$$
 \begin{aligned}
 J(p)&\ge1.35 A\min(a,C),\\
 J(\Psi p)&\ge1.35 A\min(\delta-a,C).
 \end{aligned}
$$
这两个增益分别来自 $v-u\ge a$ 与 $v'-u'\ge\delta-a$。由截断函数的次可加性，
$$
             L(p)\le\frac{0.204}{1.35}\big[J(p)+J(\Psi p)\big]
                       \qquad(p\in B). \tag{3}
$$

在 $B$ 上由 [912](912-singular-cutoff.md) 有 $d>0.931$。设 $S$ 为强制 $3a$ 时的组外最大可选集。由 $-\log(1-a/d)\le a/(d-a)$，
$$
 -\log(1-a/d)\sum_{j\in S}P_{jj}
                 \le\frac a{d-a}\sum_{j\in S}P_{jj}\le5/3 .
$$
事实上条件 (A) 给上界 $(31/20)/(0.931-0.00009)<5/3$。条件 (B) 给上界 $(5/3)(d-3a)/(d-a)$。所以 915 式 (4) 给出
$$
        \mathbb E[\mathbf1_B J(\Psi p)]\le e^{5/3}\mathbb E J
                           \le(11/2)\mathbb E J
$$
其中 $e^{5/3}<11/2$，具体常数及缩放门槛可用[程序](../checks/audit_singular_star.py)核对，见[记录](../results/singular-star-audit.txt)。若 $\Pr(B)>0$，第一条增益保证 $\mathbb E J>0$，对 (3) 积分得到
$$
 \mathbb E L\le\frac{0.204}{1.35}(1+11/2)\mathbb E J
                     <\mathbb E J .
$$
若 $\Pr(B)=0$，直接用 $L<0$ 几乎处处。证完 (1)。

## 4　拒绝概率的推论

如果组外分量在任意固定其余数据下分别有总期望份额上界，则所有组份额相加得到
$$
         \Pr\left(\exists D\ne\varnothing:\,
               \max_{j\in D}p_j\le\alpha\sum_{j\in D}w_j\right)<\alpha.
$$
特别地，以下模型均允许任意有限项数和全部 $0<\alpha<1$。

1. 所有检验等权，除一个上述奇异三元组外，其余全为相互独立的单项。此时条件 (B) 直接成立。更一般地，外部独立单项可有任意正权重，只要 $w$ 乘外部项数不超过 $31/20$ 即符合 (A)。
2. 所有检验等权，除该组三项外，允许混合独立单项、相关绝对值至多 $\sqrt{2/5}$ 的二元组、调号后等负相关且 $0\le r\le1/3$ 的三元组，以及非对角绝对行和至多 $1/4$ 且相关图无环的分量。不同组相互独立。在二元组中逆矩阵对角元为 $1/(1-\rho^2)\le5/3$，等负相关三元组中为 $(1-r)/((1+r)(1-2r))\le3/2$，最后一类由最小特征值至少 $3/4$ 得到逆矩阵对角元至多 $4/3$。故满足 (B)。总份额上界分别来自 [791](../788-797/791-all-level-groups.md)、[901](../897-903/901-sharp-triples.md) 和 [795](../788-797/795-forest-all-levels.md)。

这里不允许直接在 $P$ 中以广义逆代替逆矩阵。组外若还有一个相同的奇异三元组，缩放选中 p 值后未必仍在其支撑集上。多个这样的组在高水平下仍只有 [914](914-singular-groups.md) 的充分范围。
