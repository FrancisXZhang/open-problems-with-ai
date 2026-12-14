# 522　以各组比例的最小值衡量未拒绝

2026-12-14。局部证明草稿，待独立复核。记号见 [521](521-unrestricted-comparison.md)。本篇改变 [516](../512-520/516-witness.md) 中衡量余量的尺度。$T,B$ 始终为给定同一个 $Y$ 后独立抽取的两张表。

## 1　箱形区域

对每个组排列 $\sigma$，令 $A_j^\sigma$ 是以组 $j$ 结束的前缀，$p^\sigma_j=\alpha W(A_j^\sigma)$。定义
$$
 a_j^\sigma(y,h)=\sum_{i\in C_j}\pi_i\mathbf1_{\{p_i(y)>p^\sigma_j+h\}},\qquad
 Q^\sigma(y,h)=\prod_j a_j^\sigma(y,h).
$$
当 $Y=y$ 时，$\psi_B<-h$ 等价于至少一个排列满足 $p_{B_j}>p^\sigma_j+h$ 对每个组都成立。由左向右按选中的 p 值递增排序，反向对每个非空组集看其在排列中最后出现的成员。因各组抽样独立，每个指定排列的条件概率恰是 $Q^\sigma(y,h)$。这里没有把不同高斯变量的概率相乘。

固定小的 $k>0$，使 $2k<(1-\alpha_1)/2$。引入随机量
$$
 R(y)=\sup\{0<x\le1:\ \exists \sigma,\,
                        \min_j a_j^\sigma(y,k x)\ge x\},\qquad\sup\varnothing=0.
$$
可将上确界限于有理数。$R>0$ 恰当 $f>0$，因为严格未拒绝的一张表给出正的门槛差和正的抽样权重。无需假设上确界达到。

## 2　两类事件

存在固定 $b,\beta>0$，与 $k$ 无关。令
$$
 M=\{R>0,\ \Pr_T(\psi_T\ge bR\mid Y)\ge\beta\},\qquad
 K_T=\{0\le\psi_T<kR\}.
$$
对所有充分小的固定 $k$，当 $\Delta\to0$ 时
$$
 \boxed{\quad\mathbb E[I f\mathbf1_{M^c}]=o(D),\qquad \Pr(K_T)\le P+C D .\quad} \tag{1}
$$
$C$ 可对这些 $k$ 一致选取。$o(D)$ 项可依赖 $k$。

在 $I=1$ 时，按固定顺序选一个成功集合，设其各组入选比例为 $q_j$。取固定小的 $\tau>0$。记
$$
 A=\{j:q_j\ge\tau\},\quad
 d=\sum_{j\in A}W_j(1-q_j),\quad
 e=\sum_{j\notin A}W_jq_j\le\tau,\quad
 q=W(A)-d+e .
$$
取 $b=\alpha_0\lambda/4$，$\beta=\tau^n$，$\tau\le\min(1/4,\lambda/8)$。若 $A$ 非空，称在 $A$ 各组都抽到入选者的表为符合选择的表。其概率至少为 $\beta$，也至少为 $1-d/\lambda$，每张都有 $\psi_T\ge\alpha(d-e)$。若 $A$ 为空，$q\le\tau$。由 [515](../512-520/515-small-shares.md) 式 (3)，取 $\tau\le q_0$，$k\le k_0$，这部分对左边两个量中的 $I=1$ 部分都只贡献 $o(D)$。

## 3　$A$ 非空且 $d\ge2e$

对每个排列，取 $A$ 最后出现的组 $j$。此时 $p^\sigma_j\ge\alpha W(A)$，该组入选者全都满足 $p_i\le\alpha q\le p^\sigma_j$。故 $a_j^\sigma(Y,0)\le d/\lambda$，从而 $R\le d/\lambda$。符合选择的表都有 $\psi_T\ge\alpha_0 d/2\ge bR$。因此当 $f>0$ 时必在 $M$ 上。

若还有 $K_T$，再抽一张表 $B$，以至少 $\beta$ 的概率有 $\psi_B\ge bR$。用 [514](../512-520/514-radial-gaps.md) 式 (3)，其中 $x=R$，得本节对 $\Pr(K_T)$ 的贡献至多 $C_b kD/\beta$。

## 4　$A$ 非空且 $d<2e$

此时 $e>0$。仍取每个排列中 $A$ 的最后一组。若 $kx>e$，该组的入选者均有 $p_i\le\alpha q\le p^\sigma_j+e$，故 $a_j^\sigma(Y,kx)\le d/\lambda<2e/\lambda$。取 $k\le\lambda/2$，$kx>e$ 与 $\min_j a_j^\sigma(Y,kx)\ge x$ 不相容。因此 $kR\le e$。

由 [516](../512-520/516-witness.md) 第 3 节，在本节情形下
$$
 \Pr_B\{\psi_B\ge d_1\mid Y\}\ge e/2,\qquad d_1=\alpha_0\lambda/2 .
$$
若 $K_T$ 发生则 $0\le\psi_T<e$，由 515 式 (1) 取 $w=e/2$、$C_1=2$ 即得 $o(D)$。在这里固定 $\tau$ 足够小，此后 $\beta$ 也固定。

最后处理 $M^c$ 上 $f>0$ 的部分。至少 $3/4-\beta\ge1/2$ 比例的表符合选择且 $\psi_T<bR$，于是 $-e\le\psi_T<(b/k)e$。对固定的 $k$ 取充分小的 $e_k>0$，当 $e\le e_k$ 时用 515 式 (1)，$C_1=2\max(1,b/k)$，得到此事件的概率为 $o(D)$。若 $e>e_k$，则至少 $e_k/2$ 比例的表有余量 $\ge d_1$。将它们和所有未拒绝表配对，用 514 式 (5) 的固定正余量推论，得到这部分 $f$ 的积分为 $o(D)$。这一步只缩小 $e_k$，不改变 $\tau,\beta$。

在 $I=0$ 上，$K_T$ 的概率贡献至多为 $P$。合并得 (1)。
