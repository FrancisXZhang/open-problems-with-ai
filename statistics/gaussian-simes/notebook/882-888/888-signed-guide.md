# 888　Keeping the correlation signs / 保留相关符号

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Main bound / 主要结论](887-uniform-error.md) · [Series check / 级数核验](../checks/audit_signed_series.py) · [Mapping check / 映射核验](../checks/audit_hit_times.py)

**The general two-sided Gaussian Simes conjecture remains unresolved here.** For every positive weight vector and every $0<\alpha<1$, a sufficient condition in this draft is\
**一般双侧高斯 Simes 猜想仍未解决。** 本篇草稿中，适用于全部正权重与全部水平的一个充分条件为
$$
 \boxed{\quad\|R-I\|_{\rm op}\le
   \min\left\{2^{-447},\frac{2^{-48}}{1+\tfrac12\log(m+1)}\right\}.\quad}
$$
The left side is the largest absolute deviation of an eigenvalue of the correlation matrix from 1. The radius is extremely small. The second term still tends to zero as the dimension grows. [884](884-log-spectrum.md) defines the test and gives an alternative radius that may be larger in smaller dimensions.\
左侧是相关矩阵各特征值偏离 1 的最大绝对值。这个半径极小，第二项随维数趋于无穷仍会趋于零。[884](884-log-spectrum.md) 给出检验定义和另一种半径，在较小的维数下可能更大。

## Why the signs matter / 为什么保留符号

For a concrete example, put $S_1=(1)$ and $S_{2q}=\left(\begin{smallmatrix}S_q&S_q\\ S_q&-S_q\end{smallmatrix}\right)$. Take\
作为例子，令 $S_1=(1)$，$S_{2q}=\left(\begin{smallmatrix}S_q&S_q\\ S_q&-S_q\end{smallmatrix}\right)$，取
$$
 R=I+\frac{r}{\sqrt q}
       \begin{pmatrix}0&S_q\\ S_q^\top&0\end{pmatrix},
 \qquad q=2^l,\quad 0<r<1 .
$$
Since $S_q S_q^\top=qI$, the norm of $R-I$ equals $r$. Taking entrywise absolute values gives norm $r\sqrt q$. At $q=1024$ the two values differ by a factor of 32. This compares the quantities measured by the two conditions.\
由 $S_q S_q^\top=qI$，$R-I$ 的算子范数恰为 $r$。若先逐项取绝对值，算子范数变成 $r\sqrt q$。例如 $q=1024$ 时，两种判据所测的量相差 32 倍。

## Proof map / 证明路线

- [882](882-signed-series.md) collects even Gaussian Hermite moments in one determinant. An expansion of its logarithm keeps the signs inside matrix products. [883](883-signed-marks.md) treats the three ways two edges can overlap. [884](884-log-spectrum.md) applies these bounds to the star expansion.\
  [882](882-signed-series.md) 用一个行列式汇集偶次数高斯 Hermite 矩，在对数展开的矩阵乘积中保留符号。[883](883-signed-marks.md) 分别处理两条边的三种重合情况。[884](884-log-spectrum.md) 把这些界用于星形展开。
- [885](885-hit-times.md) estimates the probability of reaching several targets in a shared random mapping. [886](886-averaged-projection.md) applies the estimate at several scales. [887](887-uniform-error.md) gives a uniform error estimate. A dependence on the dimension remains in the separate bound on each star.\
  [885](885-hit-times.md) 估计在同一张随机映射中命中多个终点的概率。[886](886-averaged-projection.md) 在多个尺度上应用这个界。[887](887-uniform-error.md) 得到统一误差界。单个星形的下界仍有维数依赖。

The [series output](../results/signed-series-audit.txt) records 660 determinant coefficients through degree 7, with second derivatives checked against Gaussian pairings. The [mapping output](../results/hit-times-audit.txt) compares 27,631 maps with starting points to an independent enumeration of label sequences. The finite checks leave the analytic bounds and the Poisson argument for separate review.\
[级数记录](../results/signed-series-audit.txt) 核对了七阶以内的 660 个行列式系数，二阶导数另用高斯配对计数检查。[映射记录](../results/hit-times-audit.txt) 把 27,631 种映射与起点的组合和独立枚举的标号序列作比较。解析界与 Poisson 过程论证仍需另行复核。
