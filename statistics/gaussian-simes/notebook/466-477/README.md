**English**　|　[中文](README.zh-CN.md)

# 466–477 · Rare crossings with shared Gaussian inputs

[Many Simes tests](477-many-simes.md) · [One window per group](466-rare-union.md) · [Simes](472-union-bound.md) · [5% example](475-strict-shared.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Run several two-sided Simes tests on one Gaussian vector. If the largest nominal level tends to zero, Note 477 bounds the probability of any rejection by the independent uniform benchmark up to a vanishing relative error. Groups may share inputs and use different weights.

For Simes, Note 472 removes the independent noise condition from Note 463. The dispersion of cutoff times is still required. Note 475 proves a strict margin for a specific family at sufficiently large sizes. The starting size is unknown.

| Reading order | Argument |
| --- | --- |
| [466](466-rare-union.md) → [467](467-residual-scores.md) → [476 §§1–2](476-single-window.md) | Statement, scores and a direct estimate for one group |
| [468](468-marked-slope.md) → [469](469-marked-records.md) → [470](470-log-moment.md) | Project out directions and control the error at a selected threshold |
| [471](471-noise-comparison.md) → [472](472-union-bound.md) | Vary the covariance and bound the union |
| [473](473-common-span.md) | All layers span the same space |
| [474](474-conditional-union.md) → [476 §3](476-single-window.md) → [475](475-strict-shared.md) | Conditional probabilities and a strict example |
| [477](477-many-simes.md) | Remove the window restriction and handle vanishing total levels by repetition |

For a short route, use [306 §3](../305-309/306-smoothed-maximal.md) and [27](../001-050/27-groups.md), then Notes 466–472 through Section 2 of Note 472, with the single-group argument in Note 476. Combine this with [459–462](../459-465/) to obtain Note 477. Its last section supplies the small-level limit used in Section 3 of Note 472.
