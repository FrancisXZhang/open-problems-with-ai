# 478–488 · Mean squared correlation / 平均平方相关

[Statement / 命题](478-late-crossings.md) · [Proof / 证明](486-late-proof.md) · [5% example / 5% 算例](488-half-system.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial result, pending independent review / 局部证明草稿，待独立复核**

For the ordinary two-sided Gaussian Simes test, let $F(\alpha)$ be the probability of rejection under the global null. The proposed bound uses a single average over the correlation matrix, including its diagonal.\
在全局零假设下，记普通双侧高斯 Simes 检验的误报概率为 $F(\alpha)$。把相关矩阵每一项平方再取平均，包括对角线。

$$
 \frac{1}{m^2}\sum_{i,j=1}^m R_{ij}^2\longrightarrow0
 \quad\Longrightarrow\quad
 \sup_{0<\alpha<1}\left(\frac{F(\alpha)}{\alpha}-1\right)_+
 \longrightarrow0 .
$$

This covers fixed levels such as 5%, even for some singular matrices with repeated tests. The error may still be positive at each finite size. The general finite conjecture remains open here.\
这包括固定的 5% 水平，允许有完全重复项的奇异矩阵。每个有限规模上的误差仍可能为正，一般猜想尚未解决。

**A stricter conclusion in one family / 一类有严格余量的模型**\
In [Note 488](488-half-system.md), half the tests have absolute pairwise correlation $1/\log N$ where $2N$ is the total number of tests. The other half can share the same Gaussian inputs. If their own mean squared correlation tends to zero, the rejection probability eventually stays strictly below 5% by a fixed margin. Section 3 also gives a finite sufficient condition. Its constants and the starting size are unknown.\
在第 488 篇中，前一半检验两两之间的绝对相关为 $1/\log N$，后一半可以和它们共用数据。只要后一半内部的平均平方相关趋零，误报率最终与 5% 之间就有固定正余量。第 3 节还给出一个有限系统的充分条件，常数和起始检验项数未知。

| Read / 阅读 | What to check / 复核重点 |
| --- | --- |
| [478](478-late-crossings.md) → [479](479-convex-deadline.md) | A bound on small p values and a cutoff for each test / 小 p 值范围的上界和各项截止时间 |
| [480](480-future-energy.md) → [481](481-opposite-maps.md) | Matrix estimate and cancellation in two Gaussian changes of variables / 矩阵界和两次高斯换元中的抵消 |
| [482](482-future-smoothing.md) → [483](483-first-partition.md) | Smooth some counts, then partition around one common first crossing / 平滑部分计数，以同一次首次越界选取分段 |
| [484](484-selected-charge.md) → [485](485-height-transfer.md) → [486](486-late-proof.md) | Compare the probabilities and add the errors over all windows / 比较概率并合并全部区间的误差 |
| [487](487-necessary-overlap.md) → [488](488-half-system.md) | Necessary condition near equality and a strict bound / 逼近等号的必要条件和严格上界 |

Notes 479–486 treat bounded $1/\alpha$. The extension to $\alpha\to0$ uses [Note 477](../466-477/477-many-simes.md) or [Note 200](../182-216/200-constants.md). Notes 487–488 are separate consequences.\
第 479 至 486 篇处理 $1/\alpha$ 有界的情形。$\alpha\to0$ 时可接第 477 篇或第 200 篇。第 487 至 488 篇是另行推导的后果。
