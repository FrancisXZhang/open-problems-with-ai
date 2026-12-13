# 50　质量与最大强对重叠概率同量级的成员

2026-12-13。为 [48 第 4 节](48-all-weights.md) 证明第二条。序列及 $A,M,J,K,\beta_{ij}$ 的记号见 48。若 $M$ 空，无需论证。以下设 $M$ 非空，$V=t(M)\asymp J$，$b_j/K\to1$ 对 $j\in M$ 成立。$A$ 中每个质量除以 $V$ 都趋于无穷。对 48 第 2 节定义的等价类，如果有 $A$ 邻居，则该邻居唯一且为全类共有。将有邻居的项合为集合 $M_1$，其他合为 $M_0$。

## 1　新增成功集含 $A$ 的部分

断言
$$
P(R_A^c,\ \exists\text{ 与 }A\text{ 相交的成功集})\le \tfrac12 t(M_1)+o(J).
\tag{1}
$$
此处只用 $A\cup M$。设成功集与 $A$ 的交为 $S\ne\varnothing$，$q=t(S)$，其中 p 值最大的成员为 $l$。于是
$$
p_l=q+d,\qquad 0<d\le\sum_{j\in M}t_j {\bf1}_{p_j\le q+V}\le V.
$$

若 $|S|\ge2$，在 $S$ 中取最大质量项 $i$。则 $z_q/b_i\to1$，因为 $q\le n t_i$。若 $l\ne i$ 取 $k=i$，若 $l=i$ 则取任一其他成员 $k\in S$。此时由 48 式 (1) 得 $b_i\sin\beta_{lk}\to\infty$。条件于 $p_l=q+d$，成员 $k$ 的 p 值要不大于它，概率至多
$$
2\bar\Phi\!\left(z_{q+d}\sqrt{\frac{1-r_{lk}}{1+r_{lk}}}\right)
=o(1),
$$
其中 $r_{lk}=|\rho_{lk}|$，$z_{q+d}\sim b_i$，$\sqrt{(1-r)/(1+r)}=\sin\beta/(1+r)$。积分长为 $V$ 的区间，误差为 $o(J)$。

若 $S=\{h\}$，则 $q=t_h$。对任何不与 $h$ 相邻的 $j\in M$，给定 $p_h=q+d$，$p_j\le q+V$ 的概率一致为 $o(1)$。事实上 $b_h\sin\beta_{hj}\to\infty$，且 $b_h-z_{q+V}\le V/g(b_h)=o(1/b_h)$，其中 $g=2\phi$。这部分仍然可略。

对与 $h$ 相邻的各 $j$，用以 $Z_h=z_{q+d}$ 为条件的同一高斯残差。若在某个 $0<d\le V$ 处 $p_j\le q+V$，在 $d=0$ 必有 $|Z_j|\ge b_h-2V/g(b_h)$。此时条件均值绝对值是 $r_{hj} b_h$，条件标准差为 $\sin\beta_{hj}$。由 48 式 (2)，
$$
\frac{V}{g(b_h)\sin\beta_{hj}}\le C V/t_h=o(1).
$$
故基点该事件的概率至多 $1/2+o(1)$。均值指向的一侧门槛标准化后至少为 $-o(1)$，另一侧门槛趋于无穷。对固定残差，可行 $d$ 的总长度至多为这些基点事件的指示量分别乘 $t_j$ 后相加，已排除的非相邻事件另计。积分，利用每个 $j$ 至多有一个邻居，即得 (1)。

## 2　只用 $M$ 即可成功的情形

若某成功集含 $j\in M_1$，且完全位于 $M$ 内，则 $p_j\le V$。设 $h$ 为其邻居，则
$$
P(p_j\le V,\ I_h^c)=o(J) . \tag{2}
$$
为证此式，令 $b'=z_V$。有 $t_h/V\to\infty$，故 $b_h(b'-b_h)\to\infty$，否则正态风险率上界使 $\log(t_h/V)$ 保持有界。由相邻性，$r_{hj}\to1$ 且 $b_h^2(1-r_{hj})=O(1)$。因此
$$
b_h(r_{hj} b'-b_h)=r_{hj} b_h(b'-b_h)-(1-r_{hj})b_h^2\to\infty.
$$
而 $b_h\sin\beta_{hj}$ 有界。给定 $|Z_j|\ge b'$，朝条件均值方向的标准正态尾估计即得 (2)。

若成功集位于 $M_0$ 且跨两个等价类，则有两个成员 $i,j$ 满足 $p_i,p_j\le V$ 且 $K\sin\beta_{ij}\to\infty$。用两项的带符号和直接得
$$
P(p_i,p_j\le V)\le4\bar\Phi\left(z_V\sqrt{2/(1+r_{ij})}\right)
\le 2V e^{-z_V^2 f(r_{ij})/2}=o(J).
$$
最后使用 $z_V/K\to1$。故
$$
P(R_M R_A^c)\le
\sum_{\mathcal C\subseteq M_0} P(R_\mathcal C R_A^c)+o(J), \tag{3}
$$
求和仅对 $M_0$ 内的各等价类。若 $\mathcal C=\{j\}$，该项等于 $t_j-P(I_j R_A)$。

## 3　没有邻居的非平凡类有严格余量

设 $\mathcal C\subseteq M_0$ 至少两项，$T=t(\mathcal C)\asymp J$，$z=z_T\sim K$。每个成员占该类质量的比例有正下界。取一个成员 $j$ 为参照，将其余直线取与它同向的代表。各对向量夹角为 $O(1/K)$，彼此均为正相关。由 48 式 (2)，任意不同 $i,k\in\mathcal C$ 有
$$
0<c\le K\sin\beta_{ik}\le C<\infty .
$$
我们证明 $F_{\mathcal C}\le T-c'J$。

若一个成功集使用两个相反符号，某个带符号差至少为 $2z$，方差为 $O(1/K^2)$。故这种成功的概率至多 $O(e^{-c K^4})=o(J)$。其余情况只需把全正成功概率乘 2。全正规则用 $Z_i\ge z_{t(S)}$。给最大成功集内的每一项分配其质量除以最大成功集质量，未成功时全为零。

固定任一成员 $j$，条件于 $W=Y-Z_j u_j$，其余成员为
$$
Z_i(x)=\rho_{ij} x+u_i^\top W,\qquad x=Z_j,\qquad
|u_i^\top W|\le\sin\beta_{ij}\,\|W\|.
$$
各斜率为正，所以最大成功集随 $x$ 单调扩大。记该项第一次入选时的 $x$ 为 $X$，其后最大成功质量为 $Q(x)$。则 $z\le X\le b_j$ 且 $Q(x)\ge G(X)$。两倍期望份额除以 $t_j$ 等于
$$
E\int_X^\infty g(x)/Q(x)\,dx\le1.
$$
若 $y\ge X$ 时全类已成功，则积分的亏量至少为
$$
\frac{G(y)}{G(X)}\left(1-\frac{G(X)}T\right), \tag{4}
$$
对 $[X,y]$ 用分母 $G(X)$，$[y,\infty)$ 用 $T$ 即得。

取小常数 $\epsilon>0$。在 $\|W\|\le\epsilon$ 时，对 $i\ne j$，
$$
Z_i(z)\le z-(1-\rho_{ij})z+\epsilon\sin\beta_{ij}
\le z-c_0/K
$$
其中 $c_0>0$，由角度下界选 $\epsilon$ 即可。这使全类在 $x<z+c_0/K$ 时不可能成功。又任何真子集的门槛至少为 $z+c_1/K$，因为质量至多 $(1-c_2)T$，由风险率上界积分得到。因此 $X\ge z+c_3/K$。反过来 $1-\rho_{ij}=O(1/K^2)$，取足够大的常数 $C_0$，则 $y=z+C_0/K$ 时全部成功。在这个球内 (4) 有正常数下界，因为 $G(y)/T$ 与 $1-G(z+c_3/K)/T$ 均有正常数下界。该球概率也有正常数下界，$n$ 固定。故至少该项有固定比例的亏量，且 $t_j\asymp J$。加回异号成功的 $o(J)$ 后，得到所需的严格界。

## 4　合并

由 (1)、(3) 及第 3 节，
$$
F_{A\cup M}\le F_A+\tfrac12 t(M_1)+t(M_0)
-cJ\,N_0-\sum_{\{j\}\ {\rm 单成员类},\ j\in M_0} P(I_j R_A)+o(J),
$$
$N_0$ 为 $M_0$ 内至少两项的等价类个数。若 $M_1$ 非空或 $N_0>0$，则相对 $F_A+t(M)$ 至少节约 $c'J$，允许另有 $o(J)$。

若 $M_1$ 空且 $N_0=0$，则 $M$ 内各项分属不同类。由第 2 节的跨类界，达到 $J$ 的强对不可能两端均在 $M$。若有一端 $j\in M$，另一端 $h\in A$，则 $P(I_j R_A)\ge J_{hj}=J$，仍然足够。由此完成 48 第 4 节的第二条。
