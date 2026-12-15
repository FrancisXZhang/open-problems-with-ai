# 946　允许任意多个三元组之间有正负相关

2026-12-15。计算机辅助证明草稿，依赖 [940](../936-941/940-negative-cube.md) 的区间比较，待独立复核。这里给出不随组数收缩的组间相关范围。这个范围很小，不能解读为一般强度的组间相关都可以。

## 1　直接从相关矩阵检查

设 $R$ 是任意有限维半正定相关矩阵。把坐标分组，保留各组内的主子矩阵，组间元素置零，得到 $R_0$。要求 $R_0$ 属于 [940](../936-941/940-negative-cube.md) 的独立参考模型，包括该篇允许的混合组。取对称半正定平方根 $P=R_0^{1/2}$ 以及 Moore–Penrose 广义逆 $P^\dagger$。定义
$$
  A=P^\dagger(R-R_0)P^\dagger,\qquad \epsilon=\|A\|_{\rm op}.
$$
这个量在组内数据有线性关系时仍有定义。实际上
$$
          R=P(I+A)P,\qquad A_{GG}=0\quad\text{对所有组 }G . \tag{1}
$$
若向量仅支撑于一个组，且属于该组主子阵的零空间，则其 $R$ 二次型为零，半正定性给出该向量在 $R$ 的零空间内。按组相加，$\ker P\subseteq\ker R$。所以把 $R-R_0$ 两侧都乘以到 $\operatorname{ran}P$ 的正交投影 $PP^\dagger$ 后不变，得到 (1)。这里广义逆只用于表示协方差，不是把奇异高斯分布当作有全维密度的分布。

## 2　命题

取 $0<\alpha\le1/20$、和为 1 的正权重 $w_i$，$L=m\max_i w_i$。按 [942](942-block-margin.md) 令 $\mathcal B$ 为在组内调号后各条相关都可落在 $[-1/2,-1/5]$ 的三元组集合，写
$$
       H=\sum_{G\in\mathcal B}\sum_{i\in G}w_i(w(G)-w_i),
                         \qquad \beta=9/50.
$$
若
$$
   \boxed{\quad
     L\epsilon\le 2^{-29},\qquad
     2^{72}\epsilon^2 L^{2+\beta}(\alpha/m)^{11/200}\le mH ,
     \quad} \tag{2}
$$
则 $Z\sim N_m(0,R),\ p_i=2\Phi(-|Z_i|)$ 满足
$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}p_i
                   \le\alpha\sum_{i\in S}w_i\right)
   \le \alpha-\tfrac34\,2^{-13}L^{-\beta}H m^\beta\alpha^{2-\beta}.
   \tag{3}
$$
有一组属于 $\mathcal B$ 就严格。

特别地，**若所有组均属于 $\mathcal B$ 且全体等权**，则 $L=1$、$H=2/m$，对任意组数、所有 $0<\alpha\le1/20$，有统一充分条件
$$
                 \boxed{\quad\epsilon\le2^{-36}.\quad}
$$
这里 $2^{-36}$ 约为 $1.46\times10^{-11}$，是整个归一化组间矩阵的算子范数上界。只检查每个单独的组间元素是否低于这个数并不充分。组内相关仍可达到 $-1/2$。各组内也可以都奇异。

## 3　证明

记 $F_0$ 为 $R_0$ 下的拒绝概率，$F$ 为 $R$ 下的拒绝概率。若 $H=0$，条件 (2) 强制 $A=0$，用 940 即可。若 $H>0$，则由 [942](942-block-margin.md) 和 [945](945-block-comparison.md)，
$$
 \begin{aligned}
    \alpha-F_0 &\ge D:=2^{-13} L^{-\beta} H m^\beta\alpha^{2-\beta},\\
    |F-F_0| &\le 2^{57}L^2\epsilon^2\alpha^{15/8}m^{-7/8}.
 \end{aligned}
$$
由于 $15/8-(2-\beta)=11/200$，有
$$
       |F-F_0|/D\le 2^{70}\epsilon^2 L^{2+\beta}
                       \frac{(\alpha/m)^{11/200}}{mH}\le1/4.
$$
这给出 (3)。等权推论直接代入即可。整个推导都没有要求 $R$ 或 $R_0$ 可逆。

[947](947-dense-singular.md) 给出所有组之间都有非零相关且整体奇异的具体矩阵族。
