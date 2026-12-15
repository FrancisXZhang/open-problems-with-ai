# 870　在有序积分域上先除以未用质量

2026-12-15。解析证明草稿，待独立复核。沿用 [858](../853-861/858-star-reduction.md) 的 $F,F_h,\epsilon=\|R-I\|_{\rm op}$、$\beta=1/16$、$Q_*=\sum_{i\ne j} R_{ij}^2(w_i w_j)^{1+\beta}$。记
$$
 \delta=1-\alpha,\qquad t_i=\alpha w_i,\qquad
 d=\left(\delta^2+\sum_i t_i^2\right)^{1/2}.
$$
本篇用 $\nu$ 表示 Hermite 次数多指标，以免与标量 $d$ 混淆。

若 $2^{70}\epsilon\le d/2$，则
$$
 \boxed{\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{211}\epsilon\,d^{-3}\delta\,\alpha^{2+\beta}Q_* .
 \quad} \tag{1}
$$
与 858 式 (1) 比较，右边的 $\delta$ 出现在分子。固定权重让 $\alpha$ 趋于 1 时，$d$ 有正下界。

## 1　归一化的投影

令 $J$ 为 $\nu$ 的支撑，$k=|J|\ge1$，$\nu_i$ 为正偶数，$\sum_{i\in J}\nu_i=2n$。用 [853](../853-861/853-analytic-split.md) 的独立投影 $P_\nu$ 和 $A(s)$，即仅在 $J$ 上接受的指示量对 $\prod_{i\in J}h_{\nu_i}(z_{p_i})\,dp_i$ 的积分。由 [842 式 (1)](../837-846/842-weighted-pair.md) 的有符号版本，
$$
 P_\nu=-\delta\,\mathbb E\left[\frac{A(T)}{1-\sum_{i\in J}T_i}\right].
$$
对 $0<\theta_i\le1/4$，证明
$$
 |P_\nu|\le \delta\,2^{32n} d^{-k}
       \prod_{i\in J}\theta_i^{-\nu_i/2-1}
                \min(1,k t_i)^{1-\theta_i}. \tag{2}
$$

对 $A(s)/(1-\sum s_i)$ 采用 853 的全混合差分。它仍在各质量为零的面上消失。在 [847 式 (1)](../847-852/847-sorted-simplex.md) 的每个排列内，Jacobian 是 $\prod_{j=1}^k B_j$，而 $B_k=1-\sum s_i$。故先在被积函数中把末因子消去。其余过程仍分为 $\lambda_i$ 与 $\eta_i$ 两类，取 $\eta_i$ 的位置进行求导和二进制分档，其他位置直接展开端点。

## 2　更大的辅助积分域

对每个分档按 [853 第 3 节](../853-861/853-analytic-split.md) 取复半径 $\delta_i$。原上端点为 1。现在固定辅助上端点为 2，质量为 $s_i^*=s_i+\delta_i$。因为 $\sum_i\delta_i\le 1/64$，有 $B_k^*=2-\sum_i s_i^*\ge1/2$。它控制原末因子所有复扰动的模，故由 847 第 2 节的非负线性组合，
$$
 \left|\prod_{j<k}B_j(s+\zeta,1;u)\right|
 \le\prod_{j<k} B_j^*
 \le 2\prod_{j\le k} B_j^* .
$$
扰动后的原 p 值仍在以原 $p_j$ 为中心、半径 $p_j/64$ 的圆盘内。辅助实坐标满足
$$
 p_j\le p_j^*\le 3p_j,
$$
因为质量增加部分至多 $p_j/64$，而上端点增加 1 的贡献为 $\prod_{\ell=j}^k u_\ell\le p_j$。这里仅用 $p^*$ 计体积，无需把正态分位函数延拓到整个 $(0,2)$。

仍按原标号固定区间后，对 $p^*$ 换元的各排列互不相交。现将 853 的常数逐一放宽。每个位置可提取 $256\cdot2^{\nu_i}\theta_i^{-\nu_i/2}$，因为 $|h_{\nu_i}|$ 的界中多至 $3^{1/4}$ 的因子，低端函数的上界可放大至 $36\min(1,(a_i/p_i^*)^2)$。未求导位置仍积分至 2。求导位置的区间改为 $(b_i,6b_i]$，故几何求和后至多 $2^{15}r a_i^{-\theta_i}/\theta_i$。确实，乘上 $64r/b_i$ 后，单档至多为 $64\cdot6^2 r b_i^{-\theta_i}\min(1,b_i/a_i)$，两个级数合计至多再乘 $6a_i^{-\theta_i}/\theta_i$，此处级数指对 $b_i^{-\theta_i}\min(1,b_i/a_i)$ 的求和。

长方体积分中出现的 $r$ 个 $T_i$ 的混合矩用 [869 式 (2)](869-distinct-paths.md)，贡献 $(16/d)^r\prod t_i$。最后用 $r t_i\le k t_i=a_i$，并核对
$$
 2\cdot256^k 2^{2n}(2^{15})^k16^k3^k\le 2^{32n},
$$
得到 (2)。无求导位置时也可采用同一上端点变换。

## 3　回到星形余项

在 (2) 取全部 $\theta_i=1/32$，得到
$$
 |P_\nu|\le\delta\,2^{42n}d^{-n}
              \prod_{i\in J}\min(1,k t_i)^{31/32}.
$$
这与 858 式 (2) 相比，将 $2^{36n}\delta^{-n}$ 换为 $\delta\,2^{42n}d^{-n}$。858 第 2、4 节是逐次数的线性估计，星形消去、两次求导及三角形分类均不依赖上述系数。故固定 $n$ 的余项绝对值之和至多为
$$
 \delta\,2^{70n}d^{-n}\epsilon^{n-2}\alpha^{2+\beta} Q_* .
$$
这里在原 $2^{60n}$ 上乘 $2^{6n}$ 后再放宽。对 $n\ge3$ 用公比 $2^{70}\epsilon/d\le1/2$ 求和，得到 (1)。
