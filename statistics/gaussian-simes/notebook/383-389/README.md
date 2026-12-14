# 383–389 · Groups on different scales / 不同尺度的检验组

[Bound / 上界](386-mixed-bound.md) · [Examples / 例子](387-separate-scales.md) · [Limit / 极限](389-late-independent.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

[Note 386](386-mixed-bound.md) gives a sufficient condition for large finite systems. Each group has its own rank, weight and distribution of pairwise correlations. The only restriction on correlations across groups is that the joint matrix must be positive semidefinite. The bounds on group weights and the starting ranks limit practical use.\
第 386 篇分别检查各组的秩、权重和组内相关系数分布。只要整体相关矩阵半正定，组间相关不受额外限制。组权重下界很强，起始秩未知。

[Note 389](389-late-independent.md) computes a limit for a fixed number of groups. For example, form all signed sums in dimensions $d$ and $d^2$, fixing the first sign. The two groups can use nested Gaussian subspaces. At a nominal 5% level the draft gives the following limiting rejection rates under the global null.\
第 389 篇另算固定组数时的极限。以 $d$ 维和 $d^2$ 维的符号和为例，固定第一位符号，两组可以共用高斯变量。在所有原假设成立、名义水平为 5% 时，草稿给出以下极限。

| Groups / 组成 | Limit as $d$ grows / 误报率极限 |
| --- | --- |
| Two equally weighted groups of signed sums / 两组各占一半 | 0.668664% |
| Add a third group with independent entries, all three equally weighted / 加入内部独立的第三组，三组等权 | 2.092475% |

These limits do not specify the error at a given finite dimension. The general conjecture remains open in this project.\
这两个极限都没有给出指定有限维数下的误差。本项目尚未解决一般猜想。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [383](383-group-stopping.md) → [384](384-group-tails.md) | Keep a separate grid for each group / 为各组分别安排更新门槛 |
| [385](385-group-slices.md) → [386](386-mixed-bound.md) | Obtain a strict margin using one group / 只用一组取得严格余量 |
| [387](387-separate-scales.md) | Compare conditions and examples / 比较适用条件及算例 |
| [388](388-joint-limit.md) → [389](389-late-independent.md) | Compute joint limits and combine groups / 计算并合并各组极限 |
