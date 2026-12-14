# 466–477 · Rare crossings with shared Gaussian inputs / 共用高斯变量的稀有越界

[Many Simes tests / 多组检验](477-many-simes.md) · [One window per group / 分段](466-rare-union.md) · [Simes / 应用](472-union-bound.md) · [5% example / 严格例子](475-strict-shared.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Run several two-sided Simes tests on one Gaussian vector. If the largest nominal level tends to zero, Note 477 bounds the probability of any rejection by the independent uniform benchmark up to a vanishing relative error. Groups may share inputs and use different weights.\
对同一高斯向量做多组双侧 Simes 检验。只要各组显著性水平的最大值趋零，第 477 篇得到至少一组误报的渐近上界。各组可共用全部输入，组内权重也可各不相同。

For Simes, Note 472 removes the independent noise condition from Note 463. The dispersion of cutoff times is still required. Note 475 proves a strict margin for a specific family at sufficiently large sizes. The starting size is unknown.\
对 Simes 检验，第 472 篇去掉了第 463 篇的独立噪声条件，仍要求截止时间分散。第 475 篇只对特定模型给出规模充分大时的严格余量，起始规模未知。

| Reading order / 复核顺序 | Argument / 推导 |
| --- | --- |
| [466](466-rare-union.md) → [467](467-residual-scores.md) → [476 §§1–2](476-single-window.md) | Statement, scores and a direct estimate for one group / 命题、得分与单组上界 |
| [468](468-marked-slope.md) → [469](469-marked-records.md) → [470](470-log-moment.md) | Project out directions and control the error at a selected threshold / 正交投影和随机门槛处的误差 |
| [471](471-noise-comparison.md) → [472](472-union-bound.md) | Vary the covariance and bound the union / 改变协方差并估计并集 |
| [473](473-common-span.md) | All layers span the same space / 每层张成同一空间 |
| [474](474-conditional-union.md) → [476 §3](476-single-window.md) → [475](475-strict-shared.md) | Conditional probabilities and a strict example / 用条件概率证明严格余量 |
| [477](477-many-simes.md) | Remove the window restriction and handle vanishing total levels by repetition / 去掉区间限制并用独立重复处理总水平趋零的情形 |

For a short route, use [306 §3](../305-309/306-smoothed-maximal.md) and [27](../001-050/27-groups.md), then Notes 466–472 through Section 2 of Note 472, with the single-group argument in Note 476. Combine this with [459–462](../459-465/) to obtain Note 477. Its last section supplies the small-level limit used in Section 3 of Note 472.\
可从第 306 篇第 3 节和第 27 篇开始，结合第 476 篇的单段证明，读第 466–472 篇至第 472 篇第 2 节。再结合第 459–462 篇即得第 477 篇。最后回到第 472 篇第 3 节时，所需的小水平极限可直接用第 477 篇的单组推论。
