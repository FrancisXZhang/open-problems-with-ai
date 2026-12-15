# 858　用一批完整的星形模型逼近全表拒绝率

2026-12-15。解析证明草稿，待独立复核。以下不再对权重的对数加权。代价是误差依赖 $1-\alpha$。先给出一个对星形与其余项的分解，不对星形余量的符号作假设。

## 1　命题

给 $m$ 个检验正权重，和为 1。按权重从大到小编号，允许并列。置
$$
 t_i=\alpha w_i,\quad \delta=1-\alpha,\quad 0<\alpha<1,
 \qquad A=R-I,\quad \epsilon=\|A\|_{\rm op}.
$$
$F$ 为 [857](857-signed-spectrum.md) 的加权双侧高斯拒绝概率。对每个 $h$，只保留 $A$ 中 $hj,jh$ 且 $j<h$ 的元素，其余置零，所得矩阵记为 $A^{[h]}$。令 $F_h$ 为相关阵 $I+A^{[h]}$ 下的全表拒绝率，所有质量不变。因为 $\sum_{j<h}A_{hj}^2\le\epsilon^2$，在下列条件下这些矩阵均正定。

取 $\beta=1/16$，令
$$
 Q_*=\sum_{i\ne j} A_{ij}^2(w_i w_j)^{1+\beta}.
$$
若 $2^{60}\epsilon\le\delta/2$，则
$$
 \boxed{\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{181}\epsilon\,\delta^{-3}\alpha^{2+\beta}Q_* .
 \quad} \tag{1}
$$
每个星形中心的权重不大于任何一个相邻叶子的权重。允许某些中心没有邻居，这时其余量为零。若 $\epsilon=0$，由独立性等式即知 (1)。以下取 $\epsilon>0$。

## 2　哪些系数完整相消

按 [855 第 2 节](855-two-edge-derivatives.md) 的生成函数定义 $c_d(A)$。$d$ 为全偶多指标，$2n=\sum d_i>0$，支撑为 $J$，$|J|=k$。令 $h=\max J$，故 $w_h=\min_{l\in J}w_l$。若某项的非空支撑是 $J$，则唯一可能贡献它的星形是以 $h$ 为中心的那一个。事实上所有出现的边必须同时经过中心，且另一端标号更小。因此
$$
 \sum_a c_d(A^{[a]})=
 \begin{cases}
 c_d(A)& d_h=n,\\
 0&d_h\ne n .
 \end{cases}
$$
当 $d_h=n$ 时，每张对应图的所有边必经过 $h$。当 $d_h>n$ 时连原系数也为零。只有两个顶点的非零系数全部被抵消，单顶点不出现。

由 [103 第 4 节](../101-141/103-symmetric-hermite.md) 的平方可积性及逐坐标偶性，(1) 左边至多是 $k\ge3$、$d_h<n$ 的 $|P_d c_d(A)|$ 之和，$P_d$ 如 [853](853-analytic-split.md)。这里先消去完整的星形贡献，避免了对 $d_h=n$ 的单项估计。

## 3　所有水平的投影估计

[853 式 (1)](853-analytic-split.md) 对任意 $\alpha<1$ 仍成立，只须在右侧加因子 $\delta^{-k}$。该篇的有序域公式与复扰动只用到 $|s|<1$。在最后一步用 [842 式 (2)](../837-846/842-weighted-pair.md) 时，按路径的证明对任何水平都有 $\mathbb E\prod_{l\in H}T_l\le\delta^{-|H|}\prod_{l\in H}t_l$，这给出新增因子。取各 $\theta_l=1/32$，有
$$
 |P_d|\le 2^{36n}\delta^{-n}
           \prod_{l\in J}\min(1,k t_l)^{31/32}. \tag{2}
$$

对任意 $i,j\in J\setminus\{h\}$，$i\ne j$，置 $e=\{i,j\}$，$x_l=\min(1,k w_l)$。由 $x_h=k w_h$，在 $i,j,h$ 保留 $\alpha^{93/32}$。利用
$$
 (w_iw_j)^{31/32} w_h^{7/32}
 \le (w_iw_j)^{1+\beta}
$$
和 $k^3\le 2^{3n}$，从 (2) 得到
$$
 |P_d|\le 2^{39n}\delta^{-n}\alpha^{2+\beta}
        (w_iw_j)^{1+\beta}
        \prod_{l\in J\setminus e} x_l^{3/4}. \tag{3}
$$
上式的质量补偿只用 $w_h\le\min(w_i,w_j)$，没有最小权重下界。

## 4　两类余项

当 $d_h\le n-2$，用 [855 第 2、3 节](855-two-edge-derivatives.md)，这次以 $A$ 本身代替该篇的 $B$，取 $M=A/(4\epsilon)$。两次导数落在避开 $h$ 的边上。在 (3) 乘上 $A_{ij}^2$，然后用 [854 式 (2)](854-random-submatrix.md) 求和。固定 $n$ 的合计至多
$$
 (2n)^2 (4\epsilon)^{n-2} n\,2^{6n} 2^{39n}\delta^{-n}\alpha^{2+\beta} Q_*
 \le 2^{56n}\epsilon^{n-2}\delta^{-n}\alpha^{2+\beta}Q_* .
$$

当 $d_h=n-1$，用 [856 第 2 节](856-star-coefficients.md) 的奇偶分解，$n=2p+1$。其三角形记为 $h,a,b$。在 (2) 中只保留这三个位置，得到
$$
 |P_d|\le 2^{39n}\delta^{-n}\alpha^{2+\beta}
              (w_hw_aw_b)^{7/8}.
$$
在 856 第 3 节改用 $H_{ij}=|A_{ij}|(w_i w_j)^{(1+\beta)/2}$，保留 $K_{ij}=|A_{ij}|(w_iw_j)^{1/4}$。三个边上的 $H^{2/3}K^{1/3}$ 每个顶点的权重指数是 $5/6+2\beta/3=7/8$。因此三角形和至多 $Q_*\epsilon$。其余星形边连同阶乘系数之和仍至多 $2^{p+1}p\,\epsilon^{n-3}$。合计该类也不超过上面的 $2^{56n}$ 界。

两类相加，常数放宽为 $2^{60n}$，从 $n=3$ 开始求和。因 $2^{60}\epsilon/\delta\le1/2$，
$$
 \sum_{n\ge3}2^{60n}\epsilon^{n-2}\delta^{-n}
 \le 2^{181}\epsilon\delta^{-3}.
$$
即得 (1)。
