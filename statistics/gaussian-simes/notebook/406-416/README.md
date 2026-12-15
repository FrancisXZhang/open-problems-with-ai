**English**　|　[中文](README.zh-CN.md)

# 406–416 · Gaussian groups

[Result](406-block-transition.md) · [General formula](414-block-formula.md) · [Example](415-nonmonotone.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Can increasing positive correlations raise the chance of a false alarm? In [one model](415-nonmonotone.md), the limiting probability first rises and then falls. The Simes bound holds in this example.

Take $J$ groups of $J$ tests each, with correlation $1/2$ within each group and $\kappa/\log(J^2)$ between groups. As $J$ grows, the draft gives the following limits at a nominal level of 5%.

| $\kappa$ | Limiting rejection probability |
| --- | --- |
| $0$ | $2.5000\%$ |
| $1$ | $\approx 2.5199\%$ |
| $2$ | $\approx 2.4469\%$ |

![Limiting rejection rate](block-transition.svg)

The wider result allows unequal groups, singular covariance and mixed signs between groups. It requires the bounds in [406 (1)](406-block-transition.md) and levels in a fixed closed interval inside $(0,1)$. The general conjecture remains open here.

| Notes | Argument |
| --- | --- |
| [406](406-block-transition.md) → [407](407-trimmed-groups.md) → [408](408-pair-path.md) | Truncate extreme group averages and compare counts across thresholds |
| [409](409-finite-mesh.md) → [410](410-block-deficit.md) | Bound all ranks and derive a necessary condition for equality in the limit |
| [411](411-poisson-thinning.md) | Compute the limit when the scaled mean square between groups vanishes |
| [412](412-spectral-truncation.md) → [413](413-projected-counts.md) → [414](414-block-formula.md) | Keep the leading Gaussian components and integrate over them |
| [415](415-nonmonotone.md) → [416](416-explicit-loss.md) | Find the unique peak in one family and give an asymptotic bound for the larger class |
