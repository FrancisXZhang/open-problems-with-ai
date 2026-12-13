# 331–339 · Gaussian Simes bounds / 双侧高斯 Simes 界

[Two averages / 两个平均值](339-two-averages.md) · [Mixed example / 混合例子](337-mixed-examples.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial results awaiting independent review / 局部结果，待独立复核**

[Note 339](339-two-averages.md) gives a sufficient condition at 5% using only two averages over the full correlation matrix. Both sums include the diagonal. Set $T=\log m$ and $\ell=\log T$.\
[第 339 篇](339-two-averages.md)在 5% 水平给出只需计算两个全矩阵平均值的充分条件。两式均计入对角项。

$$
 \frac1{m^2}\sum_{i,j}m^{2|\rho_{ij}|/(1+|\rho_{ij}|)}\le T^{1/10},
 \qquad
 \frac{T^2}{m^2}\sum_{i,j}\rho_{ij}^2\ge\frac{400}{\ell^{2/3}} .
$$

For sufficiently large $m$ the draft gives $\Pr(\exists k:p_{(k)}\le 0.05k/m)<0.05$. The cutoff is unknown. The example has repeated tests and correlations of both signs.\
在上述条件下，对充分大的 $m$，草稿得到全局零假设下的错误拒绝概率严格小于 5%。维数起点未知。例子中有完全重复的检验，也有正负相关。

| Read / 入口 | Result / 内容 |
| --- | --- |
| [331](331-terminal-window.md) → [332](332-smoothed-count.md) → [333](333-window-bound.md) | Approximate bound with a positive error / 带正误差的近似界 |
| [334](334-slice-gain.md) → [335](335-critical-scale.md) | Strict bound using a row condition and a change of Gaussian measure / 逐行条件与高斯换测度 |
| [336](336-mixed-rows.md) → [337](337-mixed-examples.md) | Two sets with no extra cross-correlation bound, up to 5% / 两批之间无额外相关限制，覆盖从极小水平到 5% |
| [338](338-saturation.md) → [339](339-two-averages.md) | Strict bound using two global averages / 只用两个全矩阵平均值的严格界 |

The dimension thresholds are unknown. The general conjecture remains open here.\
上述结果均未确定起始维数。一般猜想仍未解决。
