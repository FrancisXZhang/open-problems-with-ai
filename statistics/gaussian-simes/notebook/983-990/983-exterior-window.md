# 983　允许各组的总权重相差任意倍

2026-12-15。解析证明草稿，待独立复核。第 983 至 988 篇研究组大小有固定上界、组数任意、组内高斯相关任意的情形。这里先控制组外数据。显著性水平的数值起点尚未求出。

## 1　局部份额

取正质量 $h_i=\alpha w_i$，权重之和为 1，$0<\alpha<1$。写 $h(J)=\sum_{i\in J}h_i$。若非空集合中每项的 p 值均不超过集合质量，就称它成功。所有成功集的并仍成功。在最大的成功集内按质量占比分配 1。无成功集时所有份额为零。

固定一个组 $B$，其余项记为 $I$。写
$$
 t=h(B),\qquad u_i=h_i/t\ (i\in B),\qquad
 Q(s)=s+\max_{J\subseteq I}\{h(J): p_j\le s+h(J)\ (j\in J)\}.
$$
空集可取，$Q(s)-s$ 随 $s$ 不减。以下先固定组外全部 p 值。给定 $A\subseteq B$，只保留 $A$ 和 $I$，质量不重标。取满足
$$
                 S\subseteq A,\qquad p_i\le Q(h(S))\quad(i\in S)
$$
的最大集合 $S$。它是所有可选集的并，恰为全局最大成功集在 $A$ 的部分，因为外部可选的最大质量为 $Q(h(S))-h(S)$。因此本组所得的份额是
$$
      H(A)=\frac{h(S)}{Q(h(S))}\quad(S\ne\varnothing),\qquad
      H(A)=0\quad(S=\varnothing).
$$
以后 $\mathbb E_B$ 只对本组取期望，$H_B=H(B)$。若 $A$ 内 p 值相互独立且边际均匀，则 $\mathbb E_B H(A)=h(A)$。实际上，将某一项强制设为零所得最大总质量为 $V$，恢复后这项的份额恰为 $h_i\mathbf1_{\{p_i\le V\}}/V$，且 $V$ 与该 p 值独立。完全相同的 p 值可合并并相加质量，因为一项入选时其余副本也能入选。

即使组内只有均匀边际，仍有
$$
                  \mathbb E_B H(A)\le 2^{|A|-1}h(A)\quad(A\ne\varnothing). \tag{1}
$$
对每个可能的非空 $S$，任选其中一项，其过线概率为 $Q(h(S))$。乘上该集合的份额后至多为 $h(S)$。相加即得。

## 2　外部增量

现在假设所有组相互独立，每组至多 $d$ 项，边际均匀。组内联合分布可以奇异。令
$$
 q_0=Q(0),\qquad q=Q(t),\qquad D=q-q_0,\qquad C_d=d2^{d-1}.
$$
当 $C_d\alpha\le1/2$ 时，
$$
 \Pr(q_0>0)\le 2^{d-1}\alpha,\qquad
 D\ge t,\qquad \mathbb E(D-t)\le 2 C_d\alpha t. \tag{2}
$$
第一式对外部系统中的每个组用 (1) 再相加。后两式来自 [924](../924-929/924-forced-increments.md)，对每个非空组内子集 $A$ 取 $c_A=|A|$，于是 $W\le C_d\alpha$。

简述增量论证。若强制质量从 $s$ 增至 $s+t$ 时组 $J$ 有新增项，令 $A$ 为增加后在 $J$ 中的全部入选项，则
$$
 Q_{I\setminus J}(s+h(A))<\max_{i\in A}p_i
                    \le Q_{I\setminus J}(s+t+h(A)).
$$
左端若失败，原来就可选入整个 $A$。右端由删组并强制 $h(A)$ 得到。按所有确定的 $A$ 求和，用组间独立性，条件概率至多为 $|A|$ 乘上区间长度。新增质量至多 $h(A)$。对剩余组数归纳，期望增量至多为 $t+C_d\alpha t/(1-C_d\alpha)=t/(1-C_d\alpha)$。归纳中 $s+t+h(I)\le\alpha$ 始终保持。

## 3　两个不同的控制量

令 $\varepsilon=\sqrt\alpha$，
$$
 \mathcal E=\{q_0=0,\ D\le(1+\varepsilon)t\}.
$$
由 (2) 得 $\Pr(\mathcal E^c)=O_d(\sqrt\alpha)$，且在 $\mathcal E$ 上同时有
$$
           s\le Q(s)\le s+\varepsilon t\qquad(0\le s\le t). \tag{3}
$$
在所有外部配置上，写 $M=\min(1,t/q_0)$，约定 $q_0=0$ 时 $M=1$。则任意 $H(A)\le M$，并且
$$
 qM\le t+D,\qquad
 \mathbb E[qM\mathbf1_{\mathcal E^c}]
 \le2t\Pr(\mathcal E^c)+\mathbb E(D-t)=O_d(t\sqrt\alpha). \tag{4}
$$
(3) 用于取得正余量，(4) 用于控制两个接近的模型在坏事件上的差。只知道 $\Pr(\mathcal E^c)=o(1)$ 并不足以直接丢掉比 $t$ 小得多的误差。后面还会单独用 $\mathbb E D=O_d(t)$ 处理三项以上的联合尾部。没有假设 $\mathbb E q=O(t)$，外部可以有质量远大于本组的项。
