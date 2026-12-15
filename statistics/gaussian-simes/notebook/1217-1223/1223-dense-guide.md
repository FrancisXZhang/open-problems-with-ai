# 1223　四到六项的完整谱区间 / Spectral intervals for four to six tests

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想在本项目尚未解决。\
Computer-assisted drafts awaiting independent review. The general conjecture remains unresolved here.

## 结论 / Results

令 $Z\sim N_m(0,R)$，其中 $R$ 是相关矩阵。令 $p_i=2\Phi(-|Z_i|)$ 并从小到大排序。若 $R$ 的所有特征值都在下表相应的闭区间内，则每个 $0<\alpha<1$ 均有
$$
   \Pr\{\exists k\le m:\ p_{(k)}\le k\alpha/m\}\le\alpha .
$$
等号恰在 $R=I$ 时成立。允许所有相关同时非零，符号任意。\
Take jointly Gaussian standard normal variables with correlation matrix $R$. If all eigenvalues fall in the corresponding closed interval below, the two-sided Simes inequality holds at every level. Equality holds exactly at independence. Every pair may be correlated, with mixed signs allowed.

| 项数 / Tests | 特征值范围 / Eigenvalues | 更简单的充分条件 / Simpler sufficient bound on $\max_{i\ne j}\lvert R_{ij}\rvert$ |
| ---: | --- | --- |
| 4 | $[0.15,1.85]$ | $17/60$ |
| 5 | $[0.25,1.75]$ | $3/16$ |
| 6 | $[0.30,1.70]$ | $7/50$ |

末列由最大绝对行和界得到。例如四个变量两两相关均可独立选择 $+1/4$ 或 $-1/4$。[定理与例子](1222-dense-levels.md)还给出一个绝对行和判据不能覆盖的混合符号例子。\
The last column follows from the maximum absolute row sum bound. For four tests one may select a correlation of $+1/4$ or $-1/4$ separately for each pair. [Theorem and examples](1222-dense-levels.md) also gives a mixed-sign example beyond the row sum bound.

## 证明路线 / Proof outline

1. [1217](1217-signed-projection.md) 利用事件在置换与反号下不变，平均各阶 Hermite 系数。内积的行列式公式给出任意有限维度的平方和界。\
   The acceptance event is invariant under permutations and sign changes. A determinant identity bounds the squared norm of each projected Hermite layer in any finite dimension.
2. [1218](1218-radial-mass.md) 对高斯二次型的偶次矩先给定各坐标绝对值，再对符号用 Jensen 不等式。扣除只含一条边的项以后，余下的总和非负。\
   Conditioning a Gaussian quadratic form on the coordinate magnitudes and applying Jensen’s inequality shows that the even moments retain a nonnegative remainder after single-edge contributions are removed.
3. [1219](1219-radial-bound.md) 每层提取一个公共系数，再控制偏差及无穷尾部。判据适用于任意有限维度，右端是否为正仍须另证。\
   One common coefficient per layer is separated before bounding the residual and the infinite tail. The bound applies in any finite dimension. Its positivity still needs proof in each application.
4. 小水平用四项的 [1060](../1046-1062/1060-four-low.md) 或五、六项的 [1220](1220-dense-small.md)。[1221](1221-dense-certificate.md) 的 3,771 个水平区间覆盖其余部分，包含趋于 1 的水平。[1222](1222-dense-levels.md) 还把结论推广到任意多项聚成四至六个紧密组的情形，组代表阵和组总权重须满足该篇的条件。\
   Small levels use [1060](../1046-1062/1060-four-low.md) or [1220](1220-dense-small.md). The remaining levels are covered by 3,771 adjoining intervals in [1221](1221-dense-certificate.md). [Note 1222](1222-dense-levels.md) extends the result to arbitrarily many tests in four to six tight clusters under conditions on the representatives and total weights.

## 范围 / Scope

本篇的谱区间不含奇异矩阵。对两组各自独立的特殊情形，[1216](../1209-1216/1216-blocks-guide.md) 仍允许更大的相关范围。本组笔记没有完成形式化验证，也不作首创声明。\
The spectral intervals exclude singular matrices. [Note 1216](../1209-1216/1216-blocks-guide.md) still covers a larger range for two groups with independence within each. No formal verification or priority claim is made.
