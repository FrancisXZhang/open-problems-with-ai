# 1069　允许每行有部分相关系数任取，包括零

2026-12-15。计算机辅助证明草稿，待独立复核。继续用 [1063](1063-first-level.md) 的有限项数、任意正权重、半正定高斯模型和最大成功集。权重和为 1，$r_{ij}=|\rho_{ij}|$，$0<\alpha\le1/20$。令
$$
        c=0.70,\qquad e=10^{-6},\qquad
        e_i=\sum_{j:r_{ij}<c}w_j .
$$
本篇与 [1070](1070-exception-costs.md) 证明下述充分条件，
$$
         \boxed{\quad e_i\le e\text{ 对每个 }i
                     \quad\Longrightarrow\quad F\le\alpha .\quad} \tag{1}
$$
等号仅在全部 p 值相同时成立。这里以每行的低相关项总权重为条件。这些项可以与本行完全不相关。并非只允许整个系统有极少数这样的对。

## 1　为什么这一范围确实包含零相关

等权时，若 $m=10^6$，每个检验可以有一个伙伴与它的相关为零。例如取独立标准正态 $X,Y,N_3,\ldots,N_m$，令
$$
 Z_1=X,\qquad Z_2=Y,\qquad
 Z_k=0.7X+0.7Y+\sqrt{0.02}N_k\quad(3\le k\le m).
$$
第三项起每项的方差为 1，彼此相关为 $0.98$，和前两项各有 $0.7$ 的相关。这是正定阵。将所有变量复制相同次得到任意大规模的奇异例子。把 $X,Y$ 两组各换成相同大小、组内完全相同的标签，还可让不同组之间有很多个零相关对。要保留正定性且增加零相关对，可将上式的 $0.7$ 先提高到 $0.705$，相应把 $0.02$ 换成 $1-2(0.705)^2$，再给每个复制标签加入足够小且相互独立的正态噪声并标准化。原先为零的相关仍为零，原先超过 $0.7$ 的仍超过 $0.7$。

## 2　只为部分标签建立正向规则

固定 $i$，用 1063 的调号条件表示 $Y_j(x)=r_jx+V_j$，$r_j=r_{ij}$，$x=|Z_i|$。取
$$
 \begin{gathered}
 a_0=1.9599,\quad a=G^{-1}(\alpha),\quad s=a/a_0\ge1,\quad
 d_0=0.04,\quad d=d_0/s^2,\\
 \sigma=\sqrt{1-c^2},\qquad \eta=(1-c)/\sigma,\quad v=c/\sigma,
 \quad B=3.2,\quad U=2.4,\quad \kappa=(\eta B)^2/2.
 \end{gathered}
$$
将标签分成三部分，
$$
       P_i=\{j:r_j\ge c\},\quad M_i=\{j:d\le r_j<c\},
       \quad O_i=\{j:r_j<d\}.
$$
用 $P_i\cup M_i$ 建立含 $i$ 的正向规则 $Q(x)$，保留每一项的原权重。它随 $x$ 不减。实际双侧集合仍使用所有标签。$X,p,\Delta,D,C,H_i$ 沿用 1063 的定义，仍有
$$
               1-H_i\ge D-\mathbb E C .
$$
本篇下界 $D$，下一篇上界 $\mathbb E C$。记
$$
          W_i=\sum_{j\in P_i}w_j\frac{\sqrt{1-r_j^2}}{\sigma}
                \in[0,1],\qquad b=\text{任一 }X\text{ 的中位数}.
$$

## 3　正向部分

[1064](1064-entry-spread.md) 前三节适用于正向规则中有斜率下界 $d$ 的子表。确实，其中只用了 $i$ 在表中、$Q$ 初次非零时至少为 $G(X)/\alpha$ 以及每个正向候选成员的残差范数上界。子表权重和可以小于 1。在 1064 式 (3) 中可用 $K_0/s^2$ 取代 $K$，其中
$$
   k_0=\lambda(a_0)\sqrt{1-d_0^2},\qquad
   K_0=2\phi(0)d_0\,k_0/\lambda(k_0).
$$
这是因为 $d/\sqrt{1-d^2}\ge d_0/s^2$，$\lambda(a_0)\sqrt{1-d^2}\ge k_0$，且 $x/\lambda(x)$ 递增。

**$b\le sB$ 时。** 采用 [1065](1065-entry-prices.md) 的逐项估计，只保留 $j\in P_i$，这些项仍满足 $r_j\ge c$，且保留的权重和至多为 1。该篇式 (1) 中的 $A$ 是当前子表的初次入选集合。取 $\mu=0.235,\ L=0.8$，令 $J_0$ 为该篇第 3 节中将 $K$ 换为 $K_0$ 的积分。由
$$
          \frac1{1+s^2\mu/K_0}\ge\frac{s^{-2}}{1+\mu/K_0}
$$
及该篇式 (4)，有
$$
              D\ge J_0\,s^{-4}e^{-\kappa(s^2-1)} W_i,
                     \qquad J_0>0.00230. \tag{2}
$$

**$b\ge sB$ 时。** 在 1064 第 4 节中只数 $P_i$ 的成员。它们的权重和至少为 $1-e$。因此在 [1066 式 (2)](1066-entry-range.md) 中改用
$$
 R(u)=\left[(1-e)\bar\Phi(\eta u)-G(u)/G(a_0)\right]_+,\qquad
 H_0=\frac{K_0}{2\phi(0)}\int_U^B I(R(u))\,du .
$$
1066 式 (4) 仍然适用，因为 $U^2(1-\eta^2)>a_0\lambda(a_0)$。按其第 1 节缩放并用上面的周长系数 $K_0/s^2$，得到
$$
              D\ge H_0\,s^{-2}e^{-\kappa(s^2-1)} W_i,
                    \qquad H_0>0.00125. \tag{3}
$$
这里最后用 $W_i\le1$ 放宽。两个分支中 $s$ 的不同幂次将分别保留。常数见[核验程序](../checks/check_sparse_exceptions.py)及[日志](../results/sparse-exceptions-checks.txt)。
