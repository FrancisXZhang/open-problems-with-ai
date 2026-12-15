# 932　整组删除时，允许外部三元阵任意相关

2026-12-15。解析证明草稿，待独立复核。取 $0<\alpha\le1/20$。组外的高斯检验分成独立组，每组至多三项，组内相关矩阵可以任意半正定。这里要控制的是强制质量增量。组外检验本身的 Simes 界需要另外证明。

## 1　任意二元相关的边界

先假设每对不同项的相关绝对值 $r<1$。沿用 [925](../924-929/925-block-maxima.md) 的二元条件化。对 $q\le\alpha$、$x=G^{-1}(q)>1$，取 $l=\sqrt{(1-r)/(1+r)}\in(0,1]$，则
$$
                   \Pr(p_j\le q\mid p_i=q)
                      =\bar\Phi(lx)+\bar\Phi(x/l)\le1/2 . \tag{1}
$$
事实上右边的尾概率和在 $l\downarrow0$ 时趋于 $1/2$。它的导数为 $x[l^{-2}\phi(x/l)-\phi(lx)]\le0$，因为
$$
              x^2(l^{-2}-l^2)\ge4\log(1/l).
$$
最后一步用 $\sinh v\ge v$，取 $v=2\log(1/l)$。

若某两项完全相同或互为相反数，先在每组内合并所有这类副本，质量相加。对任意强制质量，最大集会补齐同一 p 值的全部副本，故整个函数 $Q_I$ 保持不变。(1) 只用于合并之后的不同方向。

## 2　外部增量

对 $|A|\ge2$，由 (1) 和 925 的并集界，取 $c_A=|A|/2$，单项取 $c_A=1$。三元组中每个质量的系数至多
$$
                         1+2(2/2)+3/2=9/2 .
$$
由 [924](../924-929/924-forced-increments.md) 得到 $W\le(9/2)\alpha\le9/40$，因此
$$
 \boxed{\qquad
       \mathbb E[Q_I(s+h)-Q_I(s)]\le C h,\qquad C=40/31
       \quad(s,h\ge0,\ s+h+t(I)\le\alpha).
 \qquad} \tag{2}
$$
特别地，针对 [930](930-one-edge.md) 的 $i,j,k$，有
$$
       \mathbb E(d-u)\le C(t_j+t_k),\qquad
       \mathbb E(d-v_j)\le C t_k,\qquad \mathbb E(d-v_k)\le C t_j.
$$

## 3　何时可以不计正的贡献

如果 $v_j<d/10$，则 $9t_j\le9v_j<d-v_j$，故只用 (2) 就有
$$
                 t_j\Pr(v_j<d/10)\le(C/9)t_k . \tag{3}
$$
交换 $j,k$ 后相加得到
$$
 \boxed{\quad
 t_j\Pr(v_j\ge d/10)+t_k\Pr(v_k\ge d/10)
                    \ge(1-C/9)(t_j+t_k).
 \quad}
$$
此处的概率只涉及组外。这个加权结论允许两项权重相差任意倍数，不需要两个事件同时具有大的概率。
