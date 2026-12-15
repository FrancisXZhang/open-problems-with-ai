**English**　|　[中文](README.zh-CN.md)

# 553–558 · Which initial selections survive?

[English proof](proof.md) · [Checks](../../REPRODUCE.md)

**Partial results, pending independent review**

Keep all p-values at most $\alpha$. If there are $s>0$ of them, ask whether **all** are at most $s\alpha/m$. For arbitrary Gaussian correlations, the probability of this event is at most $\alpha$. It includes the last two Simes crossings. A smaller subset may still succeed when this test fails.

For example, with three tests at 5%, take p-values 0.010, 0.040, 0.200. Two pass initially but 0.040 exceeds $2\alpha/3$. The smallest still passes at $\alpha/3$. The tree identity isolates the loss from retaining a test too soon. The general bound on that loss remains open here.

| Note | Main step |
| --- | --- |
| [553](553-joint-tail.md) | Joint tails inside a symmetric convex set |
| [554](554-pruning.md) | Exact identity for any finite number of tests |
| [555](555-three-charges.md) | Three tests and a rectangular loss event |
| [556](556-almost-planar.md) | Three nearly dependent tests, including full rank |
| [557](557-tree-certificate.md) | A sufficient condition over a whole interval |
| [558](558-tree-examples.md) | Six examples allowing perturbations |

The last six examples start at levels from 90% to 98%. They do not cover 5%. The example at 5% above just illustrates the decision rule.
