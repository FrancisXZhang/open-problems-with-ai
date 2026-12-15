# 883　两条边的三个重合情形

2026-12-15。解析证明草稿，待独立复核。使用 [882](882-signed-series.md) 的 $M,G_M,H,P_{ef}$。$e,f$ 是标号集上的无序对，但两个位置有次序，允许 $e=f$。记 $D_{ef}=e\cup f$，$U_{ef}$ 为仅出现一次的端点集，即对称差。令 $n\ge3$，$0\le W_i,v_i\le1$，且
$$
 \sum_i W_i^2\le12n,\qquad\sum_i v_i^4\le12n .
$$
给每个无序对 $e$ 以非负数 $C_e$，设 $Q=2\sum_e C_e^2$。本篇证明
$$
 \boxed{\quad
 \sum_{e,f} C_e C_f\left(\prod_{i\in U_{ef}}v_i\right)
 \sum_{|r|=n}|[z^r]\big(G_M P_{ef}\big)|
             \prod_{i\in S(r)\setminus D_{ef}}W_i
 \le 2^{44n} Q .
 \quad} \tag{1}
$$
$G_M P_{ef}$ 正是对矩阵的二阶偏导。以下上界均在单位环面上使用，$H$ 的每一行及每一列的平方和至多 $16/9$。特别地，
$$
 T=\sum_{i,j}v_i^2 v_j^2 |H_{ij}|^2
 \le \frac{16}9\sum_i v_i^4\le 24 n ,
 \tag{2}
$$
其中先用 $2v_i^2v_j^2\le v_i^4+v_j^4$。

## 1　四个不同的端点

用 [882 式 (3)](882-signed-series.md) 于指标 $a=(e,f)$，$D_a=D_{ef}$，$\lambda_a=C_e C_f$，并取
$$
 P_a(z)=v_i v_j v_k v_l
       (H_{ij}H_{kl}+H_{ik}H_{jl}+H_{il}H_{jk}),\qquad
 e=\{i,j\},\quad f=\{k,l\}.
$$
每对内部按标号升序。三个乘积各自对 $a$ 的平方和至多 $T^2$，因为放宽到所有有序四元组后求和可分成两部分。所以可取 $U=3T$ 的统一上界 $72n$，且 $\|\lambda\|_2\le Q/2$。本类合计至多 $2^{40n}72n\,Q/2$。

## 2　恰有一个公共端点

固定公共端点 $i$，令 $e=\{i,j\}$，$f=\{i,k\}$，其中 $j,k$ 不同且都异于 $i$。这次取 $a=(j,k)$，$D_a=\{i,j,k\}$，$\lambda_a=C_e C_f$，并取
$$
 P_a(z)=v_j v_k(H_{ii}H_{jk}+2H_{ij}H_{ik}).
$$
含 $H_{ii}$ 的部分的平方和至多 $16 T/9$。第二部分的平方和至多 $4(16/9)^2$，因为 $v_j,v_k\le1$。故仍可取 $U=72n$。对于这个固定的 $i$，
$$
 \|\lambda\|_2\le\sum_{j\ne i} C_{\{i,j\}}^2 .
$$
先用 882 式 (3)，再对 $i$ 求和，合计至多 $2^{40n}72n\,Q$。先固定公共端点避免了对 $H_{ii}$ 的平方作全表求和。

## 3　两条边相同

逐个固定 $e=f=\{i,j\}$，此时 $U_{ef}$ 为空，且
$$
 |P_{ee}|=|2H_{ij}^2+H_{ii}H_{jj}|\le 3(4/3)^2\le6.
$$
用单元素族及 $\lambda=C_e^2$，再对 $e$ 求和，得 $2^{40n}6\,Q/2$。

三类相加，因 $108n+3\le 2^{4n}$ 对 $n\ge3$ 成立，得到 (1)。
