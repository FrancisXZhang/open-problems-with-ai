# How much mass has to gather near a unit direction?
# 方向接近单位长度时，附近需要多大质量？

**Conditional result, awaiting independent review.** A strict counterexample would yield the minimizing model in [650](../650-652/650-one-point-increment.md). This draft excludes some ways its support could accumulate at the unit sphere. The full conjecture remains unresolved here.\
**条件结论，待独立复核。** 若存在严格反例，就有[第 650 篇](../650-652/650-one-point-increment.md)选出的最小模型。本组笔记排除了这种模型的支撑点向单位球面聚集的部分方式。一般猜想仍未解决。

Suppose $x_n$ are interior points of the support in the norm topology, converging in norm to a unit vector. Let $\tau_n=\sqrt{1-\|x_n\|^2}$ be the standard deviation of the private noise. The proposed necessary condition is\
设 $x_n$ 是单位球内部的范数支撑点，按范数趋于某个单位向量，令 $\tau_n=\sqrt{1-\|x_n\|^2}$ 表示私有噪声的标准差。草稿给出的必要条件为

$$
 \frac{\int (1-\langle x_n,w\rangle^2)^{-1/4}\,d\mu(w)}
      {\sqrt{\log(1/\tau_n)}}\longrightarrow\infty .
$$

[671](671-near-unit-tail.md) controls extreme p-values. [672](672-localized-noise.md) and [673](673-noise-overlap.md) apply the [second variation](../653-670/665-signed-directions.md) after sharing noise within a small group. [674](674-concentration-obstruction.md) gives the opposite bound needed to deduce the displayed condition. [675](675-logarithmic-band.md) compares two explicit sequences.\
[671](671-near-unit-tail.md) 控制极小 p 值。[672](672-localized-noise.md) 和 [673](673-noise-overlap.md) 在一小组方向内共享噪声后，应用[二阶条件](../653-670/665-signed-directions.md)。[674](674-concentration-obstruction.md) 给出推导上式所需的另一侧估计。[675](675-logarithmic-band.md) 比较两组显式序列。

These notes are analytic. The discrete and numerical tests for earlier formulas do not verify the concentration argument. It leaves open highly concentrated sequences and models supported entirely on the sphere.\
本组为解析推导。先前对基础公式的离散和数值检查没有验证这个集中条件。高度集中的序列、完全位于球面上的模型等情形仍待处理。
