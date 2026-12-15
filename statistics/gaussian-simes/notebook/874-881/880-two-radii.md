# 880　任意正权重的两种算子范数条件

2026-12-15。解析证明草稿，待独立复核。这里给出独立性附近的充分条件，常数极小。一般双侧高斯 Simes 猜想尚未解决。

## 1　命题

设 $Z\sim N_m(0,R)$，$R$ 为相关矩阵，$p_i=2\Phi(-|Z_i|)$，$w_i>0$，$\sum_i w_i=1$，$0<\alpha<1$。记
$$
 F=\Pr\{\exists S\ne\varnothing,
              \forall i\in S,\ p_i\le\alpha\sum_{j\in S}w_j\}.
$$
等权时这就是通常的 Simes 拒绝概率。令
$$
 \begin{aligned}
 &A=R-I,\quad B_{ij}=|A_{ij}|,\quad
     \epsilon=\|A\|_{\rm op},\qquad b=\|B\|_{\rm op},\\
 &\delta=1-\alpha,\qquad
 d=\left(\delta^2+\alpha^2\sum_i w_i^2\right)^{1/2},
 \quad y_i=\alpha w_i/d,\quad \ell=\log(e/d),\\
 &D_i^2=\sum_j A_{ij}^2,\qquad D=\max_i D_i,\qquad
 L^2=\sum_i y_i D_i^2,\quad
 Q_\beta=\sum_{i\ne j}A_{ij}^2(y_i y_j)^{1+\beta}.
 \end{aligned}
$$
两种算子范数均指 Euclidean 算子范数。$D\le\epsilon\le b$。下表中任一行的条件均单独足够，采用该行的 $\beta$，则
$$
 \boxed{\quad \alpha-F\ge2^{-26}(1-\alpha) Q_\beta .\quad} \tag{1}
$$

| 条件 | $\beta$ |
| --- | --- |
| $\epsilon\le2^{-237}d$ | $1/16$ |
| $\max(b,L,\ell D)\le2^{-237}$ | $1/16$ |
| $\epsilon\le2^{-297}\sqrt d\,\ell^{-4}$ | $1/(32\ell)$ |
| $b\le2^{-297}\ell^{-4}$ | $1/(32\ell)$ |

特别地，第二行可用较简单的 $b\le2^{-238}\sqrt d$ 代替，因为 $\sum y_i\le1/d$ 以及 $\sqrt d\log(e/d)\le2$。所有条件下，只要存在非零相关，便有 $F<\alpha$。独立时由 [39](../001-050/39-independent.md) 取等号。

## 2　证明

按权重从大到小编号。对每个 $h$，保留从 $h$ 到每个 $j<h$ 的相关，其余非对角元取零，全体检验照常保留。记所得拒绝概率为 $F_h$。四个条件都保证 $D\ell\le2^{-48}$，第一行用 $d\ell\le1$。因此这些星形相关阵均正定，且中心的权重不超过任一相邻叶子的权重。由 [875 式 (1)](875-stronger-star.md)，每个无序对只出现一次，故
$$
 \sum_h(\alpha-F_h)\ge 2^{-25}\delta Q_\beta .
$$

第一行用 [876 式 (1)](876-scaled-remainder.md)，第二行用 [877 式 (1)](877-circuit-remainder.md)，得
$$
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{211-237}\delta Q_\beta.
$$
后两行用 [879 式 (1)](879-log-remainder.md)，其中 $\ell^4\min(\epsilon/\sqrt d,b)\le2^{-297}$，故同一绝对值至多为 $2^{271-297}\delta Q_\beta$。两次均为 $2^{-26}\delta Q_\beta$，与星形下界相减即得 (1)。

## 3　不知道权重与水平时

记 $u=(m+1)^{-1/2}$，$H=\log(e/u)=1+\tfrac12\log(m+1)$。由 [872 第 2 节](../869-873/872-uniform-weights.md) 的配方，$d\ge u$，故 $\ell\le H$。各行的简单版本给出以下两个充分条件，任一条便可同时覆盖给定 $m$ 的所有正权重与所有水平，
$$
 \begin{aligned}
 \epsilon&\le\max\{ 2^{-237}u,\ 2^{-297}\sqrt u\,H^{-4}\},\\
 b&\le\max\{2^{-238}\sqrt u,\ 2^{-297} H^{-4}\}.
 \end{aligned} \tag{2}
$$
这些半径指不同的矩阵范数。第二行不能把 $b$ 直接换为 $\epsilon$。若已知 $v=\sum_i w_i^2$，也可以用 $u=\sqrt{v/(1+v)}$ 及相应 $H$。已知 $\alpha\le\alpha_0<1$ 时可用 $u=1-\alpha_0$。旧的 [872](../869-873/872-uniform-weights.md) 与 [867](../862-868/867-spectral-radius.md) 仍可独立使用，常数差异使新界只在部分参数范围较大。

例如，令 $m$ 为偶数，取相互独立的二元组，每组相关系数为任意符号的 $r$ 或 $-r$，$r\ge0$。此时 $\epsilon=b=D=r$。用 (2) 的最后一项允许 $r\le2^{-297}H^{-4}$，而 872 的共同条件为 $r\le2^{-227}(m+1)^{-3/2}$。这是两个一般判据在同一输入上的比较，该特殊模型已有其他方法可处理。

## 4　范围

结论允许混合符号。条件都限制特征值接近 1。可以像 872 那样合并完全相同或翻号的检验，再在合并表上应用本篇。本篇没有处理合并后仍奇异的一般模型。等权时 [106](../101-141/106-uniform-all-levels.md) 曾给出不依赖维数的存在性论证。本篇的显式半径允许任意不等权，仍依赖 $m$ 或权重或水平。
