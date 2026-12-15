**English**　|　[中文](README.zh-CN.md)

# 268–276 · Unequal weights and overlapping events

[5% example](../../../../preprints/001-gaussian-simes/five-percent.pdf) · [Proof notes](275-overlap-unions.md) · [Checks](../../REPRODUCE.md)

## One calculation at 5%

[Note 276](276-five-percent.md) gives a finite example with 1,001 tests and three distinct directions. The rejection probability is about **4.996464%**. Adding the three pair deficits overstates the gap from 5% by about **78.44%**. This calculation uses interval bounds independently of the asymptotic argument.

## A small-level draft

Fix $L\ge1$ and $0\le\gamma<2$. Merge identical two-sided tests, giving each remaining direction its share $w_i$ of the original tests. Let $m$ count the remaining directions. [Note 275](275-overlap-unions.md) proposes a bound for sufficiently small $\alpha$ under
$$
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma}.
$$
It also requires a uniform bound on the sum of squared correlations above a fixed threshold in each row, and a positive lower eigenvalue bound on all principal submatrices up to a fixed size. The full matrix may be singular. Both the threshold and the required size depend on the fixed parameters. A direct parameter choice can make that size extremely large.

| Notes | Review focus |
| --- | --- |
| [268](268-light-mass.md) · [269](269-window-integral.md) | Aggregate small weights and move the integration variables. |
| [270](270-weak-coefficients.md) · [271](271-weak-expansion.md) | Recover a factor for each mass and handle near independence. |
| [272](272-sparse-windows.md) · [273](273-chain-exponents.md) | Sum over strong neighbors and integrate signed coefficients. |
| [274](274-hub-correction.md) · [275](275-overlap-unions.md) | Account for several large tests overlapping the same light test. |
| [276](276-five-percent.md) | Review the p-value partition and the quadrature error. |
