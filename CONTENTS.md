# Manuscript map / 稿件目录

[Overview / 概览](overview.pdf) · [History / 更新](history.md)

## Statistics / 统计学

### 001 · Two-sided Gaussian Simes inequality

**双侧高斯 Simes 不等式**　[Outline / 英文提纲](preprints/001-gaussian-simes/two-passes.pdf) · [Source & build / 源码与编译](preprints/001-gaussian-simes/) · [中文证明](statistics/gaussian-simes/notebook/262-267/267-two-pass.md)

The [bounds](statistics/gaussian-simes/) in the table require sufficiently small $\alpha$. The cutoff is unknown. The proofs await independent review.\
表中结论均要求 $\alpha$ 充分小，尚无显式起点。允许奇异矩阵与正负相关。一般问题尚未解决。

| Draft / 稿件 | Equal weights / 等权时的项数 | Extra assumption / 附加条件 |
| --- | --- | --- |
| [Two passes / 两轮计数](statistics/gaussian-simes/notebook/262-267/) | $m\le\alpha^{-19/20}$ | None / 无 |
| [Local shares / 局部份额](statistics/gaussian-simes/notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [Unequal groups / 不等组重](statistics/gaussian-simes/notebook/277-282/) | $m\le\alpha^{-L}$, fixed / 固定 $L\ge1$ | Row and eigenvalue bounds after merging / 合并后须满足行与谱条件 |
| [Growing dimension / 维数增长](statistics/gaussian-simes/notebook/288-291/) | $m\le\exp(\alpha^{-5\cdot10^{-8}})$ | $\sum_{j\ne i}\rho_{ij}^2\le H$ per row, fixed / 每行有固定上界 $H$ |
| [Local weight / 邻域总权重](statistics/gaussian-simes/notebook/262-267/267-two-pass.md) | Any finite $m$ / 任意有限项数 | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{19/20}$ |

[5% example / 一页算例](preprints/001-gaussian-simes/five-percent.pdf) · [Derivation / 推导](statistics/gaussian-simes/notebook/268-276/276-five-percent.md) · One model with 1,001 tests and three directions. 仅限一个有三个不同方向的具体模型。

[Grouped coordinates / 成组情形](statistics/gaussian-simes/notebook/246-group-range.md) · The same exponent can apply to the group count under extra assumptions. 在额外条件下，$21/20$ 可用于限制组数。

- [Computational checks / 复算](statistics/gaussian-simes/REPRODUCE.md) · [Audit guide / 复核导读](statistics/gaussian-simes/GUIDE.md)
- [Research notes / 研究笔记](statistics/gaussian-simes/notebook/) · [References / 文献](statistics/gaussian-simes/REFERENCES.md) · [Initiator’s prompts / 发起人的提示词](statistics/gaussian-simes/PROMPTS.md)
