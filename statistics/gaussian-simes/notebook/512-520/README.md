# 512–520 · When representatives disagree / 代表的决定不一致时

[Theorem / 命题](513-disagreement.md) · [Example / 例子](512-invisible-group.md) · [Sharpness / 最优系数](520-sharpness.md) · [Checks / 核验](../../REPRODUCE.md)

**Partial proof draft, pending independent review / 局部证明草稿，待独立复核**

[Update / 更新](../521-528/) · Note 521 removes the conditional independence assumption. The event in Section 3 of [Note 520](520-sharpness.md) was corrected. 第 521 篇去掉条件独立假设。第 520 篇第 3 节的事件已更正。

Suppose the tests form a fixed number of groups, each carrying at least a fixed positive weight. Draw one representative per group with probability proportional to its weight. Give that representative the whole group weight. Let $F$ be the original rejection probability, $\bar F$ its average after this replacement, and $2D$ the probability that two independently drawn tables disagree on the same data.\
把检验分成固定数目的组，每组权重有固定正下界。各组按权重随机抽一项代表全组。原表误报率记为 $F$，替换后误报率的平均值为 $\bar F$。同一份数据上独立抽两次代表，两个决定不同的概率记为 $2D$。

For a closed interval of levels inside $(0,1)$, take the largest within-group distance $\Delta=\max\sqrt{1-\rho_{il}^2}$ sufficiently small. Its required size is unknown.\
水平限于 $(0,1)$ 内任一固定闭区间。要求各组内部的最大距离 $\Delta$ 足够小，门槛未数值化。

| Scope / 适用范围 | Result / 结果 |
| --- | --- |
| [513](513-disagreement.md) · Independent groups given a bounded number of common Gaussian factors, including one large group with finitely many other singletons / 给定有限个公共高斯因子后各组独立，涵盖一大组加固定数目的单项组 | $F+(1-\eta)D\le\bar F$ for each fixed $0<\eta<1$. Singular tables are allowed. / 允许代表阵奇异。 |
| [519](519-exponential-error.md) · Arbitrary correlations / 任意相关 | $F-\bar F\le C e^{-c/\Delta^2}$. The sign remains open here. / 上界指数趋零，正负仍未定。 |
| [520](520-sharpness.md) · Four variables / 四个变量 | The limiting coefficient 1 cannot be increased uniformly. / 证明极限系数 1 不能一致提高。 |

[514](514-radial-gaps.md) compares pairs of tables. [515](515-small-shares.md) and [516](516-witness.md) handle tiny weights. Only [517](517-persistence.md) uses conditional independence. [518](518-integration.md) integrates the comparison.\
第 514 篇比较两张表。第 515 至 516 篇处理极小份额。仅第 517 篇使用组间条件独立。第 518 篇完成积分。

These results compare two rejection probabilities. Proving $\bar F\le\alpha$ in general remains a separate open step here.\
这里比较两个误报概率。证明代表表对任意相关阵都满足 Simes 不等式仍是独立的难点。
