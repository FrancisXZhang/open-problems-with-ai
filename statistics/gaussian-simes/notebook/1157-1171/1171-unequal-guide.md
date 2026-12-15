# 1171　Unequal weights outside concentrated groups / 集中组之外的权重可以相差多大

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[One group / 一个主组](1162-power-fractions.md) · [One or two groups / 一个或两个主组](1170-two-with-exceptions.md) · [Finite checks / 有限检查](../checks/check_unequal_exceptions.py)

## Two ways to relax the weight condition / 放宽权重条件的两种办法

For a finite centered Gaussian vector with standard normal margins, let $p_i=2\Phi(-|Z_i|)$, take positive weights of sum 1 and write $w(S)=\sum_{i\in S} w_i$. Both drafts concern\
对有限维中心高斯向量，各边际为标准正态，取 $p_i=2\Phi(-|Z_i|)$ 和合计为 1 的正权重，写 $w(S)=\sum_{i\in S}w_i$。两份草稿讨论同一个不等式

$$
 \Pr\{\exists S\ne\varnothing:\ p_i\le\alpha w(S)
                           \text{ for all }i\in S\}\le\alpha .
$$

Equal weights recover the usual Simes event. Fix a bound $k$ on the number of outside coordinates after merging identical p-values, and let $v$ be their total weight. Each main group can have arbitrarily many members. Its pairwise absolute correlations must be at least $1-\epsilon$. Cross-correlations are unrestricted subject to positive semidefiniteness.\
等权时这就是通常的 Simes 事件。合并完全相同的双侧 p 值后，预先固定外部项数上限 $k$，记外部总权重为 $v$。各主组的项数可任意大。组内两两相关的绝对值须至少为 $1-\epsilon$。主组之间、主组与外部之间的相关只受半正定性约束。

* [1162](1162-power-fractions.md) gives $\epsilon,\gamma>0$ depending on $k$. With **one** main group and $0<v\le\epsilon$, require each outside weight to satisfy $w_j\ge v^{1+\gamma}$. Outside correlations are arbitrary. This covers every $0<\alpha<1$.\
  **一个主组**，$0<v\le\epsilon$。每项外部权重只需满足 $w_j\ge v^{1+\gamma}$，外部相关任意，覆盖全部 $0<\alpha<1$。这里 $\epsilon,\gamma>0$ 只依赖 $k$。
* [1170](1170-two-with-exceptions.md) allows **one or two** main groups of weight at least $\mu>0$ each. Fix $h<1$ and $\alpha_1<1$. Distinct outside coordinates must have absolute correlations at most $h$. With $v\le\epsilon$, there is no lower bound on their individual shares. This covers $0<\alpha\le\alpha_1$. Here $\epsilon>0$ can depend on all four parameters $k,\mu,h,\alpha_1$.\
  **一个或两个主组**，各组权重至少为 $\mu>0$。固定 $h<1$ 和 $\alpha_1<1$。不同外部项之间的相关绝对值须至多为 $h$。只要求 $v\le\epsilon$，各项占比没有下限。结论覆盖 $0<\alpha\le\alpha_1$。这里 $\epsilon>0$ 可依赖 $k,\mu,h,\alpha_1$。

In both drafts equality requires and is implied by all pairwise correlations belonging to $\{-1,0,1\}$. The existence arguments give no numerical values for the new constants.\
两份草稿中，等号都等价于每对相关属于 $\{-1,0,1\}$。存在性论证未给出新常数的数值。

For example, among $n$ equal-weight tests let one outside p-value occur $\lfloor\log n\rfloor$ times, with two other outside tests. Put the rest in one sufficiently concentrated group. The smallest share outside can tend to zero, which [1155](../1143-1156/1155-fixed-exceptions.md) did not allow in its weighted assumption. The first draft applies for sufficiently large $n$ because $(\lfloor\log n\rfloor+2)^{1+\gamma}\le n^\gamma$ eventually. In the second draft the replication counts could be $1$ and $\lfloor\sqrt n\rfloor$, subject to separation and the group assumptions.\
以 $n$ 个等权检验为例，外部一个双侧 p 值重复 $\lfloor\log n\rfloor$ 次，再有两项，其余构成一个充分集中的主组。外部最小占比可趋零，这超出[此前加权条件](../1143-1156/1155-fixed-exceptions.md)。第一份草稿适用于充分大的 $n$，因为最终有 $(\lfloor\log n\rfloor+2)^{1+\gamma}\le n^\gamma$。在第二份草稿中，满足分离和主组条件时，两个外部方向的复制次数还可以分别取 $1$ 和 $\lfloor\sqrt n\rfloor$。

## Where the restrictions enter / 条件用在何处

1. [1157](1157-logarithmic-weights.md) and [1158](1158-pair-reserve.md) bound the losses from dispersion and overlapping tails. The midpoint of a concave section gives a bound for unequal masses. [1159](1159-band-refinement.md) counts coordinates forced out by earlier omissions. When the level is especially close to one, [1160](1160-band-separation.md) uses a coordinate trapped between two thresholds. [1161](1161-variable-collapse.md) then compares the test with its merged version.\
   先估算方向差异与尾部重叠造成的损失，用凹函数的中点控制不等权重。再计入因其他项出局、门槛提高而被迫出局的项。水平非常接近 1 时，改用始终处在两道门槛之间的一项。最后比较合并前后的检验。
2. [1163](1163-single-addition.md) bounds the effect of adding one small mass. [1164](1164-interior-scales.md) and [1165](1165-interior-promotion.md) track interactions between several such additions. [1166](1166-interior-overlap.md) needs the same positive limiting probability $1-T$ of nonrejection on both sides of an overlap comparison, where $T$ is the limiting level. This explains the fixed upper limit on $\alpha$.\
   先控制加入一个小权重项的影响，再处理多个小项同时作用的情形。比较重叠时，两边都要保留同一个正的不拒绝概率极限 $1-T$，其中 $T$ 是水平极限。这解释了为何要固定 $\alpha$ 的上限。
3. [1167](1167-separated-boundary.md) treats the remaining finite model. [1168](1168-multiple-means.md) and [1169](1169-multiple-tails.md) compare whole groups to single representatives at interior and low levels.\
   先解决剩余的有限项模型，再分别于内点水平和低水平比较整个组与其单项代表。

## A check by hand / 一个手算例子

Use units of $1/18$. The original masses are $(4,5,4)$ and p-values $(5,10,14)$. No subset succeeds. Add two masses $(1,2)$ with p-values $(5,5)$. The first original test can now succeed together with both additions, since $5\le4+1+2$. Counting only additions with p-values at most the original cutoff $4$ misses both. In [1165](1165-interior-promotion.md) the initial upper bound must allow the enlarged cutoff $7$.\
以 $1/18$ 为单位。原质量为 $(4,5,4)$，p 值为 $(5,10,14)$，没有子集成功。加入质量 $(1,2)$、p 值 $(5,5)$ 的两项后，第一项与新增两项可以一起成功，因为 $5\le4+1+2$。若只计 p 值至多为原门槛 $4$ 的新增项，两项都会漏掉。所以在[第 1165 篇](1165-interior-promotion.md)的初步上界中，要先允许放宽后的门槛 $7$。

[28 algebra checks](../unequal-exceptions.smt2) were run with Z3. [Integer enumeration](../checks/check_unequal_exceptions.py) checked 3,461,184 configurations for 1159 and 3,674,160 candidate extensions for 1165. Omitting the movement allowance failed in 36,136 cases. Keeping the old cutoff in the example above failed in 93,184 cases across the grid. These are deterministic counts.\
[28 条代数核验](../unequal-exceptions.smt2)使用 Z3。[整数枚举](../checks/check_unequal_exceptions.py)对第 1159 篇检查了 3,461,184 种配置，对第 1165 篇检查了 3,674,160 种候选扩展。去掉移动余量，有 36,136 次失效。沿用手算例子中的旧门槛做法，有 93,184 次失效。这些都是确定性计数。

[Z3 output / 求解器输出](../results/unequal-exceptions-checks.txt) · [Integer output / 整数枚举输出](../results/unequal-exceptions-grid.txt)

The checks cover selected implications and finite tests. The probability estimates, limit arguments and earlier dependencies await independent review. General correlation matrices need not admit either grouping. There is no general proof or certified counterexample here.\
核验覆盖部分推论和有限例子。概率估计、极限论证及早期依赖仍待独立复核。一般相关矩阵未必允许这样的分组。本项目尚无通用证明或认证反例。
