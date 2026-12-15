# 911　两个独立标准正态和它们的标准化和

2026-12-15。解析证明草稿，待独立复核。本篇研究一类秩二的三元组，组内三项质量相等。组外可以有任意数量的检验且先把它们的 p 值固定。目标是控制**组内的份额之和**。

## 1　固定组外数据

设 $X,Y$ 是相互独立的标准正态，令
$$
        W=(X+Y)/\sqrt2,\quad G(x)=2\bar\Phi(x),\quad g(x)=2\phi(x).
$$
独立于本组的组外数据按 [818](../818-824/818-pooled-triples.md) 固定。每项质量为显著性水平乘以权重，全部质量之和为 $\alpha<1$。本组三项质量同为 $a>0$。记
$$
 Q(s)=s+\max\{t(A): A\subseteq I_{\mathrm{out}},\
                       p_j\le s+t(A)\ (j\in A)\}
$$
其中 $I_{\mathrm{out}}$ 为组外指标集，$t(A)$ 为成员质量之和，空集可选。令
$$
 u=Q(a)=G(b),\qquad v=Q(2a)=G(y),\qquad d=Q(3a)=G(z).
$$
于是 $v-u\ge a,\ d-v\ge a,\ d\le\alpha,\ b>y>z>0$。沿用 [897](../897-903/897-triple-ratio.md) 的最大成功集份额 $S_i$。

给定其中一项取 $x$ 时，将另外两项的绝对值记为 $M,N$。定义
$$
 H_i(x)=\Pr(\min(M,N)\ge z\mid Z_i=x),\qquad
 K_i(x)=\Pr(\min(M,N)\ge z\ \lor\ \max(M,N)\ge y\mid Z_i=x),
$$
其中 $Z=(X,Y,W)$。下文记 $H=\sum_i H_i,\ K=\sum_i K_i$，$\langle f\rangle_l=\int_l^\infty g(x)f(x)dx/G(l)$。由 [818 式 (1)](../818-824/818-pooled-triples.md)，
$$
 \boxed{\quad
 3-\frac1a\sum_{i=1}^3\mathbb E S_i=
   \langle K\rangle_b-\langle K\rangle_y+
   \langle H\rangle_y-\langle H\rangle_z .
 \quad} \tag{1}
$$
尽管 818 求导时假定正定，这个恒等式仍适用。把一项的 p 值强制为零，若另外两项都达到 $z$，最大质量为 $d$，否则若至少一项达到 $y$，最大质量为 $v$，其余情况为 $u$。将强制项恢复后，给定最大质量 $q$ 的份额表达式是 $a\mathbf1_{\{p_i\le q\}}/q$。按 $|Z_i|$ 积分即可。所用的条件分布下文全部显式给出。

## 2　最低的绝对值门槛

令 $R=\sqrt2,\ L=1+R$，用 $[s]_+=\max(s,0)$。当 $x\ge z$ 时有
$$
 \begin{aligned}
 H_X(x)=H_Y(x)&=\bar\Phi(z)+\bar\Phi(x+Rz)+[\Phi(x-Rz)-\Phi(z)]_+,\\
 H_W(x)&=2\bar\Phi(x+Rz)+[2\Phi(x-Rz)-1]_+ .
 \end{aligned} \tag{2}
$$
事实上给定 $X=x$ 时，$Y\ge z$ 总能使 $W\ge z$。若 $Y=-q,\ q\ge z$，则需要 $q\ge x+Rz$ 或 $q\le x-Rz$。给定 $W=x$ 时 $(X,Y)$ 可写为 $((x+V)/R,(x-V)/R)$，其中 $V$ 为标准正态，故要求 $|V|\ge x+Rz$ 或 $|V|\le x-Rz$。

记 $h(z)=H(z)=G(z)+2G(Lz)$。在 $x>z$ 且避开 $Rz,Lz$ 时，
$$
 H'(x)=-4\phi(x+Rz)+2\phi(x-Rz)
         (\mathbf1_{\{x>Rz\}}+\mathbf1_{\{x>Lz\}}).
$$
由于 $\phi(x-Rz)/\phi(x+Rz)=e^{2Rzx}$ 严格增加，导数先负后正，只能转折一次。$H$ 连续，最终严格增加到 3。

令 $T(z)=\Pr(\min(|X|,|Y|,|W|)\ge z)$。任意一对的联合密度有界，故移动边界的两两重叠贡献为二阶小量。各条件概率连续，得到
$$
 -T'(z)=g(z)h(z),\quad
 \langle H\rangle_z=3T(z)/G(z),\quad
 (T/G^3)'(z)=\frac{g(z)}{G(z)^3}(\langle H\rangle_z-h(z)).
 \tag{3}
$$
若右端非负，则 $H-\langle H\rangle_z$ 先非正后为正，带权总积分为零。删除任意非空初始段均使平均严格增大。因此对任意 $y>z$ 有 $\langle H\rangle_y>\langle H\rangle_z$。

## 3　第二道门槛

对 $x\ge y$，每个 $K_i$ 都不减。

* 给定 $X=x$，若 $|Y|\ge y$ 就成功。若 $z\le |Y|<y$，要求 $|W|\ge z$。若 $|Y|<z$，要求 $|W|\ge y$。后两种情形都有 $x+Y\ge0$，所以固定 $Y$ 后成功指示随 $x$ 不减。交换 $X,Y$ 同理。
* 给定 $W=x$，用 (2) 中的 $V$。较大绝对值达到 $y$ 等价于 $|V|\ge Ry-x$。两者都达到 $z$ 等价于 $|V|\le x-Rz$ 或 $|V|\ge x+Rz$。最后一种已含在 $|V|\ge Ry-x$ 内。因此成功事件是两个随 $x$ 增大的集合的并。

特别地 $\langle K\rangle_b\ge\langle K\rangle_y$。所以只要 (3) 右侧非负，本组三项的总期望份额就严格小于 $3a$。[912](912-singular-cutoff.md) 确定这个导数的符号。[913](913-singular-gap.md) 在导数为负时利用 $v-u\ge a$ 补偿。
