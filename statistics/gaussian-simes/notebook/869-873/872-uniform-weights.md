# 872　任意权重和全部水平的显式谱半径

2026-12-15。解析证明草稿，待独立复核。本篇给出 [44](../001-050/44-unscaled-all.md) 中固定方向数、全部正权重和水平问题的显式充分条件。对固定权重，允许的半径还可以只用权重平方和表示。常数极小，未作优化。一般猜想尚未解决。

## 1　命题

任意有限 $m$，$Z\sim N_m(0,R)$，其中 $R$ 为相关矩阵。取 $p_i=2\bar\Phi(|Z_i|)$。给定 $w_i>0$，$\sum_i w_i=1$，$0<\alpha<1$，写
$$
 \begin{aligned}
 F&=\Pr\left(\exists\, S\ne\varnothing,\ \forall i\in S:
             p_i\le\alpha\sum_{j\in S}w_j\right),\\
 \delta&=1-\alpha,\qquad
 d=\left((1-\alpha)^2+\alpha^2\sum_i w_i^2\right)^{1/2}.
 \end{aligned}
$$
若
$$
 \boxed{\qquad \|R-I\|_{\rm op}\le 2^{-227} d^3,\qquad} \tag{1}
$$
则
$$
 \boxed{\quad
 \alpha-F\ge 2^{-16}(1-\alpha)\alpha^{33/16}
           \sum_{i\ne j}R_{ij}^2(w_i w_j)^{17/16}.
 \quad} \tag{2}
$$
特别地，$F\le\alpha$，且 $F=\alpha$ 当且仅当 $R=I$。此处算子范数为特征值与 1 的最大绝对差，不先对非对角元取绝对值。

以下三种选择均可分别使用。

- **固定项数，任意权重与水平。** 若 $\|R-I\|_{\rm op}\le 2^{-227}(m+1)^{-3/2}$，则所有正权重和所有 $0<\alpha<1$ 同时满足 (2)。
- **固定权重，全部水平。** 写 $v=\sum_i w_i^2$，若 $\|R-I\|_{\rm op}\le2^{-227}(v/(1+v))^{3/2}$，也有全部水平的结论。例如只要有一个权重至少为 $1/2$，便可取 $2^{-227}5^{-3/2}$，不限制其他项的数量和权重比例。
- **固定水平上限，任意权重与项数。** 若 $\alpha\le\alpha_0<1$，可用 $2^{-227}(1-\alpha_0)^3$。另可使用 [867](../862-868/867-spectral-radius.md) 的 $2^{-199}(1-\alpha_0)^6$。两条界的大小随 $\alpha_0$ 而变。

## 2　证明

按权重从大到小编号。用 [858](../853-861/858-star-reduction.md) 的星形模型 $F_h$，只保留从位置 $h$ 到所有更早位置的相关，其余检验保留原质量并取独立。置 $\epsilon=\|R-I\|_{\rm op}$、$Q_*=\sum_{i\ne j}R_{ij}^2(w_i w_j)^{17/16}$。每个中心的相关平方和不超过 $\epsilon^2$，且中心权重不超过相邻叶子权重。由 (1) 可用 [871 式 (1)](871-normalized-star.md)。每个无序对恰在一个星形中，且 $w_i+w_j\ge w_iw_j$，故
$$
 \sum_h(\alpha-F_h)\ge 2^{-15}\delta\,\alpha^{33/16}Q_*.
$$
另一方面，$0<d\le1$，所以 (1) 保证 $2^{70}\epsilon\le d/2$。由 [870 式 (1)](870-normalized-integral.md)，
$$
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{211}\epsilon\,d^{-3}\delta\,\alpha^{33/16}Q_*
 \le 2^{-16}\delta\,\alpha^{33/16}Q_* .
$$
相减得 (2)。独立时由 [39](../001-050/39-independent.md) 取等号。

最后配方，
$$
 d^2=(1+v)\left(\alpha-\frac1{1+v}\right)^2
                  +\frac{v}{1+v}
 \ge \frac{v}{1+v}\ge\frac1{m+1}.
$$
这里 $v\ge1/m$ 由 Cauchy–Schwarz 得到。结合 $d\ge1-\alpha$ 得到三个推论。

## 3　范围

当 $w_i=1/m$ 时，已有 [106](../101-141/106-uniform-all-levels.md) 的等权存在性草稿，其谱半径不依赖项数和水平。这里第一条推论针对所有不等权的同一张表，半径随 $m$ 缩小。若将 $m$ 个方向各按任意正整数重复并允许翻号，可先合并，然后在 $m$ 阶相关阵上检查上述条件。因而第一条推论也覆盖固定 $m$ 个不同方向、重复次数无上限的等权模型。

(1) 本身仍迫使合并后的矩阵正定。它没有解决存在其他线性依赖的奇异阵，也没有覆盖独立性附近以外的一般相关。
