# 1061　四项低水平结论的复核路径

2026-12-15。对应 [1060](1060-four-low.md)。本文将数学归约、有限算术、程序交叉检查分开。它们出自同一项研究，仍需外部独立审查。

## 1　分析部分的依赖关系

* [1046](1046-four-boundary.md) 的起点是 [79](../051-100/79-boundary-shares.md) 的最大集份额公式。带质量形式只用 [790 第 1 节](../788-797/790-weighted-boundary.md) 中条件高斯密度随给定坐标平移的推导，对正定阵无额外结构要求。密度下界用 [962 第 1、2 节](../961-967/962-paired-density.md) 的修订版。[1059](1059-four-weighted.md) 在相关绝对值大于一半的部分给出所需的额外比较。
* 弱相关一侧先用 [1047](1047-four-small.md) 的偶函数平移界，再用 [1048](1048-four-triangles.md) 的三角形分配。不同三角形对同一条边须采用相同的正项积分起点。若使用各自有利的起点，拆开的负项可能失去控制。
* [1049](1049-member-perimeter.md) 是任意项数的边界分配式。[1050](1050-four-strong.md) 处理每一对都足够强的情况。[1052 第 1 节](1052-four-core.md) 的强边常数用于 [1054](1054-relative-perimeter.md) 至 [1056](1056-three-crossing.md)。其中 1054 在条带内使用三项之差的最小值，负面额外分配只发生在第三档，积分为 $\log(4/3)$。这和全空间的 $\log(7/6)$ 必须分开。1052 第 2、3 节的更强特例可略过。
* [1057](1057-four-merging.md) 先证明两项和三项的合并规则。然后只使用三项合并和行下界，得到强三角形定理。合并后的两方向严格性由 [577 第 3 节](../577-582/577-discrete-merge.md) 的二元比较给出。
* [1051](1051-maximum-edge.md) 与 [1058](1058-four-close.md) 的参考边无需支配不共端点的那条边。两个方向取平均时，两个额外标签必须使用同一组非负积分权重。容许不同的权重会破坏求和的下界。
* [1059](1059-four-weighted.md) 用已经证明的强三角形定理、参考边定理和二方向结论处理重合项。至此才可以在 [1060](1060-four-low.md) 中合并两项至三方向。各处奇异极限均使用固定水平、连续的边际，只有严格正的统一余量或另外的分析才能给出极限的严格性。

## 2　程序与日志

使用 Python 3.10 或以上、python-flint 0.9.0，保持断言开启。在公开仓库的 statistics/gaussian-simes 目录运行以下命令。

~~~sh
python3 -B replay.py --four-low
~~~

| 核验项目 | 程序 | 日志 |
| --- | --- | --- |
| 门槛切换、平移及三角形 | [triangles](../checks/check_four_triangles.py) | [输出](../results/four-triangles-checks.txt) |
| 全空间周长下界 | [surface](../checks/check_four_surface.py) | [输出](../results/four-surface-checks.txt) |
| 双方向积分和负项 | [maximum](../checks/check_four_maximum.py) | [输出](../results/four-maximum-checks.txt) |
| 强边和第四项的额外分配 | [core](../checks/check_four_core.py) | [输出](../results/four-core-checks.txt) |
| 条带、负面分配和两次过线 | [slab](../checks/check_four_slab.py) | [输出](../results/four-slab-checks.txt) |
| 参考边趋近完全相关 | [close](../checks/check_four_close.py) | [输出](../results/four-close-checks.txt) |
| 三项的质量为 $2t,t,t$ | [weighted](../checks/check_four_weighted.py) | [输出](../results/four-weighted-checks.txt) |
| 直接算正态尾概率及合并常数 | [direct](../checks/check_four_direct.py) | [输出](../results/four-direct-checks.txt) |

八份程序中有共用模块，单独运行时请保留同一目录的其他源文件。复算比较输出文本。旧的密度下界还可用 [check_full_cube.py](../checks/check_full_cube.py) 复算其中的标量常数。无须用任何模拟样本。

## 3　双方向估计的第二种实现

[1053](1053-four-audit.md) 使用整数正态尾表。另写的 direct 程序不调用其他七份，在 104 位二进制精度下用 Arb 直接包围每个正态尾概率。两种实现共用同一个数学归约。交叉检查覆盖完整参数域，但二者可能同时受同一解析错误的影响。

1. 对 [1051 式 (1)](1051-maximum-edge.md) 中的 $L$，把 $[0,0.85]$ 划分成 680 段。$p$ 等分成 132 段。指数仍用 $r$ 左端点与 $p$ 右端点，速度用 $r$ 右端点。乘子 $\min(k,1/p)-1$ 的积分改用零起点原函数，$x\le1/k$ 时为 $(k-1)x$，其余为 $1+\log(kx)-x$。各段取上界。$r\ge0.85$ 仍用解析尾界。
2. 对 $0.5\le h\le0.95$ 用 160 段 $p$ 积分和 1053 的截断规则。每次以有理数区间划分两条旁边。直接使用同一小段公共权重的实数公式，保留双向括号的符号。只排除不可能满足排序的矩形和条件方差上界非正的矩形。$h$ 需要细分时整段重做。通过 91 个 $h$ 区间、2408 个终止矩形，$h$ 区间长度精确和为 $9/20$。
3. 对 $h\ge0.95$ 使用 [1058](1058-four-close.md) 的换元。标准差分界为 $0,0.096,0.193,0.255,0.313$，$y$ 等分为 121 段。四段的终止矩形数为 53、29、21、26。正态上尾的自变量分子非负时用标准差上界，负时用下界。若无法确认分母下界严格为正，可用 1。

两个范围内的每个有效终止矩形都要求分给一个标签的积分减去其两条旁边的负项上界后严格大于 $0.18$。这是充分条件的逐盒比较。终止矩形数包含排除掉的区域，仅用来复现分支。

程序检查不涉及任何文献优先权判断。证明中的集合包含、积分变换、符号选择和边界逼近仍需逐条审阅。
