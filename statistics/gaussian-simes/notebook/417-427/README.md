# 417–426 · Nearly identical tests / 高度相似的检验

[Result / 结论](417-near-partners.md) · [Poisson model / 泊松模型](423-ray-payment.md) · [5% example / 5% 算例](427-pair-limit.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

**[Start with the example / 先看算例](427-pair-limit.md)**

Take independent pairs with correlation $1-1/(4\log m)$ within each pair. At 5%, the limiting rejection probability lies between 4.05521% and 4.05522%. Exact duplicates give 5% at every even $m$.\
取相互独立的二元组，组内相关随总项数增加趋于 1。按上式趋近时，极限误报率在 4.05521% 与 4.05522% 之间。若从一开始就完全重复，每个偶数维度的误报率都等于 5%。

**General condition / 一般条件**

For $m$ tests let $T=\log m$ and $r_{ij}=|R_{ij}|$. Assume $m^{-2}\sum_{i,j}m^{2r_{ij}/(1+r_{ij})}$ stays bounded, including the diagonal. Call $j$ a partner of $i$ when
$$
 0<a\le T(1-r_{ij})\le A<\infty
$$
for fixed $a,A$. If a positive fraction of tests have a partner, the draft gives $F_R(\alpha)\le(1-c)\alpha$ for some $c>0$ and all sufficiently large $m$. The levels lie in a fixed compact subinterval of $(0,1)$. Neither the cutoff nor the size of the gap is computed.

上式要求两个检验很相似，在极小 p 值处又能区分开。若相关系数满足上述平均条件，且有这类伙伴的检验占比保持在某个正数以上，推导给出严格低于名义水平的误报率上界。允许近邻重叠、正负相关和奇异阵。要求维数充分大，显著性水平远离 0 和 1。没有算出维数起点和余量大小。

[Note 426](426-flat-batches.md) gives a long chain with overlapping neighbourhoods. It also characterises convergence to equality using the partner condition and an additional expectation involving earlier crossings.\
第 426 篇构造了一条近邻重叠的长链。逼近等号还涉及较早过线时的一个期望，单凭伙伴占比趋零无法从本文推出等号。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [417](417-near-partners.md) → [418](418-pair-band.md) → [419](419-prefix-rotation.md) | Bound pair probabilities and compare the early crossings / 二元概率与前段越界 |
| [420](420-terminal-intensity.md) → [421](421-local-generating.md) → [422](422-local-ratios.md) | Approximate small p values by batches of Poisson points / 用成批泊松点逼近极小 p 值 |
| [423](423-ray-payment.md) → [424](424-terminal-formula.md) | Derive a probability bound and combine the two parts / 推导概率界，合并两段余量 |
| [425](425-partner-loss.md) → [426](426-flat-batches.md) | Show strict loss and study the limiting equality case / 严格余量与逼近等号的条件 |
| [427](427-pair-limit.md) | Estimate the limiting false alarm rate in a paired model / 计算成对模型的极限误报率 |
