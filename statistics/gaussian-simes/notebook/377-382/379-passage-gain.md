# 379　过线概率接近上限时产生的余量

2026-12-13。局部证明草稿，待独立复核。沿用 [377](377-free-horizon.md)、[378](378-block-increments.md)。记
$$
 D_h(V)=h\Pr(\exists t\ge V:H(t)\ge h).
$$
取 377 式 (1) 及 $T^{4/5}\le L\le T$，令 $M_L=\mathcal A(96L)$。则对充分大的 $T$，
$$
 \boxed{\quad
 D_h(L)\le\gamma/256
 \quad\Longrightarrow\quad
 hF(1/h)\le1-c\gamma^{14}M_L^{-3/2}
             +C T^{-1/200}+D_h(T) .\quad}\tag{1}
$$
这里 $c,C$ 为绝对正常数。只需在第一个终点把尾部压到 $\gamma/256$，更长的第二段在 $T$ 处才要求尾部小于可能很小的余量。

## 1　何时必须经历中间区间

如果 $hF(1/h)\le1-\gamma/256$，取 $c\le1/256$ 即有结论。反之，由 377 式 (4)，
$$
 h\mu_l\ge 1-\gamma/128-O(T^{-1/20}).
$$
由该篇式 (5)，$g_l(L)\ge h_0\mu_l-e_*\ge1-\gamma/32$。因此 $d_i(l)\ge1-\gamma/8$ 的下标权重至少为 $3/4$，这里 $d_i$ 是 378 第 3 节定义的条件概率。

在起点 $U$，由 377 式 (2)、(3) 和 $h_0\ge1+\gamma/2$，
$$
 \mu_0\le C\gamma^{-2}T^{-7/10}+4e_*/\gamma=o(1).
$$
又 $\|B(U)\|_2\le\|H(U)\|_2$，因为将全部 $Z_i$ 同时换成 $bZ_i+\sigma\widehat Z_i$ 仍保持联合分布，这里 $\widehat Z$ 是整组独立副本。给定 $Y$ 后所得计数的期望为 $B(U)$，只用到了各噪声边际。由 Cauchy 得 $g_0(U)=o(1)$，故 $d_i(0)>1/2$ 的下标权重小于 $1/8$。

再扣除 378 第 3 节的例外，至少一半权重的下标从不超过 $1/2$ 开始，最终达到 $1-\gamma/8$，且在每一块上的增幅不超过 $\gamma/32$。对其中任一 $i$，取首个使 $d_i$ 达到或超过 $1-\gamma/4$ 的块右端点。该处数值至多为 $1-7\gamma/32$，故还有下一整块。这下一块中的每个小段 $[t_j,t_{j+1}]$ 都满足
$$
 1-\gamma/4\le d_i(j)\le a_{ij}(t)\le d_i(j+1)
 \le1-3\gamma/16\quad (t_j\le t\le t_{j+1}).\tag{2}
$$
不同下标采用的块可以不同。

## 2　中间区间的增长速度

固定这一个小段，令 $q(x)=\Pr(E_j\mid X_i=x)$。则 $1-q$ 是正的偶对数凹函数，条件高斯协方差正定且 $\Pr(K_j)>0$。对 $a(t)=a_{ij}(t)$ 有
$$
 a(t)=\int_0^\infty e^{-u}q(z(t+u))\,du,\qquad
 a'(t)=a(t)-q(z(t))\ge0 .
$$
设 $x=z(t),\ y=z(t+1)$。由标准正态尾的风险率上界 $x+1/x$ 和 $y^2\le2(t+1)$，有 $(y-x)/x\ge c_1/L$。由 $1-q$ 在 $0,x,y$ 上的对数凹性，
$$
 q(y)-q(x)\ge(1-q(x))
 \left[1-\exp\left\{-\frac{c_1}{L}(q(x)-q(0))\right\}\right].
$$
对积分中 $u\ge1$ 的部分使用此式，结合 $1-q(x)\ge1-a(t)\ge3\gamma/16$ 和 $q(0)\le\mu_j$，得
$$
 a'(t)\ge (c_2\gamma/L)(a(t)-a'(t)-\mu_j).
$$
由 377 式 (5) 和 (2)，$a(t)-\mu_j\ge3\gamma/20$，故
$$
 a'(t)\ge c_3\gamma^2/L .
$$

## 3　累加

$J_l$ 正好等于所有小段上 $a'_{ij}$ 的积分按 $w_i$ 求和，见 377 式 (5) 前的定义。所有被积函数都非负，对第 1 节的每个合格下标只取为它选定的那一块。由块长至少 $\delta L/4$，
$$
 J_n\ge J_l\ge c_4\gamma^2\delta\ge c_5\gamma^{14}M_L^{-3/2}.
$$
最后 377 式 (4)、(5) 给
$$
 hF(1/h)\le h\mu_n+O(T^{-1/20})+D_h(T)
 \le\frac{1-J_n+e_*}{1-4\epsilon}+O(T^{-1/20})+D_h(T),
$$
这证明 (1)。没有在不同小段上对同一次概率跳变重复取余量。只计算了各段中固定 $E_j$ 后的连续变化。
