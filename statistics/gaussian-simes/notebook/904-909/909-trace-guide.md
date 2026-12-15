# 909　Three equal absolute correlations / 三条相关的绝对值相等

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Theorem / 命题](907-all-triples.md) · [Cross-check / 交叉核验](908-trace-checks.md) · [Code / 程序](../checks/check_triple_trace.py) · [Results / 记录](../results/triple-trace-checks.txt)

## Scope / 范围

Take three jointly Gaussian variables of mean zero and variance one with $|R_{12}|=|R_{13}|=|R_{23}|=r$. Allow every sign pattern and every $r$ for which the matrix is positive semidefinite. One may add independent standard Gaussian tests independent of the triple. For $0<\alpha<1$, positive weights summing to one and $p_i=2\Phi(-|Z_i|)$, the draft proves\
三个联合高斯变量均值为零、方差为 1，且 $|R_{12}|=|R_{13}|=|R_{23}|=r$。允许所有使相关阵半正定的符号与 $r$。还可加入相互独立且独立于本组的标准正态检验。取 $0<\alpha<1$、和为 1 的正权重及 $p_i=2\Phi(-|Z_i|)$，草稿证明
$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{i\in A}p_i
                \le\alpha\sum_{j\in A}w_j\right)\le\alpha .
$$

Equality holds exactly for $r=0$ or $r=1$. Repeated copies up to sign can be merged by adding weights. [573](../573-576/573-three-levels.md) treats three arbitrary correlations with equal weights. Here the three weights can differ. The general two-sided Gaussian Simes conjecture remains open in this project.\
等号恰在 $r=0$ 或 $r=1$ 时成立。相同或反号的检验可先合并并相加权重。[573](../573-576/573-three-levels.md) 处理三项等权、相关任意的情形。这里三项权重可以不同。一般双侧高斯 Simes 猜想仍未解决。

## Beyond the conditional cutoff / 越过条件份额的限制

The [conditional bound](../897-903/903-ratio-guide.md) fails for equal negative correlations $-r$ when $r>1/3$. For one triple we can vary its three masses with their sum fixed. The three second derivatives along the edges of the mass triangle have a positive sum for $1/4\le r<1/2$. This forces a maximum onto the boundary, where two tests suffice. A circle average handles the singular endpoint.\
当三条相关均为 $-r$ 且 $r>1/3$ 时，[条件份额界](../897-903/903-ratio-guide.md)失效。对单个三元组，可在总质量固定时改变三项质量。当 $1/4\le r<1/2$ 时，沿质量三角形三条边方向的二阶导数之和严格为正。因此最大值在边界取得，归结为二元检验。圆周平均处理奇异端点。

- [904](904-triple-trace.md) expands the derivatives into six terms. / 将导数和分解成六项。
- [905](905-truncated-pair.md) bounds each term by retaining the minimum of a conditional probability. / 保留条件概率在区间内的最小值，逐项给出下界。
- [906](906-bivariate-trace.md) proves a two-variable density comparison. / 证明普通二元密度的比较式。
- [907](907-all-triples.md) treats the boundary, the other parameter ranges and independent additions. / 处理边界、其他参数范围及独立附加项。
- [908](908-trace-checks.md) compares two interval computations in 24 cases. / 用 24 个配置交叉核验两套区间计算。

The proof for $r>1/3$ with three negative correlations does not establish the result for multiple such independent triples.\
对于 $r>1/3$ 的等负相关三元组，还没有证明可将多个这样的组独立合并。
