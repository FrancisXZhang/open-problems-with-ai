# 924　独立组中额外强制一份质量，平均能多选多少

2026-12-15。解析证明草稿，待独立复核。这里的 p 值可以不是高斯的。目标是在不要求联合密度的情况下控制 [897](../897-903/897-triple-ratio.md) 的组外函数 $Q$。结果适用于任意正权重。

## 1　组内最大 p 值的一个上界

设 $I$ 是由相互独立的有限组 $D$ 组成的指标集。各项质量 $t_i>0$，记 $t(A)=\sum_{i\in A} t_i$。固定 $0<\alpha<1$。假设对所有组中每个非空子集 $A\subseteq D$，有常数 $c_A\ge0$ 使
$$
 \Pr(a<\max_{i\in A}p_i\le b)\le c_A(b-a)
                    \qquad(0\le a\le b\le\alpha).
$$
定义
$$
 W_D=\sum_{\varnothing\ne A\subseteq D}t(A)c_A,\qquad W=\sum_D W_D .
$$
给定 $s\ge0$，写
$$
 Q_I(s)=s+\max\{t(S):S\subseteq I,\ p_i\le s+t(S)\ (i\in S)\}.
$$
允许空集。记取得最大值的集合为 $S_I(s)$。可选集合的并仍可选，所以最大集唯一，随 $s$ 递增。

若 $W<1$，则对 $s,h\ge0$、$s+h+t(I)\le\alpha$ 有
$$
       \boxed{\quad
       h\le \mathbb E[Q_I(s+h)-Q_I(s)]\le\frac{h}{1-W} .
       \quad} \tag{1}
$$

## 2　整组删除

对每个 $D$，考察 $A=S_I(s+h)\cap D$。若这一组比在 $s$ 时多选了至少一项，$A$ 非空，且
$$
 Q_{I\setminus D}(s+t(A))<\max_{i\in A}p_i
                       \le Q_{I\setminus D}(s+h+t(A)). \tag{2}
$$
右侧因为在 $s+h$ 时可选的组外部分，删掉 $D$ 并把 $t(A)$ 计入强制质量后仍可选。若左侧不成立，将左端达到最大值的组外集合与 $A$ 合并，在 $s$ 时也可全选 $A$，矛盾。

该组对 $Q_I(s+h)-Q_I(s)-h$ 的贡献不超过 $t(A)$。因此可对每个非空 $A\subseteq D$ 取 $t(A)$ 乘上 (2) 的指示量再求和。**求和中的每个 $A$ 是确定的。** 条件于组外数据后，用独立性和第 1 节的上界，再取消条件，即得
$$
 \begin{aligned}
 \mathbb E[Q_I(s+h)-Q_I(s)]\le h
  +\sum_D\sum_{\varnothing\ne A\subseteq D} t(A)c_A\,\mathbb E\big[
     &Q_{I\setminus D}(s+h+t(A))\\
     &-Q_{I\setminus D}(s+t(A))\big].
 \end{aligned} \tag{3}
$$
对组数归纳。空集时差恰为 $h$。每个子问题的强制质量和余下质量之和不超过 $\alpha$，系数总和为 $W-W_D\le W$。故 (3) 右侧至多 $h+Wh/(1-W)=h/(1-W)$。下界由最大集嵌套得到。

## 3　与联合密度换元的区别

本篇只用了每个非空子集的最大 p 值在一维区间上的概率界。不同子集可以高度依赖，整组分布也可以奇异。若只有均匀边际，直接用并集界得到 $c_A=|A|$。组大小为 3 时，这给出 $W_D\le8t(D)$。下一篇利用两两高斯分布改进这个系数。
