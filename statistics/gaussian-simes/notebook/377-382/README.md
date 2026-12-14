# 377–382 · Many tests from few Gaussian variables / 少数高斯变量生成大量检验

[Rank condition / 秩与相关条件](381-rank-range.md) · [Limit and example / 极限与算例](382-cube-limit.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Take $d$ independent standard Gaussians $Y_j$ and form $2^{d-1}$ tests with equal weights. Fix the first sign to avoid duplicates in a two-sided test.\
从 $d$ 个独立标准正态变量出发，将它们相加或相减。第一项的符号固定为正，避免整体反号造成重复。得到 $2^{d-1}$ 个等权双侧检验。

$$
 Z_s=(Y_1+s_2Y_2+\cdots+s_dY_d)/\sqrt d,\qquad s_j\in\{-1,1\}.
$$

For this family [Note 382](382-cube-limit.md) derives the following limit for the Simes rejection probability under the global null, for each fixed $0<\alpha<1$.\
第 382 篇给出这个模型在全局原假设下的极限。这里 $\bar\Phi$ 表示标准正态上尾概率。

$$
 \lim_{d\to\infty}F_d(\alpha)=\bar\Phi\!\left(\sqrt{2\log(1/\alpha)}\right).
$$

At a nominal 5% the limit is about 0.7188%. No finite cutoff for $d$ is asserted. [Note 381](381-rank-range.md) separately gives a sufficient condition for large finite rank based on the distribution of pairwise correlations.\
名义水平为 5% 时，极限约为 0.7188%。草稿没有给出从哪一个维数开始接近这个数。第 381 篇另给一个充分条件，适用于秩充分大且相关系数分布受限的有限系统。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [377](377-free-horizon.md) → [378](378-block-increments.md) | Smooth the count and bound short intervals / 平滑计数并控制短区间的变化 |
| [379](379-passage-gain.md) → [380](380-quadratic-tail.md) | Bound the margin and the remaining tail / 估计余量及尾部 |
| [381](381-rank-range.md) | Apply a rank condition / 用秩及相关分布判断 |
| [382](382-cube-limit.md) | Derive a limit and check finite moments / 推导极限并核对有限维矩 |

The checks address finite computations and local algebra. The general conjecture remains open in this project.\
复算覆盖部分有限计算与局部代数。本项目尚未解决一般猜想。
