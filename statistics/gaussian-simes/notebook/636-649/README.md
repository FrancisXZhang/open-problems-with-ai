**English**　|　[中文](README.zh-CN.md)

# When can a group of identical tests have close neighbours?

**Research draft, awaiting independent review.** A strict violation of the two-sided Gaussian Simes inequality would yield a minimizing model with the properties in [634](../630-635/634-active-directions.md). The notes below restrict that model. The general inequality remains unresolved here.

## Identical tests

In the limit model, a vector $x$ of norm at most one specifies the common Gaussian component of a test. A fresh independent normal supplies the remaining variance $1-\|x\|^2$. A probability measure $\mu$ describes the distribution of the vectors. At a unit vector $u$ all copies of the test have the same two-sided p-value, including copies at $-u$. The score $J(x)$ measures the first-order decrease in normalized acceptance from using $x$ instead of an independent test. At the selected minimum it is maximal on the support.

If $w=\mu(\{u,-u\})>0$, put $\sigma=\sqrt{1-\langle u,x\rangle^2}$. The draft proves that for some model-dependent $\sigma_0>0$,

$$
 0<\sigma<\sigma_0\quad\Longrightarrow\quad
 J(u)-J(x)\ge e^{-1/\sigma}>0 .
$$

Thus a unit atom in the selected minimizing model is isolated up to sign. The conclusion leaves open the possibility of a continuous distribution on the unit sphere or infinitely many isolated atoms.

## Reading order

| Notes | Main step |
| --- | --- |
| [636](636-contact-time.md) · [637](637-score-series.md) · [638](638-radial-support.md) | A weighted contact-time bound gives an analytic expansion inside the ball. On each ray, only finitely many lengths can be supported below any fixed radius less than one. |
| [639](639-two-shares.md) · [640](640-mark-coupling.md) · [641](641-explicit-score.md) | An explicit bound links the score to the mean squared correlation of a row. |
| [642](642-atom-comparison.md) · [643](643-atom-gap.md) | A reverse change requires a small mass at the repeated test. An orthogonal transformation of Gaussian copies gives a larger contribution in the other direction. |
| [644](644-insertion-mass.md) · [645](645-split-density.md) · [646](646-density-moment.md) · [647](647-density-positive.md) | The least extra mass needed for rejection gives a score density that splits at each time. Its first moment is a derivative with respect to the endpoint parameter, plus a normalization term. |
| [648](648-atom-coefficient.md) · [649](649-atom-rate.md) | Under an integrability condition, the score difference has order $\sqrt{\sigma}$. An example shows why its leading coefficient can vanish. |

[Code](../checks/audit_direction_score.py) · [Recorded output](../results/score-audit.txt) · [Replay instructions](../../REPRODUCE.md). The checks cover finite identities, discrete decisions and floating-point comparisons for a single group. The limiting arguments and the proof of isolation require mathematical review.
