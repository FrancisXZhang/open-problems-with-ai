# 787　Independent groups of Gaussian tests / 多组相互独立的高斯检验

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Statement and proof / 命题与证明](786-star-product.md) · [Single group / 单组](../770-777/777-star-guide.md) · [Code / 程序](../checks/audit_group_product.py) · [Log / 记录](../results/group-product-audit.txt)

## Result / 结果

Each group contains independent standard normals $X_{Gi}$ and one extra test based on a standardized linear combination. The groups are mutually independent. Extra independent tests are allowed.\
每组有若干独立标准正态变量，以及一个由标准化线性组合给出的中心检验。各组相互独立，还可以有额外的独立检验。

$$
 Y_G=\sum_i r_{Gi} X_{Gi}+\tau_G N_G,\qquad
 \sum_i r_{Gi}^2+\tau_G^2=1 .
$$

Here $N_G$ is independent standard normal noise. Coefficients may have either sign, and the noise may vanish. Give all tests positive weights summing to one. Reject when every two-sided Gaussian p-value in some nonempty subset is at most $\alpha$ times its total weight. Write $w_G$ for a center weight, $w_{\max}$ for the largest weight and $F$ for the rejection probability.\
$N_G$ 是独立标准正态噪声。系数可正可负，噪声系数可以为零。给全部检验分配总和为 1 的正权重。若某个非空子集的全部双侧高斯 p 值均不超过 $\alpha$ 乘子集权重和，则拒绝。记中心权重为 $w_G$，最大权重为 $w_{\max}$，拒绝概率为 $F$。

For each fixed $L\ge1$ the draft derives a common $a_L>0$ such that\
对每个固定的 $L\ge1$，草稿推出存在共同的 $a_L>0$ 使

$$
 0<\alpha\le a_L,\qquad
 w_G\ge w_{\max}/L\quad\text{for every group}
 \quad\Longrightarrow\quad F\le\alpha .
$$

One small-level interval works for every finite number of groups and every finite group size. The other weights can be arbitrarily small. Equality requires every center to be independent of the original tests in its group or to copy one up to sign.\
任意有限组数、任意有限组内项数共用一段小水平区间。其他权重可任意小。等号要求每组的中心都独立于组内原项或完全复制其中一项，允许反号。

For example, give equal weight to every test in a collection of independent triples $(X_G,U_G,(X_G-U_G)/\sqrt2)$ with independent standard normal inputs. The conclusion covers any finite number of triples with $L=1$.\
例如，在每一组中取两个独立的标准正态变量及其标准化差值，组成三元组 $(X_G,U_G,(X_G-U_G)/\sqrt2)$。令各组独立，所有检验等权。此时取 $L=1$ 即可，三元组数任意。

## Why groups require a separate proof / 为什么要单独证明组间的结论

[Note 40](../001-050/40-independent-blocks.md) shows the danger in combining separate inequalities for general p-values. Here the proof estimates how the different groups affect the same rejection decision.\
[第 40 篇](../001-050/40-independent-blocks.md)说明对一般 p 值直接拼接各组结论存在风险。本次证明估计了不同组共同影响同一次拒绝决定时产生的误差。

* [780](780-star-groups.md)–[781](781-group-margins.md) choose a comparison law in each group and define the deficit $D_G$ when only that group has its original law. / 选定每组的比较分布，再让单个组恢复原分布，定义全表拒绝率距 $\alpha$ 的余量 $D_G$。
* [778](778-pair-variation.md), [779](779-growing-moments.md) and [782](782-group-variation.md) control narrow intervals, random masses and signed measures. / 估计窄区间、随机质量和有符号测度。
* [783](783-regular-groups.md)–[785](785-unmerged-groups.md) bound all terms involving at least two groups. [786](786-star-product.md) obtains the following relative error bound. / 控制所有涉及至少两组的项，合并得到下列相对误差界。

$$
 \left|\alpha-F-\sum_G D_G\right|\le C_L\alpha\sum_G D_G .
$$

The [finite audit](../checks/audit_group_product.py) uses integer grids and exact fractions to compare six expansions with direct sorting. It checks 22 group contrasts and 766,500 pivotal conditions. The sample laws are non-Gaussian and test the combinatorial identities only.\
[有限核验](../checks/audit_group_product.py)通过整数网格和精确分数将六次展开与直接排序比较，检查了 22 个组间差分和 766,500 次关键标签条件。样本分布为非高斯分布，只检验组合恒等式。

The constants have no numerical calibration. Groups sharing an original test fall outside the argument. The general two-sided Gaussian Simes question remains unresolved here.\
常数尚未数值化。不同组共用同一个旧检验的情形超出了本证明的范围。本项目仍未解决一般双侧高斯 Simes 猜想。
