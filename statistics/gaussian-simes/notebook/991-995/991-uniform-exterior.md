# 991　不让显著性水平趋零的外部二阶矩

2026-12-15。解析证明草稿，待独立复核。为把 [989](../983-990/989-bounded-groups.md) 的结论推进到固定水平，改用组质量趋零。本篇无需高斯假设。

## 1　以总质量的三次方和控制二阶矩

沿用 [983](../983-990/983-exterior-window.md) 的正质量 $h_i=\alpha w_i$，$h(J)=\sum_{i\in J}h_i$。设 $0<\alpha\le b<1$。各组独立、边际均匀，组内联合分布任意。固定完整组的并 $I$。写
$$
 Q_I(s)=s+\max\{h(J): J\subseteq I,\ p_i\le s+h(J)\ (i\in J)\},\qquad
 K=\left(\sum_D h(D)^3\right)^{1/2},\quad C_b=(1-\sqrt b)^{-1}.
$$
$D$ 遍历全部组，$s\ge0$。则
$$
                 \boxed{\quad \|Q_I(s)\|_2\le C_b(s+C_b K).\quad} \tag{1}
$$
使用 [961](../961-967/961-forced-moments.md) 的整组删除。令 $Q=Q_I(s)$，对 $D\subseteq I$ 的整组设 $V_D=Q_{I\setminus D}(s+h(D))$。因删除 $D$ 并将其全体强制选入只会增加门槛，$Q\le V_D$。若 $i\in D$ 入选则 $p_i\le V_D$，且 $V_D$ 与 $p_i$ 独立。由 $Q^2=sQ+\sum_{i\text{ 入选}}h_i Q$，
$$
 \|Q\|_2^2\le s\|Q\|_2+\sum_{D\subseteq I}h(D)\|V_D\|_2^2,\qquad
 \|Q\|_2\le s+\left(\sum_{D\subseteq I}h(D)\|V_D\|_2^2\right)^{1/2}.
$$
按 $I$ 中组数归纳，空集显然。对各 $V_D$ 使用同一个 $K$，再用欧氏范数的三角不等式，得
$$
 \|Q\|_2\le s+C_b\{\sqrt b(s+C_b K)+K\}
          =C_b(s+C_b K).
$$
没有要求组大小有界。后面只在处理一个指定的高斯组时限制它的大小。

## 2　局部尺度

固定一个组 $B$，令 $t=h(B),\ I=B^c,\ q=Q_I(t),\ T=q/t$。若 $K\le M t$，则由 (1)
$$
 \|T\|_2\le C_b(1+C_bM)=:C_0,\qquad
 \Pr(T>A)\le C_0^2/A^2,\qquad
 \mathbb E[T\mathbf1_{\{T>A\}}]\le C_0^2/A. \tag{2}
$$
这里 $A>1$ 是任意截断常数。与 [983 式 (3)](../983-990/983-exterior-window.md) 不同，$T$ 无须趋于 1。在 $T\le A$ 上，所有非空 $S\subseteq B$ 的门槛以 $t$ 为单位写成
$$
      v(S)=Q_I(h(S))/t,\qquad u(S)=h(S)/t .
$$
若每项的 $u_i=h_i/t\ge\eta>0$，则
$$
 \eta\le u(S)\le v(S)\le A,\qquad
 v(J)-v(S)\ge u(J)-u(S)\quad(\varnothing\ne S\subseteq J\subseteq B). \tag{3}
$$
第二个性质来自外部入选集的嵌套。以后只需要这些约束，无须知道外部 p 值的具体分布。
