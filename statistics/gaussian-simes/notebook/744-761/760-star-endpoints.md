# 760　任意权重星形模型中，独立和复制附近的统一判别

2026-12-15。解析证明草稿，待独立复核。独立标准正态 $X_i,N$，$Y=\sum_i r_i X_i+\sqrt{1-R^2}N$，$R^2=\sum_i r_i^2\le1$。$\alpha=s+\sum_i t_i$，其中 $s$ 为 $Y$ 的质量，$t_i$ 为 $X_i$ 的质量，均为正。$F$ 为双侧加权 Simes 拒绝概率。记 $\ell(x)=1+\log(1/x)$。

## 1　命题

设 $r=\max_i|r_i|$。存在绝对常数 $c,a_0>0$，只要
$$
 \boxed{\quad
 0<\alpha\le a_0,\qquad
 \min\{R^2,1-r^2\}\,\ell(s)\le c\,\ell(\alpha),
 \quad} \tag{1}
$$
则 $F\le\alpha$。在 (1) 内，等号仅在 $R=0$ 或 $r=1$ 时成立。检验项数任意有限，旧项最小质量没有要求。条件允许 $R=1$。

例如 $s\ge\alpha^K$，$K>1$ 固定时，$\min\{R^2,1-r^2\}\le c/K$ 足够。不论 $s$ 如何变化，若沿 $\alpha\downarrow0$ 有 $\min\{R^2,1-r^2\}\ell(s)=o(\ell(\alpha))$，也最终适用。

## 2　证明

完全独立以及合并复制后独立时直接取等号。其余情形有 $0<r<1$。若 $R^2\ell(s)\le c\ell(\alpha)$，使用 [758](758-star-logarithms.md)。以下设
$$
 \sigma^2\ell(s)\le c\ell(\alpha),\qquad \sigma=\sqrt{1-r^2}.
$$
取达到最大系数的标签 $j$，令 $t=t_j,\ b=t+s,\ D=\sigma z_b,\ D_s=\sigma z_s$。令 $\eta_0$ 为 [754](754-star-range.md) 中的常数，先固定 $a=\eta_0/8$。

若 $t/s\ge\alpha^a$，则 $r\ge1/2$，且 $2D^2\le 4c\ell(\alpha)$。取 $c$ 足够小使 $a+8c<\eta_0/2$，对充分小 $\alpha$ 有
$\min(1,t/s)e^{-2D^2}\ge\alpha^{\eta_0/2}$，由 754 得严格不等式。

若 $t/s<\alpha^a$，固定 [753](753-nearly-duplicate.md) 中的 $c_0>0$。当 $D\le c_0 t/b$，直接由 753 得严格不等式。否则 $D_s\ge D> (c_0/2)t/s$，满足 [759](759-unequal-pair.md) 的间隔条件。用 $c_*=c_0/2$，将 $c$ 再缩小到该篇允许的常数。于是 $F\le F_{\rm off}-c't$。关掉 $r_j$ 后，其余相关平方和至多为 $1-r^2=\sigma^2$，保持原表质量不变，故 [758](758-star-logarithms.md) 给出 $F_{\rm off}\le\alpha$。这完成证明。

先固定 $a,c_*$，再取 $c$，最后取共同的 $a_0$ 即可。以上仅为星形相关的两个参数范围。对中间相关区间和一般相关矩阵，仍缺少符号控制。
