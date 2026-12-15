# 862　独立正态发生平移时，强制门槛的期望增量

2026-12-15。解析证明草稿，待独立复核。用于去掉 [859](../853-861/859-star-margin.md) 的相关绝对和假设。下面的 $p$ 是两项的合计质量，不是一个随机 p 值。

## 1　记号与结论

有有限多个独立标准正态 $X_i$，质量 $t_i>0$，$\gamma=\sum_i t_i$。给定 $0<a\le p$、$\gamma+p\le1-\delta$、$0<\delta<1$。记 $G(x)=2\bar\Phi(x)$，$z_u=G^{-1}(u)$，$p_i=G(|X_i|)$。对 $0\le b\le p$ 置
$$
 Q_b=b+\max\{t(S):\ \forall i\in S,\ p_i\le b+t(S)\}.
$$
空集可选，$t(S)=\sum_{i\in S}t_i$。写 $W=Q_p$，$U=Q_{p-a}$，$\Delta=W-U$，以及
$$
 V=\sum_i c_i X_i,\qquad \sum_i c_i^2\le\epsilon^2 .
$$
则对任意实数 $\lambda$，
$$
 \boxed{\quad
 \mathbb E[\Delta e^{\lambda V}]
 \le \frac a\delta \exp(20\lambda^2\epsilon^2/\delta).
 \quad} \tag{1}
$$
界中保留了任意小的增量 $a$。仅对 $\Delta$ 用 Cauchy–Schwarz 会丢失这一点。

## 2　单项入选递推

先把测度乘以 $\exp(\lambda V-\lambda^2\sum c_i^2/2)$，仍为独立正态，均值变为 $\lambda c_i$，方差仍为 1。记期望为 $\mathbb E_\lambda$，$F_i$ 为此时 $p_i$ 的分布函数。用上标 $-i$ 表示删去位置 $i$。最大可选集的并仍可选。位置 $i$ 在最大集中当且仅当
$$
 p_i\le Q_{b+t_i}^{-i}.
$$
入选时 $Q_b=Q_{b+t_i}^{-i}$。其余位置和 $p_i$ 独立，所以
$$
 \mathbb E_\lambda Q_b=b+\sum_i t_i\,\mathbb E_\lambda F_i(Q_{b+t_i}^{-i}) .
$$
两端的 $b$ 相差 $a$ 时，增量由 $a$ 加上各个删除模型的增量乘以 $t_i$ 及相应区间内 $F_i'$ 的上界控制。逐步删除时，每步的两个偏移都增加同一个被删质量，仍相差 $a$。

设路径依次删去不同标号 $i_1,\ldots,i_l$。在第 $j$ 步，分布函数的两个自变量均至少为
$$
 P_j=\sum_{r\le j}t_{i_r}.
$$
由正态密度公式，$F_i'(u)=e^{-\lambda^2c_i^2/2}\cosh(\lambda c_i z_u)$。因此在 $u\ge P_j$、$i=i_j$ 时，
$$
 F_i'(u)\le 1+8\lambda^2 c_i^2 e^{2\lambda^2 c_i^2}P_j^{-1/2}.
$$
确实，$\cosh x\le1+x^2 e^{|x|}$，$|\lambda c_i|z_u\le 2\lambda^2c_i^2+z_u^2/8$，$z_u^2\le2\log(1/P_j)\le8 P_j^{-1/4}$。递推至空表可得
$$
 \frac{\mathbb E_\lambda\Delta}{a}
 \le\sum_{\rm paths}\prod_{j=1}^l
 t_{i_j}\left(1+8\lambda^2 c_{i_j}^2 e^{2\lambda^2c_{i_j}^2}P_j^{-1/2}\right),
 \tag{2}
$$
包括空路径。各路径的坐标不重复。

## 3　沿路径的前缀求和

展开 (2) 的乘积，标记选中括号内第二项的 $q$ 个位置。若 $q>0$，有
$$
 \sum_{j\ {\rm marked}}\frac{t_{i_j}}{\sqrt{P_j}}
 \le\sum_{j=1}^l\int_{P_{j-1}}^{P_j}\frac{dx}{\sqrt x}
 \le2,\qquad P_0=0 .
$$
因此标记位置上这些因子的乘积至多为 $(2/q)^q\le 2^q/q!$。这个估计使用累计质量，换成单项质量便没有同样的界。

标记位置上的指数乘积至多为 $e^{2\lambda^2\epsilon^2}$，因为标号不重复。现在可以放宽求和，标记位置上的 $\prod c_{i_j}^2$ 合计至多 $\epsilon^{2q}$。其余标号组成 $q+1$ 段，每段的质量乘积对所有长度与标号之和至多 $\sum_{l\ge0}\gamma^l\le1/\delta$。$q=0$ 时也成立，空积取 1。因此
$$
 \mathbb E_\lambda\Delta\le
 \frac a\delta e^{2\lambda^2\epsilon^2}
 \sum_{q\ge0}\frac{(16\lambda^2\epsilon^2/\delta)^q}{q!}.
$$
还原测度再乘 $e^{\lambda^2\sum c_i^2/2}$，得到 (1)。
