**English**　|　[中文](README.zh-CN.md)

# 630–635 · Which directions can occur in a minimizing model?

[English argument](proof.md) · [Bridge notation](../615-629/) · [Checks](../../REPRODUCE.md)

**Conditional result.** If a strict finite Gaussian Simes counterexample exists, the critical-scale problem has a minimizing model with a common lower bound on each direction's mean squared correlation. For some $\lambda>0$ its measure $\mu$ satisfies
$$
 \int|\langle x,y\rangle|^2\,d\mu(y)\ge\lambda
 \qquad(x\in\operatorname{supp}\mu).
$$
A single finite-dimensional subspace then captures at least $\lambda/2$ of the squared length of every supported vector. The orthogonal remainders may still matter. We do not know whether such a model can violate the inequality.

| Notes | Result |
| --- | --- |
| [630](630-bridge-stability.md) | A density estimate and a uniform sampling bound for positive $c$ |
| [631](631-correlation-gap.md) | A specified shortfall forces a positive fraction of intermediate correlations |
| [632](632-scale-approximation.md) | Two-sided approximation of the minimum at a fixed scale |
| [633](633-bridge-variation.md) | First variation for barriers with jumps |
| [634](634-active-directions.md) · [635](635-uniform-active.md) | The support condition and uniformity over minimizing models |

[Finite checks](../checks/audit_bridge_variation.py) · [Output](../results/bridge-variation-audit.txt) · These drafts await independent review. The large approximation grids have not been run.
