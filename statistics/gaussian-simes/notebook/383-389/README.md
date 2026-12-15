**English**　|　[中文](README.zh-CN.md)

# 383–389 · Groups on different scales

[Bound](386-mixed-bound.md) · [Examples](387-separate-scales.md) · [Limit](389-late-independent.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

[Note 386](386-mixed-bound.md) gives a sufficient condition for large finite systems. Each group has its own rank, weight and distribution of pairwise correlations. The only restriction on correlations across groups is that the joint matrix must be positive semidefinite. The bounds on group weights and the starting ranks limit practical use.

[Note 389](389-late-independent.md) computes a limit for a fixed number of groups. For example, form all signed sums in dimensions $d$ and $d^2$, fixing the first sign. The two groups can use nested Gaussian subspaces. At a nominal 5% level the draft gives the following limiting rejection rates under the global null.

| Groups | Limit as $d$ grows |
| --- | --- |
| Two equally weighted groups of signed sums | 0.668664% |
| Add a third group with independent entries, all three equally weighted | 2.092475% |

These limits do not specify the error at a given finite dimension. The general conjecture remains open in this project.

| Notes | Argument |
| --- | --- |
| [383](383-group-stopping.md) → [384](384-group-tails.md) | Keep a separate grid for each group |
| [385](385-group-slices.md) → [386](386-mixed-bound.md) | Obtain a strict margin using one group |
| [387](387-separate-scales.md) | Compare conditions and examples |
| [388](388-joint-limit.md) → [389](389-late-independent.md) | Compute joint limits and combine groups |
