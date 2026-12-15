# 1003　A quantitative bound for graphs of bounded degree / 最大度有界时的定量下界

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Equal weights / 等权](1001-bounded-degree.md) · [Weighted version / 加权](1002-weighted-degree.md) · [Checks / 程序](../checks/check_graph_expansion.py) · [Output / 记录](../results/graph-expansion-checks.txt)

Join two tests by an edge if their Gaussian coordinates have nonzero correlation. Fix an upper bound $d$ on the number of neighbors per vertex. The graph can be connected, the correlation matrix can be singular, and signs are unrestricted.\
两个高斯坐标的相关非零时，就在两项检验之间连一条边。固定每个顶点的邻居数上限 $d$。整张图可以连通，相关矩阵可以奇异，相关的符号不受限制。

Let $F$ denote the two-sided Gaussian Simes rejection probability for equal weights. Put $t=\alpha/m,\ a=\Phi^{-1}(1-t/2)$ and\
令 $F$ 为等权双侧高斯 Simes 检验的拒绝概率。取 $t=\alpha/m,\ a=\Phi^{-1}(1-t/2)$，记

$$
               V=\sum_{i<j}\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
$$

For any fixed $0<b<1,\ 0<\kappa<2$, [1001](1001-bounded-degree.md) gives a positive $\tau(d,b,\kappa)$ such that\
对固定的 $0<b<1,\ 0<\kappa<2$，[1001](1001-bounded-degree.md) 给出一个正数 $\tau(d,b,\kappa)$，使

$$
           0<\alpha\le b,\quad t\le\tau
                        \quad\Longrightarrow\quad
                 \alpha-F\ge \kappa\,t^2a^2 V .
$$

When $\alpha\to0$, the infimum of $(\alpha-F)/(t^2a^2V)$ over these graphs with $V>0$ tends to $4\log2$ for every fixed $d\ge1$. [1002](1002-weighted-degree.md) includes the matching two-test example and an extension to positive weights with bounded ratio. The proof gives no numerical value for $\tau$. The general conjecture remains unresolved.\
在 $\alpha\to0$ 时，对每个固定 $d\ge1$，上述图中 $V>0$ 的系统的 $(\alpha-F)/(t^2a^2V)$ 下确界趋于 $4\log2$。[1002](1002-weighted-degree.md) 给出了匹配的两项例子，并允许正权重的最大最小比有界。证明未给出 $\tau$ 的具体数值。一般猜想仍未解决。

## What this adds / 与早先结果的关系

[Note 300](../297-300/300-row-tradeoff.md) already covers the qualitative equal-weight conclusion for large systems and permits denser graphs. These notes give a different proof, a quantitative margin, and a sharp small-level constant under the degree restriction.\
[第 300 篇](../297-300/300-row-tradeoff.md)已包含大样本等权的定性结论，还允许更稠密的图。这一组笔记在最大度受限时给出另一条证明、明确的余量下界和最优的小水平渐近系数。

| Step / 步骤 | Argument / 论证 |
| --- | --- |
| [996](996-graph-expansion.md) | Expand the shares over connected sets / 按连通集展开份额 |
| [997](997-graph-moments.md) | Delete closed neighborhoods to control moments / 删除闭邻域控制高阶矩 |
| [998](998-graph-remainder.md) | Retain the small factors near independence and near exact duplication / 接近独立或完全复制时，保留余项中的小因子 |
| [999](999-graph-partition.md) | Isolate the groups containing an intermediate angle / 分出带有中间尺度夹角的单元 |
| [1000](1000-graph-local.md) | Charge higher differences to pairs and compare representatives / 以二项余量控制高阶差分和代表替换误差 |
| [1001](1001-bounded-degree.md) · [1002](1002-weighted-degree.md) | Combine the bounds and handle unequal weights / 汇总并处理不等权 |

The local estimates use the [pair calculation](../983-990/984-pair-constant.md), [rotation estimate](../983-990/988-merging-directions.md), [ray integral](../991-995/992-limit-shares.md), [separated directions](../991-995/993-variable-pairs.md) and [merging comparison](../991-995/994-large-systems.md).\
局部估计用到[二项计算](../983-990/984-pair-constant.md)、[旋转估计](../983-990/988-merging-directions.md)、[射线积分](../991-995/992-limit-shares.md)、[分离方向](../991-995/993-variable-pairs.md)及[合并比较](../991-995/994-large-systems.md)。

## Finite checks / 有限核验

The [script](../checks/check_graph_expansion.py) uses integer arithmetic on all 1,024 labeled simple graphs on five vertices with four cutoffs and two exploration orders. It also checks 31,104 rank and graph configurations and 50,421 weighted replacements. These are tests of algebra and selection rules. The probability and limit arguments need separate review.\
[程序](../checks/check_graph_expansion.py)在五个顶点的全部 1024 张带标号简单图上，使用四种截断大小和两种探索顺序做整数核验。另检查 31104 种排序与图的配置，以及 50421 次带权替换。这些计算检查代数和入选规则，概率与极限论证仍须单独复核。

带权替换例子用五个整数质量 $(2,5,3,4,7)$，每项取七种 p 值编号。任选前三项之一，换成下一项的值，第三项换成第一项。程序核对强制选入的最大总质量是否能用后两项及前三项某个子集的质量得到，并对比替换前后最大成功集的变化与该门槛的跨越。
