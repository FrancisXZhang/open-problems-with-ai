# 521　任意相关下，用随机代表压缩足够集中的组

2026-12-14。局部证明草稿，待独立复核。目标是从 [513](../512-520/513-disagreement.md) 中去掉各组在公共空间以外相互独立的假设。下文不用 [517](../512-520/517-persistence.md) 的箱形区域概率乘法，也不用 [519](../512-520/519-exponential-error.md) 的误差估计。一般双侧高斯 Simes 猜想仍未解决。

## 1　命题

固定组数 $n\ge1$、组重下界 $\lambda>0$ 和内部水平区间 $0<\alpha_0\le\alpha\le\alpha_1<1$。在任意有限维取标准高斯向量 $Y$ 和有限个单位向量 $u_i$，令
$$
 p_i=G(|\langle u_i,Y\rangle|),\qquad G(x)=2\bar\Phi(x),\qquad z_p=G^{-1}(p).
$$
正权重 $w_i$ 合计为 1。若存在非空集合 $S$ 使 $p_i\le\alpha\sum_{l\in S}w_l$ 对所有 $i\in S$ 成立，就令 $I=1$，否则 $I=0$。等权时即为原检验。用 $C_j$ 表示第 $j$ 组，写
$$
 W_j=\sum_{i\in C_j}w_i\ge\lambda,\qquad \pi_i=w_i/W_j,\qquad
 \Delta=\max_{j}\max_{i,l\in C_j}\sqrt{1-\langle u_i,u_l\rangle^2}.
$$
各组按 $\pi_i$ 独立抽一位代表，用整组权重 $W_j$。抽样独立于高斯向量。表 $T$ 的余量记为
$$
 \psi_T=\max_{\varnothing\ne A\subseteq[n]}\ \min_{j\in A}
        \{\alpha W(A)-p_{T_j}\},\qquad W(A)=\sum_{j\in A} W_j .
$$
表拒绝当且仅当 $\psi_T\ge0$。令 $s=\Pr_T(\psi_T\ge0\mid Y)$，$f=1-s$，并设
$$
 F=\mathbb E I,\qquad \bar F=\mathbb E s,\qquad D=\mathbb E[s f].
$$
在同一份数据上独立抽两张表，它们的决定不同的概率是 $2D$。

**命题。** 给定任意 $0<\eta<1$，存在只依赖 $n,\lambda,\alpha_0,\alpha_1,\eta$ 的 $\delta_*>0$，使
$$
 \boxed{\quad \Delta\le\delta_*\quad\Longrightarrow\quad F+(1-\eta)D\le\bar F .\quad} \tag{1}
$$
允许任意正负相关和奇异阵，没有整体秩、单项权重比、组内成员数或组间距离的附加条件。没有算出实用的 $\delta_*$。由 [520](../512-520/520-sharpness.md) 的四变量例子，在允许 $\alpha=1/2$ 的一般版本中，1 不能换成更大的统一极限系数。

若另有组间绝对相关至多固定的 $\rho_0<1$，则由 [510](../498-511/510-random-representatives.md) 的两个端点和本命题覆盖中间闭区间，对于充分小的 $\Delta$ 可在全部 $0<\alpha<1$ 上得到 $F\le\bar F$。这里没有声称带 $(1-\eta)D$ 的版本一直到两个端点。

## 2　意义和限制

在适用范围内，每个固定水平上，若原表违反 Simes 不等式，必有一个只含 $n$ 项的代表表在同一水平违反加权不等式。对任意给定的正有理权重，可以复制成等权表。该归约没有给出任意系统所需的分组，也没有证明所有代表表都满足 Simes 不等式。

## 3　证明路线

保留第 513 篇的 $L=\mathbb E[I f]$ 和 $P=\mathbb E[(1-I)s]$。证明对任意小的固定 $\epsilon>0$，当 $\Delta$ 充分小时
$$
 L\le\epsilon(P+D). \tag{2}
$$
因 $D\le P+L$，$\bar F-F=P-L$，取 $\epsilon\le\eta/8$ 即得 (1)。以下 $o(D)$ 均指绝对值至多为 $b(\Delta)D$ 且 $b(\Delta)\to0$，不除以 $D$。若 $\Delta=0$，组内双侧 p 值完全相同，原表等同于每一张代表表。

* [522](522-marginal-scale.md) 用各组一维的过线比例替换原来的整表失败比例，给出需要控制的两类事件。
* [523](523-localize-pair.md) 把问题缩到两张表张成空间内的一段短径向区间，并选出各组都保留足够比例的排列。
* [524](524-forward-count.md) 固定其中一组以外的代表，按剩余高斯投影的绝对值排序，证明回退中可保留足够多的成员。
* [525](525-inverse-count.md) 限制回退后同一点可能收到的原始选择的总权重，防止重复计数。这个上界和第 524 篇方向相反，两者都需要。
* [526](526-change-variables.md) 作换元和积分，给出参数选择顺序并证明 (2)。

只在上述两张表的联合张成空间内同时缩放。这个空间随两次抽样而变，维数至多为 $2n$。整项检验可以使用任意多个共同的高斯变量。
