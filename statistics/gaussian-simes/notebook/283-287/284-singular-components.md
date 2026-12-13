# 284　不等组重、允许小子阵奇异的一条充分条件

2026-12-13。解析证明草稿，待独立复核。接 [283](283-connected-without-inverses.md)。这里限制组重的不平衡程度，换取三阶和更大子阵可以任意奇异。只控制两两相关与 1 的距离和每行较大相关的平方和，无全阵正定要求。

## 1　陈述

沿用 [282](../277-282/282-polynomial-copies.md) 的 $t_i=\alpha w_i$、$F$、$\rho_{ij},r_{ij}$，各正权重合计为 1。固定 $L\ge1,\ H_0\ge1,\ 0<\kappa\le1/2,\ 0\le\gamma<1$。主张存在仅依赖这些参数的 $\delta,\alpha_0,c>0$，若
$$
\begin{gathered}
 w_{\min}\ge\alpha^L,\quad m w_{\max}\le\alpha^{-\gamma},\qquad
 \sum_s w_s^2\le\alpha^{-\gamma}\max(w_i,w_j)
          \quad\text{对每条强边 }ij,\\
 r_{ij}\le1-\kappa\quad(i\ne j),\qquad
 \sum_{j\ne i:\ r_{ij}\ge\delta} r_{ij}^2\le H_0\quad(\forall i),
 \qquad\text{强边指 }r_{ij}\ge\delta ,
\end{gathered} \tag{1}
$$
则对于 $0<\alpha\le\alpha_0$，
$$
 F\le\alpha-c\,\Phi^{-1}(1-\alpha/2)^2\sum_{i<j}t_it_j\rho_{ij}^2 .\tag{2}
$$
[282 第 3 节](../277-282/282-polynomial-copies.md) 的带并事件展开也成立，其中 $\kappa$ 只代表两项分离。等号 $F=\alpha$ 当且仅当独立。照例可先合并双侧 p 值完全相同的方向。

一个简单条件是 $m\le\alpha^{-L_1}$ 且 $w_{\max}/w_{\min}\le\alpha^{-\gamma}$，$L_1\ge1$ 固定。取 $L=L_1+\gamma$。由 $m w_{\min}\le1$、$w_{\max}\ge1/m$、$\sum w_s^2\le w_{\max}$，第一行自动成立。尤其等权时 $m$ 可以按任意预先固定的多项式增长。这里允许大量非零但小于 $\delta$ 的相关。大于阈值的邻居数有固定上界。

## 2　高阶容斥只要同时越线的概率界

记 $U=1+L,\ \xi=1-\gamma,\ \epsilon=\xi/(16U)$，
$$
 f_1(s)=\frac{\xi\epsilon}{8(2+\sqrt{H_0})}\sqrt s,\qquad M=8L+10 .
$$
先选 $K>2+4UH_0$ 使 $f_1(K)>M+2$，再选 $J>K$ 使 $f_1(J)>M+LK+2$。取 $\delta$ 使 $J\delta\le\epsilon/8$、$UK^2\delta\le\xi/2$，并满足 270 的小相关门槛及 $\delta<1/(2\sqrt U)$。以下可再调小。行条件始终用最终阈值。

令 $N(u)=\#\{i:p_i\le u\}$。若 $K\le s\le J$ 且 $1\le l\le \max(J,2m)$，则
$$
 \mathbb E\binom{N(l t_{\max})}{s}
 \le C_{J}\,l^s\alpha^{f_1(s)} .\tag{3}
$$
只要在此处用到 $l=J$ 或 $l\le m$ 也可。为证 (3)，令 $u=l t_{\max}\le C_J\alpha^\xi$。对固定的 $s$ 个位置，协方差子阵的最大特征值至多 $U_s=2+\sqrt{H_0s}$，同 272 第 1 节。在任意符号支上若全体通过 $u$，带相应符号的投影之和至少为 $sG^{-1}(u)$，方差至多 $s U_s$。于是
$$
 \Pr(\text{全体通过})\le 2^s\exp[-s G^{-1}(u)^2/(2U_s)]
 \le C_s u^{s/(2U_s)} .
$$
第二步用 $G^{-1}(u)^2\ge\log(1/u)$ 对充分小 $u$ 成立。不用联合密度。

按 [272 第 2 节](../268-276/272-sparse-windows.md) 贪心选无强边的集合 $W$，记 $r=|W|$。在 $W$ 上仍有 268 式 (5) 的 $C u^{(1-\epsilon/2)r}$ 界，因为这个子阵自动接近单位阵。将此界和刚才的全体界分别取幂 $1-\epsilon/2,\epsilon/2$ 后相乘。得
$$
 C u^{(1-\epsilon)r} u^{\epsilon s/(4U_s)} .
$$
每个未选位置都与某个已选位置有强边，故位置选择共至多 $C_{s,\delta,H_0} m^r$ 种。由 $u\ge\alpha^U$ 及 $m t_{\max}\le\alpha^\xi$，
$$
 m^r u^{(1-\epsilon)r}\le l^r\alpha^{(\xi-U\epsilon)r}.
$$
剩余幂次给出至少 $f_1(s)$，证明 (3)。

若有某个成功集大小为 $l\ge J$，则 $N(l t_{\max})\ge l$。用 (3) 取 $s=J$ 并除以 $\binom lJ\ge(l/J)^J$。对 $J\le l\le m$ 求和会多出 $m$，可改用二进制上端 $l=2^r J$，直至覆盖 $m$。每档只需 $N(l t_{\max})\ge\max(J,l/2)$，故总概率至多 $C\Lambda\alpha^{f_1(J)}$，其中 $\Lambda=1+\log(1/\alpha)$。同样 $N(J t_{\max})\ge J$ 的概率至多 $C\alpha^{f_1(J)}$。

在上述两类坏事件之外，所有成功集都只使用至多 $J-1$ 个满足 $p_i\le Jt_{\max}$ 的位置。因此 $B_T=0$ 除非 $T$ 完全包含于这些位置中，按有无某个无关下标配对即得。令 $H_K=I_{[m]}-\sum_{|T|<K}B_T$。此时 $|H_K|\le C_J$，且非零要求 $N(J t_{\max})\ge K$。在坏事件上用 $|H_K|\le C_K m^K$。由 (3) 得
$$
 \mathbb E|H_K|\le C\big(\alpha^{f_1(K)}+
 \Lambda\alpha^{f_1(J)-LK}\big)\le C'\alpha^M.\tag{4}
$$

若全图无强边，可直接用 282，按其所需的固定大小再把 $\delta$ 取得足够小，无强边时小子阵的谱下界由对角占优自动成立。另一条做法是在 (3) 的概率中用 Hölder 给多项式留出 $\epsilon/4$，其余权重取 $1-\epsilon/2,\epsilon/4$，仍保留 $f_1$ 的幂次。然后用 271 第 3 节的近独立插值。以下有至少一条强边。由 273 式 (3)，$D_2\ge\alpha^{2U+o(1)}$，(4) 为 $o(D_2)$。

## 3　一个有强边但不连通的集合

考虑 $3\le|T|<K$。固定 283 第 2 节的见证，记 $x_e=\min_{i\in T}x_i$，$e$ 最重。若有强边接触 $e$，就选这样的边 $ij$，其中 $i=e$。否则 $e$ 是孤立点，任选一条强边 $ij$，按 $t_i\ge t_j$ 排序。在 $ij$ 所在分量外，每个分量取一个根，共 $l\ge1$ 个。若 $e$ 孤立，它本身必为一根。

对 283 式 (3) 的 $\mathcal J_T(y)$，在 $ij$ 上用双项最优向量，在每个根上用 $\sqrt{x_e}$，其余为零。因 $y_s\ge x_e$ 且不同分量间的相关小于 $\delta$，
$$
 \mathcal J_T(y)+d
 \ge J_{ij}(y_i,y_j)+l x_e-UK^2\delta+d
 \ge J_{ij}(x_i,x_j)+l x_e-(x_i-x_e)-UK^2\delta .
$$
第二步用 $x_j-y_j\le d$ 及 $x_i-y_i\le x_i-x_e$。因此固定集合的 $\mathbb E|B_T|$ 至多
$$
 P_{ij}\alpha^{-UK^2\delta-o(1)}\,t_e^l(t_e/t_i).\tag{5}
$$
按分量的有根树沿强边扩展，固定这条边及各根后，剩余下标只有常数种选择。树形、见证和标记次序数也有固定上界。

* 若 $e=i$，对 $l$ 个根求和时 $t_e^l\le t_{\max}^l$，代价至多 $(m t_{\max})^l\le\alpha^{\xi l}$。
* 若 $e$ 孤立，先对其余 $l-1$ 个根求和，用 $t_e^{l-1}\le t_{\max}^{l-1}$。留下的 $t_e^2/t_i$ 对 $e$ 求和代价为
$$
 \sum_e t_e^2/t_i=\alpha\sum_e w_e^2/w_i\le\alpha^\xi .
$$
最后一步正是 (1) 对这条强边的要求。

故这些不连通集合的 $\mathbb E|B_T|$ 之和至多 $D_2\alpha^{\xi/2-o(1)}$。全弱集合仍用 [270](../268-276/270-weak-coefficients.md) 的带符号期望估计，因 $K\delta\le\epsilon/8$，且 $3(1-U\epsilon)>2$。

## 4　合并

对大小 3 至 $K-1$ 的连通集合，应用 283 式 (1)。每条强边扩展为这样的连通集合只有常数种可能。与 274 第 4 节一样，对各个中心的叶子求容斥，得到 282 第 3 节的并事件公式。单边下界只用两两分离，强邻居数只用行条件。由该节最后的比较即得 (2)。

## 5　例子

把 [283 第 6 节](283-connected-without-inverses.md) 的奇异三项相关矩阵记为 $B$。可取 $R=S_N\otimes B$，其中 $S_N$ 对角为 1，非对角为 $-1/(N-1)$。对充分大的 $N$，每行较大相关的平方和至多为 $2$，两两绝对相关至多为 $4/5$，但任一个完整三项组已经奇异。取 $N=\lfloor\alpha^{-4}/6\rfloor$，每组第一项重复 $\lfloor\alpha^{-1/2}\rfloor$ 次，其余两项各取一次。可用 $L_1=4,\gamma=1/2,L=9/2$ 的简单条件，$H_0=2,\ \kappa=1/5$。第 282 篇的局部正定假设在此不满足。这里的限制仍包括每行较大相关的平方和、两两分离和权重条件，没有给出可用的显著性水平起点。

## 6　核查范围

[有限枚举](../checks/audit_pivotal_sets.py)及[输出](../results/pivotal-sets-checks.txt)在 38,672 个样本中逐一检查非零系数的见证集合和窗口，另核对根权重、阶乘界和 283 的奇异三项例子。[实代数查询](../singular-components.smt2)及[输出](../results/singular-components-checks.txt)核对 12 项局部关系，涉及严格指数损失、同侧两条单位射线及其张成的锥等。它们没有形式化概率倾斜、极限与全体求和。复核时尤其注意 283 式 (4) 为什么要从最重位置出发，以及本篇式 (5) 为什么要保留孤立点的第二个权重因子。
