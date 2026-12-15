[English](README.md)　|　**中文**

# 331–339 · 双侧高斯 Simes 界

[两个平均值](339-two-averages.md) · [混合例子](337-mixed-examples.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部结果，待独立复核**

[第 339 篇](339-two-averages.md)在 5% 水平给出只需计算两个全矩阵平均值的充分条件。两式均计入对角项。

$$
 \frac1{m^2}\sum_{i,j}m^{2|\rho_{ij}|/(1+|\rho_{ij}|)}\le T^{1/10},
 \qquad
 \frac{T^2}{m^2}\sum_{i,j}\rho_{ij}^2\ge\frac{400}{\ell^{2/3}} .
$$

在上述条件下，对充分大的 $m$，草稿得到全局零假设下的错误拒绝概率严格小于 5%。维数起点未知。例子中有完全重复的检验，也有正负相关。

| 入口 | 内容 |
| --- | --- |
| [331](331-terminal-window.md) → [332](332-smoothed-count.md) → [333](333-window-bound.md) | 带正误差的近似界 |
| [334](334-slice-gain.md) → [335](335-critical-scale.md) | 逐行条件与高斯换测度 |
| [336](336-mixed-rows.md) → [337](337-mixed-examples.md) | 两批之间无额外相关限制，覆盖从极小水平到 5% |
| [338](338-saturation.md) → [339](339-two-averages.md) | 只用两个全矩阵平均值的严格界 |

上述结果均未确定起始维数。一般猜想仍未解决。
