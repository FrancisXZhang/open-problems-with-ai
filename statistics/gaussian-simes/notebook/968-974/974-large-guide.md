# 974　Gaussian triples up to 0.995 / 高斯三元组的相关绝对值可至 0.995

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Result and examples / 命题与例子](973-large-triples.md) · [Checks / 核验程序](../checks/check_large_triples.py) · [Output / 复算结果](../results/large-triples-checks.txt)

**Independent groups / 独立组**

For equally weighted tests with $0<\alpha\le0.05$, the draft proves the two-sided Gaussian Simes inequality for any finite number of independent triples. Within each triple the correlation matrix must be positive semidefinite, with each absolute correlation at most 0.995. The signs may vary. Singular triples, singletons and arbitrary pairs are allowed.\
等权、$0<\alpha\le0.05$ 时，草稿对任意有限个独立三元组给出双侧高斯 Simes 不等式。每组三元相关矩阵须半正定，各条相关绝对值至多 0.995。符号任意，允许奇异阵，另可加入独立的单项和任意二元组。

**Dependence between groups / 组间相关**

For systems made entirely of triples, [Note 973, Section 3](973-large-triples.md) gives a separate condition on the normalized operator norm between groups. It uses the piecewise parameter in that note.\
全部为三元组时，[第 973 篇第 3 节](973-large-triples.md)给出组间归一化算子范数的充分条件。检查时须用该篇分段定义的参数。

**Proof map / 证明路线**

[966](../961-967/966-full-cube.md) covers absolute correlations up to 0.5. For stronger correlations, [968](968-large-density.md) compares Gaussian densities directly and [969](969-large-loss.md) bounds possible losses. [970](970-large-pairing.md) pairs opposite directions of the most correlated pair. [971](971-large-positive.md) handles the remaining sign case. [972](972-large-checks.md) explains the interval calculations.\
[966](../961-967/966-full-cube.md) 覆盖相关绝对值至 0.5 的范围。更强相关下，[968](968-large-density.md) 直接比较高斯密度，[969](969-large-loss.md) 控制总损失。[970](970-large-pairing.md) 将最大相关边的两个方向配对。[971](971-large-positive.md) 处理其余符号情形。[972](972-large-checks.md) 解释区间核验。

The computations check finite inequalities. This project has no general proof or certified counterexample.\
计算核验有限不等式。本项目尚未得到一般证明或严格认证的反例。
