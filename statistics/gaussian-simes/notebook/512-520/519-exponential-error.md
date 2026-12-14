# 519　各组剩余变量任意相关时的误差界

2026-12-14。局部证明草稿，待独立复核。保留 [513](513-disagreement.md) 的组数、组重下界和内部水平闭区间，去掉公共空间和条件独立假设。写 $s_{il}=\sqrt{1-\langle u_i,u_l\rangle^2}$，$\pi_i=w_i/W_j$ 为组内比例。

## 1　结论

存在 $c,C,\epsilon>0$，使 $\Delta\le\epsilon$ 时
$$
 \boxed{\quad F-\bar F\le
 C\sum_j W_j\sum_{i,l\in C_j}\pi_i\pi_l e^{-c/s_{il}^2}
 \le C' e^{-c'/\Delta^2}
 \sum_j W_j\sum_{i,l\in C_j}\pi_i\pi_l s_{il} .\quad} \tag{1}
$$
在分母为零处约定指数项为零。这里只控制可能的正差，不能据此把右端置零。第二个不等式取 $c'<c$ 即可。证明第一个不等式时，固定每组一位基准代表 $h_j$，调号使组内 $d_i=\|u_i-h_j\|\le\sqrt2\,s(u_i,h_j)$。先证明
$$
 F-\bar F\le C\sum_i w_i e^{-c/d_i^2}. \tag{2}
$$
最后将基准代表再按组内比例平均。基准和计算 $\bar F$ 时的选择是分开的。

## 2　对低维空间的半径取首次拒绝点

让 $H$ 为基准代表的张成空间，维数 $1\le d\le n$。写 $Y=r\theta+U$，$r$ 为 $\chi_d$，$\theta$ 为 $H$ 中单位方向，$U$ 为正交补标准高斯，三者独立。固定 $\theta,U$。以 $R$ 表示原表在 $r\ge0$ 上的首次拒绝半径。成功条件为有限个闭集的并，若始终未拒绝就无需估计。原表拒绝的条件概率至多为 $S_d(R)=\Pr(\chi_d\ge R)$，不需要事件关于 $r$ 单调。

取充分小的固定 $\zeta>0$。若 $R d_i>\zeta$ 或 $|b_i|=|\langle u_i,U\rangle|>\zeta$，称该项为例外，例外总重为 $E$。其余项在 $R$ 处与基准投影相差至多 $2\zeta$。记 $q>0$ 为首次拒绝时所取一个成功集合的总重，$t=z_{\alpha q}$。下面允许产生条件误差 $C E e^{-R^2/4}$，因为
$$
 \mathbb E_{\theta,U}[E e^{-R^2/4}]
 \le C\sum_i w_i e^{-c/d_i^2}. \tag{3}
$$
第一种例外直接代入 $R>\zeta/d_i$，第二种例外用 $b_i$ 的标准差至多 $d_i$。若 $E$ 超过某个固定正数，则 $S_d(R)\le C_n e^{-R^2/4}$ 已足够。因此只需考虑 $E$ 充分小。

## 3　成功集合中有非例外项

记 $A$ 为其中有非例外项入选的组集，$W=W(A)\ge\lambda$，$D'$ 为 $W$ 减去入选非例外项总重。于是 $q\le W-D'+E$。令 $z=z_{\alpha W}\in[a,A_*]$，$a=z_{\alpha_1}>0$，$A_*=z_{\alpha_0\lambda}$。有
$$
 t\ge z+\alpha_0 D'-C E .
$$
当 $q\le W$ 时用 $G$ 为 1-Lipschitz，当 $q>W$ 时用 $D'\le E$ 和 $G^{-1}$ 在 $[\alpha_0\lambda,\alpha_1]$ 上导数有界。

抽代表表。在 $A$ 抽到任一例外项的概率至多 $E/\lambda$，先把这些表放到一边。令 $J$ 表示在 $A$ 至少一组没有抽到入选非例外项的指示，$\mathbb E_T J\le D'/\lambda$。对剩下的每张表，$A$ 中每个代表在 $R$ 处的投影绝对值至少为
$$
 B=z+\alpha_0 D'-C E-4\zeta J .
$$
取 $\zeta,E$ 充分小使 $B\ge a/2$ 且 $\zeta<a/4$。此时 $R>0$。沿投影当前符号取正向，在 $R(1+u)$ 处其有符号值至少为 $(1+u)B-|u|\zeta$，其后随半径增加，因为剩余偏置至多 $\zeta$。可取固定的小 $k>0$ 及大 $K>0$，使
$$
 u=-kD'+K(E+\zeta J),\qquad |u|\le1/(4n),
 \qquad (1+u)B-|u|\zeta\ge z . \tag{4}
$$
事实上左边减 $z$ 至少为
$$
 (\alpha_0-k(A_*+2))D'+(Ka/4-C)E+(Ka/4-4)\zeta J .
$$
先选 $k\le1/(8n)$ 和 $K$，再把 $E,\zeta$ 的上限缩小即可。于是代表表在半径至少为 $R(1+u)$ 时一定拒绝。

记 $f_d$ 为 $\chi_d$ 密度。在 (4) 范围内，
$$
 S_d(R(1+u))-S_d(R)
 \ge R f_d(R)\begin{cases}-u/2,&u\le0,\\ -2u,&u\ge0.\end{cases}
$$
在积分区间内，密度的幂因子比值在 $[1/2,2]$，指数因子向内增加、向外减少。故每张保留表的下界可取
$R f_d(R)(kD'/2-2K(E+\zeta J))$。取平均，扣除被放到一边的表至多 $(E/\lambda)S_d(R)$ 的损失。保留比例至少 $1/2$。取 $2K\zeta/\lambda\le k/4$，则 $D'$ 项合计非负。因 $S_d(R)+R f_d(R)\le C_n e^{-R^2/4}$，剩余损失已包含在 (3) 中。

## 4　成功集合中全是例外项

此时 $q\le E$。设 $E<\lambda/2$，则首次拒绝点满足
$$
 R|\langle h_j,\theta\rangle|\le H_*=z_{\alpha_0\lambda/2}+2
 \quad\text{对每一组}.
$$
否则该组中至少 $\lambda/2$ 的非例外质量在 $R$ 处严格越过单组门槛，连续性给出更早的拒绝点。$R=0$ 时此界自动成立。

当 $t$ 小于某个固定大数 $L$ 时，$E\ge q\ge G(L)$，仍由 (3) 控制。取整数 $L>2(H_*+1)$。对 $l\le t<l+1$，$l\ge L$，每个入选项在任意 $r\ge R$ 都有
$$
 r d_i+|b_i|\ge l-H_*\ge l/2 ,
$$
这是由 $R$ 处的投影和基准之差得到的，左边随 $r$ 不减。满足此条件的总权重至少为 $q\ge G(l+1)$。将 $S_d(R)$ 写成另取独立 $r$ 时 $r\ge R$ 的概率，再按总权重用 Markov 不等式，得到本节对误差的贡献至多
$$
 C_n\sum_i w_i\sum_{l\ge L}\frac{e^{-c l^2/d_i^2}}{G(l+1)} .
$$
只需用 $\chi_d$ 与单个偏置变量的高斯尾界。因为 $G(l+1)\ge 2\phi(l+2)$，而 $d_i$ 一致充分小，内和至多 $C e^{-c'/d_i^2}$。这就证明了 (2)，从而得到 (1)。
