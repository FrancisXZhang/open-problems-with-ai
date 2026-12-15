**English**　|　[中文](README.zh-CN.md)

# 331–339 · Gaussian Simes bounds

[Two averages](339-two-averages.md) · [Mixed example](337-mixed-examples.md) · [Checks](../../REPRODUCE.md)

**Partial results awaiting independent review**

[Note 339](339-two-averages.md) gives a sufficient condition at 5% using only two averages over the full correlation matrix. Both sums include the diagonal. Set $T=\log m$ and $\ell=\log T$.

$$
 \frac1{m^2}\sum_{i,j}m^{2|\rho_{ij}|/(1+|\rho_{ij}|)}\le T^{1/10},
 \qquad
 \frac{T^2}{m^2}\sum_{i,j}\rho_{ij}^2\ge\frac{400}{\ell^{2/3}} .
$$

For sufficiently large $m$ the draft gives $\Pr(\exists k:p_{(k)}\le 0.05k/m)<0.05$. The cutoff is unknown. The example has repeated tests and correlations of both signs.

| Read | Result |
| --- | --- |
| [331](331-terminal-window.md) → [332](332-smoothed-count.md) → [333](333-window-bound.md) | Approximate bound with a positive error |
| [334](334-slice-gain.md) → [335](335-critical-scale.md) | Strict bound using a row condition and a change of Gaussian measure |
| [336](336-mixed-rows.md) → [337](337-mixed-examples.md) | Two sets with no extra cross-correlation bound, up to 5% |
| [338](338-saturation.md) → [339](339-two-averages.md) | Strict bound using two global averages |

The dimension thresholds are unknown. The general conjecture remains open here.
