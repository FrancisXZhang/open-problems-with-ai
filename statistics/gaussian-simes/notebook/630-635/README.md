# 630–635 · Which directions can occur in a minimizing model? / 最小元允许哪些方向？

[English argument](proof.md) · [中文主结论](634-active-directions.md) · [Bridge notation / 布朗桥记号](../615-629/) · [Checks / 有限核对](../../REPRODUCE.md)

**Conditional result.** If a strict finite Gaussian Simes counterexample exists, the critical-scale problem has a minimizing model with a common lower bound on each direction's mean squared correlation. For some $\lambda>0$ its measure $\mu$ satisfies
$$
 \int|\langle x,y\rangle|^2\,d\mu(y)\ge\lambda
 \qquad(x\in\operatorname{supp}\mu).
$$
A single finite-dimensional subspace then captures at least $\lambda/2$ of the squared length of every supported vector. The orthogonal remainders may still matter. We do not know whether such a model can violate the inequality.

**条件结论。** 如果存在有限的严格反例，就能在临界问题中选出一个最小元，使支撑中每个方向与其余参数的平均相关平方有共同正下界。于是有一个有限维子空间，对所有支撑方向都保留至少 $\lambda/2$ 的长度平方。正交余项仍可能影响检验。尚未排除这类模型，也没有得到一般证明或反例。

| Notes / 编号 | Result / 内容 |
| --- | --- |
| [630](630-bridge-stability.md) | A density estimate and a uniform sampling bound for positive $c$ / 回落距离的密度估计及正参数下的统一抽样误差 |
| [631](631-correlation-gap.md) | A specified shortfall forces a positive fraction of intermediate correlations / 给定超额下非平凡相关对的显式比例 |
| [632](632-scale-approximation.md) | Two-sided approximation of the minimum at a fixed scale / 固定规模最小值的双侧逼近 |
| [633](633-bridge-variation.md) | First variation for barriers with jumps / 允许跳跃的障碍线一阶变化 |
| [634](634-active-directions.md) · [635](635-uniform-active.md) | The support condition and uniformity over minimizing models / 支撑条件与更换最小元时的统一性 |

[Finite checks](../checks/audit_bridge_variation.py) · [Output](../results/bridge-variation-audit.txt) · These drafts await independent review. The large approximation grids have not been run.\
[有限核对](../checks/audit_bridge_variation.py) · [记录](../results/bridge-variation-audit.txt) · 推导待独立复核，未执行大规模逼近网格。
