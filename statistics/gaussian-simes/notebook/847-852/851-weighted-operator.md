# 851　任意正权重的全水平算子范数判据

2026-12-15。解析证明草稿，待独立复核。一般双侧高斯 Simes 猜想未解决。本篇把 [844](../837-846/844-log-weights.md) 的 Frobenius 范数换成取逐项绝对值之后的算子范数，代价是更小的数值常数。两个判据可以分别使用。

## 1　命题

$m$ 为任意正整数，$Z\sim N_m(0,R)$，$R$ 是相关矩阵。取 $w_i>0$，$\sum_i w_i=1$，$L_i=\log(e/w_i)$，$p_i=2\bar\Phi(|Z_i|)$。定义
$$
 F=\Pr(\exists\, S\ne\varnothing,\ \forall i\in S:
               p_i\le\alpha\textstyle\sum_{j\in S}w_j),\qquad
 B_{ij}=\begin{cases}
 |R_{ij}|\sqrt{L_iL_j}&i\ne j,\\ 0&i=j .
 \end{cases}
$$
若
$$
 \boxed{\qquad \epsilon=\|B\|_{\rm op}\le2^{-72},\qquad} \tag{1}
$$
则对所有 $0<\alpha<1$，$F\le\alpha$。等号当且仅当 $R=I$。当 $0<\alpha\le1/100$ 时，还得到
$$
 \alpha-F\ge 2^{-10}\alpha^2 Q,\qquad
 Q=\sum_{i\ne j}R_{ij}^2w_iw_j\max(L_i,L_j).
$$
可直接用 $B$ 的最大行和作 (1) 左端的上界。允许有正负两种相关。这个结果要求正定，等权时已有更好的 [90](../051-100/90-explicit-all-levels.md)、[106](../101-141/106-uniform-all-levels.md)。

## 2　共用的步骤

写 $D=\operatorname{diag}(\sqrt{L_i})$，$A=R-I$。对任意 $x$，
$$
 |x^\top DAD x|\le |x|^\top B|x|\le\epsilon\|x\|_2^2,
$$
其中 $|x|$ 逐项取绝对值。因此 844 第 2 节的对角上下界仍成立，把 $E$ 换成 $\epsilon$ 即可。这给出 $\alpha\ge1/100$ 的结论，且 $\|A\|_{\rm op}\le\epsilon$。独立时由 [39](../001-050/39-independent.md) 取等号，以下假设 $\epsilon>0$。

在较小水平下，$|R_{ij}|\sqrt{\max(L_i,L_j)}\le\epsilon$，故由 [842](../837-846/842-weighted-pair.md) 及 844 第 3 节，得到
$$
 \alpha-F\ge 2^{-9}\alpha^2 Q-|\mathcal R|.
$$
$\mathcal R$ 为 Hermite 展开中支撑至少含三个位置的所有项之和。令 $C_{ij}=|A_{ij}|\sqrt{w_iw_j\max(L_i,L_j)}$，即 $Q=\|C\|_F^2$。以下分开估计有一个及有多个连通分量的图。

## 3　连通图

三条边时只有三角形，由 844 式 (6)，用其第 4 节的逐三角形上界，再用 [849 式 (3)](849-circuit-count.md) 对三角形求和，至多为 $2^{18}\alpha^2 Q\epsilon$。

固定 $n\ge4$ 条边，按元素置 $K_{ij}=C_{ij}^{2/n} B_{ij}^{1-2/n}$。对支撑大小至少 3 的每个连通偶度多重图 $G$，由 [843](../837-846/843-three-derivatives.md) 及 844 第 5 节逐边取几何平均的证明，其贡献绝对值至多
$$
 2^{14n}\alpha^2 W(G)\prod_{i<j}K_{ij}^{a_{ij}}.
$$
这里 $W(G)$ 是 [849](849-circuit-count.md) 的阶乘系数。此式只用到 $L_i\ge1$、度数和投影界，不依赖 $\|B\|_F$ 有界。每条对应闭路的边权乘积相同。用 849 式 (1) 计数，再用该篇式 (3)，得到合计至多
$$
 2^{16n}\alpha^2 Q\epsilon^{n-2}.
$$
求和时可以加入只经过两个顶点的非负闭路权重。实际只有两项的相关贡献已经完整保留在二元余量中。

## 4　合计

有多个连通分量的部分由 [850 式 (1)](850-many-components.md) 控制。于是
$$
 \begin{aligned}
 |\mathcal R|
 &\le\alpha^2 Q\left(2^{18}\epsilon+
       \sum_{n\ge4}(2^{16n}+2^{31n})\epsilon^{n-2}\right)\\
 &\le\alpha^2 Q\left(2^{-54}+
        2\cdot 2^{-20}/(1-2^{-41})\right)
 \le 2^{-10}\alpha^2 Q .
 \end{aligned}
$$
这也证明了所用图级数绝对收敛。若 $R\ne I$，则 $Q>0$，故有严格不等式。

## 5　连通的例子

取任意 $m\ge3$，$w_i=i^{-2}/\sum_{j\le m}j^{-2}$。令 $R_{ii}=1$，并对 $i<j$ 取
$$
 R_{ij}=R_{ji}=
 \begin{cases}
 2^{-74}/\sqrt{L_iL_j}&j-i=1,\\
 -2^{-74}/\sqrt{L_iL_j}&j-i=2,\\
 0&j-i>2 .
 \end{cases}
$$
相邻三点相关乘积为负。$B$ 的行和至多为 $4\cdot2^{-74}=2^{-72}$，故第 2 节也验证了正定性。对所有有限 $m$ 都有严格结论。而 $\|B\|_F=2^{-74}\sqrt{4m-6}$ 随 $m$ 发散，不能对全族使用 844。这里比较的是两条充分条件的适用范围，未断言例子只能由本篇方法处理。
