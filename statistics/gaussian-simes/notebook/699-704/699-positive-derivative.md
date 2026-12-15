# 699　在确定测度上沿增加质量的方向求导

2026-12-15。解析证明草稿待独立复核。为研究 [688](../676-689/688-uniform-interior-gap.md) 中的内部方向，先固定正空余 $c$。对 $(0,1]$ 上的有限有符号测度 $G$ 写
$$
 |G|_s=\int p^{-s}\,d|G|(p),\quad G_*=G((0,1]),\quad G_t=G((0,t]).
$$
本篇取非负确定测度 $\xi$，$A=\xi_*$，$H=A+c$，要求 $|\xi|_{1/2}<\infty$。用障碍 $R(t)=\xi_t$ 的 [644](../636-649/644-insertion-mass.md) 记号写
$$
 Q(\xi)=\mathbb E_D k_c(y),\qquad
 N_\xi(G)=\int_0^1 K_\nu(t)G_t\,dt .
$$
$k_c(y)=e^{H^2/2}j_c(y)$，$\mathbb E_D$ 包含通过指示量。所有辅助量按 $\xi$ 计算，$\nu=\xi/A$，$A=0$ 时直接用零障碍。$Q$ 的撇号表示固定 $\xi$ 对 $c$ 的导数。

## 1　两个候选导数

对 $|F|_{1/2},|G|_{1/2}<\infty$ 定义
$$
 \begin{aligned}
 L_\xi(G)&=(Q'+Q/c)G_*-N_\xi(G),\\
 B_\xi(F,G)&=(Q''+2Q'/c) F_*G_*
       -H\big(F_*N_\xi(G)+G_*N_\xi(F)\big)\\
 &\quad +2\int F_tG_t\,d\Lambda_\nu(t)
        +\iint (D_\nu(p,q)-L_\nu(p,q))\,dF(p)dG(q).
 \end{aligned}\tag{1}
$$
单输入的 $L_\xi$ 是线性泛函。最后一行的双位置核沿用 [659 第 1 节](../653-670/659-joint-variation.md) 的记号，$\Lambda_\nu$ 由 [654 式 (3)](../653-670/654-conditional-boundary.md) 给出。固定 $A\le A_{\max}$，则
$$
 |L_\xi(G)|\le C |G|_{1/2},\qquad
 |B_\xi(F,G)|\le C |F|_{1/2}|G|_{1/2} . \tag{2}
$$
常数仅依赖 $A_{\max},c$。由 [654](../653-670/654-conditional-boundary.md) 的负矩估计和 [657](../653-670/657-two-margins.md)，对单点输入的 $N$ 上界为 $C/\sqrt p$，双位置核为 $C/\sqrt{pq}$，而 $\Lambda_\nu([p\vee q,1])\le C/(p\vee q)$。$Q$ 的前两阶导数一致有界由正空余的 $k_c$ 得到。若 $F_*=G_*=0$，$B_\xi(F,G)$ 正是 [665](../653-670/665-signed-directions.md) 中二次型极化的两倍。

## 2　正向展开

对固定 $G\ge0,\ |G|_1<\infty$，有
$$
 Q(\xi+hG)=Q(\xi)+h L_\xi(G)+\tfrac12h^2 B_\xi(G,G)+o(h^2)
 \qquad(h\downarrow0). \tag{3}
$$
这里 $|G|_1$ 表示负一次矩，不是总变差。先将 $G$ 归一化为概率。使用 [663](../653-670/663-many-increments.md) 的正向增加公式，有以下细节。

* 当原测度和新增分布都确定时，无需无条件均匀的边际。经验逼近的原点截断如 [666 第 2 节](../653-670/666-uniform-calibration.md)，两测度负半次矩有限，故两者各自的 $\sum_{j\ge0} 2^{j/2}G_{2^{-j}}$ 型级数收敛。早期失败概率由级数尾和控制，对经验测度先取抽样期望。正空余时权重有界。远离零的网格逼近和严格等号排除对确定障碍成立。这样得到 [663 式 (3)](../653-670/663-many-increments.md)；其右侧除以 $h^2$ 后用该篇式 (2) 支配，所需联合可积性由 [657](../653-670/657-two-margins.md) 和 $|G|_{1/2}<\infty$ 得到。
* 对 [664 式 (3)](../653-670/664-distributed-variation.md) 取固定原表。最大位置 $p$ 是从 $G$ 独立抽 $j\ge1$ 次的最大值。[654](../653-670/654-conditional-boundary.md) 给出固定 $p$ 的极限及上界 $C/p$。因 $|G|_1<\infty$，对最大位置也可积，故所有这些幂次都可通过极限。按 [664 第 2 节](../653-670/664-distributed-variation.md) 的多项式逼近和对 $s=h^2v$ 的积分，得到该篇式 (4)。不需要 $\xi$ 支配 $G$。
* 合并得到 (3)，再按总质量缩放。零障碍的同一证明中 $V=0$，$\Lambda=0$，各正位置的 $m(p)=p$，也包含在内。

## 3　第一导数沿正射线连续

固定 $M\ge0,\ |M|_{1/2}<\infty$。沿 $\xi+sM$，$s\ge0$，$Q$ 和 $L_{\xi+sM}(G)$ 对每个固定 $|G|_{1/2}<\infty$ 都连续。用独立过程耦合 $V_s=V_\xi+s^2 V_M$，这是到达时间的缩放及独立增量。固定 $s_0$，在 $s\to s_0$ 时路径一致收敛。两过程在原点均为 $o(t)$，由 [655 第 2 节](../653-670/655-gaussian-boundary.md) 的二进论证。故通过事件在通过路径上最终保持，未通过时几乎必然有严格失败，由 [644 第 4 节](../636-649/644-insertion-mass.md) 得到。于是 $Q,Q'$ 连续。对每个 $p>0$，$m_s(p)$ 也一致变化。[654 式 (1)](../653-670/654-conditional-boundary.md) 的 $C v/p$ 小余量概率界使 $\mathbf1_{D_s}m_s(p)^{-1/2}$ 一致可积。故由 [666 式 (2)](../653-670/666-uniform-calibration.md) 得到 $N_{\xi+sM}(\delta_p)$ 连续，最后以 $C/\sqrt p$ 支配对 $dG(p)$ 的积分即可。
