**English**　|　[中文](README.zh-CN.md)

# 362–369 · A count of correlated pairs

[Result](368-pair-fraction.md) · [Examples](369-factor-examples.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Suppose $Z\sim N_m(0,R)$, $R\succeq0.40I$ and $p_i=2\bar\Phi(|Z_i|)$. A simple case of [Note 368](368-pair-fraction.md) counts ordered pairs with absolute correlation at least $1/2$. For sufficiently large $m$, the draft gives the following implication simultaneously for $0<\alpha\le0.05$.

$$
 \#\{(i,j):i\ne j,\ |R_{ij}|\ge1/2\}\ge m^{2-1/320000}
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)<\alpha.
$$

The starting dimension is unknown and may be extremely large. At the same spectral floor, omitting the pair count gives only an upper bound of $\alpha(1+O(m^{-1/160}))$. [Note 369](369-factor-examples.md) includes a singular example under different residual conditions.

| Notes | Argument |
| --- | --- |
| [362](362-residual-count.md) → [363](363-residual-window.md) | Smooth only the residuals |
| [364](364-factor-gain.md) → [365](365-average-squares.md) | Use the average squared correlation |
| [366](366-random-labels.md) → [367](367-residual-comparison.md) | Sample labels with replacement and bound the error |
| [368](368-pair-fraction.md) → [369](369-factor-examples.md) | Count pairs and check examples |

The general finite-dimensional conjecture remains open in this project. The checks cover selected discrete and algebraic steps.
