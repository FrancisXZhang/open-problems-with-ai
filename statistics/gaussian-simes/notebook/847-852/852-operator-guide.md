# 852　A weighted operator norm bound / 对数加权的算子范数判据

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Statement / 命题](851-weighted-operator.md) · [Code / 核验程序](../checks/audit_weighted_operator.py) · [Output / 记录](../results/weighted-operator-audit.txt)

The general problem remains open here. This draft gives a sufficient condition for all levels, every finite number of tests, and arbitrary positive weights summing to 1.\
一般问题仍未解决。这份草稿给出一个适用于所有显著性水平、任意有限项数、任意归一化正权重的充分条件。

Let $Z$ be centered Gaussian with correlation matrix $R$ and unit variances. Set $p_i=2\bar\Phi(|Z_i|)$ and $L_i=\log(e/w_i)$. Reject if there is a nonempty set $S$ with $p_i\le\alpha\sum_{j\in S}w_j$ for all $i\in S$. Form the symmetric matrix\
设 $Z$ 为中心高斯向量，各分量方差为 1，相关阵为 $R$。若某个非空集合内所有双侧 p 值均不超过显著性水平乘以集合总权重，就拒绝。令 $L_i=\log(e/w_i)$，构造对称矩阵
$$
 B_{ii}=0,\qquad B_{ij}=|R_{ij}|\sqrt{L_iL_j}\quad(i\ne j).
$$
If $\|B\|_{\rm op}\le2^{-72}$, [851](851-weighted-operator.md) gives $\Pr(\mathrm{reject})\le\alpha$ for $0<\alpha<1$, with strict inequality when $R\ne I$. This condition forces positive definiteness. The constant is very small.\
若 $\|B\|_{\rm op}\le2^{-72}$，[851](851-weighted-operator.md) 给出所有 $0<\alpha<1$ 下拒绝率至多为 $\alpha$，$R\ne I$ 时严格成立。这个条件要求正定，常数很小。

The maximum row sum of $B$ is a convenient upper bound. The [earlier criterion](../837-846/844-log-weights.md) permits a larger constant $2^{-40}$ but applies it to the square root of the sum of squares of all entries of $B$. The two tests can be used separately. In the connected example of [851 §5](851-weighted-operator.md), the row sums stay bounded while the sum of squares tends to infinity.\
可以用 $B$ 的最大行和作上界。[前一判据](../837-846/844-log-weights.md)允许较大的常数 $2^{-40}$，但限制的是 $B$ 全部元素平方和的平方根。两个条件可以分别使用。[851 第 5 节](851-weighted-operator.md)的连通例子中，行和保持有界而平方和趋于无穷。

## Proof outline / 证明路线

- [847](847-sorted-simplex.md) changes variables in each ordered acceptance region. [848](848-many-derivatives.md) sums the resulting integrals over disjoint regions and bounds a mixed derivative in any number of masses.\
  [847](847-sorted-simplex.md) 对每个排序的接受域作变量替换。[848](848-many-derivatives.md) 在互不相交的区域上合计积分，控制任意多个质量的混合偏导。
- [849](849-circuit-count.md) uses closed walks to count connected multigraphs. [850](850-many-components.md) selects one extra position of minimum weight to handle logarithmic factors across components.\
  [849](849-circuit-count.md) 用闭路计数连通多重图。[850](850-many-components.md) 额外选取权重最小的位置，用它控制多个分量产生的对数因子。
- [851](851-weighted-operator.md) combines those estimates with the two-coordinate margin from [842](../837-846/842-weighted-pair.md), the connected terms from [844](../837-846/844-log-weights.md), and the regression test from [87](../051-100/87-regression-simes.md).\
  [851](851-weighted-operator.md) 合并上述估计、[842](../837-846/842-weighted-pair.md) 的两项余量、[844](../837-846/844-log-weights.md) 的连通图估计及 [87](../051-100/87-regression-simes.md) 的回归判据。

The exact checks include 873 ordered integrals for independent uniforms and 9,840 closed walks on four labels. The checks do not certify the analytic continuation or the infinite series.\
精确核验包括独立均匀变量的 873 个排序积分和四个标号上的 9,840 条闭路。解析延拓与无限级数仍须单独审查。
