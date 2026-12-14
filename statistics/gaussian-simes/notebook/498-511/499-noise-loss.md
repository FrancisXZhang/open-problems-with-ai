# 499　固定有限表上去掉独立噪声的精确首项

2026-12-14。解析证明草稿，待独立复核。记号见 [498](498-tail-averaging.md)。本篇的 $F_b$ 仍指给定共同输入以后的条件平均。权重固定为正，水平 $0<\alpha<1$ 固定。完全重合或反号的直线先合并，剩余代表之间任意两项的绝对相关小于 1，整体可以奇异。

## 1　所有临界投影同时向外移动

令 $z_S=z_{\alpha w(S)}$，$x_i=|\langle a_i,Y\rangle|$，定义
$$
 E(c)=\{\exists S\ne\varnothing:\ x_i\ge z_S+c\ (i\in S)\},\qquad
 u=\sigma\sqrt{2\log(1/\sigma)},\quad \sigma=\sqrt{1-b^2}.
$$
对每个固定 $0<\eta<1$，当 $\sigma$ 充分小时，逐样本有
$$
 E((1+\eta)u)\ \subseteq\ \{M_b\ge1/\alpha\}
 \ \subseteq\ E((1-\eta)u). \tag{1}
$$

左边取 498 第 2 节的 $v=\sqrt{2\log(1/\sigma)}$，则 $\ell=O(\sigma)=o(u)$。因所有 $z_S$ 处于一个固定紧区间，$b(z_S+(1+\eta)u)\ge z_S+u+\ell/R(0)$，在门槛 $z_{(1-\epsilon)\alpha w(S)}$ 上求和即可。

证明右边。若 $x_i\ge z_{\{i\}}+1$ 对某一项成立，则结论已经成立。否则全部 $x_i$ 一致有界。取给出加噪成功的门槛 $s$，必有 $s\ge z_\alpha>0$。还可设 $s$ 一致有界。事实上若 $s$ 大于所有 $x_i$ 上界的两倍，则得分至多 $2\exp(-s^2/(8\sigma^2))/G(s)$，由 $G(s)\ge 2\phi(s+1)$ 知在充分大 $s$ 上一致小于 1。

取 $S=\{i:x_i\ge s-2u\}$。外面每项的过线概率至多 $2\sigma^4$，故 $S$ 非空且 $G(s)\le\alpha w(S)+2\sigma^4$，即 $s\ge z_S-O(\sigma^4)$。若存在 $j\in S$ 满足 $x_j<z_S+(1-\eta)u$，就有 $s\le z_S+3u$ 以及
$$
 1-f_b(s,x_j)\ \ge\
 \bar\Phi((1-\eta/2)u/\sigma)-\bar\Phi(z_\alpha/\sigma)
 \ \gg\ u .
$$
这里 $\gg$ 指比值趋于无穷，直接用 $\bar\Phi(y)\ge\phi(y)y/(1+y^2)$ 即可。这与
$$
 w_j(1-f_b(s,x_j))\le w(S)-G(s)/\alpha+2\sigma^4=O(u)
$$
矛盾。故 $S$ 自身给出右边的见证。这个论证用到每项权重固定，不能直接用于随噪声一起增长的原表。

## 2　边界积分和严格性

记 $P_i(x,q)$ 为固定 $|\langle a_i,Y\rangle|=x$ 后，下面两个布尔判定不同的条件概率。用第 1 节的 $E(0)$，其余项保持不变，将第 $i$ 项的所有比较 $x_i\ge z_S$ 分别设为 $\mathbf1_{\{z_S<q\}}$ 和 $\mathbf1_{\{z_S\le q\}}$。只对 $i\in S$ 的比较修改。$q$ 遍历这一项用到的**不同**门槛构成的集合 $\mathcal Z_i$。于是
$$
 \boxed{\quad
 F(\alpha)-F_b(\alpha)=u\,C+o(u),\qquad
 C=\sum_i\sum_{q\in\mathcal Z_i}g(q)\,P_i(q,q)>0 .
 \quad} \tag{2}
$$
固定 $i$ 条件化时，按回归使用同一残差并平均两个符号。其余每一项的边际仍有正方差，所以 $P_i(x,q)$ 在 $q$ 处连续。两个不同下标同时落在宽度 $c$ 的门槛带中的概率为 $O(c^2)$，只用有界的二元密度。同一项的不同门槛带在 $c$ 充分小时互不相交。因而
$$
 \Pr(E(0)\setminus E(c))=
 \sum_{i,q}\int_q^{q+c}g(x)P_i(x,q)\,dx+O(c^2)=cC+o(c).
$$
用 (1) 夹逼，再让 $\eta\downarrow0$。

最后说明 $C>0$。取一条从原点出发的射线，避开所有投影为零的方向及两条不同门槛超平面在同一半径相交的方向。要避开的都是有限个真子空间。沿射线由不拒绝变为拒绝时只有一项的一个门槛改变。在相应超平面内，一个相对开邻域有相同的其他比较，故该项的条件概率严格为正。一维时合并后只有一项，条件概率为 1。

例如一条直线给 $C=2\phi(z_\alpha)$。一般地，(2) 说明在原表恰好取等号时，任一充分小的正噪声都会造成严格损失。这一结论对原表是否满足猜想不作预设。
