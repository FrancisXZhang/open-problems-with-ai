# Manuscript map / 稿件目录

[Overview / 概览](overview.pdf) · [History / 更新](history.md)

## Statistics / 统计学

### 001 · Two-sided Gaussian Simes inequality

**双侧高斯 Simes 不等式**　[Paper / 英文稿](preprints/001-gaussian-simes/paper.pdf) · [Source & build / 源码与编译](preprints/001-gaussian-simes/) · [中文证明](statistics/gaussian-simes/notebook/235-nine-tenths.md)

All [drafts](statistics/gaussian-simes/) require sufficiently small $\alpha$. The cutoff is unknown. The proofs await independent review.\
所有草稿均要求 $\alpha$ 充分小，尚无显式起点。允许奇异矩阵与正负相关。一般问题尚未解决。

| Draft / 稿件 | Equal weights / 等权时的项数 | Extra assumption / 附加条件 |
| --- | --- | --- |
| [Outline / 提纲](preprints/001-gaussian-simes/paper.pdf) | $m\le\alpha^{-9/10}$ | None / 无 |
| [Shared neighbors / 共同伙伴](statistics/gaussian-simes/notebook/238-eleven-twelfths.md) | $m\le\alpha^{-11/12}$ | None / 无 |
| [Local shares / 局部份额](statistics/gaussian-simes/notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |

[Grouped coordinates / 成组情形](statistics/gaussian-simes/notebook/246-group-range.md) · The same exponent can apply to the group count under extra assumptions. 在额外条件下，$21/20$ 可用于限制组数。

- [Computational checks / 复算](statistics/gaussian-simes/REPRODUCE.md) · [Audit guide / 复核导读](statistics/gaussian-simes/GUIDE.md)
- [Research notes / 研究笔记](statistics/gaussian-simes/notebook/) · [References / 文献](statistics/gaussian-simes/REFERENCES.md) · [Initiator’s prompts / 发起人的提示词](statistics/gaussian-simes/PROMPTS.md)
