# 267　两轮计数给出小水平下的 $19/20$ 指数

2026-12-13。解析证明草稿，含整数区间检查，待独立复核。没有得到适用的数值起点。一般双侧高斯 Simes 猜想仍未解决，未核定这份局部结论的文献优先权。

## 1　命题

设 $Z\sim N_m(0,R)$，其中 $m$ 为任意正整数，$R$ 为任意半正定相关矩阵，允许奇异及任意正负相关。定义 $p_i=2\Phi(-|Z_i|)$。取正权重 $w_i$ 合计为 1，$w(J)=\sum_{j\in J}w_j$，记
$$
 \begin{aligned}
 a&=\Phi^{-1}(1-\alpha/2),\qquad
 \sigma_{ij}=\sqrt{1-\rho_{ij}^2},\\
 F&=\Pr\{\exists J\ne\varnothing:\max_{i\in J}p_i\le\alpha w(J)\},\\
 V&=\sum_{i<j}w_iw_j\rho_{ij}^2\sigma_{ij}.
 \end{aligned}
$$
**命题。** 存在绝对常数 $\alpha_0,c>0$，使得对 $0<\alpha\le\alpha_0$，
$$
 \boxed{\quad \min_i\sum_{j:\sigma_{ij}\le10^{-4}}w_j\ge\alpha^{19/20}
 \quad\Longrightarrow\quad F\le\alpha-c a^2\alpha^2 V .\quad} \tag{1}
$$
在这些条件下，$F=\alpha$ 当且仅当每对绝对相关是 0 或 1。

**等权推论。** 每项计入自己的邻域。因此在 $0<\alpha\le\alpha_0$ 时，
$$
 \boxed{\quad m\le\alpha^{-19/20}
 \quad\Longrightarrow\quad
 \Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}\le\alpha .\quad} \tag{2}
$$
这里对相关矩阵没有附加条件。换言之，对所有充分大的 $m$，结论覆盖 $0<\alpha\le m^{-20/19}$。若项数更大，只要每个邻域至少有 $\lceil m\alpha^{19/20}\rceil$ 项，(1) 仍然适用。可用 [261 第 1 节](../256-261/261-local-mass.md) 的正定例子，把组数限制改为 $n\le\alpha^{-19/20}$，组内项数任意。

指数 $19/20$ 高于 [250](../250-fourteen-fifteenths.md) 和 261 的 $14/15$，也高于 [239](../239-triple-obstruction.md) 中三元组直接求和的障碍 $2\sqrt2/3$。本稿没有排除 239 的例子。它只对更接近等号的假想反例导出新的计数约束。对于 [243](../243-separated.md) 的方向分离情形，其 $21/20$ 指数仍然更高。

## 2　先从原系统取得强边计数

若 $V=0$，完全重合及反号的项合并后只剩独立项。合并保持拒绝事件，独立加权等号见 [217 第 5 节](../217-standalone.md)。若 (1) 不成立，令 $c,\alpha_0$ 同时趋零，取满足邻域条件、$V>0$ 且
$$
 F\ge\alpha-o(a^2\alpha^2 V)
$$
的序列，$\alpha\downarrow0$。因 $V\le1/2$，可用 [262](262-first-count.md)。下列估计沿此序列。每次把只含 $D$ 或 $S$ 的小量用于对应参数为零的系统时，该项均为零。

262 第 1 节给出代表，组重 $W_i\ge\alpha^\gamma$，$\gamma=19/20$。任意两个代表之间的绝对相关小于 $0.97$。$S$ 为按组重平均的偏移半径。真实单组拒绝事件为 $A_i$，代表单独拒绝事件为 $B_i$。有
$$
 \sum_i\big(\Pr(B_i)-\Pr(A_i)\big)\ge\tfrac14\alpha^{1+1/1000}S,
 \qquad d=a^2S\le\alpha^{199/200-o(1)}. \tag{3}
$$
把绝对相关至少为 $\delta=1/300000$ 的代表对称为强边。令 $J_{ij}$ 为 262 第 2 节规定的两门槛指数。先从原系统得到强边数的初始约束 $M=\sum_{\rm 强}\alpha^{J_{ij}-2}\le\alpha^{-0.010-o(1)}$。

第一轮用 262 第 3 节的辅助规则。在多组门槛上暂时加上 $d$，每个中心只计算符号与相关方向一致的强邻居。这样 [263](263-marked-triples.md) 的误差只需处理至少有一条坏边的三元组。由 [264](264-first-margin.md) 消去放宽单项门槛产生的概率，得到
$$
 M\le\alpha^{0.049-o(1)} . \tag{4}
$$
这里没有将第一轮的绝对误差代入最终的余量比较。该误差可能远大于 $a^2\alpha^2 V$。

## 3　第二轮回到代表系统的原门槛

记 $F^0$ 为各代表使用原 p 值、权重 $W_i$、原水平 $\alpha$ 时的成功概率。$D=\sum_{i<j}P_{ij}$ 是 [225 第 1 节](../225-triangle-cost.md) 的两项余量总和。置 $T=\sum_{i<j}W_iW_jr_{ij}^2$，其中 $r_{ij}$ 为代表间绝对相关。由二项下界，弱边上直接用 $c_1 a^2\alpha^2 W_i W_j r_{ij}^2$，强边上用 $J_{ij}\le x_i+x_j-2\delta/(1+\delta)$，故
$$
 D\ge c_1 a^2\alpha^2 T . \tag{5}
$$

由 (4) 可用 [265](265-second-count.md) 和 [266](266-external-tensor.md)。它们证明全部强三元组、弱集合同时出现额外强边的费用均为 $o(D)$，其中也允许 225 的三项支撑用任意一致趋零的确定性门槛放宽。现在用 [226 式 (2)](../226-weak-support.md)，截断阶数 $K=240$。低阶弱集的带符号期望之和为 $o(D)$。确实，取 $\theta_k=1-(k-1)\delta-1/1000$，按 226 第 1 节的密度插值与短区间求和，
$$
 k\theta_k-2-\gamma(k-2+2(1-\theta_k))>0.04\qquad(3\le k<K).
$$
高阶尾部用 226 第 5 节，
$$
 \frac K{1+(K-1)\delta}-K\gamma-6-2\gamma>1,\qquad
 0.99K-(K+4)\gamma-2-2\gamma>1 .
$$
第一项在最大绝对相关至少为 $\alpha^2$ 时足够。更小时所有边弱，用第二项，沿独立到实际相关矩阵的线段把二阶密度导数提出，保留最大绝对相关的平方。故
$$
 F^0\le\alpha-D+o(D). \tag{6}
$$
$D=0$ 时代表独立，直接有等号。

还得到一个耦合时需要的结论。若在放宽门槛下有一个至少三项的成功集，含强边但内部没有任何成功对，则由 225 第 2 节，该集内的三元组支撑总和至少为 1。弱三元组此时伴随 $\mathcal E'$，故 265 式 (2)、(3) 给出这一事件的概率为 $o(D)$。

## 4　换回原坐标

现在不用第一轮的辅助规则。令 $I,I^0$ 为真实和代表系统的拒绝指示。由 [259](../256-261/259-neighborhood-overlap.md) 与 [260](../256-261/260-neighborhood-cost.md) 的比较，
$$
 \mathbb E\left[I-I^0-\sum_i\mathbf1_{A_i}+\sum_i\mathbf1_{B_i}\right]
 \le o(D+\alpha^{1+1/1000} S). \tag{7}
$$
列出换参数后的全部条件。

* $S=0$ 时组内完全重合，左边为 0。$S>0$ 时，259 的组外事件、异常偏移、极小 $S$ 的估计和 260 的单个保留组情形已由 264 第 3 节核对，(4) 进一步改善了计数。原代表单项区间比第一轮放宽的区间更小。
* 至少两组有保留成员时，采用 260 第 2 节的 $\eta_i=20(d_i+d/W_i)$，$d_i=a^2 R_i$。因 $d/W_i\le\alpha^{0.045-o(1)}$，放宽一致趋零，$\eta_i W_i\le40d=o(\alpha^\gamma)$。对基数至少三且含强边的最小集合用第 3 节末尾的 $o(D)$。
* 强对的两个窄区间仍可使用倾斜后的二元密度界，因 $r_{ij}<0.97$。指数差 $1+199/200-U=0.045>0$。弱集大小 $2\le k<K$ 时有 $(k-1)(1-\gamma)-k(k-1)\delta-2\gamma\delta>0.04$。两处分别给出 $o(D)$ 和 $o(\alpha^{1+1/1000}S)$。
* 若最小集合为至少 $K$ 项的弱集，固定一个代表的正交残差后，按 p 值的前缀质量至多有 $n$ 个选择。260 第 3 节给出 $K/(1+(K-1)\delta)-(K+3)\gamma>8$ 的比较，仍保留 $S$ 的一次因子。

由 (3)、(6)、(7) 得
$$
 \alpha-F\ge D+\tfrac14\alpha^{1+1/1000}S-o(D+\alpha^{1+1/1000}S).
$$
由 261 第 2 节末尾的几何比较，$V\le3T+C S$。用 (5) 及 $a^2\alpha^2=o(\alpha^{1+1/1000})$，最终有 $\alpha-F\ge c_2 a^2\alpha^2 V$，矛盾。由此得到 (1) 及等号条件。等权时，存在大小为 $k$ 的成功集等价于 $p_{(k)}\le k\alpha/m$，故有 (2)。

## 5　复核入口与仍然缺失的部分

| 程序与输出 | 核查范围 |
| --- | --- |
| [有理数界](../checks/audit_two_pass_bounds.py) · [记录](../results/two-pass-bounds-checks.txt) | 第一轮行计数、5 至 21 项的外部邻居、其余标量差值 |
| [有限枚举](../checks/audit_two_pass_sets.py) · [记录](../results/two-pass-sets-checks.txt) | 1,038,336 组门槛与边标记，含增加质量前后两种规则 |
| [三元组](../checks/audit_two_pass_triples.cpp) · [记录](../results/two-pass-triples-checks.txt) | 前六种边标记用于第一轮，三边都强只在第二轮使用 |
| [共享邻居](../checks/audit_two_pass_external.cpp) · [记录](../results/two-pass-external-checks.txt) | 3、4 项的七个分支，含对角项与非对角项分别估计 |
| [对数区间](../checks/audit_two_pass_logs.py) · [记录](../results/two-pass-logs-checks.txt) | 用 [248 的逐项有理数程序](../checks/audit_slack_logs.py) 分别复核两份 C++ 程序的 300,000 个表值 |
| [实代数](../two-pass-lemmas.smt2) · [记录](../results/two-pass-lemmas-checks.txt) | 16 个局部比较的否命题均返回 unsat |

程序没有形式化概率积分、极限一致性或整条证明。尤其值得检查 263 第 4 节的条件积分、264 第 3 节的放宽抵消以及 266 第 3 节的张量计数。若存在充分小水平下的等权严格反例，按本稿必须有 $m>\alpha^{-19/20}$，且某个固定半径 $10^{-4}$ 的邻域里少于 $m\alpha^{19/20}$ 项。仍未排除这种情形，也没有推出任意固定水平的完整结论。
