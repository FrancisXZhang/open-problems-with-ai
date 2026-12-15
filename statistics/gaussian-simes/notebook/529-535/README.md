**English**　|　[中文](README.zh-CN.md)

# 529–535 · A finite worst case at fixed rank

[Statement](529-finite-extremizer.md) · [Proof](530-switch-cost.md) · [5%](535-planar-bound.md) · [Checks](../../REPRODUCE.md)

**Proof draft, pending independent review**

Fix a rank bound $d$ and a level $0<\alpha<1$. Allow any finite number of two-sided tests of unit projections of the same $d$ independent Gaussian variables. The draft shows that a finite table with positive real weights attains the supremum rejection probability over all such tables. The supremum for equal weights is the same. Attainment with equal weights is not established.

The proof compares opposite weight transfers [530](530-switch-cost.md), counts the membership patterns they force [531](531-membership-count.md), and projects away a nearly unused Gaussian coordinate [532](532-rank-reduction.md). A maximizer must also resist adding any new direction [533](533-add-direction.md). A planar example [534](534-planar-insertion.md) checks the resulting derivative. The numerical bounds in [535](535-planar-bound.md) require an additional eigenvalue assumption.

The value of the maximum remains unknown in general. This reduction gives neither a proof nor a counterexample to the Simes inequality.
