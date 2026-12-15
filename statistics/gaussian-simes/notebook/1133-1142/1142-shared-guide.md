# 1142　Two concentrated groups at every weight and level / 两个集中组的任意权重与全部水平

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Main statement / 主要结论](1141-uniform-two-groups.md) · [Simultaneous limit / 同时极限](1140-both-limits.md) · [Exact finite tests / 有限精确检查](../checks/check_shared_strips.py)

## What changed / 这次推进了什么

Write the standardized Gaussian variables as projections of one standard Gaussian vector onto unit directions. Since the p-values are two-sided, a direction and its negative give the same test. The draft treats arbitrarily many directions near **two lines**. The two lines can have any angle.\
把各个标准正态变量表示成同一个标准高斯向量在不同单位方向上的投影。双侧 p 值不区分正向和反向。草稿处理的是任意多个方向靠近**两条直线**的情形。两条直线之间的夹角任意。

More precisely, [Note 1141](1141-uniform-two-groups.md) gives the existence of an absolute $\epsilon>0$. If the variables split into two groups and every within-group absolute correlation is at least $1-\epsilon$, the same condition works for every finite number of tests, any rank, arbitrary positive weights summing to one, and all $0<\alpha<1$.\
严格地说，[第 1141 篇](1141-uniform-two-groups.md)给出一个绝对常数 $\epsilon>0$ 的存在性。若变量分成两组，每组内部两两相关的绝对值至少为 $1-\epsilon$，则同一条件适用于任意有限项数、任意秩、合计为 1 的任意正权重和所有 $0<\alpha<1$。

For weights $w_i$ and two-sided p-values $p_i=2\Phi(-|Z_i|)$, the conclusion is\
用 $w_i$ 表示权重，$p_i=2\Phi(-|Z_i|)$ 表示双侧 p 值，结论为

$$
  \Pr\{\exists S\ne\varnothing:\ p_i\le \alpha\sum_{j\in S}w_j
                       \text{ for every }i\in S\}\le\alpha .
$$

[1121](../1116-1122/1121-all-group-levels.md) allowed the condition to depend on a minimum group weight. [1131](../1123-1132/1131-two-to-zero.md) allowed it to depend on a maximum level below one. The new step handles a group weight tending to zero while the level tends to one. For example, the same condition covers two equal-weight-per-test groups of sizes $1$ and $n-1$ at level $1-1/n^2$, for all $n\ge2$.\
[第 1121 篇](../1116-1122/1121-all-group-levels.md)允许组内条件依赖最小组权重。[第 1131 篇](../1123-1132/1131-two-to-zero.md)允许它依赖预先固定的小于 1 的水平上限。这一次处理一组权重趋零、水平同时趋于 1 的情形。例如 $n$ 项等权检验分成大小为 $1$ 和 $n-1$ 的两组，水平取 $1-1/n^2$，所有 $n\ge2$ 可共用一个组内条件。

The numerical size of $\epsilon$ is unknown. An arbitrary Gaussian correlation matrix need not have such a partition. This project has no proof or certified counterexample for the general conjecture.\
$\epsilon$ 的数值未知。一般高斯相关矩阵未必有这种分组。本项目尚未得到一般猜想的证明或认证反例。

## How to read the argument / 怎样阅读这组论证

* [1133](1133-first-failure.md) holds one member in a central interval. Immediately before the first failure of a family of threshold conditions, there is enough time to integrate an inverse weight. [1134](1134-central-paths.md) and [1135](1135-central-window.md) treat a smaller group alongside one representative.\
  固定一个成员始终落在中心区间。在一组门槛条件首次失效之前，有一段时间足以积分权重的倒数。随后处理一个代表与小组并存的情形。
* [1136](1136-shared-strips.md) divides the available probability between both groups. [1137](1137-high-cost.md) excludes higher thresholds. [1138](1138-shared-weights.md) gives the two time integrals. [1139](1139-shared-density.md) restores the Gaussian density. [1140](1140-both-limits.md) combines the bounds and handles the case without a concentrated core.\
  两组都可以有内部差异时，先决定同一批样本怎样分摊，再控制高门槛的代价，分别估计两组的时间积分并恢复高斯密度。最后合并各界，并处理找不到集中核心的情形。

## One exact diagnostic / 一个可手算的检查

Use linear thresholds $z(m)=3+m$ on $0\le t\le4$. In common units the small-group weights are $(1,1)$ and the other two weights used for the integral are $(1,3)$. Take the paths\
用线性门槛 $z(m)=3+m$，时间 $0\le t\le4$。以共同单位计，小组两项权重为 $(1,1)$，另两项用来分摊的权重为 $(1,3)$。取路径

$$
       0,\qquad 11/8-3t/8,\qquad -6+t,\qquad -15/4+t .
$$

Both small-group members stay within $(-3,3)$. For $m<2$ these two members suffice for the strict weight inequality in [1136](1136-shared-strips.md). For $2\le m\le t$ the last member is also inside the expanded interval, giving weight at least 5. The other group's active weight $P_A$ thus changes through $0,3,4$ at times $3/4$ and $3$, up to endpoints.\
小组两项始终在 $(-3,3)$ 内。对 $m<2$，这两项已足够保证 [1136](1136-shared-strips.md) 的严格权重条件。对 $2\le m\le t$，最后一项也落入扩大后的区间，权重至少为 5。另一组在原中心区间内的激活权重 $P_A$ 以 $3/4$ 和 $3$ 为分界，依次为 $0,3,4$，端点不影响积分。

$$
  \int_0^4\frac{dt}{2+P_A(t)}
      =\frac38+\frac9{20}+\frac16=\frac{119}{120}<1,\qquad
  \int_0^4\frac{dt}{2+\min(P_A(t),2)}
      =\frac38+\frac{13}{16}=\frac{19}{16}>1 .
$$

The first integral shows why unrestricted sharing can fail in the deterministic bound. The second uses the cap in the draft. This is a diagnostic for the proof technique only.\
第一个积分展示直接分摊为何可能达不到所需的确定性下界。第二个使用草稿中的截断规则。这个例子只检验论证方法，不构成高斯 Simes 猜想的反例。

## Checks / 核验

From statistics/gaussian-simes with Python 3.10 or later and Z3 on the executable path, run\
在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保可以直接运行 Z3。

~~~sh
python3 -B replay.py --shared-strips
~~~

[24 real-algebra queries / 24 条代数核验](../shared-strips.smt2) · [Output / 输出](../results/shared-strips-checks.txt) · [7,110 rational path cases / 7,110 条有理数路径](../checks/check_shared_strips.py) · [Output / 输出](../results/shared-strips-grid.txt)

The checks cover selected polynomial implications and piecewise linear examples. They do not certify the Gaussian or limiting arguments. No priority claim is made.\
核验覆盖部分多项式推论和分段线性样例。高斯论证和极限推导仍需独立复核，不主张学术优先权。
