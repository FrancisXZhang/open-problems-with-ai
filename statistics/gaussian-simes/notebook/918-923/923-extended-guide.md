# 923　Averaging beyond the conditional limit / 通过平均跨过条件份额的界限

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Theorem / 命题](922-many-negative.md) · [Change of variables / 换元](921-crossed-pairs.md) · [Script / 程序](../checks/check_negative_extension.py) · [Log / 记录](../results/negative-extension-checks.txt)

Consider independent groups of three centered standard Gaussian variables, with optional independent single tests. Within each triple, all correlations equal $-r$ after possible sign changes. The parameter $r$ may differ between triples. For two-sided p-values, the draft proves the Simes bound for **any finite number of groups and every level** $0<\alpha<1$ under either row below.\
考虑任意有限个相互独立的三元组，还可有独立单项。每组三个变量都是标准正态，经调号后三条相关都为 $-r$。不同组的 $r$ 可以不同。对双侧 p 值，下表任意一行的条件都足以在**全部显著性水平** $0<\alpha<1$ 得到 Simes 界。

| Range in each triple / 各组范围 | Positive weights / 正权重 | Proof / 证明 |
| --- | --- | --- |
| $0\le r\le1/3$ | Arbitrary / 任意 | [901](../897-903/901-sharp-triples.md) |
| $0\le r\le7/20$ | Largest at most 1.4 times smallest, including equal weights / 最大权重至多是最小权重的 1.4 倍，含等权 | [922](922-many-negative.md) |

For $\sum_i w_i=1$, the result is strict if at least one group has $r>0$. [922](922-many-negative.md) also gives a weaker restriction on the weights.\
权重之和为 1 时，结论如下。有一组 $r>0$ 时不等式严格。[922](922-many-negative.md) 还给出了更宽的权重条件。
$$
 \Pr\left(\exists A\ne\varnothing:\ \max_{i\in A}2\Phi(-|Z_i|)
                   \le\alpha\sum_{i\in A}w_i\right)\le\alpha .
$$

## Why averaging helps / 为什么要取平均

[901](../897-903/901-sharp-triples.md) shows that above $1/3$, fixing the outside data can reverse the bound on a triple's share of the rejection indicator. [918](918-negative-center.md)–[919](919-negative-intervals.md) rule out such reversals up to an absolute normal threshold of 3 for the second row. Two interval integrations check the endpoint, one without derivatives of the integrand.\
[901](../897-903/901-sharp-triples.md) 说明，超过 $1/3$ 后，固定某些组外数据会让一组分到的拒绝份额过大。对第二行的范围，[918](918-negative-center.md) 和 [919](919-negative-intervals.md) 排除了强制整组入选时绝对值门槛不超过 3 的反向。端点由两种区间积分核验，其中一种不对被积函数求导。

For larger thresholds, [920](920-negative-tail.md) bounds the possible loss. [921](921-crossed-pairs.md) finds a compensating gain at either the original data or rescaled data. In the latter case, which two tests are paired matters. The [Gaussian density comparison](../910-917/915-scaling.md) bounds the cost of changing variables.\
对更大的门槛，[920](920-negative-tail.md) 控制可能的损失。[921](921-crossed-pairs.md) 在原数据或缩放后的数据中找出足够的增益。后一种情形必须选对配对的两项。[高斯密度比较](../910-917/915-scaling.md)控制了换元代价。

The second row gives sufficient bounds. Sharpness there and the general Gaussian Simes conjecture remain open in this work.\
第二行给出充分条件。这里尚未确定其最优范围，也未解决一般双侧高斯 Simes 猜想。
