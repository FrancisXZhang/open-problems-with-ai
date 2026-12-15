# 994　任意固定组大小和任意固定水平，总项数充分大时的统一结论

2026-12-15。解析证明草稿，待独立复核。一般双侧高斯 Simes 猜想仍未解决。本篇允许水平固定在 5%、10% 或者任何预先给定的 $b<1$。总项数的起点尚未求出。

## 1　普通等权检验

固定整数 $d\ge2$ 及 $0<b<1$。存在有限整数 $m_0(d,b)$，使得对所有 $m\ge m_0(d,b)$、$0<\alpha\le b$ 及所有满足下列分组条件的 $Z\sim N_m(0,R)$，
$$
                 \boxed{\quad
                 \Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}\le\alpha ,
                 \qquad p_i=2\Phi(-|Z_i|).
                 \quad} \tag{1}
$$
分组条件为各组相互独立，组大小至多 $d$。每组允许任意半正定相关矩阵，包括奇异、混合符号及完全重复。等号当且仅当每对不同坐标的相关都属于 $\{-1,0,1\}$。

例如对任何有限个独立高斯四元组，组内无任何额外条件，等权时 (1) 对全部 $0<\alpha\le0.05$ 在组数充分多时成立。此处没有给出从第几组起可用。与 [981](../976-982/981-all-independent-triples.md) 的显式结论相比，本篇允许更大的组，需要总项数足够大。

## 2　局部定量命题

采用 [991](991-uniform-exterior.md) 的质量 $h_i=\alpha w_i$、$K=(\sum_D h(D)^3)^{1/2}$ 及组间独立假设。单独关注一个高斯组 $B$，大小至多 $d$。其余组只要求相互独立、独立于 $B$ 且有均匀边际。写
$$
 \begin{aligned}
 t&=h(B),\quad u_i=h_i/t\quad (i\in B),\quad a=z_t=\Phi^{-1}(1-t/2),\\
 V_B&=\sum_{i<j\in B} u_i u_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
 \end{aligned}
$$
令 $H_B$ 为 [983](../983-990/983-exterior-window.md) 的最大成功集中本组的总份额。固定 $\eta>0,\ M>0,\ 0<\kappa<2$。存在 $t_0=t_0(d,b,\eta,M,\kappa)>0$，使
$$
 \boxed{\quad
 \alpha\le b,\quad t\le t_0,\quad \min_{i\in B} u_i\ge\eta,\quad K\le M t
       \quad\Longrightarrow\quad
 t-\mathbb E H_B\ge\kappa t^2 a^2 V_B .
 \quad} \tag{2}
$$
下述证明没有断言系数 2 最优。[989](../983-990/989-bounded-groups.md) 中的最优渐近系数 $4\log 2$ 针对 $\alpha\to0$。

## 3　几乎重合时的合并比较

先补充 [988](../983-990/988-merging-directions.md) 在本篇条件下的版本。假设 $t\to0$，组大小固定，任一对的 $a\theta_{ij}=a\arccos|\rho_{ij}|$ 只趋于零或无穷。按 988 分类、选代表、复制并合并，沿用其中的 $\Delta_C,\Delta,H^*,V_B^*$。则沿该序列最终有
$$
       \mathbb E[H^*(B)-H_B]\ge c\,t\Delta,\qquad
                   |V_B^*-V_B|\le C\Delta/a . \tag{3}
$$
第二式是 988 第 4 节的确定性估计。第一式在 $\Delta=0$ 时取等号。只需在 $\Delta>0$ 的子列上证明。由 [991](991-uniform-exterior.md)，$T=Q_I(t)/t$ 的二阶矩至多 $C_0^2$。下文先固定 $A>1$。

当 $T\le A$ 时，所有非空集合的门槛都在 $[\eta t,At]$。在 988 第 1、2 节把上端 $2t$ 换成 $At$，则各分位数仍为 $a+O_A(1/a)$。跨过门槛且另一类活跃的概率仍为 $o_A(t\Delta)$，所以 988 式 (4) 仍成立。对于每个类，记 $w=Q_I(h(C))$，有 $h(C)/w\ge\eta/A$。以最宽角的一对应用 988 式 (5)，全选的损失至少为 $c_A t\Delta_C$。若部分入选，则必须跨过相距至少 $\eta t$ 的两道门槛；两分位数间距离至少 $c_A/a$，所以 988 第 3 节的尾积分仍为 $o_A(t\Delta_C)$。故在 $T\le A$ 上一致有
$$
                \mathbb E_B[H^*(B)-H_B]\ge c'_A t\Delta
$$
对充分靠后的序列项成立，$c'_A>0$。

对任意 $T$，由 988 式 (2)，任一处判定变化的概率至多 $C\Delta q$，$q=tT$。这是因为 $g(z_s)\le C a s$ 对 $\eta t\le s\le b$ 一致成立。份额至多为 1，故
$$
        \mathbb E_B|H^*(B)-H_B|\le C\,t\Delta T .
$$
先定 $A_0$ 使 $\Pr(T\le A_0)\ge1/2$，再对任意固定 $A>A_0$ 在中间段只用非负性，得
$$
 \liminf\frac{\mathbb E[H^*(B)-H_B]}{t\Delta}
             \ge c'_{A_0}/2-C C_0^2/A .
$$
让 $A\to\infty$ 即得 (3)。这个次序避免了比较随截断变化的正下界和尾概率。

## 4　证明局部命题

若 (2) 不成立，取违反它且 $t\to0$ 的序列。$V_B=0$ 时合并同一双侧 p 值后剩下独立代表，条件于外部也有 $\mathbb E_B H_B=t$，所以反例必有 $V_B>0$。取子列固定组大小，使 $u_i$ 收敛，每一对 $a\theta_{ij}$ 有扩展实极限。外部二阶矩由 991 一致控制。

* 若存在严格介于零与无穷的极限，由 [992](992-limit-shares.md)，$\liminf(t-\mathbb E H_B)/t>0$。这与 $V_B\le1/2,\ ta^2\to0$ 矛盾。
* 否则用第 3 节合并。因 $t^2a^2|V_B-V_B^*|\le C t^2a\Delta$，(3) 的增益足以补偿归一化量的变化。若只剩一个代表即成立。否则不同代表的缩放角都趋于无穷。令 $r$ 为代表间最大相关绝对值，则 $a\sqrt{1-r^2}\to\infty$。取子列使 $r$ 收敛。极限正时用 [993 式 (3)](993-variable-pairs.md)，极限零时用 [993 式 (4)](993-variable-pairs.md)。因 $\kappa<2$，两者对合并后的组都给出 (2)，且合并并未改变 $t$ 及外部。再次矛盾。

这就证明了 (2)。证明中 $t\to0$ 可以来自本组相对权重趋零，无须 $\alpha\to0$。

## 5　等权及加权推论

若各组皆满足 (2) 的假设，取 $t_D=h(D)$，对所有组用各自的 $u_i=h_i/t_D$。份额相加给出
$$
        F\le\alpha-\kappa\sum_D t_D^2 z_{t_D}^2 V_D , \tag{4}
$$
其中 $F$ 是存在一个非空集合使每项 p 值不超过集合总质量的概率。由逐组独立等号及 (4) 的正下界得到等号判据。

等权时每组 $u_i\ge1/d$，$t_D=\alpha|D|/m$，
$$
       K^2=(\alpha/m)^3\sum_D |D|^3
            \le d^2\alpha^3/m^2,\qquad K/t_D\le d\sqrt\alpha\le d .
$$
取 $\eta=1/d,\ M=d,\ \kappa=1$，因 $\max_D t_D\le bd/m$，得到 (1)。

加权时，只要各组大小至多 $d$，每个组内权重占比至少为固定 $\eta>0$，且
$$
                    \sum_D w(D)^3\le M^2\min_D w(D)^2 ,
$$
就有 $K\le M t_D$。至少有 $m/d$ 个组，故 $\min_D w(D)\le d/m$，从而 $\max_D t_D\le b(Md/m)^{2/3}\to0$。因此对充分大 $m$，(4) 也成立。这个条件允许最大组权重与最小组权重的比随 $m$ 增长。

## 6　留下的区域

对固定的 $d,b$ 和等权系统，将本篇与 [989](../983-990/989-bounded-groups.md) 合用，任何水平不超过 $b$ 的反例都必须同时满足 $m<m_0(d,b)$ 和 $\alpha>\alpha_d$。尚未给出这两个起点的数值，故不能声称已经把剩余区域实际穷举完毕。这里也未控制任意增大的组大小或随 $m$ 趋近 1 的显著性水平。
