[English](README.md)　|　**中文**

# 478–488 · 平均平方相关

[命题](478-late-crossings.md) · [证明](486-late-proof.md) · [5% 算例](488-half-system.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部证明草稿，待独立复核**

在全局零假设下，记普通双侧高斯 Simes 检验的误报概率为 $F(\alpha)$。把相关矩阵每一项平方再取平均，包括对角线。

$$
 \frac{1}{m^2}\sum_{i,j=1}^m R_{ij}^2\longrightarrow0
 \quad\Longrightarrow\quad
 \sup_{0<\alpha<1}\left(\frac{F(\alpha)}{\alpha}-1\right)_+
 \longrightarrow0 .
$$

这包括固定的 5% 水平，允许有完全重复项的奇异矩阵。每个有限规模上的误差仍可能为正，一般猜想尚未解决。

**一类有严格余量的模型**
在第 488 篇中，前一半检验两两之间的绝对相关为 $1/\log N$，后一半可以和它们共用数据。只要后一半内部的平均平方相关趋零，误报率最终与 5% 之间就有固定正余量。第 3 节还给出一个有限系统的充分条件，常数和起始检验项数未知。

| 阅读 | 复核重点 |
| --- | --- |
| [478](478-late-crossings.md) → [479](479-convex-deadline.md) | 小 p 值范围的上界和各项截止时间 |
| [480](480-future-energy.md) → [481](481-opposite-maps.md) | 矩阵界和两次高斯换元中的抵消 |
| [482](482-future-smoothing.md) → [483](483-first-partition.md) | 平滑部分计数，以同一次首次越界选取分段 |
| [484](484-selected-charge.md) → [485](485-height-transfer.md) → [486](486-late-proof.md) | 比较概率并合并全部区间的误差 |
| [487](487-necessary-overlap.md) → [488](488-half-system.md) | 逼近等号的必要条件和严格上界 |

第 479 至 486 篇处理 $1/\alpha$ 有界的情形。$\alpha\to0$ 时可接第 477 篇或第 200 篇。第 487 至 488 篇是另行推导的后果。
