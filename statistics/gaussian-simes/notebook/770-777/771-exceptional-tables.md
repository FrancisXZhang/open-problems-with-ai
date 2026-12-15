# 771　中心质量过小的随机表，只保留粗界

2026-12-15。解析证明草稿，待独立复核。沿用 [764](../762-769/764-star-comparison.md) 至 [767](../762-769/767-sum-subsets.md)。本篇不要求 $s\ge b^{1+e}$。先假定 $\sum r_i^2<1$，并固定 $0<\kappa<1/2$ 使 $\max|r_i|\le1-\kappa$。常数可依赖 $\kappa$。小表含 $k\ge2$ 个旧项和中心，当前质量为 $t_i,s$，和为 $b$，取 $b$ 充分小。记
$$
 g_i(t)=t\min(1,r_i^2\ell(t)),\qquad \ell(t)=1+\log(1/t).
$$
对 $i\in K$，定义只依赖原系数和标签的非负数
$$
 A_{K,i}=
 \begin{cases}
 k!\prod_{l\in K\setminus\{i\}}r_l^2,&d_K^2\ge\kappa/4,\\
 m!\prod_{l\in J\setminus\{i\}}q_l^{(k)},&d_K^2<\kappa/4 .
 \end{cases}
$$
这里 $B_k,J,m,q_l^{(k)}$ 都由全表排序给出，见 765 和 767。对固定 $k,i$ 有
$$
 \sum_{|K|=k,\ i\in K} A_{K,i}\le C^k \tag{1}
$$
由 767 第 3 节和 758 第 4 节。

## 1　粗界

对只含 $K$ 与中心的表的混合差分，总有
$$
 \boxed{\quad
 |C_K|\le C^k s^{-2} b^{(k-2)/2}\sum_{i\in K} A_{K,i} g_i(t_i) .
 \quad} \tag{2}
$$
这个估计在 $s$ 很小时可能非常宽。下一篇只在罕见事件中使用。记 $h=\min(s,\min_i t_i)$，$L_b=\ell(b)$。以下利用
$$
 b^{k-1} L_b^k\le C^k b^{(k-2)/2},\qquad
 \ell(s)\le 1/s .
$$

## 2　剩余方差有正下界

若 $d_K^2\ge\kappa/4$，直接用 [762 式 (2)](../762-769/762-star-noise.md) 的证明。那里对 $Y$ 的积分分别按全轴和 $Ch/s$ 估计，对其他带按 $h\ell(h)$ 或 $h$ 估计，导出该式并不需要比较 $s,b$。

若 $h=s$，用完整导数集，任选 $i$，有 $g_i(t_i)\ge h r_i^2$，把 $\ell(h)=\ell(s)$ 并入 $s^{-2}$。若 $h=t_i$，当 $r_i^2\ell(h)\le1$，用完整导数集，将 $h\ell(h)r_i^2$ 归给 $g_i$。否则对 $i$ 只作差，导数集中去掉它，$g_i(t_i)=h$，对应的 $L_*$ 为 1。按 757 第 2 节的 Taylor 系数计算，均得到 (2)。

## 3　接近奇异

若 $d_K^2<\kappa/4$，按 [766](../762-769/766-transfer-derivatives.md) 的 $E_0,E_1$ 分区。在 $E_0$ 内，766 式 (1) 的证明唯一用到中心质量下界的地方是最小项为中心时的 $\ell(h)\le(1+e)L_b$。此时直接保留 $\ell(s)$。因此方括号可统一放宽为
$$
 \frac h s (b L_b)^k+h (L_b+\ell(s))(bL_b)^{k-1}.
$$
取 $i=a_1$，$g_i(t_i)\ge\kappa h/(2k)$。由 765 式 (5) 和 767 式 (2)，得到 (2) 所需上界。

在 $E_1$ 内，若 $h=t_i$ 且 $r_i^2\ell(h)\le1$，用 766 式 (3)，保留 $h\ell(h)r_i^2$。否则用 766 式 (2)，保留 $h$。按 767 第 1 节同样求和。在这两个积分中不涉及 $s$ 和 $b$ 的大小比较。因此 (2) 成立。

## 4　用于比较的二元下界

[764 式 (2)](../762-769/764-star-comparison.md) 对所有质量比给出
$$
 D(t_i,s;|r_i|)\ge c s\,g_i(t_i). \tag{3}
$$
第一行用 $\ell(\min(t_i,s))\ge\ell(t_i)$，第二行用 $M^{1-\delta}\ge M$。$g_i$ 单调不减，因为 $t\ell(t)$ 和 $t$ 都不减。于是对任何原始质量 $t_i,s$，在全表只保留相关 $r_i$，由 [758 第 2 节](../744-761/758-star-logarithms.md) 消去其他项的公式和随机质量只增不减，有
$$
 d_i^{\rm full}=\alpha-F_i\ge c (1-\alpha)s g_i(t_i). \tag{4}
$$
这个下界没有随项数衰减的指数因子。
