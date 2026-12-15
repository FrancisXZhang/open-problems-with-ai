[English](README.md)　|　**中文**

# 325–330 · 从相关矩阵判断

[有限维判据](327-raw-spectrum.md) · [逐行计数](328-neighbor-profile.md) · [低秩例子](330-logarithmic-rank.md)

**局部草稿，待独立复核**

等权检验数充分大，且下列两式同时成立时，草稿给出整个 $0<\alpha\le0.05$ 的严格界。

$$
 \max_{i\ne j}|\rho_{ij}|\le0.59,\qquad
 \min_i\#\{j:|\rho_{ij}|\ge0.50\}\ge\frac{m}{(\log m)^{1/10}}.
$$

每行所需的邻居比例可降到零，各行邻居可以重叠。维数起点未知。另一条[行平均平方界](329-vanishing-energy.md)允许所有非对角相关都趋于零。

第 330 篇给出秩至多为 $152\log m$ 的奇异例子，既有正相关也有负相关。其秩排除了第 324 篇的残差条件。一般猜想仍未解决。

[截面](325-terminal-slices.md) → [有限门槛](326-horizon.md) → [谱条件](327-raw-spectrum.md) · [复算](../../REPRODUCE.zh-CN.md)
