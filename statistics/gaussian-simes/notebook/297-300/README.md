# 297–300 · Significance levels and dependence / 显著性水平与相关性

[Statement and proof / 结论与证明](300-row-tradeoff.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial result, pending review / 局部草稿，待独立复核**

For fixed $p,q\ge0$ with $p+6q<1/200$, the draft gives a sufficient condition for the two-sided Gaussian Simes bound for all sufficiently large $m$. The constants $H_0\ge1$ and $0<c_0\le1$ are fixed.

$$
 \max_i \sum_{j\ne i}\rho_{ij}^2\le H_0 m^p,\qquad 0<\alpha\le 1-c_0 m^{-q}.
$$

The range expands as $m$ grows when $q>0$. With $p=q=1/1500$ and $H_0=c_0=1$, the formula alone reaches 5% only at about $2.6\times10^{33}$ tests. The starting dimension for the proof is unknown.

每个指标可以有越来越多近乎重复的伙伴。上式给出相关性增长和水平上限趋近 1 的速度关系。取上例的参数，仅使公式覆盖 5% 就需要约 $2.6\times10^{33}$ 个检验，实际起点未知。第 300 篇另有允许稠密弱相关的推论。一般问题仍未解决。

[297 · Tuples / 元组计数](297-compatible-tuples.md) → [298 · Groups / 分组](298-moving-scales.md) → [299 · Errors / 误差](299-grid-comparison.md) → [300 · Results / 结论](300-row-tradeoff.md)
