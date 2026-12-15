# 929　Independent triples including the singular endpoint / 含奇异端点的独立三元组

2026-12-15 · Proof draft awaiting independent review / 证明草稿，待独立复核

[Theorem / 命题](927-singular-endpoint.md) · [Rational bounds / 有理数界](928-increment-checks.md) · [Script / 程序](../checks/check_forced_increments.py) · [Log / 记录](../results/forced-increments-checks.txt)

**At levels up to 10%, the draft covers any finite number of independent triples and any positive weights.** Within each triple, the three Gaussian correlations must all equal $-r$ after possible sign changes. Different triples can use different $r$ anywhere in $[0,1/2]$. Independent single tests may be included.\
**显著性水平不超过 10% 时，草稿覆盖任意有限个独立三元组和任意正权重。** 每组经坐标调号后三条相关均须为 $-r$。各组的 $r$ 可在 $[0,1/2]$ 内分别选取。可以混入独立单项。

For $p_i=2\Phi(-|Z_i|)$ and weights summing to one, the result is\
对双侧 p 值 $p_i=2\Phi(-|Z_i|)$ 及和为 1 的正权重，结论为
$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{i\in A}p_i
                   \le\alpha\sum_{i\in A}w_i\right)\le\alpha .
$$
It is strict if at least one triple has $r>0$. For example, each triple can consist of three standard normals that sum to zero, giving $r=1/2$. With equal weights and $m$ tests this example has the explicit upper bound $\alpha-21\alpha^2/(2900m)$ when every test belongs to such a triple.\
若有一组 $r>0$，则严格。例如可令每组的三个标准正态变量之和恒为零，此时 $r=1/2$。若全部 $m$ 项都来自这样的独立三元组且等权，上界可写为 $\alpha-21\alpha^2/(2900m)$。

## The argument / 证明思路

* [924](924-forced-increments.md) removes a whole outside group at a time. A change in its selected set forces the maximum p-value of some subset into an interval determined by the remaining groups. [925](925-block-maxima.md) bounds the expected increase in selected mass by $40/29$ times the extra mass forced in.\
  [924](924-forced-increments.md) 每次删除整个外部组。组内入选集若扩大，某个子集的最大 p 值就落在由剩余各组确定的区间。[925](925-block-maxima.md) 得到最大总质量的平均增量至多为额外强制质量的 $40/29$ 倍。
* For $1/3\le r\le1/2$, [926](926-uniform-two-gaps.md) compares two tail averages. The key inequality is $0.29>0.205\cdot40/29$. [927](927-singular-endpoint.md) combines this comparison with [901](../897-903/901-sharp-triples.md) for smaller $r$.\
  对 $1/3\le r\le1/2$，[926](926-uniform-two-gaps.md) 比较两种尾部平均，关键是 $0.29>0.205\cdot40/29$。[927](927-singular-endpoint.md) 结合 [901](../897-903/901-sharp-triples.md) 处理较小的 $r$。

The argument needs no inverse for the outside correlation matrix. [922](../918-923/922-many-negative.md) gives an all-level result under stronger assumptions. Neither the optimal level for this proof nor the general two-sided Gaussian Simes conjecture is settled here.\
这一论证无需对组外相关阵求逆。[922](../918-923/922-many-negative.md) 在更强假设下给出全水平结论。这里尚未确定本方法的最优水平，也未解决一般双侧高斯 Simes 猜想。
