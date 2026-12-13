# 325–330 · Conditions on the correlation matrix / 从相关矩阵判断

[Finite bound / 有限维判据](327-raw-spectrum.md) · [Row counts / 逐行计数](328-neighbor-profile.md) · [Low rank / 低秩例子](330-logarithmic-rank.md)

**Partial results, pending independent review / 局部草稿，待独立复核**

For sufficiently many equally weighted tests, the draft gives a strict two-sided Gaussian Simes bound for every $0<\alpha\le0.05$ if both inequalities below hold.\
等权检验数充分大，且下列两式同时成立时，草稿给出整个 $0<\alpha\le0.05$ 的严格界。

$$
 \max_{i\ne j}|\rho_{ij}|\le0.59,\qquad
 \min_i\#\{j:|\rho_{ij}|\ge0.50\}\ge\frac{m}{(\log m)^{1/10}}.
$$

The required fraction of neighbors tends to zero. Their sets may overlap. The cutoff in $m$ is unknown. A separate [row mean square bound](329-vanishing-energy.md) allows all off-diagonal correlations to tend to zero.\
每行所需的邻居比例可降到零，各行邻居可以重叠。维数起点未知。另一条[行平均平方界](329-vanishing-energy.md)允许所有非对角相关都趋于零。

[Note 330](330-logarithmic-rank.md) gives a singular family with both signs of correlation and rank at most $152\log m$. Its rank rules out the residual condition of [Note 324](../319-324/324-both-limits.md). The general conjecture remains open here.\
第 330 篇给出秩至多为 $152\log m$ 的奇异例子，既有正相关也有负相关。其秩排除了第 324 篇的残差条件。一般猜想仍未解决。

[325 · Slices / 截面](325-terminal-slices.md) → [326 · Finite thresholds / 有限门槛](326-horizon.md) → [327 · Spectrum / 谱条件](327-raw-spectrum.md) · [Checks / 复算](../../REPRODUCE.md)
