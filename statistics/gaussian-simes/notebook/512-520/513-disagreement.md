# 513　用两次选代表时的决定分歧衡量误报率之差

2026-12-14。局部证明草稿，待独立复核。相关背景见 [500](../498-511/500-cluster-question.md) 和 [510](../498-511/510-random-representatives.md)。[512](512-invisible-group.md) 说明，组内方向有差别，并不保证可以严格增大误报概率。这里允许代表阵奇异，改用同一份数据上两种选择的实际决定分歧。

## 1　设置与结论

固定组数 $n$、组重下界 $\lambda>0$ 和 $0<\alpha_0\le\alpha\le\alpha_1<1$。单位方向 $u_i$ 对应标准高斯向量 $Y$ 的投影，$p_i=G(|\langle u_i,Y\rangle|)$，$G(x)=2\bar\Phi(x)$，$z_p=G^{-1}(p)$。正权重合计 1。第 $j$ 组的总权重为 $W_j\ge\lambda$。记
$$
 \Delta=\max_{j}\max_{i,l\in C_j}
              \sqrt{1-\langle u_i,u_l\rangle^2}.
$$
取一个维数至多为固定常数 $d_0$ 的公共子空间 $H_0$。假设各组在 $H_0^\perp$ 上的投影所张成的子空间两两正交。即给定公共高斯变量后，各组条件独立。组内相关任意。若只有一组包含任意多项，其他各组各一项，可取那些单项的张成空间为 $H_0$。此时与其他各项之间的相关没有限制。

令 $I$ 为原检验的拒绝指示。即存在非空指标集，每个成员的 p 值不超过 $\alpha$ 乘该集总权重。每组按组内权重比例独立抽一项，保留整组权重，所成代表表记作 $T$。令
$$
 s(Y)=\Pr_T(T\text{ 拒绝}\mid Y),\qquad f(Y)=1-s(Y),\qquad
 D=\mathbb E[s f] .
$$
在同一 $Y$ 上独立抽两张表，决定不同的概率为 $2D$。记 $F=\mathbb E I$，$\bar F=\mathbb E s$。

**命题。** 对任意 $0<\eta<1$，存在只依赖上述固定参数和 $\eta$ 的 $\delta_*>0$，当 $\Delta\le\delta_*$ 时
$$
 \boxed{\qquad F+(1-\eta)D\le\bar F .\qquad} \tag{1}
$$
没有要求单项权重下界、整体秩上界、组间相关上界或代表阵最小特征值下界。常数尚未数值化。此处控制的是和压缩后系统的差。代表系统本身的 Simes 问题可以仍然未解。

若还要求组间绝对相关至多固定的 $\rho_0<1$，则结合 [510](../498-511/510-random-representatives.md) 的两个端点结论，充分小的 $\Delta$ 对全部 $0<\alpha<1$ 都有 $F\le\bar F$。式 (1) 中的系数只在内部闭区间上主张。

## 2　证明安排

设 $L=\mathbb E[I f]$，$P=\mathbb E[(1-I)s]$。前者是原表拒绝而抽样表未拒绝的概率，后者相反。于是
$$
 \bar F-F=P-L,\qquad D\le P+L .
$$
我们证明对任意 $\epsilon>0$，$\Delta$ 充分小时 $L\le\epsilon(P+D)$。由 $(1-\epsilon)L\le2\epsilon P$ 即得 (1)，包括 $D=0$ 的情形。所有 $o(D)$ 均指绝对值被 $b(\Delta)D$ 控制，$b(\Delta)\to0$，无须用 $D$ 作除数。

写 $W(A)=\sum_{j\in A}W_j$，定义代表表余量
$$
 \psi_T(Y)=\max_{\varnothing\ne A\subseteq[n]}
  \min_{j\in A}\{\alpha W(A)-p_{T_j}\}.
$$
表 $T$ 拒绝恰当 $\psi_T\ge0$。以下两种事件只涉及代表表。给定 $b,\beta>0$ 和小常数 $k>0$，令
$$
 \begin{aligned}
 M&=\{ f>0,\ \Pr_T(\psi_T\ge b f\mid Y)\ge\beta\},\\
 K_T&=\{0\le\psi_T< k x,\,
       \Pr_B(\psi_B<-k x\mid Y)\ge x
       \text{ 对某个 }0<x\le1\}.
 \end{aligned}
$$
$B$ 是另抽的一张表。事件 $K_T$ 中可以只取有理 $x$，因为稍减小 $x$ 保持两不等式。

* [514](514-radial-gaps.md) 和 [515](515-small-shares.md) 比较两张代表表。这两篇不用条件独立。
* [516](516-witness.md) 证明，存在固定的 $b,\beta>0$ 使 $\mathbb E[I f\mathbf1_{M^c}]=o(D)$，并且对每个充分小的固定 $k$ 有 $\Pr(K_T)\le P+C D$，同样不用条件独立。
* [517](517-persistence.md) 和 [518](518-integration.md) 证明，给定上述 $b,\beta$ 及任意 $\epsilon>0$，可先选 $k$ 充分小，再取 $\Delta$ 充分小，使 $\mathbb E[f\mathbf1_M]\le\epsilon(P+D)$。条件独立只用于 517 的一个箱形区域比较。

合并并调整 $\epsilon$ 得结论。
