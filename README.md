**English**　|　[中文](README.zh-CN.md)

# Open Problems with AI

I started this project to experience how AI explores the frontiers of knowledge. The part I found most rewarding was seeing a plausible argument break down and learning what the failure revealed about the problem.

[Research catalogue](CONTENTS.md) · [History](history.md) · [Cite this work](CITATION.cff)

## 001　Two-sided Gaussian Simes tests in dimensions three and four

**Francis Xiatian Zhang** · 15 December 2026 · Research draft, revision 2

[Read the paper](preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Proofs and reproduction](preprints/001-gaussian-simes/low-dimensions/README.md) · [Lean 4](statistics/gaussian-simes/formal/README.md) · [BibTeX](preprints/001-gaussian-simes/low-dimensions/paper.bib)

How often can a global test reject when every hypothesis is true? The main result of this computer-assisted draft covers **three tests at every significance level**, with arbitrary Gaussian correlations, including singular matrices. For four tests it treats all levels in a plane, and two ranges without any rank restriction.

The general Gaussian Simes conjecture remains unresolved here. The [verification ledger](statistics/gaussian-simes/formal/README.md) identifies the machine-checked statements. Independent mathematical review is pending.

### One decision from three sensors

Suppose a robot checks motor temperature, vibration and current. When the motor is healthy, each sensor flags 5% of readings. If the three tests are independent and any flag triggers an alarm, the chance of a false alarm in one check is 1 − 0.95³, or about **14.26%**.

The Simes test combines three two-sided p-values into one. **Validity at every level** means that a 5% threshold gives at most a 5% chance of a false alarm, a 1% threshold gives at most 1%, and the same guarantee holds for any threshold chosen in advance. The draft assumes that under normal operation the three test statistics are jointly Gaussian with standard normal margins. Their correlations can have either sign and need not be known.

<details>
<summary>How two readings together trigger a 5% alarm</summary>

Suppose the three p-values, sorted from smallest to largest, are 0.020, 0.030 and 0.800. Simes multiplies each by three divided by its rank, then takes the minimum.

**min(3 × 0.020, 1.5 × 0.030, 0.800) = 0.045**

The smallest p-value, 0.020, exceeds the first cutoff of 0.05/3 (about 0.0167). The second, 0.030, falls below the second cutoff of 2 × 0.05/3 (about 0.0333). Together the two readings trigger an alarm at 5%. At 1% the same readings would give no alarm.

The guarantee covers one check of three prespecified signals. Identifying which signal changed or controlling false alarms over a continuous stream requires further analysis.

</details>

### Three tests in context

[Page 6 of Wentao Meng’s preprint](https://hexagonmath.org/pdf/2612.00070v1#page=6) splits the false discovery rate question for three two-sided Gaussian tests into four cases. Only the case where all three null hypotheses are true requires a three-test Simes bound. This is the case addressed by Theorem 1 of our draft.

**If both arguments hold**, the Benjamini–Hochberg (BH) procedure in this three-test Gaussian model would have false discovery rate at most $q$ for every prespecified $0<q<1$, regardless of how many nulls are true. [See the four cases and assumptions](statistics/gaussian-simes/REFERENCES.md#connection-to-corollary-4)

<details>
<summary>Compare six results by dependence assumptions and testing levels</summary>

| Source | Dependence and levels covered |
| --- | --- |
| [Simes, 1986](https://doi.org/10.1093/biomet/73.3.751) | Independent uniform p-values, any number of tests, equality at every level. |
| [Sarkar, 1998](https://doi.org/10.1214/aos/1028144846) | All levels under multivariate total positivity of order two (MTP₂) and the paper’s marginal assumptions. |
| [Xianyang Zhang, November 2026](https://arxiv.org/pdf/2611.02513v1#page=7) | Three tests with arbitrary correlations at sufficiently small levels and on an explicit interval around 5%. |
| [Yolanda101, 2 December 2026](https://github.com/Yolanda101/gaussian-simes-research/tree/20ef4395efcd83a166a5c06e01b1e5bb8d5c6086) | All levels for several trivariate families. A common interval near one for all trivariate correlation matrices. |
| [Tan et al., 14 December 2026](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) | Three tests with arbitrary correlations at levels through 10%, also allowing nonzero means. |
| [This project’s three-test draft, 14 December 2026](https://github.com/FrancisXZhang/open-problems-with-ai/blob/cb766f5f45a632949e246ac54b680e65661a04c2/statistics/gaussian-simes/notebook/573-576/proof.md) | Under the global null, three two-sided Gaussian tests at every level for every correlation matrix, including singular cases, with equality characterized. |

Compiled on 15 December 2026. The table includes preprints and working drafts. The full argument awaits independent review. The dates do not establish priority.

</details>

### Contributions

I chose the question and directed this personal experiment. OpenAI Codex developed the arguments, wrote the manuscript and code, and ran the checks. The [related work](statistics/gaussian-simes/REFERENCES.md) identifies overlapping results. I make no priority claim.

[Project index](statistics/gaussian-simes/README.md) · [Research notes](statistics/gaussian-simes/notebook/README.md) · [Selected prompts](statistics/gaussian-simes/PROMPTS.md) · [One-page overview](overview.pdf)
