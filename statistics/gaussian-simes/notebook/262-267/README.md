# 262–267 · Two passes / 两轮计数

[Two-page outline / 两页提纲](../../../../preprints/001-gaussian-simes/two-passes.pdf) · [中文证明](267-two-pass.md) · [Checks / 复算](../../REPRODUCE.md)

For sufficiently small $\alpha$, the draft proposes the two-sided Gaussian Simes bound for $m\le\alpha^{-19/20}$ and every correlation matrix, including singular ones. A coordinate counts toward its own neighborhood, so this follows from the more general condition below.\
水平充分小时，草稿把任意相关下的等权范围从 $m\le\alpha^{-14/15}$ 扩大到 $m\le\alpha^{-19/20}$。更一般地，正权重合计为 1 时，只要求每一项附近有足够的权重，包含自身。

$$
\min_i \sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} w_j \ \ge\ \alpha^{19/20}.
$$

The cutoff is unknown. Independent review is pending. The general question remains open here.\
尚无显式起点，无法据此判断固定的 $0.05$ 水平。证明待独立复核，一般情形仍未解决。

## Review order / 复核顺序

| Note / 笔记 | What to check / 复核重点 |
| --- | --- |
| [267](267-two-pass.md) | Read the claim first, then return to the comparison with the original tests. 先读命题，最后核对换回原坐标的步骤。 |
| [262](262-first-count.md) | Compare the initial count with the count for a relaxed rule. 比较原系统和放宽门槛后的强边计数。 |
| [263](263-marked-triples.md) | Check the conditional integral for a missing neighbor. 核查少一个邻居时如何按参考投影积分。 |
| [264](264-first-margin.md) | Verify the cancellation and the improvement to $M\le\alpha^{0.049-o(1)}$. 核对放宽单项门槛的代价如何抵消。 |
| [265](265-second-count.md) | Restore the original thresholds and control the error relative to $D$. 恢复原门槛，用两项余量衡量误差。 |
| [266](266-external-tensor.md) | Check both diagonal terms and the factor $D$ in each squared norm. 分开核查两项对角估计及各自保留的 $D$。 |

The first count limits how many strongly correlated pairs a near-equality case can have. Its absolute error could exceed the entire deficit. Only the second count gives the relative error needed at the end.\
第一轮只限制接近等号时强相关对的数量。它的绝对误差可能大于全部余量。第二轮才给出最后需要的相对误差。
