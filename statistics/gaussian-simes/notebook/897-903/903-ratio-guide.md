# 903　A sharp conditional bound for triples / 三元组条件份额的精确界

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Theorem / 命题](901-sharp-triples.md) · [5% example / 5% 算例](902-five-percent.md) · [Checks / 核验程序](../checks/audit_triple_ratio.py) · [Output / 记录](../results/triple-ratio-audit.txt)

Consider any finite collection of independent groups of three standard Gaussian variables. Within each group, after possible sign changes, all three correlations equal $-r$. The value of $r$ can differ by group. Independent single tests are allowed.\
考虑任意有限个相互独立的三元组，每一项的边际都是标准正态。组内允许逐项调号后，三对相关均为 $-r$。每组的 $r$ 可以不同，还可有独立单项。

For $0\le r\le1/3$ in every group, the draft gives the following bound for any positive weights summing to one, $0<\alpha<1$ and $p_i=2\Phi(-|Z_i|)$.\
若每组都满足 $0\le r\le1/3$，对和为 1 的任意正权重、任意 $0<\alpha<1$，令 $p_i=2\Phi(-|Z_i|)$，草稿得到
$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{j\in A}p_j
                      \le\alpha\sum_{j\in A}w_j\right)\le\alpha .
$$
Equal weights give the ordinary Simes test. A nonzero $r$ in any group gives strict inequality. The previous [bound](../798-804/800-negative-triangles.md) without a restriction on total group weight was $1/5$.\
等权时即通常的 Simes 检验。只要一组的 $r$ 非零，就得到严格不等式。先前[无需限制整组权重的界](../798-804/800-negative-triangles.md)为 $1/5$。

## What is sharp / 精确性指什么

When rejection occurs, divide one unit among the members of the largest successful set in proportion to their weights. For each test, the expected share stays below or at $\alpha w_i$ even after fixing all data outside its group, provided $r\le1/3$. For every $1/3<r\le1/2$, some outside data of positive probability reverse this bound for all three tests.\
一旦拒绝，就把 1 按权重比例分给最大成功集中的检验。若 $r\le1/3$，即使固定组外全部数据，每个检验的期望份额仍至多为 $\alpha w_i$。对每个 $1/3<r\le1/2$，都能找到正概率的组外事件，使本组三项同时超过各自的份额上界。

**The cutoff applies to the conditional bound. The general Gaussian Simes conjecture remains open in this project.** In the [5% example](902-five-percent.md) the conditional bound fails while the unconditional Simes inequality holds strictly.\
**临界值针对条件份额界。一般双侧高斯 Simes 猜想仍未解决。** [5% 算例](902-five-percent.md)中条件份额界失败，无条件 Simes 不等式仍严格成立。

## Proof and checks / 证明与核验

[897](897-triple-ratio.md) reduces arbitrary weights in one triple to a comparison of two tail averages. [898](898-tail-derivatives.md)–[900](900-ratio-sign.md) prove that for $0<r\le1/3$ and $z>0$,\
[897](897-triple-ratio.md) 将一组三个任意权重的检验化为截断尾部平均的比较。[898](898-tail-derivatives.md) 至 [900](900-ratio-sign.md) 证明，对 $0<r\le1/3$ 及 $z>0$，
$$
 \frac d{dz}
 \left(\frac{\Pr(\min_{1\le i\le3}|Z_i|\ge z)}
                 {[2\bar\Phi(z)]^3}\right)>0 .
$$
The [script](../checks/audit_triple_ratio.py) checks 1,521 conditional identities, 4,040 derivative coefficient comparisons, 1,782 forcing thresholds and the rational bounds of the example. The sign argument over the continuum is analytic and still needs independent review.\
[程序](../checks/audit_triple_ratio.py)核对 1,521 个条件恒等式、4,040 组导数系数、1,782 个强制门槛及算例的有理数界。连续区间上的变号论证需要独立审查。
