# 857　直接使用带符号相关矩阵的加权谱判据

2026-12-15。解析证明草稿，待独立复核。一般双侧高斯 Simes 猜想仍未解决。本篇给出一个允许任意权重、在所有水平下使用同一常数的充分条件。与 [851](../847-852/851-weighted-operator.md) 比较，保留相关符号，但数值常数更小。

## 1　陈述

任意有限 $m$，$Z\sim N_m(0,R)$，其中 $R$ 为相关矩阵。权重 $w_i>0$，$\sum_i w_i=1$，记
$$
 \begin{aligned}
 p_i&=2\bar\Phi(|Z_i|),\qquad L_i=\log(e/w_i),\qquad
 D=\operatorname{diag}(\sqrt{L_i}),\\
 F&=\Pr\left(\exists\,S\ne\varnothing,\ \forall i\in S:
             p_i\le\alpha\sum_{j\in S}w_j\right),\\
 Q&=\sum_{i\ne j}R_{ij}^2 w_iw_j\max(L_i,L_j).
 \end{aligned}
$$
则
$$
 \boxed{\quad
 \epsilon=\|D(R-I)D\|_{\rm op}\le2^{-148}
 \quad\Longrightarrow\quad F\le\alpha \quad(0<\alpha<1).
 \quad} \tag{1}
$$
等号当且仅当 $R=I$。在 $0<\alpha\le1/100$ 时，还有
$$
 \alpha-F\ge 2^{-10}\alpha^2 Q . \tag{2}
$$
算子范数取最大特征值绝对值。尤其，若存在 $0\le u_i\le2^{-148}/L_i$ 使
$$
 I-\operatorname{diag}(u_i)\preceq R\preceq I+\operatorname{diag}(u_i),
$$
则 (1) 适用。若已有更大的等权谱范围，可直接使用 [90](../051-100/90-explicit-all-levels.md) 或 [106](../101-141/106-uniform-all-levels.md)。

## 2　证明

设 $B=D(R-I)D$。由 $-\epsilon I\preceq B\preceq\epsilon I$，
$$
 I-\epsilon D^{-2}\preceq R\preceq I+\epsilon D^{-2}.
$$
故 $R$ 正定，谱在 $(0,2)$ 内。当 $\alpha\ge1/100$，直接用 [844 第 2 节](../837-846/844-log-weights.md) 的逐坐标回归证明，该处只需上述对角上下界。在独立情形，由 [39](../001-050/39-independent.md) 取等号。

设 $\epsilon>0$，$\alpha\le1/100$。由 $|R_{ij}|\sqrt{\max(L_i,L_j)}\le\epsilon$ 对 $i\ne j$ 成立，[842](../837-846/842-weighted-pair.md) 式 (3) 适用于每对。用 [844 第 3 节](../837-846/844-log-weights.md) 的 Hermite 展开，将支撑为两项的全部次数合计，得到
$$
 \alpha-F\ge2^{-9}\alpha^2 Q-
       \sum_{d:\, |S(d)|\ge3}|P_d c_d(R-I)|.
$$
这里只需全偶次数。$P_d$ 为独立高斯下拒绝指示在相应标准化 Hermite 乘积上的系数，$c_d$ 是高斯密度比的系数。两者定义分别见 [853](853-analytic-split.md)、[854](854-random-submatrix.md)。这里取绝对值的单位是整个多指标。

按 $2n=\sum_i d_i$ 分组。每个支撑内取权重最小者 $h$。若 $d_h\le n-2$，用 [855](855-two-edge-derivatives.md) 的双重求导界。若 $d_h\ge n-1$，用 [856](856-star-coefficients.md) 的星形与三角形界。当 $n=3$ 时只有第二种情形。于是误差至多
$$
 \begin{aligned}
 \alpha^2 Q\left(2^{135}\epsilon+
         2\sum_{n\ge4} 2^{60n}\epsilon^{n-2}\right)
 &\le\alpha^2 Q\left(2^{-13}+
       2^{-55}/(1-2^{-88})\right)\\
 &\le 2^{-10}\alpha^2 Q .
 \end{aligned}
$$
这给出 (2)。非独立时 $Q>0$，所以小水平也严格。证毕。

## 3　为何保留符号有区别

令 $m=2^a$，$a\ge2$，指标为二进制向量。设 $H_{ij}=(-1)^{i\cdot j}$，内积模 2 计算。取任意上述正权重，例如按二进制编号 $j=0,\ldots,m-1$ 取 $w_j$ 正比于 $(j+1)^{-2}$。定义
$$
 R=I+\frac{2^{-149}}{\sqrt m}\,
        D^{-1}(H-\operatorname{diag}H)D^{-1}.
$$
$H^2=mI$ 由二进制字符正交性得到。因此 $R$ 的对角为 1 且 $\epsilon\le2^{-149}(1+m^{-1/2})$，所以正定并满足 (1)。每个非对角元都非零，$0,e_1,e_1+e_2$ 三个标号的相关乘积为负。

而 $B$ 逐项取绝对值后的算子范数为 $2^{-149}(m-1)/\sqrt m$，随 $m$ 趋于无穷。[851](../847-852/851-weighted-operator.md) 不能处理这一整族。这个例子只比较两个判据，不涉及通用最优常数。
