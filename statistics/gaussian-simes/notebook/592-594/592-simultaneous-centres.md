# 592　同时固定若干项为零时的局部极大性

2026-12-14。解析证明草稿，待独立复核。沿用 [583](../583-591/583-projection-equality.md) 的记号。以下只讨论投影比较，不假设任何低维 Simes 结论。

## 1　一个不依赖于被删指标的函数

在 $\mathbb R^d$ 中考虑 $g\ge2$ 条不同的无向直线，代表单位向量 $u_l$ 张成全空间。允许任意正权重 $w_l$，总和不超过 1。记 $z_q=G^{-1}(q)$，其中 $G(x)=2\bar\Phi(x)$。写
$$
 f(y)=\max_{\varnothing\ne S\subsetneq\{1,\dots,g\}}
       \frac{\min_{l\in S}|u_l^\top y|}{z_{w(S)}}.
$$
只取真子集，以保证分母严格为正。$f$ 连续、一次正齐次，且在非零点严格为正。若 $y\perp u_i$，则 $f(y)=L_i(y)$。事实上非零点的最优集合不可能含投影为零的成员，零点处所有分数都为零。定义 $J_i$ 仍用 [583 式 (1)、(2)](../583-591/583-projection-equality.md)，其等价条件 $H_i=L_i$ 对这里的权重仍有效。

记 $P_i=I-u_i u_i^\top$ 为投向 $u_i^\perp$ 的正交投影算子，本篇和下两篇不以 $P_i$ 表示概率。若 $J_i=0$，则对每个 $0\ne y\perp u_i$，存在以 $y$ 为中心的开球，使其中所有 $x$ 满足
$$
 f(x)\le f(P_i x). \tag{1}
$$

证明。在 $y$ 处，凡是含有投影为零成员的集合，其分数严格低于最大值。有限个这样的集合在一个小球内都不会最优。对所有 $u_l^\top y\ne0$ 的成员有 $l\ne i$。若 $l\perp i$，则 $u_l^\top x=u_l^\top P_i x$。否则在 $x=y$ 有
$$
 |u_l^\top x|<\frac{|u_l^\top P_i x|}{\sqrt{1-(u_l^\top u_i)^2}} .
$$
缩小球后，不等式在球内仍成立。逐项比较给出 $f(x)\le H_i(P_i x)=L_i(P_i x)=f(P_i x)$。这个证明对并列最优没有要求。

## 2　同时投影

设 $E$ 是一组原方向 $u_i$ 张成的真子空间，这组指标记为 $I$。假设对每个 $i\in I$ 都有 $J_i=0$。记 $W=E^\perp$。对任意 $0\ne y\in W$ 和充分小的 $v\in E$，
$$
 \boxed{\quad f(y+v)\le f(y).\quad} \tag{2}
$$
更一般地，在 $y$ 附近有 $f(x)\le f(\operatorname{proj}_W x)$。

取使 (1) 对所有 $i\in I$ 都成立的同一个球。各 $P_i$ 保持该球并固定 $W$，又将 $E$ 映入 $E$。将这些投影按固定顺序各做一次，乘积为 $Q$。当 $E\ne\{0\}$，$Q$ 在 $E$ 上的算子范数严格小于 1。否则由紧性有一个单位向量在每一步长度都不变，则每一步都固定该向量，与 $E\cap W=\{0\}$ 矛盾。反复使用 (1) 并令 $n\to\infty$，
$$
 f(x)\le f(Q^n x)\longrightarrow f(\operatorname{proj}_W x).
$$
零子空间的结论直接成立。

## 3　每一个并列最优集合都受约束

给定 $0\ne y\in W$，取 $f(y)$ 的任一最优集合 $S$。设最小绝对投影为 $c>0$，达到者组成 $M$。对 $l\in M$ 调号使 $u_l^\top y=c$，令 $a_l=\operatorname{proj}_E u_l$。则
$$
 0\in\operatorname{conv}\{a_l:l\in M\}.
$$
否则取一个方向使全部内积严格为正，该集合的分数将严格增加，违反 (2)。

对每个 $i\in I$ 还有更强的结论，
$$
 \boxed{\quad 0\in\operatorname{conv}\{a_l:l\in M,\ u_l\perp u_i\}.\quad} \tag{3}
$$
在 $y$ 处，$S$ 中不与 $i$ 正交的成员在标准化后都严格高于 $c$。故必有达到者与 $i$ 正交，否则 $H_i(y)>f(y)$。若 (3) 失败，取 $v\in E\cap u_i^\perp$ 使右方所有向量与 $v$ 的内积严格为正。可取该紧凸包中离原点最近的点。对充分小的 $\epsilon>0$，$H_i(y+\epsilon v)$ 的 $S$ 分支严格超过 $f(y)$，而 $H_i(y+\epsilon v)=f(y+\epsilon v)\le f(y)$，矛盾。

式 (3) 只使用生成方向的零增益。若这些方向之外还有 $u_i\in E$ 且 $J_i=0$，将它加入 $I$ 后该式对它也成立。
