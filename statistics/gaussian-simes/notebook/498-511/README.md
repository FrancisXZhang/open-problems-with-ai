**English**　|　[中文](README.zh-CN.md)

# 498–511 · Nearly repeated tests

[Theorem](507-all-levels.md) · [Random selection](510-random-representatives.md) · [Examples](508-cluster-examples.md) · [Checks](../../REPRODUCE.md)

**Partial draft, pending independent review**

Take a fixed number of groups. Give each group at least a fixed positive share of the total weight. Let the largest distance $\sqrt{1-\rho_{ik}^2}$ within any group be sufficiently small. There is no bound on the number of tests, the rank of the whole system or the ratio of individual weights. The required distance is unknown.

| Setting | Claim |
| --- | --- |
| Two groups, arbitrary correlations between them | Simes holds for all levels. |
| Any fixed number of groups with sufficiently weak correlations between groups | Same conclusion. |
| Three groups, arbitrary correlations between them | Simes holds for levels sufficiently close to 1. |
| Some selection of one test per group has a fixed positive lower eigenvalue bound | At each level the original rejection probability is at most the average for randomly selected representatives. The bound for the representatives may still be open. |

[500](500-cluster-question.md) sets out the hypotheses. [501–502](502-interior.md) compare the original system with its group centers. [503–506](503-central-intervals.md) handle levels tending to 1 by measuring acceptance regions. [509](509-rare-compression.md) and [511](511-small-level-review.md) give a second proof of the small-level step used in [507](507-all-levels.md).

[498](498-tail-averaging.md) and [499](499-noise-loss.md) can be read separately. They describe the effect of adding independent noise to infinitely repeated tests, including a first-order loss formula for each fixed finite starting system. The general finite conjecture remains open here.
