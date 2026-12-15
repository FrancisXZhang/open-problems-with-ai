# 967　No lower bound on individual correlations / 不再要求每条相关都有正的绝对值下限

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Results and example / 命题与例子](966-full-cube.md) · [Finite checks / 有限核验](../checks/check_full_cube.py) · [Log / 记录](../results/full-cube-checks.txt)

For equally weighted two-sided Gaussian tests at $0<\alpha\le0.05$, the draft gives two sufficient conditions for the Simes inequality. Both allow arbitrary signs and singular correlation matrices.\
对等权双侧高斯检验，在 $0<\alpha\le0.05$ 时，草稿给出两组充分条件。两者都允许任意符号和奇异相关阵。

| Setting / 设置 | Within triples / 三元组内部 | Between groups / 组与组之间 |
| --- | --- | --- |
| Independent groups, with optional singletons or pairs / 独立分组，可加单项和二元组 | Each correlation in $[-0.5,0.5]$, including zero / 每条相关均在 $[-0.5,0.5]$，包括零 | Independent / 独立 |
| $N$ triples / $N$ 个三元组 | Same interval / 同一区间 | Normalized operator norm up to $10^{-4}$ if $H\ge0.2$ / 若 $H\ge0.2$，归一化算子范数可至万分之一 |

For each triple, take the largest absolute correlation. $H$ is the root mean square of these $N$ numbers. [Note 966](966-full-cube.md) gives the normalization, the strict margin when $H>0$, and a bound for smaller $H$.\
每组取三条相关绝对值的最大值，$H$ 为这 $N$ 个数的均方根。[第 966 篇](966-full-cube.md)给出归一化方式、$H>0$ 时的严格余量及 $H$ 较小时可用的界。

## Proof map / 证明路线

1. [961](961-forced-moments.md) bounds two moments by deleting an entire group. / 整组删除，控制强制门槛的两个矩。
2. [962](962-paired-density.md) and [963](963-triple-gains.md) keep both Gaussian endpoints to capture a gain proportional to the squared correlation. / 把两个高斯端点一起估计，保留与相关平方成正比的增益。
3. [964](964-triple-loss.md) bounds losses through folded normal probabilities. / 用折叠正态概率之差控制可能的损失。
4. [965](965-sorted-cube.md) orders the three correlations by magnitude and checks the resulting inequalities on two different subdivisions. / 按绝对值排序，在两套不同的分割上检查不等式。
5. [966](966-full-cube.md) sums the margins and applies the [perturbation bound](../949-954/953-equal-comparison.md). / 将各组余量相加，再用[扰动界](../949-954/953-equal-comparison.md)。

The checks cover the finite inequalities. The general conjecture remains open in this project.\
程序核验有限不等式。一般猜想在本项目中仍未解决。
