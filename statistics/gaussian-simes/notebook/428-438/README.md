**English**　|　[中文](README.zh-CN.md)

# 428–438 · Unequal weights

[Bound](428-weight-clocks.md) · [Near copies](437-cluster-times.md) · [Example](438-distinct-groups.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Suppose the largest test weight tends to zero. If the tests can be split into a fixed number of sets with vanishing maximum absolute correlation inside each set, the upper bound on the relative excess tends to zero at all levels. The smallest weight may shrink arbitrarily fast, and the sets may depend on one another.

[Note 437](437-cluster-times.md) lets a group of nearly identical tests share a cutoff determined by its total weight. [Note 438](438-distinct-groups.md) obtains a strict gap for a positive definite example with mixed signs. The general bound still has a positive error.

| Notes | Argument |
| --- | --- |
| [428](428-weight-clocks.md) → [429](429-moving-set.md) → [430](430-frozen-scores.md) | Estimate the cost of removing tests and control the remaining counts |
| [431](431-last-window.md) → [432](432-reverse-step.md) → [433](433-weight-bound.md) | Replace the last test in each interval in reverse order, then sum the probabilities |
| [434](434-weight-applications.md) → [435](435-weight-necessity.md) → [436](436-many-scales.md) | Allow a large weight and derive a necessary condition for approaching equality |
| [437](437-cluster-times.md) → [438](438-distinct-groups.md) | Keep the individual p values of nearly identical tests |
