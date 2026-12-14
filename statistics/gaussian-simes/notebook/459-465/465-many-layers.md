# 465　若干相关层的例子与旧条件的比较

2026-12-14。局部解析证明草稿，待独立复核。构造一族相关矩阵，验证 [464](464-layer-criterion.md) 的条件。也证明无法直接通过 [448 式 (1)](../448-458/448-variable-neighbours.md) 的检查，包括 [449](../448-458/449-median-schedule.md) 中的两个缩短时间的方法。没有排除其他证明路线。

## 1　模型

取 $n\to\infty$，分 $n$ 层，各层总重 $1/n$。第 $j$ 层用参数
$$
 L=L_j=4^{n+j},\qquad r=r_j=L^{-1/2},\qquad
 G_j=\left\lceil e^{(12/5)\sqrt L}\right\rceil,\quad
 B_j=\left\lceil e^{9L/10}\right\rceil,\quad
 K_j=\left\lceil e^{L/10}\right\rceil .
$$
层内下标为 $(g,b,k)$，三者分别从 1 到 $G_j,B_j,K_j$，每个权重为 $1/(nG_jB_jK_j)$。取平面上三个两两夹角为 $120^\circ$ 的单位向量，$v_j$ 在三者中依次循环。令 $Y_g$ 为各大组编号共用的二维标准高斯，$A_{jg},C_{jgb},D_{jgbk}$ 为一维标准高斯，所有底层变量相互独立。令
$$
 \begin{aligned}
 X_{jg}&=\sqrt{1-r_j}\,A_{jg}+\sqrt{r_j}\langle v_j,Y_g\rangle ,\\
 Z_{jgbk}&=\sqrt{r_j}\,X_{jg}
               +\sqrt{1/2-r_j}\,C_{jgb}+2^{-1/2}D_{jgbk}.
 \end{aligned}
$$
每项方差为 1。层内同一小组的不同项相关为 $1/2$，同一大组不同小组为 $r_j$，不同大组为零。跨层只有大组编号相同时才会相关，此时相关系数为 $r_jr_l\langle v_j,v_l\rangle$。所有项都有独立噪声，矩阵正定。前三层取同一大组编号即有三条负边。

所有权重都是有理数。若要等权问题，取 $m$ 为各 $nG_j B_j K_j$ 的公倍数，将每项复制 $m/(nG_j B_j K_j)$ 次。各时刻 $H(t)$ 不变。复制后相关阵允许奇异。

## 2　验证新判据

取 $t_j=17L_j/20$。则 $\log(1/w_i)=L_j+(12/5)\sqrt{L_j}+\log n+O(1)\le2t_j$ 最终一致成立，每个二倍区间内至多一个 $t_j$。对第 $j$ 层内所有有序对，含对角的同小组比例为 $1/(G_jB_j)$，同大组不同小组比例不超过 $1/G_j$。第一部分用 $L_\rho(t,t)\le e^t$，第二部分用 [332 式 (3)](../331-339/332-smoothed-count.md) 的 $L_r(t,t)\le C(1+t)e^{2tr}$。故
$$
 n^2\operatorname{Var} H_{\text{第 }j\text{ 层}}(t_j)
 \le \frac{e^{t_j}}{G_jB_j}+\frac{C(1+t_j)e^{2t_jr_j}}{G_j}
 \le e^{-L_j/20}+C(1+L_j)e^{-7\sqrt{L_j}/10}=o(1)
$$
一致成立。于是所有层的标准差之和趋零。

在协方差中只保留各层独有的 $A,C,D$，得到分层块对角阵。在每一层，原来 $X$ 所给的那部分协方差保留了 $1-r_j\ge1/2$，其余两部分全部保留。被略去的共享部分本身半正定，所以 464 式 (2) 可取 $\tau=1/2$。由该篇得
$$
 \boxed{\quad \limsup_{n\to\infty}\sup_{0<\alpha<1}F_n(\alpha)/\alpha\le1 .\quad}
$$
这里没有证明所有充分大的有限模型都有精确界。

## 3　中间相关的指数求和为何不适用

固定 448 中的 $\theta,\gamma$，记 $\lambda=1/2+\theta+\gamma>1/2$，$\kappa=1/\theta-1>1$。假定沿子列有参数 $P\to\infty$ 满足 448 式 (1)。由第一层的对角项
$$
 e^{-10P^a}\ge v\ge\frac1{n^2G_1B_1K_1},\qquad
 a=100(1/\theta+1/\gamma+1/(1-\lambda))>2 ,
$$
故 $P=O(L_1^{1/a})=o(\sqrt{L_1})$。以下估计对所有层一致。

先考虑 449 的中位点 $T_i^0$。对任意整数 $1\le l\le t_j$，跨层绝对相关不超过 $r_j$，而 $r_j< t_j^{-\theta}$。因此在 $l^{-\theta}$ 以上的邻项只有同一个小组中的项。其得分即便全部入选也至多为 $e^{t_j}/(nG_jB_j)<1$。于是 $T_i^0>t_j$。

若还使用 449 的 $V_i$ 与集合 $K_0$，记 $I_j$ 为第 $j$ 层中 $V_i\le t_j$ 的项。按中心对称凸集的截面单调性，
$$
 \sum_j\mathbb E[\mathbf1_{K_0} H_{I_j}(t_j)]
 \le \sum_{i:V_i<\infty} w_i \Pr(K_0\mid W_i\ge V_i-1)\le P^{-3}.
$$
另一方面，因同一时间各对计数协方差非负，$\operatorname{Var} H_{I_j}(t_j)\le\operatorname{Var} H_{\text{第 }j\text{ 层}}(t_j)$。第 2 节的标准差之和趋零，因此 $(1-P^{-3})\sum_j\beta_{I_j}\le P^{-3}+o(1)$。不用 $V_i$ 时令 $I_j$ 为空。必有一层在删除 $I_j$ 后保留至少一半权重。剩余项的每个允许上界 $U_i$ 都不小于 $t_j$。

在此层按大组对剩余权重作平方和，柯西不等式给出至少 $1/(4n^2G_j)$。扣掉所有同小组的对至多减去 $1/(n^2G_jB_j)$，所以同大组不同小组的剩余有序对总权重至少为 $1/(8n^2G_j)$。它们满足
$$
 U_{ik}^{-\lambda}\le t_j^{-\lambda}<r_j<P^{-\theta},\qquad
 3\min(U_{ik}r_j,r_j^{-\kappa})\ge(51/20)\sqrt{L_j}.
$$
于是 448 式 (1) 的和至少为
$$
 \frac{\exp((51/20)\sqrt{L_j})}{8n^2G_j}
 \ \ge\ \frac{\exp((3/20)\sqrt{L_j})}{16n^2}> e^P
$$
对充分大 $n$ 成立，矛盾。对等权复制的模型，同项的全部副本仍在同一个小组里，第一层 $v$ 的下界用同原项的全部副本对即可。
