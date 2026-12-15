# 867　任意正权重与任意有限项数共用一个谱半径

2026-12-15。解析证明草稿，待独立复核。半径只依赖显著性水平的上限。一般双侧高斯 Simes 猜想仍未解决。

## 1　命题

任意有限 $m$，$Z\sim N_m(0,R)$，$R$ 为相关矩阵。取 $p_i=2\bar\Phi(|Z_i|)$，正权重 $w_i$ 的和为 1。记
$$
 F=\Pr\left(\exists S\ne\varnothing,\ \forall i\in S:
                   p_i\le\alpha\sum_{j\in S}w_j\right),\qquad 0<\alpha<1 .
$$
令 $\delta=1-\alpha$，$\beta=1/16$。若
$$
 \boxed{\qquad
 \|R-I\|_{\rm op}\le 2^{-199}\delta^6 ,
 \qquad} \tag{1}
$$
则
$$
 \boxed{\qquad
 \alpha-F\ge 2^{-18}\delta^3\alpha^{2+\beta}
          \sum_{i\ne j}R_{ij}^2(w_iw_j)^{1+\beta}.
 \qquad} \tag{2}
$$
算子范数是 $R$ 的各特征值与 1 的最大绝对差。这里直接使用带符号的 $R$。等号 $F=\alpha$ 当且仅当 $R=I$。若预先指定 $0<\alpha_0<1$，可将 (1) 中的 $\delta$ 换成 $1-\alpha_0$，同时覆盖所有 $0<\alpha\le\alpha_0$、所有正权重和所有有限项数。

常数很小。与 [860](../853-861/860-unweighted-rows.md) 的第二个判据相比，(1) 去掉排序后的绝对行和限制，代价是谱半径缩小八倍。与 [857](../853-861/857-signed-spectrum.md) 相比，这里不需要对数加权，但半径随 $\alpha$ 趋于 1 而趋零。等权情形另有 [106](../101-141/106-uniform-all-levels.md) 的全水平存在性结论。

## 2　证明

按权重从大到小编号。用 [858](../853-861/858-star-reduction.md) 中的星形模型 $F_h$，只保留中心 $h$ 到所有 $j<h$ 的边，其他位置为独立检验。令 $\epsilon=\|R-I\|_{\rm op}$。由
$$
 \sum_{j<h}R_{hj}^2\le\|(R-I)e_h\|_2^2\le\epsilon^2,
$$
及 (1)，每个星形均满足 [866 式 (1)](866-star-square-sum.md)。因此
$$
 \sum_h(\alpha-F_h)\ge 2^{-17}\delta^3\alpha^{2+\beta} Q_*,
 \qquad Q_*=\sum_{i\ne j} R_{ij}^2 (w_i w_j)^{1+\beta}.
$$
这里用 $w_i+w_j\ge w_iw_j$，且每个无序对在左边恰被使用一次。

(1) 还保证 $2^{60}\epsilon\le\delta/2$。故 858 式 (1) 的绝对误差至多为
$$
 2^{181}\epsilon\delta^{-3}\alpha^{2+\beta}Q_*
 \le 2^{-18}\delta^3\alpha^{2+\beta}Q_* .
$$
相减得 (2)。独立时的等号由 [39](../001-050/39-independent.md) 得到。

## 3　行和无界的例子

取 $0<\alpha\le1/2$、$m=2^a$、$a\ge2$。令 $H_{ij}=(-1)^{i\cdot j}$，标号为长度 $a$ 的二进制向量，内积模 2。置
$$
 R=I+\frac{2^{-206}}{\sqrt m}(H-\operatorname{diag}H).
$$
用 $H^2=mI$，得 $\|R-I\|_{\rm op}\le 2^{-206}(1+1/\sqrt m)\le2^{-205}$。故 $R$ 正定，满足 (1)。任一行的非对角绝对和为 $2^{-206}(m-1)/\sqrt m$，随 $m$ 趋于无穷。任意排序的最后一行也有这个向前的绝对和。故 [860](../853-861/860-unweighted-rows.md) 的两个判据都不能覆盖整个矩阵族。这里权重可以任取。

若将各坐标按任意正整数重复，允许逐项改变符号，则合并重复项后，权重为重复次数的比例。故以上还给出一些等权奇异模型。合并前没有重复方向的一般奇异阵不满足 (1)。
