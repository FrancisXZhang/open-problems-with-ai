# 001 · 双侧高斯 Simes 不等式

[Paper / 英文稿](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/235-nine-tenths.md) · [Checks / 复算](REPRODUCE.md) · [Notes / 笔记](notebook/)

Let $Z\sim N_m(0,R)$, with $R$ any correlation matrix, possibly singular. Set $p_i=2\Phi(-|Z_i|)$ and sort in increasing order. Does the following hold for every finite $m$ and every $0<\alpha<1$?

对任意有限个联合标准高斯边际，将双侧 p 值从小到大排序。允许奇异矩阵和任意正负相关。下式是否在所有显著性水平下成立？

$$
\Pr\left(\exists\, k\in\{1,\ldots,m\}:\ p_{(k)}\le k\alpha/m\right)\le\alpha .
$$

**Open here / 尚未解决**　For sufficiently small $\alpha$, the outline treats $m\le\alpha^{-9/10}$. A [supplement](notebook/238-eleven-twelfths.md) proposes $m\le\alpha^{-11/12}$. Both await independent review.\
要求 $\alpha$ 充分小。五页提纲讨论 $m\le\alpha^{-9/10}$，[补充稿](notebook/238-eleven-twelfths.md)提出 $m\le\alpha^{-11/12}$。两者均待独立复核。

[Audit guide / 复核导读](GUIDE.md) · [References / 文献](REFERENCES.md) · [Initiator’s prompts / 发起人的提示词](PROMPTS.md) · [Catalogue / 总目录](../../CONTENTS.md)
