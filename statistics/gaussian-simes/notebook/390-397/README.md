**English**　|　[中文](README.zh-CN.md)

# 390–397 · Relative error

[Uniform bound](397-uniform-correlation.md) · [More general criterion](394-uniform-ratio.md) · [Strict bound](395-strict-ratio.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Let $F_R(\alpha)$ be the probability of a two-sided Gaussian Simes rejection under the global null. [Note 397](397-uniform-correlation.md) gives the following bound with a single absolute constant for all finite $m\ge2$, all correlation matrices and all levels.

$$
 \sup_{0<\alpha<1}\frac{F_R(\alpha)}{\alpha}
 \le 1+C\left(\max_{i\ne j}|R_{ij}|\right)^{1/9}.
$$

The excess tends to zero as the largest absolute correlation between distinct tests tends to zero. The bound still allows a positive excess. The constant has no practical numerical value here.

| Notes | Argument |
| --- | --- |
| [390](390-count-energy.md) → [391](391-log-gradient.md) | Integrate squared gradients over all thresholds |
| [392](392-rotation.md) → [393](393-moving-noise.md) | Rotate the Gaussian input and bound first crossings |
| [394](394-uniform-ratio.md) | Allow some large correlations by counting pairs |
| [395](395-strict-ratio.md) → [396](396-correlation-scale.md) | Obtain a strict bound on fixed level intervals under extra assumptions |
| [397](397-uniform-correlation.md) | Compare with independence on the shorter interval |
