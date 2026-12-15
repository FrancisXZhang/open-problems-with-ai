**English**　|　[中文](README.zh-CN.md)

# 417–426 · Nearly identical tests

[Result](417-near-partners.md) · [Poisson model](423-ray-payment.md) · [5% example](427-pair-limit.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

**[Start with the example](427-pair-limit.md)**

Take independent pairs with correlation $1-1/(4\log m)$ within each pair. At 5%, the limiting rejection probability lies between 4.05521% and 4.05522%. Exact duplicates give 5% at every even $m$.

**General condition**

For $m$ tests let $T=\log m$ and $r_{ij}=|R_{ij}|$. Assume $m^{-2}\sum_{i,j}m^{2r_{ij}/(1+r_{ij})}$ stays bounded, including the diagonal. Call $j$ a partner of $i$ when
$$
 0<a\le T(1-r_{ij})\le A<\infty
$$
for fixed $a,A$. If a positive fraction of tests have a partner, the draft gives $F_R(\alpha)\le(1-c)\alpha$ for some $c>0$ and all sufficiently large $m$. The levels lie in a fixed compact subinterval of $(0,1)$. Neither the cutoff nor the size of the gap is computed.

[Note 426](426-flat-batches.md) gives a long chain with overlapping neighbourhoods. It also characterises convergence to equality using the partner condition and an additional expectation involving earlier crossings.

| Notes | Argument |
| --- | --- |
| [417](417-near-partners.md) → [418](418-pair-band.md) → [419](419-prefix-rotation.md) | Bound pair probabilities and compare the early crossings |
| [420](420-terminal-intensity.md) → [421](421-local-generating.md) → [422](422-local-ratios.md) | Approximate small p values by batches of Poisson points |
| [423](423-ray-payment.md) → [424](424-terminal-formula.md) | Derive a probability bound and combine the two parts |
| [425](425-partner-loss.md) → [426](426-flat-batches.md) | Show strict loss and study the limiting equality case |
| [427](427-pair-limit.md) | Estimate the limiting false alarm rate in a paired model |
