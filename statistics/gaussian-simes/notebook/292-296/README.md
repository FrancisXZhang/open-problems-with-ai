**English**　|　[中文](README.zh-CN.md)

# 292–296 · Growing row sums

[Statement and proof](296-growing-rows.md) · [Checks](../../REPRODUCE.md)

**Partial result, pending review**

For $e=10^{-6}$ and sufficiently large $m$, the draft proposes the usual two-sided Gaussian Simes bound under
$$
 \max_i\sum_{j\ne i}\rho_{ij}^2\le m^e,\qquad 0<\alpha\le 1-m^{-e}.
$$
Correlations may have either sign, the matrix may be singular, and the number of near copies per test can grow. The starting dimension is unknown. Even reaching 5% in this formula requires $\log m>51\,000$.

| Notes | Main step |
| --- | --- |
| [292](292-grid-tail.md) | Bound the probability of a large successful set. |
| [293](293-isolated-grid.md) | Merge isolated groups at a random threshold. |
| [294](294-moving-partner.md) | Vary one Gaussian residual while holding outside values fixed. |
| [295](295-two-layers.md) | Use pairwise comparisons for more distant tests. |
| [296](296-growing-rows.md) | Combine the bounds and characterize equality. |
