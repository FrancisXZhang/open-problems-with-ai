# 884　任意正权重下只按对数收紧的带符号谱界

2026-12-15。解析证明草稿，待独立复核。本篇沿用 [880](../874-881/880-two-radii.md) 的加权双侧高斯模型。结论只适用于独立性附近，常数极小。

## 1　命题

设 $Z\sim N_m(0,R)$，$R$ 为相关矩阵，$p_i=2\Phi(-|Z_i|)$。正权重 $w_i$ 之和为 1，$0<\alpha<1$。记
$$
 \begin{aligned}
 F&=\Pr\{\exists S\ne\varnothing,\ \forall i\in S,\
                   p_i\le\alpha\sum_{j\in S} w_j\},\\
 A&=R-I,\qquad \epsilon=\|A\|_{\rm op},\qquad
 \delta=1-\alpha,\qquad t_i=\alpha w_i,\\
 d&=\sqrt{\delta^2+\sum_i t_i^2},\quad y_i=t_i/d,\quad
 \ell=\log(e/d),\quad \theta=1/(32\ell),\\
 Q_\theta&=\sum_{i\ne j} A_{ij}^2(y_i y_j)^{1+\theta}.
 \end{aligned}
$$
则有如下充分条件，
$$
 \boxed{\quad
 \epsilon\le 2^{-327}\ell^{-6}
 \quad\Longrightarrow\quad
 \alpha-F\ge2^{-26}(1-\alpha)Q_\theta .
 \quad} \tag{1}
$$
左边只取 $R$ 的特征值与 1 之差的最大绝对值，保留矩阵中的相关符号。特别地，
$$
 \epsilon\le 2^{-327}\left(1+\tfrac12\log(m+1)\right)^{-6}
 \tag{2}
$$
保证任意水平与任意正权重都有结论。对给定权重可将 (2) 中的 $m$ 换为 $1/\sum_i w_i^2$。这是因为 $d^2\ge v/(1+v)$，其中 $v=\sum_i w_i^2\ge1/m$。

## 2　用两次求导保留全部偶次数

独立时由 [39](../001-050/39-independent.md) 取等号。下设 $\epsilon>0$。按权重从大到小编号，以 $F_h$ 记 [858](../853-861/858-star-reduction.md) 的星形模型拒绝率。令 $M=A/(4\epsilon)$，满足 [882](882-signed-series.md) 的范数条件。固定 $n\ge3$，考虑全偶多指标 $\nu=2r$，$|r|=n$，支撑 $J=S(r)$，$|J|\ge3$，$h=\max J$，$\nu_h<n$。这恰是减去星形贡献后还须控制的范围。

任意对称零对角矩阵 $X$ 的多项式 $c_{2r}(X)$ 中，每个单项式均有 $n-\nu_h$ 条边不经过 $h$，计重数。因此
$$
 (n-\nu_h)(n-1)c_{2r}(A)
  =\sum_{e:\,h\notin e}\sum_f A_e A_f
                    (\partial_f\partial_e c_{2r})(A) .
$$
这是先按不经过 $h$ 的边计一次，再对剩下的 $n-1$ 次齐次多项式使用 Euler 公式。第二条边可以经过 $h$，也可与第一条边相同。用 882 式 (1)、(2) 以及齐次性，有
$$
 |c_{2r}(A)|\le
 2^n(4\epsilon)^{n-2}
 \sum_{e:\,h\notin e}\sum_f |A_e A_f|
       \left|[z^r]\big(G_M P_{ef}\big)\right| .
 \tag{3}
$$
其中 $P_{ef}$ 是 882 的解析函数。每个非零项的 $e,f$ 均在 $J$ 内。仅需 $n-\nu_h\ge1$，故三角形也包含在 (3) 中。

## 3　给两个端点对分配权重

以 $\Pi_{2r}$ 记 [878 第 3 节](../874-881/878-disjoint-moments.md) 的独立投影，避免与 $P_{ef}$ 混淆。用该篇按 $n$ 确定的 $x_i$，有 $x_i\le4n y_i$，且
$$
 |\Pi_{2r}|\le\delta\,2^{42n}\ell^{2n}
                        \prod_{i\in J}x_i^{1-\theta}.
$$
取
$$
 W_i=x_i^{1-5\theta},\qquad v_i=x_i^{1/2-6\theta},\qquad
 C_{\{i,j\}}=|A_{ij}|(y_i y_j)^{(1+\theta)/2}.
$$
因为 $24\theta\le1/\ell$，由 878 式 (3)，$\sum W_i^2,\sum v_i^4\le4e n\le12n$。另有 $2\sum_e C_e^2=Q_\theta$。用 [883](883-signed-marks.md) 的 $D_{ef}$ 与 $U_{ef}$，我们有
$$
 |A_e A_f|\prod_{i\in J}x_i^{1-\theta}
 \le (4n)^5 C_e C_f
      \prod_{i\in U_{ef}}v_i
      \prod_{i\in J\setminus D_{ef}}W_i .
 \tag{4}
$$
验证如下。$h$ 是权重最小的位置且 $h\notin e$，故最多在两条边中出现一次。先在 $h$ 用 $x_h^{4\theta}\le(4n y_h)^{4\theta}$。对出现两次的端点 $i$，把 $x_i^{1-\theta}$ 换为 $(4n y_i)^{1-\theta}$，再用 $y_h^{2\theta}\le y_i^{2\theta}$ 补足 $1+\theta$。最多有两个这样的端点。对只出现一次的端点，留出 $v_i$ 后即使该点为 $h$，尚有至少
$$
 1-\theta-4\theta-(1/2-6\theta)=1/2+\theta
 \ \ge\ (1+\theta)/2 .
$$
因此可取出 $(4n y_i)^{(1+\theta)/2}$。所有非端点都有足够的幂次留下 $W_i$。总共使用 $4n$ 的指数不超过 5，即得 (4)。

## 4　全表余量

在 (3) 乘上 $|\Pi_{2r}|$，用 (4)，然后放宽 $h$ 与支撑限制。此时剩下的非负和正可用 883 式 (1)。固定 $n$ 的余项绝对值之和至多为
$$
 \delta\,2^{42n}\ell^{2n} 2^n (4\epsilon)^{n-2}
                      (4n)^5\,2^{44n} Q_\theta
 \le \delta\,2^{100n}(\epsilon\ell^6)^{n-2} Q_\theta .
$$
末步用 $n\ge3$ 时 $2n\le6(n-2)$ 与 $(4n)^5\le2^{6n}$。因 $2^{100}\epsilon\ell^6\le1/2$，从 $n=3$ 起求和有
$$
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{301}\delta\,\epsilon\ell^6 Q_\theta\le 2^{-26}\delta Q_\theta.
$$
另一方面每个星形中心的行平方和至多 $\epsilon^2\le2^{-96}/\ell^2$，所以由 [875](../874-881/875-stronger-star.md)，星形余量总和至少为 $2^{-25}\delta Q_\theta$。相减即得 (1)。

本篇将 [880](../874-881/880-two-radii.md) 中带符号矩阵的维数依赖改到对数级，仍须特征值集中在 1 附近。旧界在部分维数或权重下更宽。这里没有去掉矩阵条件，也没有覆盖合并后仍然奇异的一般相关阵。
