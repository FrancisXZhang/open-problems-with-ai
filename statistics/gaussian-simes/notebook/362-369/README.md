# 362–369 · A count of correlated pairs / 只要求足够多的相关对

[Result / 结论](368-pair-fraction.md) · [Examples / 算例](369-factor-examples.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部草稿，待独立复核**

Suppose $Z\sim N_m(0,R)$, $R\succeq0.40I$ and $p_i=2\bar\Phi(|Z_i|)$. A simple case of [Note 368](368-pair-fraction.md) counts ordered pairs with absolute correlation at least $1/2$. For sufficiently large $m$, the draft gives the following implication simultaneously for $0<\alpha\le0.05$.\
假设每项保留方差为 0.40 的独立噪声。第 368 篇的一个特例只需数出绝对相关至少为 $1/2$ 的有序对。草稿给出以下推论，对充分大的 $m$ 和所有 $0<\alpha\le0.05$ 同时成立。

$$
 \#\{(i,j):i\ne j,\ |R_{ij}|\ge1/2\}\ge m^{2-1/320000}
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)<\alpha.
$$

The starting dimension is unknown and may be extremely large. At the same spectral floor, omitting the pair count gives only an upper bound of $\alpha(1+O(m^{-1/160}))$. [Note 369](369-factor-examples.md) includes a singular example under different residual conditions.\
起始维数未知，可能极大。仅保留最小特征值下界时，上界允许正误差。第 369 篇还给出满足另一组残差条件的奇异例子。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [362](362-residual-count.md) → [363](363-residual-window.md) | Smooth only the residuals / 只平滑残差 |
| [364](364-factor-gain.md) → [365](365-average-squares.md) | Use the average squared correlation / 按相关平方平均取得余量 |
| [366](366-random-labels.md) → [367](367-residual-comparison.md) | Sample labels with replacement and bound the error / 有放回抽样并估计误差 |
| [368](368-pair-fraction.md) → [369](369-factor-examples.md) | Count pairs and check examples / 数出相关对并核对例子 |

The general finite-dimensional conjecture remains open in this project. The checks cover selected discrete and algebraic steps.\
本项目尚未解决一般有限维猜想。复算只覆盖部分离散和代数步骤。
