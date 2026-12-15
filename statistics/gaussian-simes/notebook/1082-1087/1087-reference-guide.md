# 1087　Any number of groups and tests per group / 组数和组内项数都可任意大

2026-12-15 · Computer-assisted proof drafts, independent review pending / 计算机辅助证明草稿，待独立复核

[Main theorem / 主结论](1086-unbounded-groups.md) · [31 finite bounds / 31 组有限参数](1084-weight-table.md) · [Check / 核验程序](../checks/check_coherent_groups.py) · [Log / 记录](../results/coherent-groups-checks.txt)

## What is covered / 适用范围

Consider any finite jointly Gaussian vector with standard normal marginals. Split the tests into $k$ mutually independent groups. Set $p_i=2\Phi(-|Z_i|)$, give the tests positive weights summing to one, and write $g_D$ for the sum of weights in group $D$. Reject if some nonempty subset has every p-value at most $\alpha$ times its total weight. Equal weights give the usual Simes test.\
取任意有限个联合标准高斯边际，分成 $k$ 个相互独立的组。设 $p_i=2\Phi(-|Z_i|)$，各检验权重为正且合计 1，$g_D$ 为第 $D$ 组权重之和。若存在一个非空子集，其中所有 p 值均不超过 $\alpha$ 乘子集总权重，则拒绝。等权时即通常的 Simes 检验。

At **every** $0<\alpha\le0.05$, each row gives a sufficient condition for rejection probability at most $\alpha$. All correlation bounds apply only within a group.\
对**所有** $0<\alpha\le0.05$，下表每行各给出一组充分条件，使拒绝概率至多为 $\alpha$。相关条件只针对组内各对。

| Minimum absolute correlation / 相关绝对值下限 | Required group weights / 每组总权重 |
| ---: | --- |
| 0.87 | $1/(1.3 k)\le g_D\le 1.3/k$ |
| 0.90 | $1/(14 k)\le g_D\le 14/k$ |
| 0.90 | $k^{-2}\le g_D\le k^{-7/10}$ |

There is no upper bound on the number of groups, their ranks or the number of tests in a group. Individual weights may be arbitrarily small. Equality holds exactly when each group has rank one. The general conjecture remains unresolved here.\
组数、每组的秩和项数都没有上限，单项权重可任意小。各组秩均为 1 时取等号，其他情况严格。一般猜想仍未解决。

For example, take any number of equally sized groups with equal test weights. Absolute correlations of at least 0.87 within each group suffice. The groups can have different covariance matrices, including singular matrices. With unequal test weights the same result applies to groups of different sizes if their total weights agree.\
例如，任取多个等大组，各检验等权。只要组间独立、同组相关绝对值均至少为 0.87 即可，各组协方差矩阵可以不同，也允许奇异。不等权时，各组大小可以不同，只需每组总权重相同，就能用同一结论。

## How the estimates fit together / 估计如何衔接

1. [Move one coordinate per group](1082-reference-shift.md). Orient each group to make its correlations positive. A successful subset may contain both signs in a group. The proof removes members opposing a reference coordinate and moves that coordinate to recover the lost weight.\
   [每组只移动一个参考坐标](1082-reference-shift.md)。把组内相关调成正值后，成功集仍可能在同一组里用到两种符号。移去与参考项反向的成员，再移动参考坐标补偿损失的权重。
2. [Bound the margin](1083-coherent-margin.md) for rejection using a single sign in each group. This step leads to [31 sufficient conditions](1084-weight-table.md) when the group count and minimum group weight are prescribed.\
   [估计每组只用一个符号时的余量](1083-coherent-margin.md)，在给定组数和最小组权重的条件下得到 [31 组参数](1084-weight-table.md)。
3. [Split by the weight of the successful set](1085-local-shift.md). Independence makes unusually large selected weights unlikely. The improved bound compensates for the growing number of coordinates being moved. [The final comparison](1086-unbounded-groups.md) also accounts for shrinking group weights.\
   [按成功集权重分段](1085-local-shift.md)。组间独立使入选权重过大的概率受到控制，抵消了要移动的坐标数增加带来的损失。[最后的比较](1086-unbounded-groups.md)也处理了组权重变小的情形。

## Verification / 核验

From statistics/gaussian-simes, use Python 3.10 or later with python-flint 0.9.0 and assertions enabled.\
在 statistics/gaussian-simes 目录运行，使用 Python 3.10 或以上和 python-flint 0.9.0，保持断言开启。

~~~sh
python3 -B replay.py --reference-shift
~~~

The code checks numerical bounds and compares the tables with the output. The reductions for arbitrary dimensions still need independent mathematical review. No claim of priority is made.\
程序核验数值界并比对表格。任意维数的解析归约仍需独立数学复核，不主张学术优先权。
