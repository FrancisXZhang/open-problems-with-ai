# 603–606 · A sparse sequence equivalent to the full conjecture / 一列与一般猜想等价的稀疏矩阵族

[English proof](proof.md) · [中文定理](606-sparse-diagonal.md) · [Reproduction / 复算](../../REPRODUCE.md) · [Project / 课题](../../)

Write $F_{m,R}(\alpha)$ for the rejection probability and $B=(1-F_{m,R}(\alpha))/(1-\alpha)$. The conjecture asks whether $B\ge1$ for every finite table. The draft reduces its full scope to one asymptotic lower bound.\
记原检验的拒绝概率为 $F_{m,R}(\alpha)$，令 $B=(1-F_{m,R}(\alpha))/(1-\alpha)$。猜想要求每张有限表都有 $B\ge1$。本组草稿把完整问题归约到一条渐近下界。

At $n=\lceil(\log_2 m)^{1/4}\rceil$ and $\alpha_m=1-n/\lceil\sqrt m\rceil$, [Note 606](606-sparse-diagonal.md) specifies a finite family of positive definite matrices with only $O(m\log m)$ nonzero off-diagonal entries. The minimum of $B$ over this family tends to its infimum over all finite dimensions, correlations and levels. **Whether that limit equals one remains open here.**\
在 $n=\lceil(\log_2 m)^{1/4}\rceil$、$\alpha_m=1-n/\lceil\sqrt m\rceil$ 时，[第 606 篇](606-sparse-diagonal.md)给出有限个正定矩阵，每张仅有 $O(m\log m)$ 个非零非对角元。这个矩阵族中 $B$ 的最小值，趋于任意有限维、任意相关、任意水平的总下确界。**这里仍未证明该极限等于 1。**

| Notes / 笔记 | Content / 内容 |
| --- | --- |
| [603](603-random-mapping.md) | Random mapping for independent additions / 独立新增项的随机映射 |
| [604](604-rooted-forest.md) | Conditional forest law and covariance / 无环条件下的分布与协方差 |
| [605](605-level-transfer.md) | Transfer to higher levels with independent noise / 提高水平与加入独立噪声 |
| [606](606-sparse-diagonal.md) | The explicit family and the equivalent asymptotic question / 具体矩阵族与等价渐近问题 |

From the [project directory](../../), use Python 3.10+ with assertions enabled.\
在[课题目录](../../)中使用 Python 3.10 或以上版本，保留断言。

~~~sh
python3 -B replay.py --forest
~~~

[Exact small-grid audit](../checks/audit_random_forest.py) · [Expected output](../results/random-forest-audit.txt) · Analytic proof draft pending independent review.\
[小网格精确核对](../checks/audit_random_forest.py) · [输出记录](../results/random-forest-audit.txt) · 解析证明草稿，待独立复核。
