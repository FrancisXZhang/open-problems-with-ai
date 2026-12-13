# 261　按邻域总权重控制双侧高斯 Simes 拒绝概率

2026-12-13。小水平下的证明草稿，待独立复核。一般猜想仍未解决。未确定适用的数值起点，也没有核定优先权。

## 1　命题与例子

设 $Z$ 为任意有限维中心高斯向量，方差均为 1，相关矩阵可奇异，允许任意正负相关。取正权重 $w_i$ 合计为 1。记
$$
 p_i=2\Phi(-|Z_i|),\qquad \sigma_{ij}=\sqrt{1-\rho_{ij}^2},\qquad
 a=\Phi^{-1}(1-\alpha/2),\qquad \gamma=14/15 .
$$
以 $w(J)$ 表示集合的总权重，令
$$
 F=\Pr\{\exists J\ne\varnothing:\max_{i\in J}p_i\le\alpha w(J)\},
 \qquad V=\sum_{i<j}w_iw_j\rho_{ij}^2\sigma_{ij}.
$$
**命题。** 存在绝对常数 $c,\alpha_0>0$，对 $0<\alpha\le\alpha_0$，
$$
 \boxed{\quad\min_i\sum_{j:\ \sigma_{ij}\le10^{-4}}w_j\ \ge\ \alpha^{14/15}
 \quad\Longrightarrow\quad F\le\alpha-c a^2\alpha^2 V.\quad} \tag{1}
$$
此范围内 $F=\alpha$ 当且仅当任意两项的绝对相关为 0 或 1。

等权时，$F$ 就是至少一个 $p_{(k)}\le k\alpha/m$ 的概率。每项都计入自己的邻域，所以 (1) 包含 [250](../250-fourteen-fifteenths.md) 中 $m\le\alpha^{-14/15}$ 的情形。更大的 $m$ 需要每个邻域至少有 $\lceil m\alpha^{14/15}\rceil$ 项。这个条件仍要求很强的局部相关性，$|\rho_{ij}|\ge\sqrt{1-10^{-8}}$ 才计入。

**一个正定例子。** 任选 $1\le n\le\alpha^{-14/15}$ 及任意正整数 $k$。令 $Y_1,\ldots,Y_n$ 有任意联合高斯标准边际，$\xi_{it}$ 是与它们独立的相互独立标准高斯。取 $h=10^{-4}/2$，令
$$
 Z_{it}=\sqrt{1-h^2}\,Y_i+h\xi_{it}\qquad(1\le i\le n,\ 1\le t\le k).
$$
全部 $m=nk$ 项等权。组内相异项的 $\sigma_{ij}\le\sqrt2 h$，每个邻域总重至少 $1/n$。加入的噪声使相关矩阵正定，即使 $Y$ 退化也一样。可以任意增大 $k$，也可以把任意项变号。此例中的坐标没有完全重合，不能靠合并相同 p 值来减少项数。

## 2　证明

若 $V=0$，每对投影方向平行或正交。将平行项合并并相加权重，成功事件保持不变，合并后为独立系统。由 [217 第 5 节](../217-standalone.md) 得 $F=\alpha$。若 (1) 不成立，逐次令 $\alpha_0$ 和 $c$ 都取 $1/j$，可选 $\alpha\downarrow0$ 的反例序列满足邻域条件、$V>0$ 及
$$
 F\ge\alpha-o(a^2\alpha^2 V).
$$
由 $V\le1/2$，可用 [257](257-neighborhood-groups.md) 的近等号假设。以下各步沿此序列，所有常数与维数和最小单项权重无关。

**1　分组。** 257 将全部坐标分入若干组 $C$，每组总重 $W_C\ge\alpha^\gamma$，组内直径至多 $2.1\cdot10^{-4}$。组内典型项直径小于 $5a^{-6}$，不同组的典型项绝对相关小于 $0.95$。例外项仍参加原检验。

**2　组内项。** 按 [258 第 1 节](258-neighborhood-count.md) 为每组选一个典型代表 $i_C$。真实单组成功事件为 $A_C$，代表单组事件为 $B_C=\{p_{i_C}\le\alpha W_C\}$。$R_C$ 是 [256](256-trimmed-radius.md) 中该代表的平均半径，$S=\sum_C W_C R_C$。由 258 式 (1)、(2)，
$$
 \sum_C(\Pr(B_C)-\Pr(A_C))\ge\tfrac14\alpha^{1+1/1000}S,
 \qquad S\le\alpha^{199/200-o(1)} .
$$

**3　组间项。** 令 $F^0$ 为代表系统在权重 $W_C$ 下的拒绝概率，$D$ 为代表系统的两项余量和，$T=\sum_{C<E} W_C W_E\rho_{i_C i_E}^2$。这里 $C<E$ 只表示每对不同组计算一次。由 258 第 2、3 节，利用 [250 第 3 节](../250-fourteen-fifteenths.md) 的代表系统估计，
$$
 \alpha-F^0\ge D-o(D),\qquad D\ge c_1 a^2\alpha^2 T .
$$
若 $D=0$，上述误差取零。这个引用只在代表之间使用最小权重，所需的强边计数由 258 重新推导。

**4　同时成功带来的修正。** 把真实系统和代表系统放在同一高斯样本上。记各自拒绝指示为 $I,I^0$。定义
$$
 H=I-I^0-\sum_C\mathbf1_{A_C}+\sum_C\mathbf1_{B_C}.
$$
当 $S>0$ 时，[259](259-neighborhood-overlap.md) 和 [260](260-neighborhood-cost.md) 给出 $\mathbb E H\le o(D+\alpha^{1+1/1000}S)$。当 $S=0$ 时，256 式 (5) 说明组员全与代表平行，故 $H=0$。取期望重排得
$$
 \alpha-F=\alpha-F^0+\sum_C(\Pr(B_C)-\Pr(A_C))-\mathbb E H
 \ \ge\ D+\tfrac14\alpha^{1+1/1000}S-o(D+\alpha^{1+1/1000}S). \tag{2}
$$

最后将右侧换回原系统。记 $s_j=\sigma_{j i_C}$ 对 $j\in C$。组内 $\sigma_{jl}\le s_j+s_l$。跨组 $j\in C,l\in E$ 时，调号后单位向量与本组代表的欧氏距离至多为对应 $s$ 的 $\sqrt2$ 倍，故
$$
 |\rho_{jl}|\le |\rho_{i_C i_E}|+\sqrt2(s_j+s_l),\qquad
 \rho_{jl}^2\le3\rho_{i_C i_E}^2+6(s_j+s_l).
$$
按权重相加，用 256 式 (5) 得 $V\le3T+7\sum_j w_j s_j\le3T+C_1 S$。因此 $D+\alpha^{1+1/1000}S>0$。因 $a^2\alpha^2=o(\alpha^{1+1/1000})$，式 (2) 最终给出 $\alpha-F\ge c_2 a^2\alpha^2 V$，与序列选择矛盾。等号条件也随之得到。

## 3　剩余情形与核验

若存在充分小水平下的等权严格反例，按本草稿，至少有一项的 $10^{-4}$ 邻域内少于 $m\alpha^{14/15}$ 项。若还有 $m\le\alpha^{-21/20}$，则按 [247](../247-necessary-concentration.md)，至少有一个中心的 $\alpha^{1/1000}$ 邻域内超过 $\alpha^{-\epsilon}$ 项，某个绝对 $\epsilon>0$。两条必要条件可以同时成立，仍须处理不同方向附近的质量相差很大的系统。

| 材料 | 可复核的步骤 |
| --- | --- |
| [有理数程序](../checks/audit_neighborhood_bounds.py) · [记录](../results/neighborhood-bounds-checks.txt) | 中位数、残差尾、代表偏移、强弱集等若干常数 |
| [枚举](../checks/audit_neighborhood_sets.py) · [记录](../results/neighborhood-sets-checks.txt) | 352,947 组次可加性检查及 759,808 组离散门槛样本，含 3,578 个仅一组有保留成员且须其他组参与的样本 |
| [实代数查询](../neighborhood-lemmas.smt2) · [记录](../results/neighborhood-lemmas-checks.txt) | 14 项局部比较的否命题均返回 unsat |

枚举只检查有限情形下的集合关系。保留成员在枚举中使用离散的 p 值比值条件。上述程序未形式化概率积分、渐近估计或引用的证明链。
