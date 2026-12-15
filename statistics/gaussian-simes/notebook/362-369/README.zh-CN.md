[English](README.md)　|　**中文**

# 362–369 · 只要求足够多的相关对

[结论](368-pair-fraction.md) · [算例](369-factor-examples.md) · [复算](../../REPRODUCE.zh-CN.md)

**局部草稿，待独立复核**

假设每项保留方差为 0.40 的独立噪声。第 368 篇的一个特例只需数出绝对相关至少为 $1/2$ 的有序对。草稿给出以下推论，对充分大的 $m$ 和所有 $0<\alpha\le0.05$ 同时成立。

$$
 \#\{(i,j):i\ne j,\ |R_{ij}|\ge1/2\}\ge m^{2-1/320000}
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)<\alpha.
$$

起始维数未知，可能极大。仅保留最小特征值下界时，上界允许正误差。第 369 篇还给出满足另一组残差条件的奇异例子。

| 笔记 | 推导 |
| --- | --- |
| [362](362-residual-count.md) → [363](363-residual-window.md) | 只平滑残差 |
| [364](364-factor-gain.md) → [365](365-average-squares.md) | 按相关平方平均取得余量 |
| [366](366-random-labels.md) → [367](367-residual-comparison.md) | 有放回抽样并估计误差 |
| [368](368-pair-fraction.md) → [369](369-factor-examples.md) | 数出相关对并核对例子 |

本项目尚未解决一般有限维猜想。复算只覆盖部分离散和代数步骤。
