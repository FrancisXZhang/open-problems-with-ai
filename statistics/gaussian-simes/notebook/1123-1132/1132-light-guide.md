# 1132　Two groups of arbitrary weights / 两组的权重可以任意不平衡

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Main statement / 主要结论](1131-two-to-zero.md) · [Algebra / 代数核验](../light-groups.smt2) · [Finite tests / 有限检查](../checks/check_light_groups.py)

## One outlying direction / 一个例外方向

Take $n$ equally weighted tests from a centered Gaussian vector with standard normal marginals. Suppose $n-1$ of the tests have pairwise absolute correlations at least $1-\epsilon$. The remaining test can have any correlations compatible with the full covariance matrix. For $p_i=2\Phi(-|Z_i|)$ the draft gives a single $\epsilon>0$ such that, for every $n\ge2$ and $0<\alpha\le0.05$,\
考虑 $n$ 项等权检验，来自具有标准正态边际的联合高斯向量。其中 $n-1$ 项两两相关的绝对值至少为 $1-\epsilon$，最后一项与它们的相关只需满足整体半正定。取 $p_i=2\Phi(-|Z_i|)$。草稿给出同一个 $\epsilon>0$ 的存在性，使得对所有 $n\ge2$ 和 $0<\alpha\le0.05$ 有

$$
     \Pr\{\exists k:\ p_{(k)}\le k\alpha/n\}\le\alpha .
$$

The last test has weight $1/n$, which tends to zero. It can also be replaced by a second group of any size with the same internal correlation condition. More generally, [Note 1131](1131-two-to-zero.md) allows arbitrary positive weights summing to one and replaces $0.05$ by any fixed upper level below one. The required $\epsilon$ may depend on that upper level. No numerical value has been derived.\
最后一项的权重为 $1/n$，可以趋于零。它还可以换成任意多项组成的第二组，满足相同的组内相关条件。[第 1131 篇](1131-two-to-zero.md)允许合计为 1 的任意正权重，并且可把 $0.05$ 换成任意预先固定的小于 1 的水平上限。所需 $\epsilon$ 可以依赖该上限，具体数值未知。

| Result / 结论 | Total group weights / 组权重 | Range of levels / 水平范围 |
| --- | --- | --- |
| [1121](../1116-1122/1121-all-group-levels.md) | Both at least a fixed positive constant / 两者有固定正下限 | $0<\alpha<1$ |
| [1131](1131-two-to-zero.md) | Arbitrary / 任意 | $0<\alpha\le\alpha_+<1$ for fixed $\alpha_+$ / 固定上限 |

A uniform result for two groups over all weights and levels still requires the simultaneous limit of one group weight tending to zero and the level tending to one.\
两组情形若要同时放开权重和全部显著性水平，还需处理小组权重趋零、水平同时趋近 1 的情形。

## Proof route / 证明路径

1. [1123](1123-strip-paths.md) couples truncated Gaussian quantiles after a single coordinate is restricted to a central interval. This preserves monotone paths for same-sign success within the smaller group.\
   限制一个坐标落在中心区间后，用同一分位数耦合截断正态分布，使小组内同号成功的路径保持单调。
2. For levels in a compact subinterval of $(0,1)$, [1124](1124-light-reduction.md) separates success by the smaller group from joint success. [1125](1125-light-window.md) integrates over the narrow transition interval. [1126](1126-two-free-weights.md) compares the resulting error to the available margin.\
   水平位于 $(0,1)$ 的紧子区间时，先分离小组单独成功和两组共同成功，再对过渡区积分，最后将得到的误差与余量比较。
3. As the level tends to zero, [1127](1127-paired-shift.md) pairs opposite residuals to estimate how much the larger group moves the threshold. [1128](1128-tail-window.md) and [1129](1129-separated-thresholds.md) use this estimate when the two thresholds are well separated. [1130](1130-close-thresholds.md) treats ratios tending to one.\
   水平趋零时，把大组的两组相反残差配对，估计门槛移动的平均幅度。两组单独成功的门槛比值远离 1 时使用这一估计，比值趋近 1 时另作比较。

## Checks / 核验

In statistics/gaussian-simes, use Python 3.10 or later and Z3 on the executable path.\
在 statistics/gaussian-simes 目录使用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --light-groups
~~~

[24 polynomial implications / 24 条多项式推论](../light-groups.smt2) · [Output / 输出](../results/light-groups-checks.txt) · [Integer and rational grids / 整数与有理数网格](../checks/check_light_groups.py) · [Grid results / 网格结果](../results/light-groups-grid.txt)

The finite tests cover signed subset selection, interval lengths and paired residuals. They check selected steps and examples. The probability arguments and limiting estimates still need independent review. The general conjecture remains unresolved in this project. No priority claim is made.\
有限检查覆盖同号子集选择、区间长度和相反残差配对，仅核对部分步骤和样例。概率论证与极限估计仍待独立复核，本项目尚未解决一般猜想，不主张学术优先权。
