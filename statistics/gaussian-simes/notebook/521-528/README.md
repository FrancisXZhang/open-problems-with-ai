**English**　|　[中文](README.zh-CN.md)

# 521–528 · Random representatives under arbitrary correlations

[Theorem](521-unrestricted-comparison.md) · [Endpoint](527-coefficient-one.md) · [All levels](528-separated-reduction.md) · [Checks](../../REPRODUCE.md)

**Partial proof draft, pending independent review**

Fix the number of groups, a positive lower bound for each group’s weight and a closed interval of levels inside $(0,1)$. In each group independently draw one representative in proportion to the member weights. Assign it the whole group weight. Let $F$ be the original rejection probability, $\bar F$ the average after this replacement and $2D$ the probability that two independent draws disagree on the **same data**.

For each fixed $0<\eta<1$, if the largest within-group distance $\sqrt{1-\rho_{il}^2}$ is sufficiently small, Note 521 gives

$$
 F+(1-\eta)D\le\bar F .
$$

The distance cutoff is unknown. The Gaussian variables may have arbitrary correlations, including singular dependence. [Note 527](527-coefficient-one.md) rules out setting $\eta=0$, even at 5%. This concerns the stronger comparison. The original Simes question remains open here.

[522](522-marginal-scale.md) and [523](523-localize-pair.md) select a pair of tables. [524](524-forward-count.md) tracks how much weight stays below the rejection thresholds as the data move. [525](525-inverse-count.md) controls how many choices can lead to the same point. [526](526-change-variables.md) combines the two counts. [528](528-separated-reduction.md) allows merging whole groups first to use one sampling distribution for every level.
