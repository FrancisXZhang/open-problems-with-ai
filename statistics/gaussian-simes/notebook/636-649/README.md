# When can a group of identical tests have close neighbours?
# 完全重合的检验附近还能出现其他方向吗？

**Research draft, awaiting independent review.** A strict violation of the two-sided Gaussian Simes inequality would yield a minimizing model with the properties in [634](../630-635/634-active-directions.md). The notes below restrict that model. The general inequality remains unresolved here.\
**研究草稿，待独立复核。** 若双侧高斯 Simes 猜想有严格反例，[634](../630-635/634-active-directions.md) 可以选出一个具有特定性质的最小模型。下文继续限制这种模型的结构，一般猜想仍未解决。

## Identical tests / 完全重合的检验

In the limit model, a vector $x$ of norm at most one specifies the common Gaussian component of a test. A fresh independent normal supplies the remaining variance $1-\|x\|^2$. A probability measure $\mu$ describes the distribution of the vectors. At a unit vector $u$ all copies of the test have the same two-sided p-value, including copies at $-u$. The score $J(x)$ measures the first-order decrease in normalized acceptance from using $x$ instead of an independent test. At the selected minimum it is maximal on the support.\
在极限模型里，向量 $x$ 指定检验的公共高斯成分，其余方差 $1-\|x\|^2$ 由独立噪声补足。$\mu$ 描述向量的分布。单位向量 $u$ 和 $-u$ 上的所有副本都有完全相同的双侧 p 值。分数 $J(x)$ 衡量相对于加入独立检验，改用 $x$ 时归一化接受概率的一阶下降量。在选出的最小模型里，所有支撑点都达到最高分。

If $w=\mu(\{u,-u\})>0$, put $\sigma=\sqrt{1-\langle u,x\rangle^2}$. The draft proves that for some model-dependent $\sigma_0>0$,\
给定 $w=\mu(\{u,-u\})>0$，令 $\sigma=\sqrt{1-\langle u,x\rangle^2}$。草稿证明存在依赖模型的 $\sigma_0>0$，使

$$
 0<\sigma<\sigma_0\quad\Longrightarrow\quad
 J(u)-J(x)\ge e^{-1/\sigma}>0 .
$$

Thus a unit atom in the selected minimizing model is isolated up to sign. The conclusion leaves open the possibility of a continuous distribution on the unit sphere or infinitely many isolated atoms.\
因此在选出的最小模型中，带正质量的单位方向在忽略正负号后是孤立的。仍允许球面上有连续分布，也允许无穷多个分别孤立的原子。

## Reading order / 阅读顺序

| Notes / 笔记 | Main step / 主要步骤 |
| --- | --- |
| [636](636-contact-time.md) · [637](637-score-series.md) · [638](638-radial-support.md) | A weighted contact-time bound gives an analytic expansion inside the ball. On each ray, only finitely many lengths can be supported below any fixed radius less than one. 加权接触时刻估计给出开球内的解析展开。每条射线上，任一严格小于 1 的半径以内只有有限个支撑长度。 |
| [639](639-two-shares.md) · [640](640-mark-coupling.md) · [641](641-explicit-score.md) | An explicit bound links the score to the mean squared correlation of a row. 从随机质量的比较得到分数与逐行平均相关平方的显式界。 |
| [642](642-atom-comparison.md) · [643](643-atom-gap.md) | A reverse change requires a small mass at the repeated test. An orthogonal transformation of Gaussian copies gives a larger contribution in the other direction. 反向变化要求重合组的质量很小。对高斯副本作正交变换可构造更大的正向贡献。 |
| [644](644-insertion-mass.md) · [645](645-split-density.md) · [646](646-density-moment.md) · [647](647-density-positive.md) | The least extra mass needed for rejection gives a score density that splits at each time. Its first moment is a derivative with respect to the endpoint parameter, plus a normalization term. 由触发拒绝所需的最小新增质量得到可按时刻分段的分数密度。其一阶矩等于端点参数导数加一项归一化修正。 |
| [648](648-atom-coefficient.md) · [649](649-atom-rate.md) | Under an integrability condition, the score difference has order $\sqrt{\sigma}$. An example shows why its leading coefficient can vanish. 可积条件下分数差与 $\sqrt{\sigma}$ 同阶。例子说明主项系数有时会消失。 |

[Code](../checks/audit_direction_score.py) · [Recorded output](../results/score-audit.txt) · [Replay instructions](../../REPRODUCE.md). The checks cover finite identities, discrete decisions and floating-point comparisons for a single group. The limiting arguments and the proof of isolation require mathematical review.\
[代码](../checks/audit_direction_score.py) · [记录](../results/score-audit.txt) · [复算](../../REPRODUCE.md)。核验覆盖有限恒等式、离散判定和单组模型的浮点比较。极限推导和隔离证明仍需数学审查。
