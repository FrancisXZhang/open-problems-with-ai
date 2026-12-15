[English](REFERENCES.md)　|　**中文**

# 已有工作与结论重叠

[课题索引](README.zh-CN.md) · [中文论文](../../preprints/001-gaussian-simes/low-dimensions/paper.zh-CN.pdf)

比较截至 2026 年 12 月 15 日，区分正式论文、预印本和公开工作稿。我们没有独立核验其他团队的计算。以下是针对性查阅，不构成首创声明。

## 三项检验与已有结果的比较

表中列出各项工作对相关结构和显著性水平的要求。下节说明[本稿与 Wentao Meng 推论 4 的关系](#与推论-4-的关系)。

| 来源 | 依赖条件与显著性水平 |
| --- | --- |
| [Simes，1986](https://doi.org/10.1093/biomet/73.3.751) | 独立均匀 p 值，任意项数，全部水平下取等号。 |
| [Sarkar，1998](https://doi.org/10.1214/aos/1028144846) | 满足多元二阶全正性（MTP₂）等条件时，全部水平成立。 |
| [Xianyang Zhang，2026 年 11 月](https://arxiv.org/pdf/2611.02513v1#page=7) | 三项任意相关，水平充分小时成立，另覆盖 5% 附近的一个显式区间。 |
| [Yolanda101，2026 年 12 月 2 日](https://github.com/Yolanda101/gaussian-simes-research/tree/20ef4395efcd83a166a5c06e01b1e5bb8d5c6086) | 若干三项相关结构覆盖全部水平。任意三项相关矩阵共享一个接近 1 的区间。 |
| [Tan 等，2026 年 12 月 14 日](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) | 三项任意相关，水平不超过 10%。还允许非零均值。 |
| [本项目三项证明草稿，2026 年 12 月 14 日](https://github.com/FrancisXZhang/open-problems-with-ai/blob/cb766f5f45a632949e246ac54b680e65661a04c2/statistics/gaussian-simes/notebook/573-576/573-three-levels.md) | 全局零假设下，三项双侧高斯检验、任意相关矩阵、全部水平，含奇异矩阵与等号条件。 |

## 与推论 4 的关系

Wentao Meng 的 [Hexagon 预印本第一版（2026 年 12 月 1 日）](https://hexagonmath.org/2612.00070v1)研究 Benjamini–Hochberg（BH）程序的错误发现率何时可能超过目标水平。文中[第 6 页的命题 3 和推论 4](https://hexagonmath.org/pdf/2612.00070v1#page=6)说明了**为什么三项检验的关键在于三个零假设同时成立的情形**。

### 原文覆盖的范围

设检验数 $K=3$，三个统计量联合服从高斯分布，均值向量任意，各项方差为一，相关矩阵任意。采用双侧 p 值 $p_i=2\Phi(-|Z_i|)$，在预先指定的水平 $0<q<1$ 下运行普通等权 BH 程序。用 $m_0$ 表示成立的零假设数，即均值为零的坐标数。错误发现率（FDR）是所有被拒绝的假设中误拒比例的期望。没有拒绝时，比例记为零。

Meng 的推论 4(iii) 对上述任意均值和相关矩阵给出 $\mathrm{FDR}\le q$，适用于充分小的水平以及以下区间。

$$
\left[\frac{1}{20}-2^{-21},\ \frac{1}{20}+\frac{2^{-20}}{6}\right].
$$

水平限制来自下表最后一行。Meng 在这一步引用了 [Xianyang Zhang 的定理 2.1、定理 3.1 和推论 3.2](https://arxiv.org/pdf/2611.02513v1#page=7)。

| 真实零假设数 $m_0$ | 为什么能控制错误发现率 |
| --- | --- |
| 0 | 没有真实零假设，误拒不可能发生，FDR 为零。 |
| 1 | 发生误拒时，唯一真实零假设的 p 值必定不超过 BH 的最大门槛 $q$。该 p 值服从均匀分布，所以误拒概率至多为 $q$，FDR 也至多为 $q$。 |
| 2 | Meng 的命题 3 在全部水平下给出控制。它还允许余下的 p 值与两个高斯零假设统计量任意依赖。 |
| 3 | 所有拒绝都是误拒。此时 FDR 恰好等于至少拒绝一次的概率，也就是[本稿定理 1](../../preprints/001-gaussian-simes/low-dimensions/paper.zh-CN.pdf#page=2)研究的三项 Simes 拒绝概率。 |

### 两份论证若成立，可以推出什么

在最后一种情形下，将三个 p 值从小到大排列。BH 至少拒绝一次，当且仅当以下三个条件中至少有一个成立。

$$
p_{(1)}\le q/3 \quad\lor\quad p_{(2)}\le 2q/3 \quad\lor\quad p_{(3)}\le q.
$$

本稿定理 1 给出该事件的概率在每个 $0<q<1$ 下都不超过 $q$，包括相关矩阵奇异的情形。**如果 Meng 的命题 3 和本稿定理 1 的论证都正确，合并以上四种情况，就能在这一模型下对三项检验、任意均值向量和全部显著性水平给出 BH 错误发现率控制。**

Meng 的推论 4(i) 已排除真实零假设少于三个的反例。结合上述推导，任何水平下的反例都至少需要四项检验。Meng 已在 5% 水平得到这个下界。这里的条件性推论将下界扩展到全部水平。

涉及非零均值时，必须用到表中另外几行的论证。本稿定理 1 本身只讨论全局零假设。以上是对照两份工作得到的条件性推论，仍待独立复核，与 Meng 在更高维数中给出的反例相容。[Tan 等人 12 月 14 日的补充稿](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md)也直接讨论了三项任意均值的情形，覆盖所有不超过 10% 的水平。

[六项工作对比表](#三项检验与已有结果的比较) · [12 月 14 日的三项证明原稿](https://github.com/FrancisXZhang/open-problems-with-ai/blob/cb766f5f45a632949e246ac54b680e65661a04c2/statistics/gaussian-simes/notebook/573-576/573-three-levels.md)

## 已发表的研究

- R. J. Simes（1986）。[最初的检验方法与独立情形的等号](https://doi.org/10.1093/biomet/73.3.751)。
- E. Samuel-Cahn（1996）。[二元问题](https://doi.org/10.1093/biomet/83.4.928)。本篇第 3 节单独给出所用的条件概率证明。
- S. K. Sarkar（1998）。[多元二阶全正条件下的精确结果](https://doi.org/10.1214/aos/1028144846)。
- A. Prékopa（1973）。[边际积分保持对数凹性](https://acta.bibl.u-szeged.hu/14411/)。

## 预印本

- Xianyang Zhang（2026）。[双侧高斯检验的精确 Simes 不等式](https://arxiv.org/pdf/2611.02513v1#page=7)。定理 2.1 给出每个固定维数下一致的充分小水平区间，定理 3.1 和推论 3.2 覆盖三项 5% 及其邻域。份额分解见附录 A 和 C。
- Zijian Wei（2026）。[高斯依赖下 BH 程序的错误发现率一致性](https://arxiv.org/abs/2611.40273v1)。常数因子大于一的界并不推出全局零假设下的精确结论。参见补充材料 S5。

## 公开工作稿

- [Yolanda101 第二版](https://github.com/Yolanda101/gaussian-simes-research)。若干三项相关族在全部水平下成立，任意三项相关阵也有共同的高水平区间。
- [Yu-Jusang](https://github.com/Yu-Jusang/simes-four-gaussian)。四项任意相关在 5% 成立。
- Zhehan Tan、Di Wu、Xizhi Yang、Jialuo Zhang 参与的[高斯 BH 研究第 1.4.0 版](https://github.com/mrzhsz3210/gaussian-bh-research/releases/tag/v1.4.0)中，[三项补充稿](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md)覆盖至 10%，[四项补充稿](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/uniform.md)覆盖至 5%。两者还讨论任意高斯均值。本文四项低水平的范围已全部包含在其全局零假设结论中。
