**English**　|　[中文](README.zh-CN.md)

# 478–488 · Mean squared correlation

[Statement](478-late-crossings.md) · [Proof](486-late-proof.md) · [5% example](488-half-system.md) · [Checks](../../REPRODUCE.md)

**Partial result, pending independent review**

For the ordinary two-sided Gaussian Simes test, let $F(\alpha)$ be the probability of rejection under the global null. The proposed bound uses a single average over the correlation matrix, including its diagonal.

$$
 \frac{1}{m^2}\sum_{i,j=1}^m R_{ij}^2\longrightarrow0
 \quad\Longrightarrow\quad
 \sup_{0<\alpha<1}\left(\frac{F(\alpha)}{\alpha}-1\right)_+
 \longrightarrow0 .
$$

This covers fixed levels such as 5%, even for some singular matrices with repeated tests. The error may still be positive at each finite size. The general finite conjecture remains open here.

**A stricter conclusion in one family**
In [Note 488](488-half-system.md), half the tests have absolute pairwise correlation $1/\log N$ where $2N$ is the total number of tests. The other half can share the same Gaussian inputs. If their own mean squared correlation tends to zero, the rejection probability eventually stays strictly below 5% by a fixed margin. Section 3 also gives a finite sufficient condition. Its constants and the starting size are unknown.

| Read | What to check |
| --- | --- |
| [478](478-late-crossings.md) → [479](479-convex-deadline.md) | A bound on small p values and a cutoff for each test |
| [480](480-future-energy.md) → [481](481-opposite-maps.md) | Matrix estimate and cancellation in two Gaussian changes of variables |
| [482](482-future-smoothing.md) → [483](483-first-partition.md) | Smooth some counts, then partition around one common first crossing |
| [484](484-selected-charge.md) → [485](485-height-transfer.md) → [486](486-late-proof.md) | Compare the probabilities and add the errors over all windows |
| [487](487-necessary-overlap.md) → [488](488-half-system.md) | Necessary condition near equality and a strict bound |

Notes 479–486 treat bounded $1/\alpha$. The extension to $\alpha\to0$ uses [Note 477](../466-477/477-many-simes.md) or [Note 200](../182-216/200-constants.md). Notes 487–488 are separate consequences.
