# Auditing the small-level bound

[English outline](../../preprints/001-gaussian-simes/paper.pdf) · [Chinese proof draft](notebook/228-four-fifths.md) · [Checks](REPRODUCE.md) · [References](REFERENCES.md)

The draft proposes absolute constants $\alpha_0,c>0$. Write $a=\Phi^{-1}(1-\alpha/2)$. Under a centered Gaussian law with unit marginal variances, let $F$ be the probability that some nonempty set has every two-sided p-value at most $\alpha$ times its total weight. When the weights sum to one, each is at least $\alpha^{4/5}$ and $0<\alpha\le\alpha_0$, the proposed estimate is

$$
\alpha-F\ \ge\ c a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

Equal weights give the ordinary Simes event with $m\le\alpha^{-4/5}$. Neither constant is numerical. This does not settle arbitrary dimensions at a fixed testing level.

## Review order

1. [Note 228](notebook/228-four-fifths.md) states the claim. Its near-equality hypothesis replaces strict violation in the supporting notes. Check that the only change is in the initial bound on the weighted sum of local deficits.
2. [Note 217, Section 2](notebook/217-standalone.md) controls the first local success. [Note 221, Sections 2–5](notebook/221-group-count.md) transfers mass into a short interval by mixing two residual samples. [Note 224](notebook/224-partner-pairs.md) updates their parameters and counts pairs of partners within each row.
3. [Note 225](notebook/225-triangle-cost.md) improves the lower bound for two unequal weights. In the triple estimate, distinguish the exponent used to count pairs from the one used to value their deficit. Check how the Frobenius norm controls the number of triangles.
4. [Note 226](notebook/226-weak-support.md) keeps signed inclusion–exclusion terms on weakly correlated sets. Review the interval ending near zero and the case of a strong pair entirely outside the set. The final interpolation is needed when all correlations can vanish arbitrarily fast.
5. [Note 227](notebook/227-all-groups.md) compares gains and losses when replacing all groups by their representatives. Check the conditional bound for the total outside weight, then the two narrow intervals forced by a set of minimum cardinality among relaxed successes of size at least two.
6. Return to [Note 228, Section 3](notebook/228-four-fifths.md) to translate the two deficits back to the original correlations.

The interval computation covers continuous boxes. The set tests cover specific finite inputs. The SMT-LIB file checks eight real-algebra statements. The analytic proof still awaits independent review.

## Separate result for weak correlations

[Note 229](notebook/229-growing-order.md) selects the truncation order using the average squared correlation. [Note 230](notebook/230-growing-constants.md) tracks constants. For equal weights write $A=\log(1/\alpha)$, $L=\log(m/\alpha)$, $\mu=\max_{i\ne j}|\rho_{ij}|$ and $\eta=m^{-2}\sum_{i\ne j}\rho_{ij}^2$. The separate draft proposes

$$
 A\ge1000,\qquad \mu L\le\frac{A^2}{1000(A+\log L)}
 \quad\Longrightarrow\quad F\le\alpha-\frac{\alpha^2 L\eta}{400}.
$$

Here $F$ denotes the Simes rejection probability. The estimate applies to any finite number of tests under the stated correlation bound. Its explicit cutoff applies only to this supplement. Check the corner subtraction in the density integral and the count of matchings when sampling indices with replacement. [Finite checks](notebook/checks/audit_growing_order.py) cover integer configurations only.
