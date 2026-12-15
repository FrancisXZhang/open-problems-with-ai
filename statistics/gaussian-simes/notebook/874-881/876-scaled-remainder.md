# 876　按同一个尺度抽取随机子阵与估计余项

2026-12-15。解析证明草稿，待独立复核。沿用 [875](875-stronger-star.md) 的 $\delta=1-\alpha$、$t_i=\alpha w_i$、$d^2=\delta^2+\sum_i t_i^2$、$y_i=t_i/d$、$\beta=1/16$。令 $A=R-I$，$\epsilon=\|A\|_{\rm op}$，置
$$
 \xi=\epsilon/d,\qquad
 Q_y=\sum_{i\ne j} A_{ij}^2(y_i y_j)^{1+\beta}.
$$
按权重从大到小排序，用 [858](../853-861/858-star-reduction.md) 的星形模型 $F_h$。若 $2^{70}\xi\le1/2$，则
$$
 \boxed{\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{211}\delta\,\xi\, Q_y .
 \quad} \tag{1}
$$
$\epsilon=0$ 时显然。下设 $\epsilon>0$。

## 1　投影中把 $d$ 放入幂次

用 [870](../869-873/870-normalized-integral.md) 的全偶多指标 $\nu$、支撑 $J$、$k=|J|$、$2n=\sum_i\nu_i$ 和独立投影 $P_\nu$。先证
$$
 |P_\nu|\le\delta\,2^{42n}\prod_{i\in J}x_i^{31/32},
 \qquad x_i=\min(1,k y_i). \tag{2}
$$
只在 [853 第 2 节](../853-861/853-analytic-split.md) 和 870 第 2 节的解析积分中将分割参数改为 $a_i=k t_i/d$，取 $\theta_i=1/32$。参数 $a_i$ 在混合差分的整个长方体上仍是常数。$a_i\ge1$ 时仍只取 $\lambda_i=1$。对于 $r$ 个求导位置，积分回随机质量后，由 [869 式 (2)](../869-873/869-distinct-paths.md) 的混合矩界得 $(16/d)^r\prod_{i\in H}t_i$。此时每个求导位置上的 $r t_i/d$ 已至多为 $a_i$，故积分中 $a_i^{-1/32}$ 乘回后为 $a_i^{31/32}$，不再另取 $d^{-k}$。数值常数仍为 870 式 (2) 的 $2^{32n}$ 再乘 $32^{n+k}$。这就证明了 (2)。

## 2　随机子阵中的补偿

取 $M=A/(4\xi\sqrt d)$，则 $\|M\|_{\rm op}=\sqrt d/4$。对任意抽取概率 $p_i$，有
$$
 \sum_{\nu}|c_\nu(M)|^2\prod_{i\in S(\nu)}p_i
 \le \exp\left(d\sum_i p_i^2\right). \tag{3}
$$
这里和式包括奇次数。依 [854 第 1 节](../853-861/854-random-submatrix.md) 的子阵密度平方积分与独立分组证明，每行和每列的 $\sum_j M_{ij}^2$ 此时至多 $d/16$。前面的两次指数估计仍成立，最后一步得到 (3)。

在本节的求和中，$k,n$ 固定且 $3\le k\le n$。固定无序对 $e$，$\nu$ 遍历支撑 $J\supseteq e$ 的全偶多指标，$f$ 遍历 $J$ 中无序对，$\nu'=\nu-\mathbf1_e-\mathbf1_f$。取 $p_i=1$ 当 $i\in e$，其他 $p_i=\sqrt{x_i}$。由于 $\sum_i x_i\le k/d$，(3) 右边至多为 $e^{k+2}$，此处指数函数的底为自然常数。

还要控制 [854 第 2 节](../853-861/854-random-submatrix.md) 的第二个平方和。此处 $\sum x_i$ 可能达到 $k/d$，直接照用 $\prod(1+x_i)$ 会损失 $d$ 的幂次。因此在第二个平方和中需要保留这个损失。具体有
$$
 \sum_{\nu,f}\prod_{i\in J\setminus e}x_i
 \le k^2 2^n \frac{(k/d)^{k-2}}{(k-2)!}
 \le k^2 2^n e^k d^{-(k-2)} .
$$
第一步用基本对称多项式不超过相应幂除以阶乘；第二步由指数级数。于是 Cauchy–Schwarz 给出
$$
 \sum_{\nu,f}|c_{\nu'}(M)|\prod_{i\in J\setminus e}x_i^{3/4}
 \le 2^{6n}d^{-(k-2)/2}. \tag{4}
$$

这里另一个平方和按 854 的计数至多 $k^2 e^{k+2}$，因为只有 $e$ 中的顶点可能从支撑消失，给定 $\nu'$ 至多有 $k^2$ 种恢复方式。注意 (4) 中的 $d^{-(k-2)/2}$ 不能直接略去。

## 3　余项的两个情形

令 $h=\max J$。由 [858 第 2 节](../853-861/858-star-reduction.md)，只需计 $k\ge3$、$\nu_h<n$ 的项。若 $\nu_h\le n-2$，取 $e=\{i,j\}\subset J\setminus\{h\}$。因 $y_h\le\min(y_i,y_j)$，有
$$
 (y_i y_j)^{31/32}y_h^{7/32}\le(y_i y_j)^{17/16}.
$$
所以 (2) 给出
$$
 |P_\nu|\le\delta\,2^{45n}(y_i y_j)^{17/16}
              \prod_{l\in J\setminus e}x_l^{3/4}.
$$
在 $h$ 处只使用 $x_h^{7/32}\le(k y_h)^{7/32}$，无需 $k y_h\le1$。由 [855 第 2 节](../853-861/855-two-edge-derivatives.md) 对避开 $h$ 的边求两次导数，剩余系数按齐次性满足
$$
 c_{\nu'}(A)=(4\xi\sqrt d)^{n-2}c_{\nu'}(M).
$$
故 (4) 里的损失与此处的 $\sqrt d$ 幂次合并为 $d^{(n-k)/2}\le1$。固定 $n$，上述情形合计至多
$$
 (2n)^2\,4^{n-2}\xi^{n-2} n\,2^{6n}\delta\,2^{45n} Q_y
 \le\delta\,2^{62n}\xi^{n-2}Q_y .
$$

若 $\nu_h=n-1$，按 [856 第 2 节](../853-861/856-star-coefficients.md) 去掉三角形 $h,a,b$。由 (2) 保留这三个位置，
$$
 |P_\nu|\le\delta\,2^{45n}(y_h y_a y_b)^{7/8}.
$$
取 $H_{ij}=|A_{ij}|(y_i y_j)^{17/32}$，$K_{ij}=|A_{ij}|(y_i y_j)^{1/4}$。有 $\|H\|_F^2=Q_y$，且
$$
 \|K\|_F^2\le\sum_i y_i\sum_j A_{ij}^2\le\epsilon^2/d\le\xi^2.
$$
仿 856 第 3 节，三角形在每条边上用 $H_{ij}^{2/3}K_{ij}^{1/3}$，则每个顶点恰得指数 $7/8$，求和至多 $Q_y\xi$。对 $n=2p+1$，剩下的星形边和阶乘系数合计至多 $2^{p+1}p\epsilon^{n-3}$，故也有上述 $2^{62n}$ 的界。

两种情形合计每阶至多 $\delta\,2^{70n}\xi^{n-2} Q_y$。从 $n=3$ 起以公比 $2^{70}\xi\le1/2$ 求和，得到 (1)。
