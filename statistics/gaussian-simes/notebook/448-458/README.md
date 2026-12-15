**English**　|　[中文](README.zh-CN.md)

# 448–458 · Several correlation scales

[Bound](448-variable-neighbours.md) · [Sampling](457-random-retention.md) · [Example](458-group-counts.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Two tests may move together in the tail even as their correlation tends to zero. Note 448 varies the correlation threshold with the p value under inspection. Note 453 bounds the combined score of the tests that are costly to move. The estimate still has a positive error and conditions on the distribution of correlations.

Note 457 samples tests independently and checks one crossing. Combining the two arguments gives a strict bound for a specified model with any number of large groups. The starting size is unknown.

| Notes | Argument |
| --- | --- |
| [448](448-variable-neighbours.md) → [449](449-median-schedule.md) → [450](450-simultaneous-pairs.md) | Set deadlines and count simultaneous crossings |
| [451](451-relative-kernel.md) → [452](452-uniform-scores.md) → [453](453-charge-selection.md) | Bound the change in the remaining scores |
| [454](454-transfer-bound.md) → [455](455-variable-gap.md) → [456](456-three-scales.md) | Combine intervals and prove a strict example |
| [457](457-random-retention.md) → [458](458-group-counts.md) | Preserve a crossing by random sampling |
