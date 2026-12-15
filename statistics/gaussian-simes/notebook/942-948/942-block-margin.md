# 942　独立参考模型的余量随组质量增强

2026-12-15。计算机辅助证明草稿，依赖 [938](../936-941/938-cube-gain.md) 至 [940](../936-941/940-negative-cube.md)，待独立复核。目的是允许不同组之间有相关，先增强完全独立时的余量。

## 1　记号和结论

沿用 940 的独立组模型，允许该篇列出的混合组，$0<\alpha\le1/20$，共 $m$ 项，正权重之和为 1。令 $\mathcal B$ 是其中经调号后三条相关均落在 $[-1/2,-1/5]$ 的三元组集合。记
$$
      t_i=\alpha w_i,\qquad w(B)=\sum_{i\in B}w_i,\qquad
      L=m\max_i w_i\ge1,\quad
      H=\sum_{B\in\mathcal B}\sum_{i\in B}w_i(w(B)-w_i).
$$
此处 $L$ 表示权重上界的倍数，940 中的损失函数下文记为 $L_0(U)$。记独立组参考分布下的拒绝概率为 $F_0$，$\beta=9/50$。将证
$$
 \boxed{\qquad
        \alpha-F_0\ \ge\ 2^{-13}L^{-\beta}H m^\beta\alpha^{2-\beta}.
       \qquad} \tag{1}
$$
若全由 $\mathcal B$ 中的三元组组成并等权，则 $H=2/m,\ L=1$。此时 (1) 中的 $m$ 次幂合计为 $-41/50$。

## 2　保留原来的尾概率

固定 $B\in\mathcal B$，先假设其正定。用 [940](../936-941/940-negative-cube.md) 的 $i,j,k,T,\varepsilon,d,u,U$ 以及 $a=1.95$。写 $h=t(B)$。在 [938 第 1 节](../936-941/938-cube-gain.md) 中应用 [937 式 (3)](../936-941/937-regression-shift.md)，原有因子是
$$
             (G(a)/v_j)^\beta=(G(a)/d)^\beta(d/v_j)^\beta .
$$
第一项在 938 被下放到 1。把它保留，它对两个方向相同。因此 940 第 3 节的下界增强为
$$
 \begin{aligned}
  1-\mathbb E[S_i\mid p_I]/t_i
    \ge &\ [M(U)-2L_0(U)]T-2L_0(U)\varepsilon\\
        &+\big[(G(a)/d)^\beta-1\big]M(U)T .
 \end{aligned} \tag{2}
$$
这里 $I$ 是组外系统，$T=t_j+t_k$。由 938 有 $M(U)\ge0.106$，且 $d\le1/20<G(a)$。

## 3　至少一半概率上 $d$ 不大

由 [924](../924-929/924-forced-increments.md) 和 940 第 2 节，
$$
          \mathbb E[Q_I(h)-Q_I(0)]\le(80/69)h .
$$
$Q_I(0)>0$ 等价于仅用外部检验、按其原始质量拒绝。若外部非空，将权重按其和归一化，显著性水平改为 $\alpha-h$。外部各组仍属于 940，所以 $\Pr(Q_I(0)>0)\le\alpha-h\le1/20$。空外部时概率为零。由于 $d=Q_I(h)$，由并集界和 Markov 不等式，
$$
             \Pr(d>4h)\le1/20+20/69<1/2 .
$$
此处使用的是已经由 940 证明的独立组结论，不要求外部拒绝事件独立于 $d$。

## 4　相加

取 (2) 的期望，前两项按 940 处理，最后一项在 $d\le4h$ 时使用上面的下界。写 $[x]_+=\max(x,0)$，得到
$$
 1-\mathbb E S_i/t_i
 \ge\left[\frac{11}{23000}+0.053\big((G(a)/(4h))^\beta-1\big)_+\right]T
 \ge\frac{11}{23000}(80h)^{-\beta}T .
$$
最后一步用 $0.053>11/23000$ 以及 $G(a)>1/20$。奇异时同 940 取极限。由 $h\le3L\alpha/m$，有
$$
 \alpha-F_0\ge\frac{11}{23000}\cdot 240^{-\beta}
                    L^{-\beta}H m^\beta\alpha^{2-\beta}.
$$
由 $240<2^8$ 和 $8\beta<3/2$，前面的数值系数大于 $2^{-13}$。这证明了 (1)。
