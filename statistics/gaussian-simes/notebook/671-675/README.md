**English**　|　[中文](README.zh-CN.md)

# How much mass has to gather near a unit direction?

**Conditional result, awaiting independent review.** A strict counterexample would yield the minimizing model in [650](../650-652/650-one-point-increment.md). This draft excludes some ways its support could accumulate at the unit sphere. The full conjecture remains unresolved here.

Suppose $x_n$ are interior points of the support in the norm topology, converging in norm to a unit vector. Let $\tau_n=\sqrt{1-\|x_n\|^2}$ be the standard deviation of the private noise. The proposed necessary condition is

$$
 \frac{\int (1-\langle x_n,w\rangle^2)^{-1/4}\,d\mu(w)}
      {\sqrt{\log(1/\tau_n)}}\longrightarrow\infty .
$$

[671](671-near-unit-tail.md) controls extreme p-values. [672](672-localized-noise.md) and [673](673-noise-overlap.md) apply the [second variation](../653-670/665-signed-directions.md) after sharing noise within a small group. [674](674-concentration-obstruction.md) gives the opposite bound needed to deduce the displayed condition. [675](675-logarithmic-band.md) compares two explicit sequences.

These notes are analytic. The discrete and numerical tests for earlier formulas do not verify the concentration argument. It leaves open highly concentrated sequences and models supported entirely on the sphere.
