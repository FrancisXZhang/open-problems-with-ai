# 529–535 · A finite worst case at fixed rank / 固定秩下最坏情形可由有限项达到

[Statement / 命题](529-finite-extremizer.md) · [Proof / 证明](530-switch-cost.md) · [5% / 条件界](535-planar-bound.md) · [Checks / 复算](../../REPRODUCE.md)

**Proof draft, pending independent review / 证明草稿，待独立复核**

Fix a rank bound $d$ and a level $0<\alpha<1$. Allow any finite number of two-sided tests of unit projections of the same $d$ independent Gaussian variables. The draft shows that a finite table with positive real weights attains the supremum rejection probability over all such tables. The supremum for equal weights is the same. Attainment with equal weights is not established.\
固定秩上限 $d$ 和水平 $\alpha$，允许任意有限个检验，每个检验都来自同一组 $d$ 个独立标准高斯变量的单位投影。草稿给出最坏误报率由一张有限实权重表达到的证明。等权表的上确界相同，能否用等权表恰好达到仍不清楚。

The proof compares opposite weight transfers [530](530-switch-cost.md), counts the membership patterns they force [531](531-membership-count.md), and projects away a nearly unused Gaussian coordinate [532](532-rank-reduction.md). A maximizer must also resist adding any new direction [533](533-add-direction.md). A planar example [534](534-planar-insertion.md) checks the resulting derivative. The numerical bounds in [535](535-planar-bound.md) require an additional eigenvalue assumption.\
第 530 篇比较两个方向间正反转移权重的效果，第 531 篇对入选记录计数，第 532 篇处理某一维的作用趋于零的情形。第 533 篇给出增加任意新方向的必要条件，第 534 篇用平面例子核对导数。第 535 篇的数字依赖额外的特征值条件。

The value of the maximum remains unknown in general. This reduction gives neither a proof nor a counterexample to the Simes inequality.\
最坏误报率一般是多少仍未确定。此归约没有解决 Simes 猜想。
