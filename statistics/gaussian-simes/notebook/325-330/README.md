**English**　|　[中文](README.zh-CN.md)

# 325–330 · Conditions on the correlation matrix

[Finite bound](327-raw-spectrum.md) · [Row counts](328-neighbor-profile.md) · [Low rank](330-logarithmic-rank.md)

**Partial results, pending independent review**

For sufficiently many equally weighted tests, the draft gives a strict two-sided Gaussian Simes bound for every $0<\alpha\le0.05$ if both inequalities below hold.

$$
 \max_{i\ne j}|\rho_{ij}|\le0.59,\qquad
 \min_i\#\{j:|\rho_{ij}|\ge0.50\}\ge\frac{m}{(\log m)^{1/10}}.
$$

The required fraction of neighbors tends to zero. Their sets may overlap. The cutoff in $m$ is unknown. A separate [row mean square bound](329-vanishing-energy.md) allows all off-diagonal correlations to tend to zero.

[Note 330](330-logarithmic-rank.md) gives a singular family with both signs of correlation and rank at most $152\log m$. Its rank rules out the residual condition of [Note 324](../319-324/324-both-limits.md). The general conjecture remains open here.

[325 · Slices](325-terminal-slices.md) → [326 · Finite thresholds](326-horizon.md) → [327 · Spectrum](327-raw-spectrum.md) · [Checks](../../REPRODUCE.md)
