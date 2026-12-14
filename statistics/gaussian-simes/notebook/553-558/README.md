# 553–558 · Which initial selections survive? / 初选后还需剔除哪些项？

[English proof](proof.md) · [中文证明](553-joint-tail.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial results, pending independent review / 局部结果，待独立复核**

Keep all p-values at most $\alpha$. If there are $s>0$ of them, ask whether **all** are at most $s\alpha/m$. For arbitrary Gaussian correlations, the probability of this event is at most $\alpha$. It includes the last two Simes crossings. A smaller subset may still succeed when this test fails.\
先选出所有不超过 $\alpha$ 的 p 值。若选出了 $s>0$ 个，就看它们是否全部不超过 $s\alpha/m$。草稿证明了任意高斯相关下这个事件的概率至多为 $\alpha$，包含 Simes 最后两档的联合事件。初选集整体未过关时，较小的子集仍可能过关。

For example, with three tests at 5%, take p-values 0.010, 0.040, 0.200. Two pass initially but 0.040 exceeds $2\alpha/3$. The smallest still passes at $\alpha/3$. The tree identity isolates the loss from retaining a test too soon. The general bound on that loss remains open here.\
例如三项检验取 5%，p 值为 0.010、0.040、0.200。初选两项，但 0.040 超过了 0.0333…，两项未能一起过关。单看最小的 0.010，它又低于 0.0166…。逐项检查的恒等式分离出了过早保留某项带来的损失。一般情形还缺这项损失的上界。

| Note / 笔记 | Main step / 关键步骤 |
| --- | --- |
| [553](553-joint-tail.md) | Joint tails inside a symmetric convex set / 对称凸集内的联合尾概率 |
| [554](554-pruning.md) | Exact identity for any finite number of tests / 任意有限项的精确恒等式 |
| [555](555-three-charges.md) | Three tests and a rectangular loss event / 三项时的矩形损失事件 |
| [556](556-almost-planar.md) | Three nearly dependent tests, including full rank / 三项近似线性相关，允许满秩 |
| [557](557-tree-certificate.md) | A sufficient condition over a whole interval / 整段水平上的充分条件 |
| [558](558-tree-examples.md) | Six examples allowing perturbations / 六组允许扰动的例子 |

The last six examples start at levels from 90% to 98%. They do not cover 5%. The example at 5% above just illustrates the decision rule.\
最后六组从 90% 至 98% 之间的不同水平起算，不覆盖 5%。上面的 5% 例子只说明判定规则。
