# 816　Equal negative correlations in arbitrary group sizes / 任意大小的等负相关组

2026-12-15 · Draft awaiting independent review / 证明草稿待独立复核

[Fixed fraction / 固定比例](815-explicit-fraction.md) · [Alternative bound / 另一显式界](809-equal-negative.md) · [Triples / 三元组](../798-804/804-triangle-guide.md) · [Code / 程序](../checks/audit_equal_signs.py) · [Log / 记录](../results/equal-signs-audit.txt)

## Result / 结果

Split a finite family of standard Gaussian variables into independent groups. In a group of size $n\ge3$, suppose all the pairwise correlations equal $-r$ after possible sign flips. Both $n$ and $r$ may vary by group. Each row below is sufficient in the draft. One may use a different row in each group.\
把有限个联合高斯变量分成相互独立的组，每项边际均为标准正态。对大小为 $n\ge3$ 的一组，假设允许逐项调号后组内不同项的相关均为 $-r$。各组的 $n,r$ 可以不同。表中每行都是草稿给出的充分条件，可以按组分别选用。

| Size / 大小 | Sufficient range / 充分范围 | Reference / 依据 |
| --- | --- | --- |
| $n\ge3$ | $0\le r\le 1/(2^{38}n+n-1)$ | [815](815-explicit-fraction.md) |
| $n\ge3$ | $0\le r\le 1/(10^6 n^2+n-1)$ | [809](809-equal-negative.md) |
| $n=3$ | $0\le r\le1/5$ | [800](../798-804/800-negative-triangles.md) |

With $p_i=2\Phi(-|Z_i|)$, all positive weights summing to one, and any $0<\alpha<1$, the conclusion is\
对双侧高斯 p 值、总和为 1 的任意正权重以及任何 $0<\alpha<1$，结论为

$$
 \Pr\left(\exists S\ne\varnothing:\ \max_{i\in S}p_i
                      \le\alpha\sum_{i\in S}w_i\right)\le\alpha .
$$

One can merge exact copies up to sign before checking the conditions. A remaining nonzero correlation gives strict inequality. The [tree components](../788-797/797-forest-guide.md) can also be included independently.\
可先合并完全相同或反号的检验，权重相加。合并后仍有非零相关时严格。还可独立加入满足[树形判据](../788-797/797-forest-guide.md)的分量。

For equal negative correlations, positive semidefiniteness allows $0\le r\le1/(n-1)$. The first row covers at least a fixed fraction $2^{-39}$ of this interval for every group size. This fraction is about $1.82\times10^{-12}$. For $n\le274877$ the second row is wider. The third row is much wider for triples.\
等负相关矩阵的半正定条件允许 $0\le r\le1/(n-1)$。第一行对每个组大小都覆盖可行区间至少 $2^{-39}$ 的比例，约为 $1.82\times10^{-12}$。这一比例很小。若 $n\le274877$，第二行更宽。三元组则有宽得多的第三行。

## Proof route / 证明路线

* [805](805-equal-block.md)–[806](806-smooth-signs.md) turn a directed boundary contribution into a Gaussian average over random signs. / 把有向边界项写成对随机符号的高斯平均。
* [807](807-conditioned-signs.md)–[809](809-equal-negative.md) compare each binomial layer with the model obtained by moving all selected magnitudes down to the threshold. / 把所有入选幅度降到门槛，按符号和分层估计恢复原幅度时的误差。
* [810](810-sign-exchange.md)–[811](811-sign-layers.md) exchange two signs and compare the error with the mean of a weighted sum. / 交换两个符号，再把误差与加权后的平均偏移比较。
* [812](812-tilted-signs.md)–[813](813-equal-linear.md) give a limiting argument. [814](814-tilt-constants.md)–[815](815-explicit-fraction.md) replace it by explicit bounds. / 先给出极限论证，随后用定量不等式替换取极限的部分。

The [checks](../checks/audit_equal_signs.py) enumerate 16,380 sign vectors for the conditional moments. They also enclose 87 finite Gaussian sums and check 492 sign exchanges by rational arithmetic. They fix the excesses above the threshold and do not certify the continuous probability argument.\
[核验](../checks/audit_equal_signs.py)枚举 16,380 个符号向量检查条件矩，还用有理数区间包围 87 个有限高斯和，核查 492 次符号交换。样本固定了各幅度超过门槛的部分，不足以认证连续概率推导。

[Note 817](817-unequal-triangle.md) constructs three arbitrarily weak and nearly equal negative correlations for which one integrated boundary contribution changes sign. Other contributions remain. This obstructs an extension of the proof and leaves the full inequality undecided in general.\
[第 817 篇](817-unequal-triangle.md)构造了三条任意弱且几乎相等的负相关。选定最大集后，其中一部分边界贡献在积分后仍为负。其他贡献尚未合计。这个例子限制了证明方法的推广，一般双侧高斯 Simes 问题仍未解决。
