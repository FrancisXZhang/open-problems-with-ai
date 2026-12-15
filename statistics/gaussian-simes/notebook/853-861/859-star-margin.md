# 859　中心权重较小时，星形模型的显式余量

2026-12-15。解析证明草稿，待独立复核。用 [858](858-star-reduction.md) 的 $F_h$、$\delta=1-\alpha$、$\beta=1/16$。本篇只考察一个星形，$r_j=|R_{hj}|$，$j<h$，故 $t_h\le t_j$。若
$$
 \sum_{j<h}r_j\le1/128 ,
$$
则
$$
 \boxed{\quad
 \alpha-F_h\ge 2^{-13}\delta^3\alpha^{2+\beta}
               \sum_{j<h}r_j^2 (w_hw_j)^{1+\beta}.
 \quad} \tag{1}
$$
允许任意多项，任意 $0<\alpha<1$。证明只取从中心出发的有向贡献，其余份额的符号由 [791](../788-797/791-all-level-groups.md) 得到。

## 1　一维平移的较慢衰减下界

将叶子调号后记作 $X_j$，独立标准正态。中心写成 $Y=\sum_{j<h}r_j X_j+\tau N$，独立噪声 $N$ 标准正态，$\tau^2=1-\sum_{j<h}r_j^2\ge1-2^{-14}$。其余独立项可看作系数为零的叶子。

取 $x\ge z>0$，$0<r\le1/128$。设对称变量 $V=\sum_l c_l B_l$ 满足 $\sum_l |c_l|\le1/128$ 且 $|B_l|\preceq X_z$，右侧为给定标准正态超过 $z$ 的条件分布。写 $u=x/\tau$，$v=rz/\tau$，$\phi_\tau(y)=\phi(y/\tau)/\tau$。有
$$
 \mathbb E[\phi_\tau(x-rz-V)-\phi_\tau(x+rz-V)]
 \ge \tfrac18 e^{-u^2/128}[\phi_\tau(x-rz)-\phi_\tau(x+rz)]. \tag{2}
$$
这是 [789](../788-797/789-truncated-shift.md) 的小系数版本，需要保留接近 1 的正态尾部指数。

令 $D$ 为 [788 第 1 节](../788-797/788-shifted-kernel.md) 的对称密度差，$T=|V|/\tau$。所求比值为 $\mathbb E[D(T)/D(0)]$。由 789 式 (3)，取 $a=\sum |c_l|/\tau\le1/64$。若 $a=0$ 直接成立。若 $u\le1$，$\mathbb E T^2\le 3/4096$，由 788 式 (1) 得 (2)。

若 $u\ge1$，$\mathbb E T\le a(z+1)\le u/32$，所以 $T\le u/8$ 的概率至少 $3/4$。在 $0\le T\le u$ 上，788 第 3 节在放宽指数前给出
$$
 D(T)/D(0)\ge e^{-T^2/2}(1-T/u).
$$
因此这一部分至少贡献 $(21/32)e^{-u^2/128}$。对尾部写 $U=u/a\ge64u$，用 789 第 3 节的凸函数比较，
$$
 \mathbb E(T/u-1)_+\le
 \frac{\lambda(z)}{U(1+U^2)}e^{-(U^2-z^2)/2}
 \le e^{-2u^2},\qquad \lambda(z)=\phi(z)/\bar\Phi(z).
$$
由 788 式 (2)，负部至多为 $\tfrac12 e^{-3u^2/2}$。两部分相减仍大于 $\tfrac18 e^{-u^2/128}$。

特别地，若 $x\ge1/2$ 且 $z\ge\delta$，则
$$
 \boxed{\quad
 \mathbb E[\phi_\tau(x-rz-V)-\phi_\tau(x+rz-V)]
 \ge \frac{r\delta}{16}\phi(x)G(x)^\beta ,
 \quad G(x)=2\bar\Phi(x).
 \quad} \tag{3}
$$
确实，(2) 中的方括号为 $\phi_\tau(x-rz)(1-e^{-2rxz/\tau^2})$，最后的括号至少为 $r\delta/2$。因 $0\le x-rz\le x$，
$$
 e^{-u^2/128}\phi_\tau(x-rz)
 \ge \phi(x)\exp\left[-x^2\frac{1/128+(1-\tau^2)/2}{\tau^2}\right]
 \ge\phi(x)e^{-x^2/32}\ge\phi(x)G(x)^{1/16}.
$$

## 2　较大门槛有正概率不太大

固定 $j<h$ 且 $r=r_j>0$，$p=t_h+t_j$。对除 $h,j$ 外的全体独立检验，用 [790](../788-797/790-weighted-boundary.md) 的
$$
 Q_b=b+\max\{t(S):\ \forall l\in S,\ p_l\le b+t(S)\},
 \qquad W=Q_p,\quad U_0=Q_{t_h}.
$$
空集可选。有 $p\le W\le\alpha$，$U_0\le W-t_j$。此外，
$$
 \Pr(W\le2p/\delta)\ge \delta/2 . \tag{4}
$$
令 $b_0=(1+\alpha)/2$。若 $W>2p/\delta$，则某个非空 $S$ 有 $t(S)=W-p>b_0 W$，各成员均有 $p_l\le W<t(S)/b_0$。由 [39](../001-050/39-independent.md) 的独立等号，发生概率至多为 $(\alpha-p)/b_0$。故补事件概率至少为 $(1-\alpha)/(1+\alpha)\ge\delta/2$。

## 3　取中心到叶子的有向份额

在 [790 第 2 节](../788-797/790-weighted-boundary.md) 的第二行，按 $W$ 的最大集分组。对每个固定 $x$，相应权重为
$$
 K(x)=\{\min(1,G(x)/U_0)-\min(1,G(x)/W)\}
                         \frac{\phi(z)}{\phi(x)},\qquad z=G^{-1}(W).
$$
由该篇第 3 节，在任一分组中按 $K(x)$ 加权并归一化，$V=\sum_{l\ne j}r_l X_l$ 关于零对称，每一叶子的绝对值都受 $X_z$ 随机支配。零权重组略去。因而 $x>z$ 时可用 (2)，每组贡献非负。$x\le z$ 时 $K=0$。

只取 $W\le2p/\delta$ 的分组，并在每组取 $W/4\le G(x)\le W/2$。此时 $x\ge1/2$，$z\ge\delta$。因为 $G(1/2)>1/2$，而 $1-G(z)\le z$。又 $\phi(z)/\phi(x)\ge1$。若 $G(x)\ge U_0$，花括号至少为 $1/2$；否则至少为
$$
 \frac{W-U_0}{4W}\ge\frac{t_j}{4W}\ge\frac{\delta}{16},
$$
最后用 $t_j\ge p/2$。所以 $K(x)\ge\delta/16$。用 (3) 后乘回该组原来的权重，且 $\int_{W/4\le G(x)\le W/2}\phi(x)\,dx=W/8$，得 790 式 (2) 中的有向因子至少为
$$
 B_{hj}\ge \Pr(W\le2p/\delta)
       \frac{\delta}{16}\frac{r\delta}{16}
       (p/4)^\beta\,\frac p8
 \ge 2^{-13}r\delta^3p^{1+\beta}.
$$
没有把 $U_0$ 作为额外的分组条件。最后由 790 式 (1)，乘以 $t_h r$ 并求和，其他起点的余量均非负。由 $t_hp^{1+\beta}\ge\alpha^{2+\beta}(w_hw_j)^{1+\beta}$ 得到 (1)。
