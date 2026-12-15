**English**　|　[中文](README.zh-CN.md)

# 262–267 · Two passes

[Two-page outline](../../../../preprints/001-gaussian-simes/two-passes.pdf) · [Proof notes](267-two-pass.md) · [Checks](../../REPRODUCE.md)

For sufficiently small $\alpha$, the draft proposes the two-sided Gaussian Simes bound for $m\le\alpha^{-19/20}$ and every correlation matrix, including singular ones. A coordinate counts toward its own neighborhood, so this follows from the more general condition below.

$$
\min_i \sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} w_j \ \ge\ \alpha^{19/20}.
$$

The cutoff is unknown. Independent review is pending. The general question remains open here.

## Review order

| Note | What to check |
| --- | --- |
| [267](267-two-pass.md) | Read the claim first, then return to the comparison with the original tests. |
| [262](262-first-count.md) | Compare the initial count with the count for a relaxed rule. |
| [263](263-marked-triples.md) | Check the conditional integral for a missing neighbor. |
| [264](264-first-margin.md) | Verify the cancellation and the improvement to $M\le\alpha^{0.049-o(1)}$. |
| [265](265-second-count.md) | Restore the original thresholds and control the error relative to $D$. |
| [266](266-external-tensor.md) | Check both diagonal terms and the factor $D$ in each squared norm. |

The first count limits how many strongly correlated pairs a near-equality case can have. Its absolute error could exceed the entire deficit. Only the second count gives the relative error needed at the end.
