# 235　双侧高斯 Simes 不等式在小水平及 $m\le\alpha^{-9/10}$ 时的证明草稿

2026-12-13。阶段性结果，包含有限整数区间核验，未经独立审查。没有给出可数值代入的 $\alpha_0$，一般猜想仍未解决。不主张首创。

## 1　命题

令 $Z$ 是任意有限个联合中心高斯变量，边际方差为 1。允许奇异矩阵和任意正负相关。设 $p_i=2\Phi(-|Z_i|)$，正权重 $w_i$ 之和为 1，记
$$
 F=P\{\exists S\ne\varnothing:\ \max_{i\in S}p_i\le\alpha\sum_{i\in S}w_i\},\qquad
 a=\Phi^{-1}(1-\alpha/2),\qquad
 V=\sum_{i<j}w_iw_j\,\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
草稿主张存在绝对常数 $c,\alpha_0>0$，使得
$$
 \boxed{\ 0<\alpha\le\alpha_0,\quad \min_i w_i\ge\alpha^{9/10}
 \quad\Longrightarrow\quad F\le\alpha-c a^2\alpha^2V.\ } \tag{1}
$$
在此范围内，$F=\alpha$ 当且仅当每对绝对相关是 0 或 1。等权时，$m\le\alpha^{-9/10}$ 对应 $0<\alpha\le m^{-10/9}$，再加上小水平要求。此时拒绝事件就是某个 $p_{(k)}\le k\alpha/m$。原 [228](228-four-fifths.md) 的维数指数为 $4/5$。

## 2　从接近等号到代表系统

取任意 $\alpha\downarrow0$ 且 $F\ge\alpha-a^2\alpha^2$ 的序列。精确合并相同或反号的投影不改变 $F,V$。[232](232-two-threshold-count.md) 在原系统上分组，选定代表。记 $\gamma=9/10,\ \delta=1/200000$，组重为 $W_i$，组内到代表最大距离为 $s_i$，$x_i=1+\log W_i/\log\alpha$，代表间绝对相关为 $r_{ij}$。有 $W_i s_i\le\alpha^{1-o(1)}$，$r_{ij}\le0.91$。在强边 $r_{ij}\ge\delta$ 上用 [225](225-triangle-cost.md) 的两项指数 $J_{ij}$，得到
$$
 \sum_{\text{强边 }ij}\alpha^{J_{ij}-2}\le\alpha^{-o(1)} . \tag{2}
$$
以下用 $D=\sum_{i<j}P_{ij}$ 表示代表系统的两项余量和，用 $B=\alpha a\sum_i W_i s_i$ 表示组内尺度。没有假定替换后的系统满足接近等号条件。

先证 $F_{\rm rep}\le\alpha-D+o(D)$。若代表独立则用独立等号。否则按 [226 第 1、2 节](226-weak-support.md) 的逐样本分解把截断阶数改成 $K=120$。下面逐项给出所用的改变。

1. 弱集合内部所有绝对相关均小于 $\delta$。对 $3\le k<K$ 的带符号项 $B_T$，按 [217 第 7.1 节](217-standalone.md) 的密度二阶导数证明，可取 $\theta_k=1-(k-1)\delta-1/1000$，因为它不大于 $(1+(k-1)\delta)^{-1}-1/1000$。按 226 固定一对的权重求和，幂次差 $k\theta_k-2-\gamma(k-2+2(1-\theta_k))>1/12$。故这些期望的绝对值之和为 $o(D)$。
2. 含强边的三元组由 [233](233-triple-tilts.md) 给出 $\sum\mathbb E C_T=o(D)$。若弱集合外存在与之相邻的强边，用 [234](234-many-neighbors.md)。若只有与该集合完全分离的强边，直接用 226 第 3、4 节的分离估计。幂次差 $k(1-\gamma)-k(k+3)\delta>1/12$。两种误差均为 $o(D)$，也适用于后面放宽门槛的比较。
3. 有 $K$ 个互为弱边的代表都通过 $\alpha$ 门槛时，对应集合的预期数至多 $\alpha^{K/(1+(K-1)\delta)-K\gamma-o(1)}$。这是对每个符号和用高斯尾界，再对至多 $\alpha^{-K\gamma}$ 个集合求和。若代表的最大绝对相关 $\mu\ge\alpha^2$，则 $D\ge\alpha^{6+2\gamma+o(1)}$，由 [233 第 1 节](233-triple-tilts.md) 得到。上面的尾部指数超过 $6+2\gamma+1$。同样允许所有门槛乘 $1+o(1)$。
4. 若 $0<\mu<\alpha^2$，使用 226 第 5 节的全阵密度插值。此时代表数 $n\le\alpha^{-\gamma}$，$n\mu=o(1)$，尾部二阶导数界为 $C n^{K+4}\mu^2\alpha^{0.99K-o(1)}$。由于 $0.99K-(K+4)\gamma>2+2\gamma$，它是 $o(D)$。尾部在独立点的均值与一阶导数都为零。这里没有用绝对尾概率去控制任意小的正余量。

这些比较给出代表系统所需的上界。上面第 2、3 步还给出了 [227 第 5 节](227-all-groups.md) 需要的非负误差估计。

## 3　同一样本上比较合并前后

证明合并新增的拒绝概率至少 $c_1B$。只需替换 227 第 1 节末尾的组外估计。固定代表 $i$，令 $x=x_i$，其绝对投影在 $[z(W_i),z(W_i)+s_i/4]$，其中 $z(q)=\Phi^{-1}(1-\alpha q/2)$。按组外伙伴的参数 $y=x_j,\ r=r_{ij}$ 分格，仍令 $f_x(u,r)=(\sqrt u-r\sqrt x)_+^2/(1-r^2)$。给定参考投影，单个伙伴通过 $4\alpha Q$ 的条件概率至多 $\alpha^{f_x(u,r)-o(1)}$，这里 $u=1+\log Q/\log\alpha$，$1\le u\le x$。

弱边用伙伴总数 $\alpha^{-\gamma}$ 即可，因为 $(1-\delta\sqrt{1.9})^2>\gamma$。强边用 (2) 给出的格内数量 $\alpha^{2-J(x,y,r)-o(1)}$，其中 $J$ 总先排序。若组外总质量不超过 $W_i$，用 $u=x$ 且系数为 1，有
$$
 2-J(x,y,r)+f_x(x,r)\ge2-\max(x,y)\ge1/10
$$
因为 $J\le E$。其余尺度用 227 式 (2) 后的加权求和，对 $Q/2<V_{\rm out}\le Q$，每项多出 $\alpha^{(y-u)_+}$ 的量级。这里
$$
 f_x(u,r)+(y-u)_+\ge J(x,y,r)-x . \tag{3}
$$
当 $y\le x$，右端是 $f_x(y,r)$，用 $f_x$ 在 $[1,x]$ 上不减且导数至多 1。当 $y>x$，左端至少是 $f_x(x,r)+y-x$，再用 $J\le y+x(1-r)/(1+r)$。故幂次差至少 $2-x\ge1/10$。按多项对数个格与尺度相加即可排除组外干扰。此处使用 (2) 后无需舍弃例外伙伴。

由 227 第 2 节，通常各组投影差不超过 $40a s_j$。若参考组内最远成员的同向残差在 $[-s_i,-s_i/2]$，则整组不能成功。真子集还需多过至少 $w_0/(2aW_i)\gg a s_i$ 的门槛。对 $s_i>0$，该残差条件概率有固定正下界。代表已经单项成功，且这些新增事件互斥，积分给出 $c_1B$。

丢失的概率为 $o(B+D)$。沿用 227 第 3 至 5 节，具体替换如下。

- 若所有 $s_i<\alpha^{19/20}$，则 $w_0/(a s_i)\ge\alpha^{-1/20}/a$。227 第 3 节的投影差界给出 $o(B)$，允许 $s_i$ 任意快趋零。若有 $s_i\ge\alpha^{19/20}$，则 $B\ge a\alpha^{2.85}$。舍去 $\alpha^{100}$ 的概率后，可统一使用 $\eta_i=200a^2s_i$，$p'_i=p_i/(1+\eta_i)$，有 $W_i\eta_i\le\alpha^{1-o(1)}\ll w_0$。
- 最小的至少二项的放宽成功集仍满足 227 式 (4)、(5) 的两个窄区间。二项为强边时，用 $E_{ij}+2-\max(x_i,x_j)\ge J_{ij}+1/10$。二项为弱边时，$2/(1+\delta)>1+\gamma$。前者总计 $o(D)$，后者 $o(B)$。
- $3\le k<K$ 且全为弱边时，两个区间给出额外因子 $O(\eta_i W_i/Q)$，用 $(k-1)(1-\gamma)-k(k-1)\delta>1/12$，合计 $o(B)$。全弱且 $k\ge K$ 用上面的绝对尾界和 $B$ 下界。若含强边且至少三项，集内无放宽成功的两项集合，按 225 第 2 节覆盖，用本篇第 2 节第 2 步估计，得到 $o(D)$。

## 4　结论与核验范围

相加得 $\alpha-F\ge D+c_1B-o(D+B)$。按 [228 第 3 节](228-four-fifths.md) 的原始相关比较，$D\ge c_2a^2\alpha^2\sum W_iW_jr_{ij}^2$，求和限于 $i<j$，且 $V\le3\sum W_iW_jr_{ij}^2+7\sum W_i s_i$。所以得到 (1)。若不能选取统一正数，可取 $V>0$、$(\alpha-F)/(a^2\alpha^2 V)$ 的上极限至多为零的序列，它最终满足接近等号条件，矛盾。$V=0$ 时精确合并后只剩独立投影，故等号成立。

| 可复算文件 | 检查的内容 |
| --- | --- |
| [区间程序](checks/audit_nine_tenths_bounds.py) · [输出](results/nine-tenths-bounds-checks.txt) | 232 式 (4)、234 可选平移系数的比较，以及本篇的阶数与尾部余量 |
| [三项程序](checks/audit_nine_tenths_triples.cpp) · [输出](results/nine-tenths-triples-checks.txt) | 233 式 (4)，七种强弱组合 |
| [直接枚举程序](checks/audit_spoke_direct.py) · [输出](results/spoke-direct-checks.txt) | 234 式 (5)，三组固定平移系数 |
| [实代数查询](nine-tenths-lemmas.smt2) · [输出](results/nine-tenths-lemmas-checks.txt) | 九个反例查询，包括相关上端、导数和式 (3) 的两个分支。变量 $x,y,u$ 在文件中代表指数的平方根 |

计算没有形式化局部规则、条件概率、容斥分解或合并论证。结论仍依赖这些解析步骤。在 $\alpha$ 充分小以外，或项数更大时，本文不提供一般结论。
