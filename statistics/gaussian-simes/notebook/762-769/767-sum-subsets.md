# 767　对接近奇异的相关子集求和

2026-12-15。解析证明草稿，待独立复核。沿用 [765](765-small-derivatives.md)、[766](766-transfer-derivatives.md)，$\max_i|r_i|\le1-\kappa$。记
$$
 q_i^{(k)}=r_i^2/P_k\quad(i\notin B_k).
$$
若 $P_k=0$ 则均置零。空积取 1。固定 $k$ 时这些确定权重之和至多为 1。

## 1　单张小表的界

设 $d_K^2<\kappa/4$，且 $s\ge b^{1+e}$，$0<e\le e_0$，$e_0$ 足够小。记 $D_i=D(t_i,s;|r_i|)$ 为二元余量。则对充分小 $b$，有仅依赖 $\kappa$ 的 $C,\gamma>0$，使
$$
 \boxed{\quad
 |C_K|\le C^k m! b^{\gamma(k-1)}
 \sum_{i\in K}D_i \prod_{l\in J\setminus\{i\}}q_l^{(k)} .
 \quad} \tag{1}
$$
先假设所有 $r_i>0$，对零系数差分直接为零。按 765 式 (3)，对任意 $J'\subseteq J$，
$$
 d_K^{-2|J'|}\prod_{l\in J'} r_l^2\le 2^{|J'|}\prod_{l\in J'}q_l^{(k)}. \tag{2}
$$

先看 766 的 $E_0$。指定 $i=a_1\in K\cap B_k$。由 [764 式 (2)](764-star-comparison.md) 和 $r_i^2\ge\kappa/(2k)$，
$$
 D_i\ge c h s/k .
$$
当 $k=2$，还可令 764 中的固定 $r_0$ 小于 $\sqrt{\kappa/4}$，从而 $D_i\ge c h s^{1-\delta}$。这是因为 $\min(t_i,s)\ge h$ 且 $\max(t_i,s)\ge s$。所以用 765 式 (5)、766 式 (1) 以及 (2)，对 $k\ge3$，除去 $C^k m! D_i\prod_{l\in J}q_l^{(k)}$ 后剩余至多为
$$
 L_b^k\left(\frac{b^k}{s^2}+\frac{b^{k-1}}s\right)
 \le 2 L_b^k b^{k-2-2e}.
$$
$k=2$ 时还可乘 $s^\delta\le b^\delta$。取 $e_0\le\min(1/8,\delta/8)$，与 764 一样，均有 $b^{\gamma(k-1)}$ 增益。

再看 $E_1$，指定 $i=l$ 为达到最小质量 $h$ 的旧标签。这里 $l\in J$，且 $k\ge3$。若 $D_l\ge c h s^{1-\delta}$ 对应 764 式 (2) 第二行，就对 $l$ 只作差，用 766 式 (2)，并在 (2) 中取 $J'=J\setminus\{l\}$。若对应第一行，则
$$
 D_l\ge c h s r_l^2\ell(h).
$$
此时用 766 式 (3)，在 765 式 (5) 中保留 $r_l^2$ 归给 $D_l$。由于分部积分，应用本篇 (2) 时仍只需 $J'=J\setminus\{l\}$。两种情形下，除去 $C^k m!D_l\prod_{i\in J\setminus\{l\}} q_i^{(k)}$，至多剩 $(b L_b)^{k-1}/s\le b^{k-2-e} L_b^{k-1}$。这证明 (1)。

## 2　还原独立项

全表原水平为 $\alpha$，原中心质量为 $s_0\ge\alpha^{1+e}$。对每个 $K$，用 [758 第 2、3 节](../744-761/758-star-logarithms.md) 的随机质量消去独立项。消去后 $s\ge s_0\ge b^{1+e}$，(1) 适用。$B_k,P_k,J$ 与随机质量无关。令 $d_i^{\rm full}=\alpha-F_i$ 为只保留第 $i$ 条相关时相对于原水平的余量。给定质量表时，保留一个相关的余量至少为 $2^{-k}D_i$。故用 758 的正权重积分并将 $2^k$ 并入 $C^k$，得
$$
 |C_K^{\rm full}|\le C^k m!\alpha^{\gamma(k-1)}
 \sum_{i\in K}d_i^{\rm full}\prod_{l\in J\setminus\{i\}}q_l^{(k)} . \tag{3}
$$

## 3　每个指定标签的总倍数

固定 $i,k$。$K\cap B_k$ 至多有 $2^{\lceil4k/\kappa\rceil}$ 种选择，可并入 $C^k$。给定这一选择后 $m$ 固定。

* 若 $i\in B_k$，则对所有 $m$ 元集 $J$ 求和，$m!\sum_J\prod_{l\in J}q_l^{(k)}\le1$。
* 若 $i\notin B_k$，则 $m\ge1$ 且 $i\in J$。对其余 $m-1$ 个标签求和，同一上界变成 $m!/(m-1)!=m$。

这只是非负展开和 $\sum q_i^{(k)}\le1$。因此 (3) 对所有满足 $d_K^2<\kappa/4$ 的 $k$ 元集的绝对值和至多为
$$
 C^k\alpha^{\gamma(k-1)}\sum_i d_i^{\rm full}. \tag{4}
$$
这一估计对全表剩余噪声没有固定下界要求。关键在于只为 $J$ 中的项支付阶乘，并且 $P_k$ 由整个排序决定，同一 $k$ 的所有子集共用。
