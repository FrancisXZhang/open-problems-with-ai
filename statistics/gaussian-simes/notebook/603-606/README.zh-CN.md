[English](README.md)　|　**中文**

# 603–606 · 一列与一般猜想等价的稀疏矩阵族

[中文定理](606-sparse-diagonal.md) · [复算](../../REPRODUCE.zh-CN.md) · [课题](../../README.zh-CN.md)

记原检验的拒绝概率为 $F_{m,R}(\alpha)$，令 $B=(1-F_{m,R}(\alpha))/(1-\alpha)$。猜想要求每张有限表都有 $B\ge1$。本组草稿把完整问题归约到一条渐近下界。

在 $n=\lceil(\log_2 m)^{1/4}\rceil$、$\alpha_m=1-n/\lceil\sqrt m\rceil$ 时，[第 606 篇](606-sparse-diagonal.md)给出有限个正定矩阵，每张仅有 $O(m\log m)$ 个非零非对角元。这个矩阵族中 $B$ 的最小值，趋于任意有限维、任意相关、任意水平的总下确界。**这里仍未证明该极限等于 1。**

| 笔记 | 内容 |
| --- | --- |
| [603](603-random-mapping.md) | 独立新增项的随机映射 |
| [604](604-rooted-forest.md) | 无环条件下的分布与协方差 |
| [605](605-level-transfer.md) | 提高水平与加入独立噪声 |
| [606](606-sparse-diagonal.md) | 具体矩阵族与等价渐近问题 |

在[课题目录](../../README.zh-CN.md)中使用 Python 3.10 或以上版本，保留断言。

~~~sh
python3 -B replay.py --forest
~~~

[小网格精确核对](../checks/audit_random_forest.py) · [输出记录](../results/random-forest-audit.txt) · 解析证明草稿，待独立复核。
