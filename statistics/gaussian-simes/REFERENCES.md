**English**　|　[中文](REFERENCES.zh-CN.md)

# Prior work and overlapping claims

[Project](README.md) · [Paper](../../preprints/001-gaussian-simes/low-dimensions/paper.pdf)

The comparison is dated 15 December 2026. It distinguishes published theorems, preprints and public working drafts. We have not independently certified the other groups’ computations. This is a targeted search, with no claim of priority.

## Three tests in context

The table compares dependence assumptions and testing levels. The next section explains [how the three-test result relates to Wentao Meng’s Corollary 4](#connection-to-corollary-4).

| Source | Dependence and levels covered |
| --- | --- |
| [Simes, 1986](https://doi.org/10.1093/biomet/73.3.751) | Independent uniform p-values, any number of tests, equality at every level. |
| [Sarkar, 1998](https://doi.org/10.1214/aos/1028144846) | All levels under multivariate total positivity of order two (MTP₂) and the paper’s marginal assumptions. |
| [Xianyang Zhang, November 2026](https://arxiv.org/pdf/2611.02513v1#page=7) | Three tests with arbitrary correlations at sufficiently small levels and on an explicit interval around 5%. |
| [Yolanda101, 2 December 2026](https://github.com/Yolanda101/gaussian-simes-research/tree/20ef4395efcd83a166a5c06e01b1e5bb8d5c6086) | All levels for several trivariate families. A common interval near one for all trivariate correlation matrices. |
| [Tan et al., 14 December 2026](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) | Three tests with arbitrary correlations at levels through 10%, also allowing nonzero means. |
| [This project’s three-test draft, 14 December 2026](https://github.com/FrancisXZhang/open-problems-with-ai/blob/cb766f5f45a632949e246ac54b680e65661a04c2/statistics/gaussian-simes/notebook/573-576/proof.md) | Under the global null, three two-sided Gaussian tests at every level for every correlation matrix, including singular cases, with equality characterized. |

## Connection to Corollary 4

Wentao Meng’s [*Finite-Dimensional Counterexamples to FDR Control of the Benjamini–Hochberg Procedure under Two-Sided Gaussian Dependence*](https://hexagonmath.org/2612.00070v1) (Hexagon preprint, version 1, 1 December 2026) studies when the Benjamini–Hochberg (BH) procedure can exceed its target false discovery rate. [Proposition 3 and Corollary 4, page 6](https://hexagonmath.org/pdf/2612.00070v1#page=6) explain why **the three-test question reduces to the global null**.

### The scope of the preprint

Let $K=3$ and let the three test statistics be jointly Gaussian with arbitrary means, unit variances and any correlation matrix. Use two-sided p-values $p_i=2\Phi(-|Z_i|)$ and the usual unweighted BH procedure at a fixed level $0<q<1$. Write $m_0$ for the number of true nulls, those indices whose means are zero. The false discovery rate (FDR) is the expected fraction of rejections that are false, taking the fraction to be zero when there are no rejections.

Meng’s Corollary 4(iii) gives $\mathrm{FDR}\le q$ for all such means and correlations at sufficiently small levels and on the interval

$$
\left[\frac{1}{20}-2^{-21},\ \frac{1}{20}+\frac{2^{-20}}{6}\right].
$$

The restriction on $q$ comes from the last row below. For that row Meng invokes [Xianyang Zhang, Theorems 2.1 and 3.1 and Corollary 3.2](https://arxiv.org/pdf/2611.02513v1#page=7).

| True nulls $m_0$ | Why this case is controlled |
| --- | --- |
| 0 | There can be no false rejections, so FDR is zero. |
| 1 | A false rejection requires the single true-null p-value to be at most $q$, the largest BH cutoff. Uniformity bounds this probability by $q$, which also bounds FDR. |
| 2 | Meng’s Proposition 3 gives control at every level for the two Gaussian nulls. It even allows the remaining p-value to depend arbitrarily on them. |
| 3 | Every rejection is false. FDR therefore equals the probability of at least one rejection. This is exactly the three-test Simes probability in [Theorem 1 of our draft](../../preprints/001-gaussian-simes/low-dimensions/paper.pdf#page=2). |

### What follows if both arguments hold

In the last row, order the p-values increasingly. BH makes at least one rejection precisely when

$$
p_{(1)}\le q/3 \quad\text{or}\quad p_{(2)}\le 2q/3 \quad\text{or}\quad p_{(3)}\le q.
$$

Theorem 1 of our draft bounds the probability of this event by $q$ for every $0<q<1$, including singular correlation matrices. **If the arguments in Meng’s Proposition 3 and our Theorem 1 are correct, the four cases give BH FDR control for three tests at every level and every mean vector in this model.**

Meng’s Corollary 4(i) already rules out counterexamples with fewer than three true nulls. Combining the two arguments would force any counterexample to involve at least four tests. Meng obtained this lower bound at 5%. The conditional implication here extends it to every level.

The nonzero-mean cases use the separate arguments above. Theorem 1 itself concerns the global null. This conditional inference is recorded here for comparison and awaits independent review. It leaves the higher-dimensional counterexamples in Meng’s paper intact. The [14 December supplement by Tan and collaborators](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) also treats arbitrary means for three tests through 10%.

[Comparison of six results](#three-tests-in-context) · [Original three-test argument, 14 December](https://github.com/FrancisXZhang/open-problems-with-ai/blob/cb766f5f45a632949e246ac54b680e65661a04c2/statistics/gaussian-simes/notebook/573-576/proof.md)

## Published background

- R. J. Simes (1986). [An improved Bonferroni procedure for multiple tests of significance](https://doi.org/10.1093/biomet/73.3.751). The procedure and the independent equality.
- E. Samuel-Cahn (1996). [Is the Simes improved Bonferroni procedure conservative?](https://doi.org/10.1093/biomet/83.4.928). The bivariate question. Section 3 of our article gives the short conditional proof used here.
- S. K. Sarkar (1998). [Some probability inequalities for ordered MTP₂ random variables](https://doi.org/10.1214/aos/1028144846). An exact result under a positive dependence assumption.
- A. Prékopa (1973). [On logarithmic concave measures and functions](https://acta.bibl.u-szeged.hu/14411/). Integration preserves log-concavity.

## Preprints

- Xianyang Zhang (2026). [Exact Simes inequalities for two-sided Gaussian tests](https://arxiv.org/pdf/2611.02513v1#page=7). Theorem 2.1 gives a uniform small-level interval at each fixed dimension. Theorem 3.1 and Corollary 3.2 handle three tests at and around 5%. Compare the share decompositions in Appendices A and C.
- Zijian Wei (2026). [Uniform FDR consistency of the Benjamini–Hochberg procedure under Gaussian dependence](https://arxiv.org/abs/2611.40273v1). A bound with a factor greater than one would not imply the exact global-null inequality. See Supplement S5.

## Public working drafts

- [Yolanda101, version 2](https://github.com/Yolanda101/gaussian-simes-research). All levels for specified three-test families and a common upper interval for arbitrary trivariate covariance.
- [Yu-Jusang](https://github.com/Yu-Jusang/simes-four-gaussian). Four unrestricted tests at 5%.
- Zhehan Tan, Di Wu, Xizhi Yang and Jialuo Zhang, project contributors. [Gaussian BH Research, version 1.4.0](https://github.com/mrzhsz3210/gaussian-bh-research/releases/tag/v1.4.0). The [three-test supplement](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) covers levels through 10%. The [four-test supplement](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/uniform.md) covers levels through 5%. Both state results for arbitrary Gaussian means. Our global-null four-test lower interval overlaps theirs in full.
