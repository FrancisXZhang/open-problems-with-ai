# 001 · 双侧高斯 Simes 不等式

[Paper / 英文稿](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/250-fourteen-fifteenths.md) · [Checks / 复算](REPRODUCE.md) · [Notes / 笔记](notebook/)

Let $Z\sim N_m(0,R)$, with $R$ any correlation matrix, possibly singular. Set $p_i=2\Phi(-|Z_i|)$ and sort in increasing order. Does the following hold for every finite $m$ and every $0<\alpha<1$?

对任意有限个联合标准高斯边际，将双侧 p 值从小到大排序。允许奇异矩阵和任意正负相关。下式是否在所有显著性水平下成立？

$$
\Pr\left(\exists\, k\in\{1,\ldots,m\}:\ p_{(k)}\le k\alpha/m\right)\le\alpha .
$$

**Open here / 尚未解决**　The drafts require sufficiently small $\alpha$. The cutoff is unknown. Independent review is pending.\
各份草稿都要求 $\alpha$ 充分小，尚无显式起点。证明待独立复核。

| Draft / 稿件 | Range / 维数 | Assumption / 相关条件 |
| --- | --- | --- |
| [Revision 4 / 第四版](notebook/250-fourteen-fifteenths.md) | $m\le\alpha^{-14/15}$ | Any correlation matrix / 任意相关矩阵 |
| [Local shares / 局部份额](notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [Local weight / 邻域总权重](notebook/256-261/) | Any finite $m$ / 任意有限项数 | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{14/15}$ |

[Grouped coordinates / 成组情形](notebook/246-group-range.md) · See the conditions on group weights and distances. 另需组重及组内外距离条件。

[Audit guide / 复核导读](GUIDE.md) · [References / 文献](REFERENCES.md) · [Initiator’s prompts / 发起人的提示词](PROMPTS.md) · [Catalogue / 总目录](../../CONTENTS.md)
