# 489–497 · Early and late crossings / 两段误报概率的合并

[Results / 结论](489-early-late.md) · [Examples / 算例](496-mixed-examples.md) · [Equivalent problem / 等价问题](497-fixed-noise.md) · [Checks / 核验](../../REPRODUCE.md)

**Partial draft, pending independent review / 局部证明草稿，待独立复核**

The general finite conjecture remains unresolved. These notes combine moderate and very small p values even when the tests share Gaussian inputs. Both strict bounds below have unknown constants.\
一般有限猜想尚未解决。这里允许产生普通 p 值和极小 p 值的检验共用高斯变量。下列两类严格结论都没有给出可直接使用的数值起点。

| Read / 阅读 | Result / 结论 |
| --- | --- |
| [495](495-average-condition.md) | At 5%, a positive lower bound on the average of $R_{ij}^2$ and a sufficiently small average of $(\lvert R_{ij}\rvert-0.60)_+$ give a strict margin. Both averages include the diagonal. / 在 5% 水平下，若相关系数的平均平方有正下界，绝对相关超过 0.60 的部分平均后足够小，就有严格余量。两者都含对角。 |
| [493](493-two-lines.md) → [494](494-two-line-fit.md) | Fit the correlation matrix by a Gram matrix of vectors on two lines. Vanishing mean squared error gives an asymptotic bound at all levels. Additional conditions give strict margins on compact intervals. / 用两条直线上的向量拟合相关矩阵。均方误差趋零时，有覆盖全部水平的渐近界。附加条件下，在固定闭区间有严格余量。 |
| [497](497-fixed-noise.md) | At each fixed level the worst-case probability equals the supremum of the limits for tests with independent noise and repeated observations. With bounded original rank, taking the noise to zero works uniformly in the number of tests and copies for levels bounded away from 1. / 固定在任一水平，原问题的最坏误报率等于带独立噪声的重复系统的极限误报率上确界。若原秩有界、水平远离 1，去掉噪声的误差可同时控制所有检验项数与重复次数。 |

**Proof route / 证明路线**\
[490](490-spectral-limit.md) describes the limit at fixed thresholds. [491](491-convex-replacement.md) retains those thresholds when replacing later tests by a random convex continuation region. [492](492-limit-rule.md) gives two ways to combine the bounds. The earlier [late crossing argument](../478-488/) supplies the replacement step.\
第 490 篇讨论固定门槛的极限。第 491 篇在保留早期检验的同时，用随机凸区域替换晚期检验，接续上一组笔记。第 492 篇给出两种合并方法。第 497 篇的等价性可独立阅读。
