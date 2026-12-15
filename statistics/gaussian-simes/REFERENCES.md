**English**　|　[中文](REFERENCES.zh-CN.md)

# Prior work and overlapping claims

[Project](README.md) · [Paper](../../preprints/001-gaussian-simes/low-dimensions/paper.pdf)

The comparison is dated 15 December 2026. It distinguishes published theorems, preprints and public working drafts. We have not independently certified the other groups’ computations. This is a targeted search, with no claim of priority.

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
