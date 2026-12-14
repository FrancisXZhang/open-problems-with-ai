# 464　通过每层的一次方差检查验证时间分散

2026-12-14。局部解析证明草稿，待独立复核。给出使用 [463](463-small-windows.md) 的一个充分条件，只涉及预先给定的分层、权重与相关阵。无需数值求解不动点。

## 1　条件

每个系统分为有限个非空层 $G_k$，层总重为 $b_k=\beta_{G_k}$。设有确定数 $t_k\ge1$ 和固定 $A>1$。下列条件均对系统序列而言。
$$
 \begin{aligned}
 &\min_k t_k\to\infty,\qquad
    \log(1/w_i)\le A t_k\quad(i\in G_k),\\
 &\sup_{x\ge1}\sum_{k:x\le t_k<2x} b_k\longrightarrow0 ,\\
 &\sum_k\sqrt{\operatorname{Var} H_{G_k}(t_k)}\longrightarrow0 .
 \end{aligned}\tag{1}
$$
每层的方差仅需二元正态概率，含对角。若每个 $[x,2x)$ 中的 $t_k$ 个数有统一上界 $N_0$，并且有某个固定 $\tau>0$ 使
$$
 R\succeq\tau\,\operatorname{diag}(R_{G_kG_k}:k),\tag{2}
$$
则 $\limsup\sup_{0<\alpha<1}F(\alpha)/\alpha\le1$。若只要求 (1)，仍有 [463 式 (7)](463-small-windows.md) 的对数界。

## 2　低于本层检查时间的权重

令 $L_r(t,u)$ 如 [461](461-count-increments.md)，现在允许 $0\le r\le1$。则 $L_r(t,u)\ge1$ 且对 $t,u$ 分别不减。事实上给定 $|X|=x$，另一投影绝对值超过任一门槛的条件概率为 $\Pr(|rx+\sqrt{1-r^2}N|\ge z(u))$，随 $x\ge0$ 不减。这可以对正态分布函数微分验证，$r=1$ 时为阶梯函数。再对 $x\ge z(t)$ 作条件平均即可。交换两个变量可得另一方向，零时刻两者都从 1 开始。

固定 [460](460-simultaneous-cutoffs.md) 的 $K,\delta$ 和任一组解。令 $I_k=\{i\in G_k:s_i\le t_k\}$，$U_k=\sum_{i\in I_k}w_i e^{s_i}\mathbf1_{\{W_i\ge s_i\}}$。由上述单调性，
$$
 \operatorname{Var} U_k
 =\sum_{i,l\in I_k}w_iw_l(L_{r_{il}}(s_i,s_l)-1)
 \le \operatorname{Var}H_{G_k}(t_k).
$$
同 460 第 4 节，$(1-e/K-\delta)\beta_{I_k}\le\sqrt{\operatorname{Var}U_k}$。故 $I=\bigcup_k I_k$ 的总重趋零。其余项在所在层满足
$$
 t_k<u_i=s_i+1\le1+\log(K/w_i)\le (A+1)t_k\tag{3}
$$
对充分靠后的系统成立。由 (1) 的第二行，将 $[x/(A+1),2x)$ 用固定数目的二倍区间覆盖，得到 463 式 (5)。

再验证 $v\to0$。由 (1) 中的权重分散条件，有 $\max b_k\to0$，但这本身不足以控制跨层相关。对任意固定 $B$，由 (3) 及 $\beta_I\to0$ 得 $\beta_{\{i:s_i\le B\}}\to0$。在剩余项对上用 $r^2\le 32 e^{z(B)^2 r/4}/z(B)^4$ 及 460 式 (1)，先取系统上极限，再令 $B\to\infty$ 即得。

## 3　避免一层被截成两个保留组

在 [462](462-window-reduction.md) 中取 $D>A+1$，将 $I$ 中的下标也放进丢弃集，额外损失的概率至多 $e\beta_I/d=o(1)$。保留组相隔一个倍率至少为 $D$ 的空档，而 (3) 中同层时间之比至多 $A+1$。因此每层余下的下标至多出现在一个保留组中。

注意 (2) 对合并后的组未必仍以相同常数成立，因为组内可能还存在跨层相关。
不过，对固定的分段参数 $M$，由 (3)，每个组包含的原层数至多为 $N_*=N_0(M+\lceil\log_2(A+1)\rceil+1)$。组内任意线性组合按层拆开，逐样本得
$$
  \left(\sum_k X_k\right)^2\le N_*\sum_k X_k^2 .
$$
取期望得到该组协方差不超过各层主子阵组成的块对角阵的 $N_*$ 倍。先在 (2) 中取保留项主子阵，再逐组使用这个上界，故 463 式 (1) 以常数 $\tau/N_*$ 成立。取极限时 $M$ 先固定，正好足够。应用 463 第 2–3 节即得结论。
