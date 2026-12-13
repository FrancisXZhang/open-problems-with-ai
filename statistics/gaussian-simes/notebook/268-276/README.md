# 268–276 · Unequal weights and overlapping events / 不等权重与重复过线

[5% example / 一页算例](../../../../preprints/001-gaussian-simes/five-percent.pdf) · [中文证明](275-overlap-unions.md) · [Checks / 复算](../../REPRODUCE.md)

## One calculation at 5% / 一个固定水平的计算

[Note 276](276-five-percent.md) gives a finite example with 1,001 tests and three distinct directions. The rejection probability is about **4.996464%**. Adding the three pair deficits overstates the gap from 5% by about **78.44%**. This calculation uses interval bounds independently of the asymptotic argument.\
[第 276 篇](276-five-percent.md)给出一个单独可以核验的例子。前两组各重复 500 次，第三组只有一次。第三组同时与两组过线时，逐对计算会重复扣除。区间只适用于这个模型。

## A small-level draft / 小水平草稿

Fix $L\ge1$ and $0\le\gamma<2$. Merge identical two-sided tests, giving each remaining direction its share $w_i$ of the original tests. Let $m$ count the remaining directions. [Note 275](275-overlap-unions.md) proposes a bound for sufficiently small $\alpha$ under
$$
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma}.
$$
It also requires a uniform bound on the sum of squared correlations above a fixed threshold in each row, and a positive lower eigenvalue bound on all principal submatrices up to a fixed size. The full matrix may be singular. Both the threshold and the required size depend on the fixed parameters. A direct parameter choice can make that size extremely large.

合并重复项后，除了上述权重条件，还要求每行较大相关的平方和有界，并要求一定规模以内的主子矩阵有统一的正特征值下界。对任意固定 $1\le\gamma<2$，原等权项数至多为 $\alpha^{-\gamma}$ 时可取 $L=\gamma$，此时两个权重条件自动满足。相关条件仍须单独核查。这里没有显式的水平起点，草稿待独立复核。任意相关矩阵的结论仍见[第 267 篇](../262-267/267-two-pass.md)。

| Notes / 笔记 | Review focus / 复核重点 |
| --- | --- |
| [268](268-light-mass.md) · [269](269-window-integral.md) | Aggregate small weights and move the integration variables. 轻项总重与光滑换元。 |
| [270](270-weak-coefficients.md) · [271](271-weak-expansion.md) | Recover a factor for each mass and handle near independence. 保留各项权重并处理极小相关。 |
| [272](272-sparse-windows.md) · [273](273-chain-exponents.md) | Sum over strong neighbors and integrate signed coefficients. 强邻居计数和带符号系数。 |
| [274](274-hub-correction.md) · [275](275-overlap-unions.md) | Account for several large tests overlapping the same light test. 合并同一轻项与多个重项的重叠。 |
| [276](276-five-percent.md) | Review the p-value partition and the quadrature error. 核查区间划分和求积误差。 |

The general Gaussian Simes problem remains unsolved here. 这里没有得到一般证明或反例。
