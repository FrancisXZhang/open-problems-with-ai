# 1195　三个独立检验加任意第四项 / Three independent tests and any fourth direction

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般问题尚未解决。\
Computer-assisted drafts awaiting independent review. The general problem remains open here.

[四项结论 / Main result](1192-four-star.md) · [微弱相关 / Weak correlations](1193-weak-leaves.md) · [核查范围 / Checks](1194-star-review.md)

## 结论 / Result

设 $X_1,X_2,X_3,N$ 相互独立，均为标准正态。任取实系数满足
$$
     Y=r_1 X_1+r_2 X_2+r_3 X_3+\tau N,\qquad
                     r_1^2+r_2^2+r_3^2+\tau^2=1.
$$
对 $X_1,X_2,X_3,Y$ 取双侧高斯 p 值 $2\Phi(-|Z|)$。新草稿对所有 $0<\alpha<1$ 得到
$$
                 \Pr\{\exists k\le4:\ p_{(k)}\le k\alpha/4\}\le\alpha.
$$
允许 $\tau=0$，例如第四项可以完全由前三项决定，且三个系数可以相差很大。仅在四项独立，或第四项完全复制某一项（含反号）时取等号。此前[第 1183 篇](../1178-1187/1183-sum-four.md)处理靠近标准化和的四个方向，这里去掉了对第四项方向的限制。

Let $X_1,X_2,X_3,N$ be independent standard normals. Take any real coefficients satisfying the formula above. The draft gives the inequality for the two-sided Gaussian p-values of $X_1,X_2,X_3,Y$ at every level in $(0,1)$. It includes $\tau=0$ and unequal coefficients. Equality requires independence or an exact copy up to sign, and both give equality. [Note 1183](../1178-1187/1183-sum-four.md) treated a neighborhood of a standardized sum. With independent original tests the fourth direction is now unrestricted.

[1193](1193-weak-leaves.md) 还证明，只要其中三项的三对相关绝对值都不超过 $10^{-10}$，第四项仍可任意相关。常数取值保守。该篇最后把结论推广至四个组内高度集中的组，允许任意有限项数，组内门槛未量化。

[Note 1193](1193-weak-leaves.md) also permits the three pairwise absolute correlations within a triple to be at most $10^{-10}$. This is a conservative sufficient bound. Its last section treats four concentrated groups of arbitrary finite sizes, with an unspecified within-group tolerance.

## 证明路线 / Proof

| 范围 / Range | 方法 / Method |
| --- | --- |
| $0<\alpha\le0.05$ 或 / or $0.9999\le\alpha<1$ | [1060](../1046-1062/1060-four-low.md) · [580](../577-582/580-four-high.md)　已有四项任意相关的端点草稿 / Earlier endpoint drafts for arbitrary four-test correlations |
| 中段，相关平方和适当小于 1 / Middle levels, sum of squared correlations bounded away from one | [1188](1188-star-series.md)　用 Hermite 展开和 Bernstein 系数的次数提升控制部分和 / Hermite expansion and degree elevation of Bernstein coefficients |
| 中段，相关平方和可达 1 且最大单项平方至多 0.985 / Middle levels, sum up to one and individual squares at most 0.985 | [1189](1189-star-jump.md) · [1190](1190-star-certificate.md)　沿最大相关边积分，2,707 个水平区间 / Integrate along the strongest edge, with 2,707 level intervals |
| 中段，某一项的相关平方大于 0.985 / Middle levels, one squared correlation above 0.985 | [1191](1191-star-merging.md)　合并一对方向，验证两个占双份的模型 / Merge a pair and check both models with a repeated coordinate |

在 statistics/gaussian-simes 目录运行下列命令。程序要求 Python 3.10 或更新、python-flint 0.9.0 和支持有符号 128 位整数的 GNU C++17 编译器。\
Run from statistics/gaussian-simes with Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers.

~~~sh
python3 -B replay.py --star-series
~~~

[核查说明](1194-star-review.md)区分了完整的区间覆盖与有限交叉检查。尚未形式化。即使只看四项，也还缺少一般相关矩阵在 $0.05<\alpha<0.9999$ 上的统一证明。

[Verification notes](1194-star-review.md) distinguish the interval covers from the smaller cross-checks. There is no formal verification. Even for four tests a uniform argument for arbitrary correlation matrices at $0.05<\alpha<0.9999$ remains missing.
