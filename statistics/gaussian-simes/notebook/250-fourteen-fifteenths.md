# 250　任意相关下的小水平界，等权时允许 $m\le\alpha^{-14/15}$

2026-12-13。局部证明草稿，尚待独立复核。本文加强 [238](238-eleven-twelfths.md) 的维数范围，去掉了 [243](243-separated.md) 和 [246](246-group-range.md) 中的方向或组重假设，维数指数低于那两篇。这里没有解出一般双侧高斯 Simes 猜想，没有得到显式的水平起点，也不主张优先权。

## 1　命题

令 $Z$ 是任意有限维中心高斯向量，边际方差为 1，允许奇异矩阵和任意正负相关。记
$$
 p_i=2\Phi(-|Z_i|),\qquad a=\Phi^{-1}(1-\alpha/2).
$$
取和为 1 的正权重，记
$$
 F=\Pr\{\exists\,S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha\sum_{j\in S}w_j\},\qquad
 V=\sum_{i<j}w_iw_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
草稿主张存在绝对常数 $c,\alpha_0>0$，使得
$$
 0<\alpha\le\alpha_0,\qquad \min_i w_i\ge\alpha^{14/15}
 \quad\Longrightarrow\quad F\le\alpha-ca^2\alpha^2 V. \tag{1}
$$
等号 $F=\alpha$ 当且仅当每对绝对相关为 0 或 1。等权时，存在一个大小为 $k$ 的成功集等价于 $p_{(k)}\le k\alpha/m$。于是 (1) 给出
$$
 \boxed{\quad 0<\alpha\le\alpha_0,\qquad m\le\alpha^{-14/15}
 \quad\Longrightarrow\quad
 \Pr\big(\exists k:\ p_{(k)}\le k\alpha/m\big)\le\alpha .\quad}
$$
也就是说，对所有充分大的 $m$，结论覆盖 $0<\alpha\le m^{-15/14}$。未知的 $\alpha_0$ 限制了具体应用。

## 2　本次的两处改动

1. [248](248-two-neighbor-classes.md) 对同一中心的两批邻居使用偶次张量。要在两批之间形成很多强边，各批内部也必须有相应数量的相关对。按中心求和时保留了两项余量 $D$ 的一次因子。这个方法处理一个重坐标和两个轻坐标的部分三元组。
2. [249](249-deficit-split.md) 先比较总余量 $D$ 与弱集合的全部支撑费用。余量足够大时，不需枚举每一个可能的外部坐标。余量小时，全矩阵的强边数随 $D$ 下降，可减少每一行的候选数。在三项弱集上还使用两名候选之间的弱相关性。

## 3　逐步核对其余条件

取
$$
 \gamma=14/15,\quad U=29/15,\quad \delta=1/300000,\quad r_{\max}=0.95,\quad K=240.
$$
若 (1) 不成立，可取 $\alpha\downarrow0$ 的序列，满足 $V>0$ 与 $F\ge\alpha-o(a^2\alpha^2 V)$。$V=0$ 时完全相同或反号的坐标合并后独立，见 [217 第 5 节](217-standalone.md)。精确合并保持 $V,F$ 和权重下界。由 $V\le1/2$，上述序列最终满足 $F\ge\alpha-a^2\alpha^2$。

**分组和计数。** 按 [228 第 2 节](228-four-fifths.md) 由接近等号得到局部余量的加权平均界，继而用 [232 第 1 节](232-two-threshold-count.md) 分组。因为 $1-\gamma=1/15>0$ 且 $U<1.4^2$，组内半径 $s_i$ 与组重 $W_i$ 满足
$$
 W_i s_i\le\alpha^{1-o(1)},\qquad s_i\le\alpha^{1/15-o(1)} .
$$
代表之间的绝对相关满足 $r_{ij}\le\gamma+o(1)<0.95$。用 232 第 2 节的两个门槛得到 $J_{ij}\ge2-o(1)$。在该篇式 (4) 中将 $1/10$ 换为 $1/15$，上端换为 $U,0.95$，得到均匀的 $1/1800$ 正差。见[区间输出](results/slack-bounds-checks.txt)中的 16,322 个计数参数盒。由其第 3 节二阶矩推导，$\sum_{\rm 强边}\alpha^{J_{ij}-2}\le\alpha^{-o(1)}$。[225 第 1 节](225-triangle-cost.md) 的二元下界只需把相关上限改为 $0.95$，分位数上限为 $1.4a$，在弱边上 $\delta(1+1.4)<1$。于是 248 式 (1) 成立。

**代表系统。** 令 $D$ 为代表的两项余量和。[226 第 2 节](226-weak-support.md) 的逐样本不等式对任意固定截断阶数 $K$ 都成立。三元组有强边的部分由 248 控制，弱集同时遇到强边的部分由 249 式 (1) 控制。对剩余带符号项取 $\theta_k=1-(k-1)\delta-1/1000$，则
$$
 k\theta_k-2-\gamma(k-2+2(1-\theta_k))>0.001\qquad(3\le k<K).
$$
尾部的两项差值为
$$
 \frac K{1+(K-1)\delta}-K\gamma-6-2\gamma>1,\qquad
 0.99K-(K+4)\gamma-2-2\gamma>1 .
$$
按 226 第 5 节，这同时处理最大代表间相关绝对值小于 $\alpha^2$ 时的二阶密度插值。故 $F_{\rm rep}\le\alpha-D+o(D)$。当 $D=0$ 时直接用独立等号。

**合并增益。** 按 [227](227-all-groups.md) 在同一样本上比较原系统与代表系统，记 $B=\alpha a\sum_i W_i s_i$。如 [235 第 3 节](235-nine-tenths.md)，给定一个代表刚超过本组门槛，组外干扰的强边项由该节式 (3) 得到指数差至少为 $2-U=1/15$。弱边用 $(1-\delta\sqrt U)^2>\gamma$。真子集需要提高的门槛远大于 $a s_i$，因为 $\alpha a^2\alpha^{-o(1)}\ll\alpha^\gamma$。故代表系统新增的拒绝概率至少为 $c_1B$。

**合并损失。** 若每组 $s_i<\alpha^{29/30}$，则 $\alpha^\gamma/(a s_i)\ge\alpha^{-1/30}/a$ 对非零 $s_i$ 成立。227 第 3 节给出损失 $o(B)$。否则 $B\ge a\alpha^{1+\gamma+29/30}=a\alpha^{29/10}$。允许舍去 $\alpha^{100}$ 的例外概率，并用确定性放宽 $p'_i=p_i/(1+200a^2s_i)$。此时仍有 $W_i(200a^2s_i)=o(\alpha^\gamma)$。

* 放宽后的最小成功集含两项时，强边部分按 227 第 4 节用 $2-U=1/15$，弱边部分用 $2/(1+\delta)>1+\gamma$。
* 对 $3\le k<K$ 的全弱集合，该节的两个短区间给出 $(k-1)(1-\gamma)-k(k-1)\delta>0.001$。全弱且项数至少为 $K$ 时用上面的绝对尾界及 $B$ 的下界。
* 若至少三项且含强边，227 第 5 节使用的正是 248 的强三元组和与 249 式 (1) 中 $k=3$ 的弱集费用。弱三元组只需同时出现某条强边，不用按每一条可能的外部强边重算费用。两项结论对放宽门槛均适用。

所以总损失为 $o(B+D)$。整个比较不要求代表系统也满足原始近等号条件。

**换回原始相关。** 相加得 $\alpha-F\ge D+c_1B-o(B+D)$。按 228 第 3 节，
$$
 D\ge c_2 a^2\alpha^2\sum_{i<j}W_iW_j r_{ij}^2,\qquad
 V\le3\sum_{i<j}W_iW_j r_{ij}^2+7\sum_i W_i s_i .
$$
因此 $\alpha-F\ge c_3 a^2\alpha^2 V$，与所取序列矛盾。证得 (1)。

## 4　复核入口与范围

| 材料 | 能检查的内容 |
|---|---|
| [标量程序](checks/audit_slack_bounds.py)与[输出](results/slack-bounds-checks.txt) | 两次命中的指数差、弱集相邻项、剩余阶数及尾部常数 |
| [三元组程序](checks/audit_slack_triples.cpp)与[输出](results/slack-triples-checks.txt) | 七种强弱组合、跨两批邻居的计数、固定倾斜后的角点比较 |
| [直接区间程序](checks/audit_slack_direct.py)与[输出](results/slack-direct-checks.txt) | 更换网格与最小值算法复查相邻项 |
| [对数复核](checks/audit_slack_logs.py)与[输出](results/slack-logs-checks.txt) | 用 $\log(S/i)=\sum_{j=i}^{S-1}\log((j+1)/j)$ 的逐项有理界重新包围全部 300,000 个表值 |
| [实代数查询](slack-lemmas.smt2)与[输出](results/slack-lemmas-checks.txt) | 14 次反例查询，含二元倾斜、权重截断、张量计数的一维极值与两位置下界，均返回 unsat |

三元组程序另用未定义行为检测和 128 位整数复算，得到相同输出。这两次复算仍使用同一细分逻辑。程序没有形式化高斯积分、分组、渐近一致性或整条证明。[239](239-triple-obstruction.md) 中的限制仍存在，不能按本篇的原始三元组求和直接推到指数 $2\sqrt2/3$。
