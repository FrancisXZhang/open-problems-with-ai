# 777　One correlated test and arbitrarily many lighter tests / 一个相关检验与任意多个轻权重检验

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Statement and proof / 命题与证明](776-star-upper-masses.md) · [Earlier criterion / 此前的判别](../762-769/768-heavy-center.md) · [Code / 程序](../checks/audit_root_weights.py) · [Log / 记录](../results/root-weights-audit.txt)

## Result / 结果

Take independent standard normals $X_1,\ldots,X_n,N$. Add one test based on a standardized linear combination $Y$. The coefficients may have either sign and the noise may vanish.\
取相互独立的标准正态变量，增加一个基于标准化线性组合 $Y$ 的检验。系数可以取任意正负号，独立噪声可以为零。

$$
 Y=\sum_{i=1}^n r_i X_i+\tau N,\qquad \sum_i r_i^2+\tau^2=1 .
$$

Give the new test weight $w_0$ and the original tests weights $w_i$, all positive and summing to one. Use two-sided Gaussian p-values. Reject when all p-values in some nonempty subset are at most the level $\alpha$ times that subset's total weight.\
给新增项权重 $w_0$，旧项权重 $w_i$，全部为正且和为 1。使用双侧高斯 p 值。若某个非空子集的全部 p 值都不超过显著性水平 $\alpha$ 乘子集权重和，则拒绝。

The draft derives absolute constants $a_0,\delta>0$ such that\
草稿给出的结论中存在绝对常数 $a_0,\delta>0$，使得

$$
 0<\alpha\le a_0,\qquad
 \max_{1\le i\le n}\frac{w_i}{w_0}\le(\alpha w_0)^{-\delta}
 \quad\Longrightarrow\quad \Pr(\text{reject})\le\alpha .
$$

In particular, the new test can have the same weight as the largest original test. The smaller weights may approach zero at arbitrary rates. This includes equal weights for every finite number of tests under this dependence structure. Equality requires independence or an exact copy up to sign.\
尤其是，新增项与最重旧项等权就满足权重条件，其他旧项的权重可以任意快地趋零。在这个相关结构下，任意有限项数的等权表都适用。只有独立或完全复制（允许反号）能取等号。

For example, let the new test have weight $1/(n+1)$. Split each of the remaining $n$ equal shares into any number of positive parts. Use independent normals for all these parts and any standardized linear combination for the new test. One small-level interval works for every such split.\
例如，新增项占 $1/(n+1)$。把剩下的 $n$ 份等额权重各自任意细分，每份都用一个独立正态变量，再取任意标准化线性组合作为新增项。所有这些分配共用一段小水平区间。

## Proof route / 证明路线

* [770](770-root-moments.md) controls the random mass after removing independent tests, even when weighted by the mass of one tiny label. / 消去独立检验后，即使按一个极轻标签的质量重新加权，随机总质量仍有矩界。
* [771](771-exceptional-tables.md)–[772](772-star-largest-mass.md) combine this estimate with the earlier [subset argument](../762-769/767-sum-subsets.md) for correlations away from exact duplication. / 将矩界和此前的子集求和结合，处理远离复制的相关。
* [773](773-coupled-residual.md)–[775](775-star-thin-band.md) couple the residual with an independent Gaussian and compare the two decisions near duplication. / 将剩余投影与独立高斯变量耦合，比较接近复制时的拒绝事件。
* [776](776-star-upper-masses.md) combines both ranges. / 合并两个范围。

The [finite checks](../checks/audit_root_weights.py) enumerate 5,361 random maps and 32,365 exterior samples. They check 47 mass bins, 28 moment recursions and 3,336 conditional distributions using integer and rational arithmetic.\
[有限核验](../checks/audit_root_weights.py)用整数和有理数枚举 5,361 张映射及 32,365 个外部样本，检查 47 个质量分档、28 个矩递推和 3,336 个条件分布。

The constants have no numerical calibration. The result still assumes that deleting one test leaves independent tests. The general Gaussian Simes question remains unresolved in this project.\
常数尚未数值化。删去一项后其余检验仍须独立。项目中一般双侧高斯 Simes 猜想的证明与严格反例仍然缺失。
