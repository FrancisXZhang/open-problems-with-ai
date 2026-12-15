**English**　|　[中文](README.zh-CN.md)

# Adding one test

**Draft, awaiting independent review.** The goal remains the general two-sided Gaussian Simes inequality. These are local calculations at a proposed minimizing model.

[650](650-one-point-increment.md) gives an exact formula for adding weight at one observed p-value. Minimizing $b(A)+\kappa A$ over the full positive half-line forces the common score of the supported directions to equal $\kappa$.

[651](651-mass-boundary.md) isolates a positive term bounded below by a positive constant times $h^2$ for small $h$. For each fixed $s>0$, the derivative of $\exp(-h^2/(2s))$ vanishes at $h=0$. Small random masses $s$ still contribute to the second-order calculation after integration.

[652](652-atom-curvature.md) evaluates this term for an existing atom in two ways. In the single-group case it cancels a negative term exactly, as required by constant normalized acceptance. The analogue for a test with no existing atom remains unresolved here.

[Exact finite checks](../checks/audit_atom_increment.py) · [Output](../results/atom-increment-audit.txt) · [Replay](../../REPRODUCE.md)
