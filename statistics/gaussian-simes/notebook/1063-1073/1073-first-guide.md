# 1073　Bounds independent of the number of Gaussian tests / 不限制高斯检验项数的界

2026-12-15 · Computer-assisted proof drafts, independent review pending / 计算机辅助证明草稿，待独立复核

[Main table / 主表](1067-first-level-table.md) · [Integer check / 整数复算](1068-integer-row.md) · [Arbitrary exceptions / 任意例外](1069-row-exceptions.md) · [Small correlations / 较小相关](1071-separated-rows.md)

## What the drafts cover / 适用范围

Let $Z$ have standard Gaussian marginals and a joint Gaussian distribution. The weights $w_i>0$ sum to one. Write $p_i=2\Phi(-|Z_i|)$. Reject if some nonempty set has every p-value at most $\alpha$ times its total weight. For equal weights this is the usual Simes event. Under each condition below the draft bounds its probability by $\alpha$ for **every finite number of tests**, with equality exactly when all p-values coincide almost surely.

设 $Z$ 为联合高斯向量，每项边际为标准正态。权重为正且总和为 1。若有一个非空子集，其中每个双侧 p 值都不超过 $\alpha$ 乘该子集总权重，则拒绝。等权时即通常的 Simes 规则。在下列任一条件下，草稿对**任意有限项数**给出拒绝概率至多为 $\alpha$ 的结论，等号恰在所有 p 值几乎必然相同时成立。相关矩阵可以奇异。

| Levels / 显著性水平 | Sufficient condition / 充分条件 |
| --- | --- |
| $0<\alpha\le0.05$ | Every pair has absolute correlation at least 0.48. [Seventeen choices of lower bound and level cap](1067-first-level-table.md) include 0.55 at 12% and 0.80 at 50%. / 每一对相关绝对值至少为 0.48。[十七组参数](1067-first-level-table.md)还包括下限 0.55 对应 12%、下限 0.80 对应 50%。 |
| $0<\alpha\le0.05$ | In each row the total weight of entries with absolute correlation below 0.70 is at most one millionth. Those entries [can include zeros](1069-row-exceptions.md). / 每行中相关绝对值低于 0.70 的标签总权重至多为百万分之一，这些相关系数[可以为零](1069-row-exceptions.md)。 |
| $0<\alpha\le0.05$ | In each row all absolute correlations are at least 0.70 except for a total weight at most 1%, and each exception has absolute correlation at most 0.001. See [seven choices](1071-separated-rows.md). / 每行至多有 1% 的权重例外。例外的相关绝对值至多为 0.001，其余至少为 0.70。见[七组参数](1071-separated-rows.md)。 |

For example, with 100 equally weighted tests, two coordinates may be independent while each of the other 98 is correlated with both. The exact construction in [Note 1071](1071-separated-rows.md) meets the last condition. The argument uses no simulation. The conditions are sufficient and have not been proved optimal. The general problem is still open in this project.

例如，100 项等权检验中有两项彼此独立，另外 98 项都可以同时依赖这两项。[第 1071 篇](1071-separated-rows.md)给出满足最后一行的正定构造。证明不依赖模拟。表中条件是充分条件，没有证明为最优条件。一般情形仍未解决。

## Where the estimates come from / 如何得到这些界

Fix one coordinate and follow the other coordinates as its absolute value increases. After suitable sign changes, the positive crossings persist. The actual two-sided rule can admit the coordinate earlier. [Note 1063](1063-first-level.md) controls this extra contribution by recording the first position at which each threshold is used. It does not assume that the selected set in the two-sided rule grows monotonically.

固定一个坐标，观察其绝对值上升时其他坐标的变化。调整符号后，正向过线会保持，实际的双侧规则却可能提前接纳本项。[1063](1063-first-level.md) 按每个门槛首次起作用的位置估计这笔额外份额，不要求双侧入选集合单调扩大。

[Gaussian expansion](1064-entry-spread.md) controls the spread of the first positive entry time. [A bound for each member](1065-entry-prices.md) handles a moderate median. [Scaling](1066-entry-range.md) compares these bounds with the extra contribution over the entire level interval. [Notes 1069–1070](1070-exception-costs.md) combine rows when some entries are unrestricted. [Notes 1071–1072](1072-separated-costs.md) treat nearly uncorrelated entries by estimating the two tails separately.

[高斯测度的扩张](1064-entry-spread.md)控制初次正向入选时刻的波动。[逐项下界](1065-entry-prices.md)处理中位数适中的情形。[尺度比较](1066-entry-range.md)把余量和额外份额放在整个水平区间内比较。[1069 至 1070](1070-exception-costs.md) 允许部分相关任取，并按行合计。[1071 至 1072](1072-separated-costs.md) 分开估计两侧尾部，处理接近不相关的项。

## Checks / 复算

In statistics/gaussian-simes, use Python 3.10 or later with python-flint 0.9.0 and assertions enabled. The second command checks just the 0.48 row with the Python standard library.\
在 statistics/gaussian-simes 目录使用 Python 3.10 或以上和 python-flint 0.9.0，保持断言开启。第二条命令仅使用标准库，单独核验 0.48 这一行。

~~~sh
python3 -B replay.py --first-level
python3 -I -B notebook/checks/check_first_integer.py
~~~

| Program / 程序 | Output / 输出 |
| --- | --- |
| [Main table / 主表](../checks/check_first_level.py) | [Interval bounds / 区间界](../results/first-level-checks.txt) |
| [Standard library / 标准库](../checks/check_first_integer.py) | [Integer bounds / 整数界](../results/first-integer-checks.txt) |
| [Arbitrary entries / 部分项任取](../checks/check_sparse_exceptions.py) | [Two grids / 两套网格](../results/sparse-exceptions-checks.txt) |
| [Separated ranges / 两段相关范围](../checks/check_row_gaps.py) | [Seven bounds / 七组界](../results/row-gaps-checks.txt) |

These programs check finite inequalities. The analytic reductions still require independent scrutiny. No claim of priority is made.\
程序核验有限不等式。解析归约仍待独立复核，不主张学术优先权。
