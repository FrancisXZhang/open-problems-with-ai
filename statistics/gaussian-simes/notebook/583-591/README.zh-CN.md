[English](README.md)　|　**中文**

# 583–591 · 投影何时改变决定

[中文定理](590-all-triangle-free.md) · [条件推论](591-high-alternative.md) · [复算](../../REPRODUCE.zh-CN.md)

**几何结果。** 将相关系数非零的两个检验连边。取不同方向、等权的双侧高斯检验。若图有边且没有三角形，就能选出一项，固定它为零后，将其余投影标准化会以正概率把接受变成拒绝。剩余门槛固定为 $k/m$。有边且最大度不超过三的图也有这个结论。

**条件推论。** 若 $n=m-1,m-2$ 项在各自的单一水平 $n/m$ 对任意相关矩阵满足 Simes 不等式，则靠近 1 时，没有三角形的图及其一个邻域内成立完整的 $m$ 项不等式。此处无须低维等号分类。低维假设尚未全部证明，一般猜想仍未解决。

[四项检验的例子](583-projection-equality.md)给出了具体数值。固定其中一项为零，标准化前后约有 9.77% 的概率作出不同决定。

| 笔记 | 内容 |
| --- | --- |
| [583](583-projection-equality.md) · [584](584-missing-directions.md) | 投影等号与秩的限制 |
| [585](585-projection-alternative.md) · [586](586-forced-singletons.md) | 线段单调性与单项比较 |
| [587](587-triangle-free.md) | 大规模时的正交邻点 |
| [588](588-three-neighbours.md) · [589](589-cubic-projection.md) | 最多三个邻点 |
| [590](590-all-triangle-free.md) | 所有无三角形图 |
| [591](591-high-alternative.md) | 降维与反例的必要条件 |

在[项目目录](../../README.zh-CN.md)下用 Python 3.10 或以上版本和 python-flint 0.9.0 运行，保留断言。

~~~sh
python3 -B replay.py --projection-graph
~~~

[Arb 输出](../results/projection-graph-checks.txt) · [整数区间输出](../results/projection-graph-audit.txt) · 计算机辅助证明草稿，待独立复核。
