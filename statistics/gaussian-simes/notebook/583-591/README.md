# 583–591 · When projection changes the decision / 投影何时改变决定

[English proof](proof.md) · [中文定理](590-all-triangle-free.md) · [条件推论](591-high-alternative.md) · [Reproduction / 复算](../../REPRODUCE.md)

**Geometric result.** Draw an edge for each pair of nonzero correlation. Take distinct Gaussian directions with equal weights. If the graph has an edge and no triangles, there is a coordinate such that conditioning it to be zero and then standardizing the remaining projections changes acceptance to rejection with positive probability. The remaining thresholds are $k/m$. The same conclusion holds for any nonempty graph of maximum degree at most three.\
**几何结果。** 将相关系数非零的两个检验连边。取不同方向、等权的双侧高斯检验。若图有边且没有三角形，就能选出一项，固定它为零后，将其余投影标准化会以正概率把接受变成拒绝。剩余门槛固定为 $k/m$。有边且最大度不超过三的图也有这个结论。

**Conditional consequence.** Suppose the Simes inequality holds for arbitrary correlation matrices at the two lower counts $n=m-1,m-2$, each at the single level $n/m$. Then the full $m$-test inequality holds near level one for triangle-free graphs and a neighbourhood of them. This uses no classification of equality in the lower-dimensional problems. The general conjecture remains open here.\
**条件推论。** 若 $n=m-1,m-2$ 项在各自的单一水平 $n/m$ 对任意相关矩阵满足 Simes 不等式，则靠近 1 时，没有三角形的图及其一个邻域内成立完整的 $m$ 项不等式。此处无须低维等号分类。低维假设尚未全部证明，一般猜想仍未解决。

In a [four-test example](proof.md) the conditional decision changes with probability about 9.77%. [Note 583](583-projection-equality.md) gives the calculation.\
[四项检验的例子](583-projection-equality.md)给出了具体数值。固定其中一项为零，标准化前后约有 9.77% 的概率作出不同决定。

| Notes / 笔记 | Topic / 内容 |
| --- | --- |
| [583](583-projection-equality.md) · [584](584-missing-directions.md) | Equality and rank constraints / 投影等号与秩的限制 |
| [585](585-projection-alternative.md) · [586](586-forced-singletons.md) | Moving along a segment and testing singletons / 线段单调性与单项比较 |
| [587](587-triangle-free.md) | Orthogonal neighbours for large counts / 大规模时的正交邻点 |
| [588](588-three-neighbours.md) · [589](589-cubic-projection.md) | At most three neighbours / 最多三个邻点 |
| [590](590-all-triangle-free.md) | All triangle-free graphs / 所有无三角形图 |
| [591](591-high-alternative.md) | Reduction and restrictions on possible counterexamples / 降维与反例的必要条件 |

From the [project directory](../../) with Python 3.10+ and python-flint 0.9.0, keep assertions enabled and run the following command.\
在[项目目录](../../)下用 Python 3.10 或以上版本和 python-flint 0.9.0 运行，保留断言。

~~~sh
python3 -B replay.py --projection-graph
~~~

[Arb output](../results/projection-graph-checks.txt) · [Integer interval output](../results/projection-graph-audit.txt) · Computer-assisted proof draft awaiting independent review.\
[Arb 输出](../results/projection-graph-checks.txt) · [整数区间输出](../results/projection-graph-audit.txt) · 计算机辅助证明草稿，待独立复核。
