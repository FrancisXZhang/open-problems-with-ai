# 861　Two criteria for unequal weights / 不等权检验的两个判据

2026-12-15 · Proof drafts awaiting independent review / 证明草稿待独立复核

[Signed spectrum / 带符号谱](857-signed-spectrum.md) · [Row sums / 行和](860-unweighted-rows.md) · [Checks / 程序](../checks/audit_signed_spectrum.py) · [Output / 记录](../results/signed-spectrum-audit.txt)

Let $Z$ be centered Gaussian with correlation matrix $R$ and unit variances. Take arbitrary positive weights summing to 1. Write $F$ for the probability that some nonempty set $S$ satisfies $2\Phi(-|Z_i|)\le\alpha\sum_{j\in S}w_j$ for all $i\in S$. Equal weights give the usual Simes test.\
设 $Z$ 为中心高斯向量，边际方差为 1，相关矩阵为 $R$。取和为 1 的任意正权重。若某个非空集合中每一项的双侧 p 值都不超过显著性水平乘以集合总权重，就拒绝。记拒绝概率为 $F$。等权即原 Simes 检验。

**Either condition below gives $F\le\alpha$, strictly if $R\ne I$.** Both are sufficient conditions with very small constants. The general problem remains open here.\
**以下任一条件均给出 $F\le\alpha$，只要 $R\ne I$ 就严格。** 两条充分条件的常数都很小，一般问题仍未解决。

## 1　One bound for every level / 同一个界覆盖所有水平

Set $D_{ii}=\sqrt{\log(e/w_i)}$ with off-diagonal entries zero. The criterion in [857](857-signed-spectrum.md) is\
取对角矩阵 $D$，第 $i$ 个对角元为 $\sqrt{\log(e/w_i)}$。[857](857-signed-spectrum.md) 的条件为
$$
 \|D(R-I)D\|_{\rm op}\le2^{-148}.
$$
This uses the original signs of the correlations. The example in [857 §3](857-signed-spectrum.md) has bounded signed norm and unbounded norm after taking entrywise absolute values as the dimension grows. The [absolute value criterion](../847-852/851-weighted-operator.md) has a larger numerical constant.\
这里保留相关系数的正负号。在 [857 第 3 节](857-signed-spectrum.md) 的例子里，随着维数增长，保留符号时范数有界，逐项取绝对值后范数发散。[绝对值判据](../847-852/851-weighted-operator.md)允许较大的数值常数。

## 2　One bound for every weight vector / 同一个界覆盖所有权重

Fix $0<\alpha_0<1$. The criterion in [860](860-unweighted-rows.md) works for every finite number of tests, all positive weights and every $0<\alpha\le\alpha_0$ when\
给定 $0<\alpha_0<1$。只要满足下式，[860](860-unweighted-rows.md) 就适用于任意有限项数、所有正权重及所有 $0<\alpha\le\alpha_0$，
$$
 \max_i\sum_{j\ne i}|R_{ij}|\le 2^{-196}(1-\alpha_0)^6 .
$$
This bound shrinks as $\alpha_0$ approaches 1. There is also a version using the signed operator norm and the absolute row sum restricted to earlier tests in decreasing order of weight.\
这个范围在 $\alpha_0$ 趋近 1 时缩小。还有一个版本同时使用带符号算子范数，并按权重从大到小排列，只统计每行与排在它之前的项之间的绝对相关之和。

## Proof outline / 证明路线

- [853](853-analytic-split.md) splits an integral at a scale set by the number of active coordinates. [854](854-random-submatrix.md) averages the squared Gaussian density ratio over random principal submatrices.\
  [853](853-analytic-split.md) 按参与项的数量选取积分尺度。[854](854-random-submatrix.md) 在随机主子阵上对高斯密度比的平方积分取平均。
- [855](855-two-edge-derivatives.md) differentiates twice in correlations that avoid the smallest weight. [856](856-star-coefficients.md) handles the exceptions by counting stars and triangles. Together they give the first criterion.\
  [855](855-two-edge-derivatives.md) 避开最小权重，对其余相关求两次导数。[856](856-star-coefficients.md) 用星形和三角形处理例外。两者合成第一条判据。
- [858](858-star-reduction.md) keeps the entire star contribution for each center. [859](859-star-margin.md) gives an explicit lower bound on its margin. Together they give the second criterion.\
  [858](858-star-reduction.md) 对每个中心保留整个星形模型的贡献。[859](859-star-margin.md) 给出其余量的显式下界。两者合成第二条判据。

The checks use exact arithmetic for the coefficient identities, 81 inclusion profiles for random submatrices and 48,000 outside configurations. Analytic estimates still require independent review.\
程序用精确算术核验系数恒等式、81 组子阵抽取概率和 48,000 个外部配置。解析估计仍待独立审查。
