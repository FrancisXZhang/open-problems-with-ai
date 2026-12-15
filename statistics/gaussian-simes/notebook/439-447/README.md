**English**　|　[中文](README.zh-CN.md)

# 439–447 · Overlapping neighbourhoods

[Bound](439-neighbour-times.md) · [Three tests](440-median-time.md) · [Example](447-edge-model.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

How far into the tail must one observation move before it is likely to bring its neighbours across the threshold? Note 440 uses a conditional probability of one half to define a time for each test. A test may have many strongly correlated neighbours and the neighbourhoods may overlap.

The estimate in Note 439 has a positive error. It requires small mean squared correlation and a restriction on intermediate correlations. Note 447 gives a family with a strict gap for sufficiently large systems. Its starting size is unknown.

| Notes | Argument |
| --- | --- |
| [439](439-neighbour-times.md) → [440](440-median-time.md) → [441](441-future-matrix.md) | Select times and bound early and late contributions |
| [442](442-moving-width.md) → [443](443-long-block.md) → [444](444-block-transfer.md) | Compare counts with convex functions over a whole interval |
| [445](445-neighbour-bound.md) → [446](446-neighbour-gap.md) → [447](447-edge-model.md) | Sum the bounds and derive a strict example |
