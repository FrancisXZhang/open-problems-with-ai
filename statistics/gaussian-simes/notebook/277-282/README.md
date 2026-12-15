**English**　|　[中文](README.zh-CN.md)

# 277–282 · Repeated tests

[Statement and proof](282-polynomial-copies.md) · [Checks](../../REPRODUCE.md) · [Previous bound](../268-276/275-overlap-unions.md)

**Draft, pending review**

Suppose an experiment has $n$ tests, with some tests repeated. Identical two-sided p-values are merged and their multiplicities become weights. For any fixed $L\ge1$, the draft allows $n\le\alpha^{-L}$ for sufficiently small $\alpha$, with arbitrary multiplicities. The previous argument restricted the largest group relative to the average group.

Two conditions remain on the merged correlation matrix. Each row must have bounded total squared correlation above a fixed threshold. Every principal submatrix up to a fixed size must have a uniform positive lower eigenvalue bound. The full matrix can be singular. The constants and required size depend on the fixed parameters.

| Notes | What to check |
| --- | --- |
| [277](277-insertions.md) · [278](278-moving-boundaries.md) | Bound the number of boundary coordinates and simultaneous solutions. |
| [279](279-query-calculus.md) · [280](280-query-derivatives.md) | Include jumps when the selected set changes. |
| [281](281-query-sums.md) · [282](282-polynomial-copies.md) | Sum over indices, then take limits to include singular matrices. |
