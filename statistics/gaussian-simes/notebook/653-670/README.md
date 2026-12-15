**English**　|　[中文](README.zh-CN.md)

# A second variation for the Gaussian Simes problem

**Research draft, awaiting independent review.** The general two-sided inequality remains unresolved in this project.

If a strict counterexample exists, [650](../650-652/650-one-point-increment.md) selects a limiting model minimizing normalized acceptance plus a linear cost in the block size parameter. Here we ask what happens when weight moves between groups of directions in this model. A necessary condition is the weighted inequality in [669](669-variance-inequality.md).

For a bounded change of weights with mean zero, let $F(t)$ be the change in the conditional proportion of p-values at most $t$, and set $f(t)=F(t)/t$. The draft derives the following necessary condition.

$$
 \mathbb E\int_{0<t<r<1}tr\,K^{(2)}_\nu(t,r)(f(t)-f(r))^2\,dt\,dr
 \le \mathbb E\int_0^1 t f(t)^2(\partial_c+1/c)K_\nu(t)\,dt .
$$

The left side is strictly positive whenever the change affects the conditional distribution with positive probability. The right side contains a signed density. The open step is to find an admissible change violating this condition in every putative minimizing model, or to use another argument to exclude such models.

## Reading guide

| Notes | Main step |
| --- | --- |
| [653](653-weighted-time.md) · [654](654-conditional-boundary.md) · [655](655-gaussian-boundary.md) · [656](656-curvature-jumps.md) | A weighted identity for Brownian hitting times gives the second derivative for one inserted test. Its coefficient can jump both at independence and at exact duplication. |
| [657](657-two-margins.md) · [658](658-last-prefix.md) · [659](659-joint-variation.md) · [660](660-cone-condition.md) | Joint expansion for finitely many actual tests and the allowed signs of their weight changes. |
| [661](661-moving-base.md) · [662](662-joint-stability.md) · [663](663-many-increments.md) · [664](664-distributed-variation.md) | Stability as the original height changes and control of the error as the number of new positions increases. |
| [665](665-signed-directions.md) · [666](666-uniform-calibration.md) · [667](667-square-difference.md) · [668](668-three-intervals.md) · [669](669-variance-inequality.md) | Signed changes of the direction distribution, calibration with an independent background and the two kernels in the inequality. |
| [670](670-variation-checks.md) | Exact discrete tests and floating-point comparisons for a barrier with one jump. |

[Code](../checks/audit_margin_variation.py) · [Output](../results/margin-variation-audit.txt) · [Replay](../../REPRODUCE.md). The checks do not certify the limiting arguments.
