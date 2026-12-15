# 1216　两组高斯检验 / Two groups of Gaussian tests

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想在本项目尚未解决。\
Computer-assisted drafts awaiting independent review. The general conjecture remains unresolved here.

## 结论 / Results

把 $m=d+e$ 个联合高斯标准正态变量分为两组，每组内部独立，组间相关矩阵 $C$ 的符号任意。写
$$
   R=\begin{pmatrix}I_d&C\\ C^\top&I_e\end{pmatrix},\quad
   \rho=\|C\|_{\rm op},\quad p_i=2\Phi(-|Z_i|).
$$
$\rho$ 是从每组各取一个方差为 1 的线性组合所能得到的最大相关。以下每一行都保证对所有 $0<\alpha<1$，
$$
       \Pr\{\exists k\le m:\ p_{(k)}\le k\alpha/m\}\le\alpha.
$$
等号恰在全部变量独立时成立。

Take jointly Gaussian standard normal variables in two groups, with independence within each group. The cross-correlation matrix $C$ may have either sign in each entry. Its operator norm $\rho$ is the largest correlation between two unit-variance linear combinations, one from each group. Each row gives the two-sided Simes inequality at every level, with equality exactly under joint independence.

| 分组 / Group sizes | 条件 / Sufficient condition | 证明 / Proof |
| --- | --- | --- |
| $2+2$ | $\rho\le0.98$ | [两个角度 / Two angles](1209-mixed-angles.md) · [证书 / Certificate](1210-mixed-certificate.md) · [结论 / Theorem](1211-four-split.md) |
| $1+4,\ 2+3$ | $\rho\le0.85$ | [展开 / Expansion](1212-block-transfer.md) · [小水平 / Small levels](1213-small-blocks.md) · [证书 / Certificate](1214-block-certificate.md) |
| $1+5,\ 2+4,\ 3+3$ | $\rho\le0.85$ | [展开 / Expansion](1212-block-transfer.md) · [小水平 / Small levels](1213-small-blocks.md) · [证书 / Certificate](1214-block-certificate.md) |

四项的改进是允许较小奇异值在 $[0,\rho]$ 中任取。例如 $0.98,0.6$ 这对奇异值现已包括在内。[1211](1211-four-split.md) 也允许显式范围内的微小组内相关。五项、六项在 $0<\alpha\le0.001$ 时，只需所有组间相关的绝对值不超过 $0.999$，可含奇异相关阵。

For four tests the smaller singular value can now be anywhere in $[0,\rho]$, including the example $0.98,0.6$. [Note 1211](1211-four-split.md) also gives an explicit allowance for small within-pair correlations. For five or six tests at levels up to $0.001$, the entrywise bound $|C_{ij}|\le0.999$ suffices and can include singular models.

## 证明要点 / Main arguments

* [1209](1209-mixed-angles.md) 中两个旋转角的影响可部分保留到各阶求和之后。双重分部求和同时覆盖两个奇异值。[1210](1210-mixed-certificate.md) 检查 1,781 个相接的水平区间。\
  [Note 1209](1209-mixed-angles.md) retains a common angular term across degrees. Two summations by parts bound both singular values simultaneously. [Note 1210](1210-mixed-certificate.md) checks 1,781 adjoining level intervals.
* [1212](1212-block-transfer.md) 对任意有限组大小，从对称张量的两个不同位置取出 $\|C\|_F^2/\sqrt{de}$，再将每条边上的不同次幂先合并。对五项、六项，[1214](1214-block-certificate.md) 的 601 和 805 个区间给出 $0.001\le\alpha<1$ 上的下界 $\alpha-F\ge10^{-8}(1-\alpha)\|C\|_F^2$，其中 $F$ 为拒绝概率。\
  For any two finite group sizes, [Note 1212](1212-block-transfer.md) uses two different tensor factors to extract $\|C\|_F^2/\sqrt{de}$ and retains a polynomial for each cross-correlation. For five and six tests, [Note 1214](1214-block-certificate.md) covers 601 and 805 intervals respectively and proves the displayed margin for the rejection probability $F$.
* [1215](1215-uniform-blocks.md) 用这个余量处理趋于 1 的水平。允许任意多项聚为五个或六个紧密组，各组总权重接近相等，组代表的相关阵接近上表相应的两组模型。组内成员的 p 值不必完全相同。允许的偏差只证明存在，未给出数值。\
  [Note 1215](1215-uniform-blocks.md) uses this margin near level one. Arbitrarily many tests may form five or six tight clusters of nearly equal total weight, provided their representatives are close to the corresponding model in the table. Members need not have identical p-values. The tolerance is existential.

## 复核与局限 / Verification and limits

区间核验说明及交叉检查见 [1210](1210-mixed-certificate.md)、[1213](1213-small-blocks.md) 和 [1214](1214-block-certificate.md)。未形式化，未核定文献优先权。尚缺一般四项的中间水平证明，也没有把这些结构条件从任意维度的推导中去掉。\
The checks and their scope are documented in [1210](1210-mixed-certificate.md), [1213](1213-small-blocks.md) and [1214](1214-block-certificate.md). There is no formal verification or priority claim. The middle range for unrestricted four-test correlations and the unrestricted finite-dimensional conjecture remain open in this project.
