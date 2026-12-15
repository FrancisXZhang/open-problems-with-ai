**English**　|　[中文](README.zh-CN.md)

# 512–520 · When representatives disagree

[Theorem](513-disagreement.md) · [Example](512-invisible-group.md) · [Sharpness](520-sharpness.md) · [Checks](../../REPRODUCE.md)

**Partial proof draft, pending independent review**

[Update](../521-528/) · Note 521 removes the conditional independence assumption. The event in Section 3 of [Note 520](520-sharpness.md) was corrected.

Suppose the tests form a fixed number of groups, each carrying at least a fixed positive weight. Draw one representative per group with probability proportional to its weight. Give that representative the whole group weight. Let $F$ be the original rejection probability, $\bar F$ its average after this replacement, and $2D$ the probability that two independently drawn tables disagree on the same data.

For a closed interval of levels inside $(0,1)$, take the largest within-group distance $\Delta=\max\sqrt{1-\rho_{il}^2}$ sufficiently small. Its required size is unknown.

| Scope | Result |
| --- | --- |
| [513](513-disagreement.md) · Independent groups given a bounded number of common Gaussian factors, including one large group with finitely many other singletons | $F+(1-\eta)D\le\bar F$ for each fixed $0<\eta<1$. Singular tables are allowed. |
| [519](519-exponential-error.md) · Arbitrary correlations | $F-\bar F\le C e^{-c/\Delta^2}$. The sign remains open here. |
| [520](520-sharpness.md) · Four variables | The limiting coefficient 1 cannot be increased uniformly. |

[514](514-radial-gaps.md) compares pairs of tables. [515](515-small-shares.md) and [516](516-witness.md) handle tiny weights. Only [517](517-persistence.md) uses conditional independence. [518](518-integration.md) integrates the comparison.

These results compare two rejection probabilities. Proving $\bar F\le\alpha$ in general remains a separate open step here.
