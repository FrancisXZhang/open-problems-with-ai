# 228　任意相关下的小水平 Simes 不等式与等号条件，项数至多 $\alpha^{-4/5}$

2026-12-13。阶段性证明草稿，未独立审查。包含整数区间证书、有限样本检查和部分实代数形式化。没有得到可代入的水平起点，没有解决一般猜想，也不作首创声明。

## 1　命题

设 $Z$ 是任意有限维的联合中心高斯向量，边际方差均为 1，相关系数 $\rho_{ij}$ 无符号限制，允许奇异。令 $G(x)=2\Phi(-x)$，$p_i=G(|Z_i|)$，$a=G^{-1}(\alpha)$。正权重 $w_i$ 之和为 1，记
$$
 F=P\{\exists S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha\sum_{i\in S}w_i\},\qquad
 V=\sum_{i<j}w_iw_j\,\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
草稿主张存在绝对常数 $\alpha_0>0,\ c>0$，当 $0<\alpha\le\alpha_0$ 且每项 $w_i\ge\alpha^{4/5}$ 时，
$$
 \boxed{\quad F\le \alpha-c a^2\alpha^2 V.\quad} \tag{1}
$$
在上述范围内，$F=\alpha$ 当且仅当所有 $|\rho_{ij}|\in\{0,1\}$。等权时得到
$$
 m\le\alpha^{-4/5}\quad\Longrightarrow\quad
 P\{\exists k\le m:\ p_{(k)}\le k\alpha/m\}\le\alpha .
$$
换言之，充分大的 $m$ 对应的全部 $0<\alpha\le m^{-5/4}$ 都在该范围内。一般问题要求去掉小水平和项数这两项限制。

## 2　证明依赖关系与接近等号的情形

若 $F<\alpha-a^2\alpha^2$，因为 $V\le1/2$，式 (1) 对 $c\le1$ 已成立。现考虑任意满足
$$
 F\ge\alpha-a^2\alpha^2 \tag{2}
$$
的 $\alpha\downarrow0$ 模型序列。可先合并完全相同或相反的投影。这些成员的 p 值相同，任一成功集遇到其中一项就能加入全部复制项，故 $F$ 不变。组内在 $V$ 中贡献为零，组外绝对相关完全相同，故 $V$ 也不变。

[224](224-partner-pairs.md) 从严格反例出发。改成 (2) 所需的唯一改动在 [217 第 2.1 节](217-standalone.md)。原来的上界
$$
 F/\alpha\le 1-\sum_i w_iD_i+K a^4\alpha
$$
对所有系统成立，结合 (2) 得 $\sum_i w_iD_i\le K a^4\alpha+a^2\alpha\le K' a^4\alpha$。余下局部推导只用此上界。下面各环节因而都可用于 (2)。

1. [224 第 1、2 节](224-partner-pairs.md) 应用 [217 第 2 节](217-standalone.md) 与 [221 第 2 至 5 节](221-group-count.md) 的局部规则，把几乎重合的方向分组。设组重为 $W_i$，代表取本组局部余量最小者，$s_i$ 为本组成员到代表的最大距离，距离定义为绝对相关 $r$ 对应的 $\sqrt{1-r^2}$。有 $W_i s_i\le\alpha^{1-o(1)}$。第 3 节数一行内伙伴之间的配对，给出全矩阵强边计数。此时没有替换原模型。
2. [225](225-triangle-cost.md) 给出代表之间的两项余量 $P_{ij}$，令 $D=\sum P_{ij}$。把三元组的总数与三个位置上各自的配对数比较，结合高斯平移控制含强边的三元组误差。该步骤的指数比较由完整区间细分核验。
3. [226](226-weak-support.md) 只保留内部各对都为弱边的带符号容斥项。对同时出现强边的样本，分别处理邻接弱集合和完全在其外部的强边。对于权重很小的成员，短区间可能贴零，该文第 3 节单独处理这一情形。最后得到 $F_{\rm rep}\le\alpha-D+o(D)$。代表独立时直接用等号。
4. [227](227-all-groups.md) 将各组同时替换成代表，置 $B=\alpha a\sum_i W_i s_i$。若某个代表刚过本组门槛，组外检验必须提供足够的总质量才能干扰这一比较。由此测得新增概率至少为 $kB$。丢失概率由最小的放宽成功集及至多两个窄区间控制，为 $o(B+D)$。不要求替换后仍同样接近等号。

因此对满足 (2) 的模型序列有
$$
 \alpha-F\ge D+kB-o(D+B)\ge k_1(D+B) \tag{3}
$$
对充分小的水平成立。所有余量估计仅依赖固定参数。$B=D=0$ 时用独立等号。

## 3　将余量下界写回原始相关系数

记代表之间的绝对相关为 $r_{ij}$。由 225 的弱边下界及强边式 (1)、(2)，
$$
 D\ge k_2 a^2\alpha^2\sum_{i<j} W_i W_j r_{ij}^2 . \tag{4}
$$
事实上强边给出 $P_{ij}\ge W_iW_j\alpha^{2/(1+r_{ij})+o(1)}$，且 $2/(1+r_{ij})\le2/(1+\delta)<2$，故足以吸收 $a^2$。

同一组的两成员之间距离至多 $2s_i$，组内对 $V$ 的贡献至多 $W_i^2s_i$。跨组的两个成员分别与代表对齐后，单位方向的欧氏距离至多 $\sqrt2 s_i,\sqrt2 s_j$。两成员的绝对相关因此至多 $r_{ij}+\sqrt2(s_i+s_j)$，其平方至多 $3r_{ij}^2+6(s_i^2+s_j^2)$。按全部对相加，用 $s_i^2\le s_i$ 得
$$
 V\le 3\sum_{i<j}W_iW_j r_{ij}^2+7\sum_i W_i s_i .
$$
结合 (3)、(4) 和 $a\alpha\le1$，得 (1)。若没有统一常数，可选 $\alpha\downarrow0,\ V>0$ 且 $(\alpha-F)/(a^2\alpha^2 V)$ 小于趋零正数的序列。它满足 (2)，与上述统一比较矛盾。最后 $V=0$ 等价于每对绝对相关是 0 或 1。精确合并后只剩独立投影，按 [217 第 5 节](217-standalone.md) 的独立等号得 $F=\alpha$。

## 4　可复算证据及限制

| 文件 | 检查范围 |
| --- | --- |
| [三元组程序](checks/audit_four_fifths_triples.py) · [输出](results/four-fifths-triples-checks.txt) | 225 式 (5)。1,605,209 个终端盒通过，1,159 个与前提不相容 |
| [有理数程序](checks/audit_four_fifths_bounds.py) · [输出](results/four-fifths-bounds-checks.txt) | 224 的二阶矩比较，226 的各阶幂次，227 的部分计数余量 |
| [实代数文件](four-fifths-lemmas.smt2) · [输出](results/four-fifths-lemmas-checks.txt) | Z3 4.13.4 核对 8 项反例条件。包括 227 组外质量的严格差和 226 的 3 至 6 阶比较 |
| [集合程序](checks/audit_four_fifths_sets.py) · [输出](results/four-fifths-sets-checks.txt) | 三组整数权重上，87,561 个支撑格子及 716,504 个放宽门槛格子。只检查这些有限输入 |

~~~sh
# 从仓库根目录执行
cd statistics/gaussian-simes/notebook/checks
python3 guard.py -- python3 audit_four_fifths_triples.py
python3 guard.py -- python3 audit_four_fifths_bounds.py
python3 guard.py -- python3 audit_four_fifths_sets.py
python3 guard.py -- z3 ../four-fifths-lemmas.smt2
~~~

独立复核可优先检查 224 的全矩阵计数是否足以覆盖权重差异很大的伙伴，225 的三角形数与整数舍入，226 式 (3) 的零端点及带符号余项，227 中条件尾界的尺度求和与最小放宽成功集。计算未形式化高斯概率推导、极限的一致性或核验程序的正确性。
