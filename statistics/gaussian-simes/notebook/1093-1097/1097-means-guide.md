# 1097　Two groups with unrestricted cross-correlations / 两组之间的相关可以任意

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Comparison / 均值比较](1093-group-means.md) · [Table / 参数表](1094-two-means.md) · [Near independence / 独立点附近](1095-near-independent-means.md) · [Extension / 推广](1096-lifting.md)

## Two groups / 两组

Let the $Z_i$ be jointly Gaussian with standard normal marginals. Write $p_i=2\Phi(-|Z_i|)$, with positive weights $w_i$ summing to one. The draft gives the following bound under either set of conditions below.\
设各项联合高斯，边际均为标准正态。取 $p_i=2\Phi(-|Z_i|)$，正权重 $w_i$ 合计 1。在以下两行条件中任选一行，草稿得到

$$
 \Pr\left\{\exists\, S\ne\varnothing:\ p_i\le\alpha\sum_{j\in S}w_j
                  \text{ for all }i\in S\right\}\le\alpha .
$$

| Total weight of each group / 每组总权重 | Minimum absolute correlation within a group / 组内相关绝对值下限 | Level / 水平 |
| --- | --- | --- |
| $\ge 1/3$ | $0.99998$ | $0.01\le\alpha\le0.95$ |
| $1/2$ | $0.99989$ | $\alpha=0.05$ |

There is **no extra condition on cross-group correlations**. The full correlation matrix may be singular and must be positive semidefinite. Each group can contain any finite number of tests. Equality holds exactly when the p-values within each group coincide almost surely and the two representatives have absolute correlation zero or one. With equal individual weights the event is the ordinary Simes rejection event.\
**跨组相关不加限制**。完整相关矩阵须半正定，允许奇异。每组可有任意有限项。等号恰在组内 p 值几乎必然相同，且两组代表的相关绝对值为 0 或 1 时取得。每项等权时，左侧就是通常的 Simes 拒绝概率。

[Note 1094](1094-two-means.md) gives 52 sufficient parameter choices. The requirements within groups are stringent. [Note 1092](../1088-1092/1092-bridge-guide.md) allows a smaller within-group correlation of $0.98$ at levels up to 5% if cross-group correlations are sufficiently small.\
[第 1094 篇](1094-two-means.md)列出 52 组充分条件。这里要求组内非常接近完全相关。[第 1092 篇](../1088-1092/1092-bridge-guide.md)在组间相关足够小时，允许水平至 5%，组内相关绝对值下限可放宽至 $0.98$。

## Why keep the means unscaled? / 为什么保留组均值的原始方差？

After aligning signs within each group $D$, take the weighted mean $M_D$ with weights normalized within that group. Averaging lowers variance. For two means this gives a positive margin in the rejection bound proportional to the total weighted variance loss $V$. [Note 1093](1093-group-means.md) controls the cost of replacing the full test by the test on means. It first separates sets far from every mean, then bounds the probability that a mean lies just below a threshold. Regression on that mean keeps the estimate valid under arbitrary dependence. For fixed group count and minimum group weight, the cost is $o(V)$ as groups concentrate, uniformly on compact level intervals inside $(0,1)$.\
在每组内调号后，用组内归一化权重取均值 $M_D$。平均会降低方差。两组时，这使拒绝概率的上界留出一块与加权方差损失 $V$ 成正比的余量。[第 1093 篇](1093-group-means.md)估计用均值代替原检验的代价。先单独处理远离所有组均值的成功集，再估计某个均值恰好略低于门槛的概率。把残差向该均值作回归，就能保留任意相关。固定组数和每组权重下限，水平位于 $(0,1)$ 的紧区间时，随着各组内部趋向完全相关，代价为 $o(V)$。

## More groups / 更多组

[Note 1096](1096-lifting.md) starts from a result for a fixed number of tests and fixed positive weights, valid for every correlation matrix with the usual equality classification. It extends this result to tightly concentrated groups with nearby total weights, uniformly on compact sets of covered levels. Limits at equality may merge groups. [Note 1095](1095-near-independent-means.md) handles the resulting unequal weights near independence.\
[第 1096 篇](1096-lifting.md)从固定项数、固定正权重的结论出发，要求它对任意相关矩阵成立且等号已分类。这样就能在已覆盖水平的紧子集上，统一推广到组内充分集中、总权重接近给定值的多组模型。等号极限中有些组会合并。[第 1095 篇](1095-near-independent-means.md)处理合并后权重不相等、接近独立的情形。

* Three groups with weights near $1/3$ on $[0.01,0.95]$ use [Note 573](../573-576/573-three-levels.md). / 三组权重接近 $1/3$ 时，水平区间 $[0.01,0.95]$ 的例子依赖[第 573 篇](../573-576/573-three-levels.md)。
* Four groups with weights near $1/4$ on $[0.01,0.05]$ use [Note 1060](../1046-1062/1060-four-low.md). / 四组权重接近 $1/4$ 时，水平区间 $[0.01,0.05]$ 的例子依赖[第 1060 篇](../1046-1062/1060-four-low.md)。

These applications depend on earlier proof drafts. For three and four groups the argument gives existence of a neighborhood, without a numerical radius. The general conjecture remains open in this project.\
这些应用依赖早先的证明草稿。三组和四组的论证只给出邻域存在性，未算出具体半径。本项目尚未解决一般猜想。

## Reproduction / 复算

From statistics/gaussian-simes with Python 3.10 or later and python-flint 0.9.0, run both checks. The second command runs just the standard-library audit.\
在 statistics/gaussian-simes 目录使用 Python 3.10 或以上及 python-flint 0.9.0。第一条命令运行两套核验，第二条单独运行只需标准库的程序。

~~~sh
python3 -B replay.py --group-means
python3 -I -B notebook/checks/audit_group_means.py
~~~

[Interval code](../checks/check_group_means.py) · [Log](../results/group-means-checks.txt) · [Rational code / 有理数程序](../checks/audit_group_means.py) · [Log / 记录](../results/group-means-audit.txt)

Both checks cover every full interval in the two-group table. They check scalar inequalities. The probability arguments still need independent review. No priority claim is made.\
两套程序均覆盖两组参数表中各个完整区间，核验的是标量不等式。概率论证仍待独立复核，不主张学术优先权。
