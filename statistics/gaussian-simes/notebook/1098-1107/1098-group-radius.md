# 1098　低水平下用组内距离的分位数给出余量

2026-12-15。解析证明草稿，待独立复核。本组笔记处理显著性水平趋于零的情形。目标是把每组任意多项与一个代表作比较，组内的最小单项权重可以任意小。先给出单组结论。

## 1　模型和一个尺度

所有变量联合高斯，边际标准正态。记
$$
 G(x)=2\bar\Phi(x),\quad g(x)=2\phi(x),\quad
 \lambda(x)=g(x)/G(x),\quad a=G^{-1}(\alpha).
$$
正权重 $w_i$ 合计为 1。非空集 $S$ 成功指其中全部 $|Z_i|\ge z(w(S))$，其中 $z(q)=G^{-1}(\alpha q)$。记存在成功集为 $F$，以下 $F$ **表示事件**。每组 $D$ 的权重 $g_D=\sum_{i\in D}w_i\ge m_0>0$，组内归一化权重为 $\omega_i=w_i/g_D$。本文取 $a$ 充分大，各界对满足条件的模型一致。

固定 $0<\sigma\le 0.01$。同组要求
$$
        s_{ij}=\sqrt{1-\rho_{ij}^2}\le\sigma .
$$
按 [1082 第 1 节](../1082-1087/1082-reference-shift.md) 各自调号使组内 $\rho_{ij}\ge c=\sqrt{1-\sigma^2}$。在每组中取
$$
 r_i=\inf\{r\ge0:\ \sum_{j\in D:s_{ij}>r}\omega_j\le r\},
 \qquad u_D=\min_{i\in D} r_i.
$$
因此 $0\le u_D\le\sigma$。取达到最小的代表 $i_D$，写 $X_D=Z_{i_D}$。由右连续性和从左边取极限，对这个代表以及任意 $i\in D$ 分别有
$$
     \sum_{s_{i_D j}>u_D}\omega_j\le u_D,\qquad
     \sum_{s_{ij}\ge u_D}\omega_j\ge u_D . \tag{1}
$$
第二式在 $u_D>0$ 时用所有 $r<u_D\le r_i$。于是
$$
       \sum_{j\in D}\omega_j s_{i_Dj}\le(1+\sigma)u_D,\qquad
       \sum_{j\in D}\omega_j\operatorname{sd}(Z_j-X_D)\le 3u_D . \tag{2}
$$
因为 $2(1-\rho_{i_D j})\le2s_{i_D j}^2$。$u_D=0$ 当且仅当调号后组内所有变量几乎必然相同。

定义 $b_D=z(g_D)$。用 $A_D^*=\{|X_D|\ge b_D\}$ 表示仅靠该组代表就能拒绝。$A_D$ 表示该组内存在一个成功集，且入选项全部与 $X_D$ 同号，零点任选符号。无需代表本身入选。令
$$
            S_D=\Pr(A_D^*)-\Pr(A_D)=\alpha g_D-\Pr(A_D).
$$
本篇将证，对充分大 $a$，只需依赖 $\sigma,m_0$，
$$
       \boxed{\quad S_D\ge \frac1{25}\,\alpha g_D u_D
                              \exp(-20\sigma^2 a^2).\quad} \tag{3}
$$

## 2　同时观察一批落后的组内成员

若 $u_D=0$ 结论直接成立。以下写 $u=u_D>0$。放宽 $A_D$，允许入选成员共享任一符号。对每个 $i\in D$，取包含 $i$ 的这种成功集的最大质量 $Q_i$，质量指权重乘 $\alpha$，无成功集时记零。若有同号成功集，取一个质量最大的，其中每个 $Q_i$ 恰为该质量。故
$$
        \Pr(A_D)\le\alpha\sum_{i\in D}w_i\,\mathbb E f(Q_i),
                  \quad f(q)=1/q\ (q>0),\quad f(0)=0.
$$

固定 $i$。以 $Z_i$ 的符号同时翻转整组，写 $x=|Z_i|$，则
$$
        Y_j(x)=\rho_{ij}x+V_j,\qquad
        V_j\sim N(0,s_{ij}^2).
$$
全部 $V_j$ 与 $x$ 独立。包含 $i$ 的同号成功集只允许正向。固定残差，$Q_i(x)$ 不减，其首次正值位置记为 $X$，则 $X\ge b_D,\ Q_i(X)\ge G(X)$。首次位置存在，因为集合有限且单项 $i$ 最终成功。记
$$
       \Delta=1-\int_X^\infty g(x)/Q_i(x)\,dx
             =\int_X^\infty
                 (1-G(X)/Q_i(x))\frac{g(x)}{G(X)}\,dx\ge0.
$$
这给出 $1-\mathbb Ef(Q_i)=\mathbb E\Delta$。

有 $\Pr(X>2a)<0.01$。确实，$z(g_D/2)\le 1.1a$ 对充分大 $a$ 一致成立，因为 $G(1.1a)/G(a)\to0$。在 $x=2a$，若至少一半组权重正向达到该门槛，则其中包括 $i$，且这批成员单独成功。否则用未达标组权重的期望和 Markov 不等式，概率至多为 $2\bar\Phi((2c-1.1)a/\sigma)$。

取所有 $s_{ij}\ge u$ 的成员组成 $J$，其组内权重 $M\ge u$。从 $J$ 中选出
$$
           -s_{ij}\le V_j\le-s_{ij}/2
$$
的成员，记这批成员的组内权重为 $L$。每个成员入选的概率至少为 $\phi(1)/2>0.12$。所以
$$
            \mathbb E[L\mathbf1_{\{X\le2a\}}]\ge0.11M . \tag{4}
$$
没有要求不同成员独立。

## 3　按是否已入选分两种情形

取 $X\le2a$。在 $X$ 处固定一个达到 $Q_i(X)$ 的集合。

* 若这个集合含有上面的任一落后成员，门槛至多为 $X-u/2$，故
$$
        \Delta\ge 1-G(X)/Q_i(X)
                 \ge 1-e^{-au/2}\ge u/2 .
$$
  第一条指数界用 $\lambda(y)\ge y$，且实际门槛至少为 $a$。最后一步用 $a\ge2,\ u\le0.01$。
* 否则，全部落后成员都可在 $X+d$ 加入，取
$$
           d=(2a\sigma^2+\sigma)/c\le 4\sigma^2a ,
$$
  这里 $a\ge1/\sigma$ 且 $1-c\le\sigma^2$。此时各落后成员均达到 $X$，原集合仍然成功。对 $x\ge X+d$ 有 $Q_i(x)\ge G(X)+\alpha g_D L$，且 $Q_i(x)\le\alpha g_D$，故
$$
          \Delta\ge L\,G(X+d)/G(X)
                   \ge L\exp(-20\sigma^2 a^2).
$$
  最后一步用 $X\le 2a$ 和 $\lambda(y)\le y+1/y$，在积分区间内该上界至多为 $4a$。

由 $u\le M$ 和 $L\le M$，两种情形都给出
$$
             \Delta\ge (u/2)(L/M)\exp(-20\sigma^2a^2).
$$
用 (4) 并按 $w_i$ 相加即得 (3)。这一步保留的是分位数 $u_D$，当一小批成员的权重和它们的距离都很小时，它可以比加权平均距离大得多。
