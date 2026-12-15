**English**　|　[中文](README.zh-CN.md)

# 459–465 · Crossing at different times

[Reduction](462-window-reduction.md) · [Limit](463-small-windows.md) · [Example](465-many-layers.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Write time as $t=-\log p$. A test can contribute to many thresholds. Notes 459–462 assign it a single time window and bound the combined error outside the assigned windows. This part works for arbitrary Gaussian correlations. The error can be made small along sequences with vanishing weighted mean squared correlation, including the diagonal.

The remaining events can overlap. For two groups of equal mass at 5%, the separate bounds $1/39$ and $1/40$ add up to more than 5%. Under independence the product correction gives exactly 5% at those bounds. Note 463 controls the correction when each window carries little mass and the groups have independent noise components. This gives an asymptotic bound. The finite problem remains open here.

| Notes | Argument |
| --- | --- |
| [459](459-retained-pairs.md) → [460](460-simultaneous-cutoffs.md) | Bound pair correlations and choose cutoffs simultaneously |
| [461](461-count-increments.md) → [462](462-window-reduction.md) | Control increments and reduce to disjoint groups |
| [463](463-small-windows.md) → [464](464-layer-criterion.md) → [465](465-many-layers.md) | Bound the union probability and test the assumptions |
