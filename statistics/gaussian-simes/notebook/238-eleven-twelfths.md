# 238　用共同伙伴间的相关性把维数指数提高到 $11/12$

2026-12-13。对 [235](235-nine-tenths.md) 的补充证明草稿，未独立复核。没有显式起始水平，没有解决一般猜想。

## 1　陈述

设 $Z$ 为任意有限维联合中心高斯向量，各边际方差为 1，允许任意正负相关与奇异矩阵。令 $p_i=2\Phi(-|Z_i|)$，$a=\Phi^{-1}(1-\alpha/2)$。草稿主张存在绝对常数 $c,\alpha_0>0$，当 $0<\alpha\le\alpha_0$ 且 $\sum_i w_i=1,\ \min_i w_i\ge\alpha^{11/12}$ 时，
$$
 P\{\exists S\ne\varnothing:\ \max_{i\in S} p_i\le\alpha\sum_{i\in S}w_i\}
 \le \alpha-c a^2\alpha^2\sum_{i<j} w_i w_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$
因此在该范围内每对绝对相关均为 0 或 1 当且仅当拒绝概率等于 $\alpha$。对等权情形，
$$
 \boxed{0<\alpha\le\alpha_0,\quad m\le\alpha^{-11/12}
 \quad\Longrightarrow\quad P(\exists k:\ p_{(k)}\le k\alpha/m)\le\alpha.}
$$

## 2　核对 235 中需要改变的每一步

令 $\gamma=11/12,\ U=1+\gamma=23/12,\ \delta=1/300000$，代表间的绝对相关上限取 $0.92$，弱集合的截断阶数取 $K=144$。以下是相对 235 的全部替换。取 $\alpha\downarrow0$ 且原系统 $F\ge\alpha-a^2\alpha^2$ 的序列，精确合并相同及反号的投影。

1. **分组与全矩阵计数。** [232](232-two-threshold-count.md) 的分组只需 $1-\gamma>0$ 和 $U<1.4^2$。有 $W_i s_i\le\alpha^{1-o(1)}$，由单边 $E\ge2-o(1)$ 得 $r_{ij}\le11/12+o(1)<0.92$。232 第 2 节用两门槛得到 $J\ge2-o(1)$，故 $f_x(y,r)\ge1/12-o(1)$。232 式 (4) 把 $1/10,1.9,0.91$ 分别换成 $1/12,23/12,0.92$，仍有 $1/100$ 的下界。见[程序](checks/audit_eleven_twelfths_bounds.py) 的 occupancy 和[记录](results/eleven-twelfths-bounds-checks.txt) 的 19881 个终端盒。因此 $\sum_{\rm 强}\alpha^{J_{ij}-2}\le\alpha^{-o(1)}$，可用 236 的配对计数。
2. **三元组。** [233](233-triple-tilts.md) 的两项下界与每行计数仍成立，所用上限固定小于 1 且 $U<2$。同一三项比较改用新参数和整数尺度 300000，目标差值仍为 $1/500$。见[程序](checks/audit_eleven_twelfths_triples.cpp) 和[记录](results/eleven-twelfths-triples-checks.txt)。七种组合共有 22,776,783 个通过盒和 1,962 个排除盒。用 $100\cdot300000^3<2^{63}-1$ 控制乘积并另开未定义行为检查复算。由 233 的紧性与逐格求和仍得强三元组总贡献 $o(D)$。
3. **相邻误差。** [236](236-weak-neighbor-pairs.md) 在投影下界为 $r_i,r_j$ 的两个位置上，若 $7/4\le x_i,x_j\le2$ 且 $0.003\le r_i,r_j\le1/5$，利用彼此的弱相关改进原始计数，幂次增加 $3(r_i r_j-\delta)$。[237](237-shared-neighbors.md) 通过二元投影的熵不等式同时计数，再在两种固定强边的方法间取较好的界。每种方法只使用一次两项余量和 $D$。这给出 [234 式 (1)](234-many-neighbors.md) 在新参数下的版本。$3\le k\le13$ 的指数差取 $1/1000$，$14\le k<144$ 直接固定一对得到大于 $7/100$ 的差。
4. **其余弱项。** 沿用 235 第 2 节。取 $\theta_k=1-(k-1)\delta-1/1000$。对 $3\le k<K$，带符号项、完全分离强边与放宽的全弱成功集三种幂次差
$$
 k\theta_k-2-\gamma(k-2+2(1-\theta_k)),\quad
 k(1-\gamma)-k(k+3)\delta,\quad (k-1)(1-\gamma)-k(k-1)\delta
$$
均大于 $7/100$。两项尾部比较 $K/(1+(K-1)\delta)-K\gamma-6-2\gamma$ 和 $0.99K-(K+4)\gamma-2-2\gamma$ 均大于 1。见上述标量程序 other。由 [226](226-weak-support.md) 的分解，代表系统有 $F_{\rm rep}\le\alpha-D+o(D)$，允许 $D$ 任意小。独立时用等号。
5. **合并增益与损失。** 235 式 (3) 不含旧的参数限制，故组外强边贡献的指数差至少为 $2-U=1/12$，弱边用 $(1-\delta\sqrt U)^2>\gamma$。组内距离满足 $s_i\le\alpha^{1-\gamma-o(1)}$。若所有 $s_i<\alpha^{23/24}$，则 $w_0/(a s_i)\ge\alpha^{-1/24}/a$，丢失概率为 $o(B)$。否则 $B\ge a\alpha^{23/8}$，绝对尾概率和异常投影概率仍为 $o(B)$。两项放宽估计在强边上用 $2-U=1/12$，在弱边上用 $2/(1+\delta)>1+\gamma$。更高阶的放宽估计已由步骤 2 至 4 覆盖。故仍有 $\alpha-F\ge D+c_1 B-o(B+D)$。

按 235 第 4 节与 [228 第 3 节](228-four-fifths.md) 换回原始相关系数，得到命题和等号条件。所有常数只在固定的这组参数下使用。

## 3　复核边界

最值得反查的是 236 的对角项、237 在奇数个位置上的计数、首项不是强边时对系数的限制，以及分格前后误差的一致性。相邻误差有[另一套区间程序](checks/audit_joint_direct.py)与[记录](results/joint-direct-checks.txt)。[集合程序](checks/audit_joint_sets.py)及[输出](results/joint-sets-checks.txt)只核对有限例子。[实代数文件](tensor-pair.smt2)与[输出](results/tensor-pair-checks.txt)只检查 236 的五个辅助比较。这些计算共用同一解析论证。
