**English**　|　[中文](README.zh-CN.md)

# 489–497 · Early and late crossings

[Results](489-early-late.md) · [Examples](496-mixed-examples.md) · [Equivalent problem](497-fixed-noise.md) · [Checks](../../REPRODUCE.md)

**Partial draft, pending independent review**

The general finite conjecture remains unresolved. These notes combine moderate and very small p values even when the tests share Gaussian inputs. Both strict bounds below have unknown constants.

| Read | Result |
| --- | --- |
| [495](495-average-condition.md) | At 5%, a positive lower bound on the average of $R_{ij}^2$ and a sufficiently small average of $(\lvert R_{ij}\rvert-0.60)_+$ give a strict margin. Both averages include the diagonal. |
| [493](493-two-lines.md) → [494](494-two-line-fit.md) | Fit the correlation matrix by a Gram matrix of vectors on two lines. Vanishing mean squared error gives an asymptotic bound at all levels. Additional conditions give strict margins on compact intervals. |
| [497](497-fixed-noise.md) | At each fixed level the worst-case probability equals the supremum of the limits for tests with independent noise and repeated observations. With bounded original rank, taking the noise to zero works uniformly in the number of tests and copies for levels bounded away from 1. |

**Proof route**
[490](490-spectral-limit.md) describes the limit at fixed thresholds. [491](491-convex-replacement.md) retains those thresholds when replacing later tests by a random convex continuation region. [492](492-limit-rule.md) gives two ways to combine the bounds. The earlier [late crossing argument](../478-488/) supplies the replacement step.
