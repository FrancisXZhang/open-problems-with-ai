# 856　经过同一顶点的边占全部或只差一条

2026-12-15。解析证明草稿，待独立复核。用 [855](855-two-edge-derivatives.md) 的记号。$0<\alpha\le1/100$，$A=R-I$，$B_{ij}=A_{ij}\sqrt{L_iL_j}$，$\epsilon=\|B\|_{\rm op}\le1/4$。令 $n\ge3$，对全偶次数 $d$，$\sum_i d_i=2n$，只考虑支撑大小至少为 3 的项。$h$ 仍是在支撑内取最小权重的顶点。证明
$$
 \boxed{\quad\sum_{d:\,d_h\ge n-1}|P_d c_d(A)|
      \le 2^{45n}\alpha^2 Q\epsilon^{n-2} .\quad} \tag{1}
$$
用 [844 式 (4)](../837-846/844-log-weights.md) 的多重图。若 $d_h>n$，没有对应图。其余情况都是星形或在星形上另加一条边。这里说的是单项式的图，原矩阵无须有星形结构。

## 1　全部经过 $h$

若 $d_h=n$，则 $n=2p$。每个其余顶点 $l$ 与 $h$ 之间有 $2s_l$ 条边，$\sum_{l\ne h}s_l=p$，至少两个 $s_l$ 为正。其阶乘系数至多为
$$
 \sqrt{(2p)!}\prod_{l\ne h}\frac1{\sqrt{(2s_l)!}}
 \le 2^p\frac{p!}{\prod_{l\ne h}s_l!}.
$$

在叶子中取 $j$ 使 $L_j$ 最小，并列取首个。用 [843 式 (1)](../837-846/843-three-derivatives.md) 于 $h,j$。把全部边的 $|A_{hl}|$ 换成 $|B_{hl}|/\sqrt{L_hL_l}$ 后，$h,j$ 的对数因子完全抵消，其余叶子贡献 $\prod_{l\ne h,j}L_l^{-s_l}\le1/L_j$。因此投影乘以边权绝对值的积至多
$$
 2^{14n}\alpha^2 Q_{hj}\prod_{l\ne h}|B_{hl}|^{2s_l-2\mathbf1_{l=j}}.
$$
这里 $w_hw_j B_{hj}^2/L_j=Q_{hj}$，因为 $L_h\ge L_j$。

固定 $h,j$，上界中的 $s$ 可以放宽到仅要求 $s_j\ge1$、总和为 $p$。由多项式定理，计入阶乘系数后，除 $2^{14n}\alpha^2 Q_{hj}$ 外的和至多
$$
 2^p p\left(\sum_l B_{hl}^2\right)^{p-1}
 \le 2^p p\,\epsilon^{n-2}.
$$
这是用 $1\le s_j$ 后对多项式求导。对 $h,j$ 求和即得相应界。

## 2　只差一条边

若 $d_h=n-1$，则 $n=2p+1$。唯一不经过 $h$ 的边记为 $ab$。偶度要求 $ha,hb$ 的边数为奇数，其余均为偶数。去掉三角形 $ha,hb,ab$，余下为星形，边重 $2s_l$，$\sum s_l=p-1$。阶乘系数至多
$$
 2^{p+1}\frac{p!}{\prod s_l!}.
$$
确实，对 $a,b$ 两个位置，用 $\sqrt{(2s+2)!}/(2s+1)!\le\sqrt{2}/s!$，其余同第 1 节。

对全支撑用 [853 式 (1)](853-analytic-split.md)，所有位置取 $\theta_l=1/6$。只保留三角形的三项质量，其他位置的最小值因子均至多为 1。因 $k\le n$，得到
$$
 |P_d|\le 2^{26n}6^{n+k} k^{5/2}\alpha^{5/2}(w_hw_aw_b)^{5/6}
 \le 2^{36n}\alpha^2(w_hw_aw_b)^{5/6}.
$$
固定 $h,a,b$，余下星形边权连同阶乘系数求和，至多为
$$
 2^{p+1}p\left(\sum_l A_{hl}^2\right)^{p-1}
 \le 2^{p+1}p\,\epsilon^{n-3}.
$$
此步保留三角形的三个 $|A|$ 因子，行平方和用 $|A_{ij}|\le |B_{ij}|$。

## 3　保留三角形权重

置非负对称矩阵
$$
 H_{ij}=|A_{ij}|\sqrt{w_iw_j},\qquad
 K_{ij}=|A_{ij}|(w_iw_j)^{1/4},\qquad
 U_{ij}=H_{ij}^{2/3}K_{ij}^{1/3}.
$$
则 $\|H\|_F^2\le Q$，且
$$
 \|K\|_F^2=\sum_{i,j} A_{ij}^2\sqrt{w_iw_j}
 \le\sum_i w_i\sum_j A_{ij}^2\le\epsilon^2.
$$
三角形的三个 $|A|$ 与 $(w_hw_aw_b)^{5/6}$ 相乘，恰为 $U_{ha}U_{hb}U_{ab}$。对所有有序标号求和，按 Hölder 得
$$
 \operatorname{tr}(U^3)\le\|U\|_F^3
 \le\|H\|_F^2\|K\|_F\le Q\epsilon .
$$
这里没有用逐项绝对值矩阵的算子范数界。合并第 2 节得到 $2^{36n+p+1}p\,\alpha^2 Q\epsilon^{n-2}$ 的界。与第 1 节按 $n$ 的奇偶性择一，均蕴含 (1)。
