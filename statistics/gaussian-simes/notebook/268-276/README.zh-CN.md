[English](README.md)　|　**中文**

# 268–276 · 不等权重与重复过线

[一页算例](../../../../preprints/001-gaussian-simes/five-percent.pdf) · [中文证明](275-overlap-unions.md) · [复算](../../REPRODUCE.zh-CN.md)

## 一个固定水平的计算

[第 276 篇](276-five-percent.md)给出一个单独可以核验的例子。前两组各重复 500 次，第三组只有一次。第三组同时与两组过线时，逐对计算会重复扣除。区间只适用于这个模型。

## 小水平草稿

$$
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma}.
$$

合并重复项后，除了上述权重条件，还要求每行较大相关的平方和有界，并要求一定规模以内的主子矩阵有统一的正特征值下界。对任意固定 $1\le\gamma<2$，原等权项数至多为 $\alpha^{-\gamma}$ 时可取 $L=\gamma$，此时两个权重条件自动满足。相关条件仍须单独核查。这里没有显式的水平起点，草稿待独立复核。任意相关矩阵的结论仍见[第 267 篇](../262-267/267-two-pass.md)。

| 笔记 | 复核重点 |
| --- | --- |
| [268](268-light-mass.md) · [269](269-window-integral.md) | 轻项总重与光滑换元。 |
| [270](270-weak-coefficients.md) · [271](271-weak-expansion.md) | 保留各项权重并处理极小相关。 |
| [272](272-sparse-windows.md) · [273](273-chain-exponents.md) | 强邻居计数和带符号系数。 |
| [274](274-hub-correction.md) · [275](275-overlap-unions.md) | 合并同一轻项与多个重项的重叠。 |
| [276](276-five-percent.md) | 核查区间划分和求积误差。 |

这里没有得到一般证明或反例。
