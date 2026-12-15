[English](README.md)　|　**中文**

# 方向接近单位长度时，附近需要多大质量？

**条件结论，待独立复核。** 若存在严格反例，就有[第 650 篇](../650-652/650-one-point-increment.md)选出的最小模型。本组笔记排除了这种模型的支撑点向单位球面聚集的部分方式。一般猜想仍未解决。

设 $x_n$ 是单位球内部的范数支撑点，按范数趋于某个单位向量，令 $\tau_n=\sqrt{1-\|x_n\|^2}$ 表示私有噪声的标准差。草稿给出的必要条件为

$$
 \frac{\int (1-\langle x_n,w\rangle^2)^{-1/4}\,d\mu(w)}
      {\sqrt{\log(1/\tau_n)}}\longrightarrow\infty .
$$

[671](671-near-unit-tail.md) 控制极小 p 值。[672](672-localized-noise.md) 和 [673](673-noise-overlap.md) 在一小组方向内共享噪声后，应用[二阶条件](../653-670/665-signed-directions.md)。[674](674-concentration-obstruction.md) 给出推导上式所需的另一侧估计。[675](675-logarithmic-band.md) 比较两组显式序列。

本组为解析推导。先前对基础公式的离散和数值检查没有验证这个集中条件。高度集中的序列、完全位于球面上的模型等情形仍待处理。
