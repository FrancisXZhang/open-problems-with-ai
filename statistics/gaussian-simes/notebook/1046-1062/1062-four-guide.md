# 1062　Four Gaussian tests at levels up to 5% / 四项高斯检验在 5% 及以下

[Theorem and proof / 定理与总证明](1060-four-low.md) · [Checks / 复算与依赖](1061-four-review.md)

## Result / 结论

For four standard Gaussian coordinates with any joint Gaussian correlation matrix, use the two-sided p-values $p_i=2\Phi(-|Z_i|)$. The computer-assisted draft gives
$$
  \Pr\left(\min_{1\le k\le4}\frac{4p_{(k)}}{k}\le\alpha\right)
     \le \alpha,\qquad 0<\alpha\le 0.05 .
$$
It allows singular matrices and any pattern of signs. Equality holds precisely when all off-diagonal entries are in $\{-1,0,1\}$. Equivalently, after identifying copies of the same p-value, the different groups are independent.

对任意四个联合高斯的标准正态变量，使用双侧 p 值。计算机辅助证明草稿给出上述不等式，允许奇异相关矩阵及任意正负相关。等号恰好对应所有非对角元都属于 $\{-1,0,1\}$。把相同的 p 值合并后，各组相互独立。

For example, at 5% the four sorted p-values are compared with 0.0125, 0.025, 0.0375 and 0.05. Under the joint null the chance of at least one crossing is at most 5%. If even one pair has absolute correlation strictly between zero and one, the bound is strict.

例如在 5% 水平，按顺序比较的四个门槛是 0.0125、0.025、0.0375 和 0.05。在联合零假设下，至少一项过线的概率至多为 5%。只要某一对相关绝对值严格介于 0 和 1 之间，概率就严格小于 5%。

## Proof map / 证明路线

[Note 1046](1046-four-boundary.md) expresses the difference between the level and rejection probability as a sum over ordered pairs. The two remaining coordinates affect which threshold is active. Depending on the correlation matrix, the proof bounds that effect in three different ways.

[1046](1046-four-boundary.md) 将显著性水平与拒绝概率的差写成所有有序对的贡献之和。另两项会改变当前使用的门槛。根据相关矩阵的结构，证明分三种方式处理这种影响。

| Case / 情形 | Main argument / 主要方法 |
| --- | --- |
| All absolute correlations at most 0.5 / 所有相关绝对值至多 0.5 | [Triangle bounds](1048-four-triangles.md) split the errors by the third label. / 按第三个标签分摊误差。 |
| Three coordinates with all three absolute correlations at least 0.6 / 有三项两两相关绝对值均至少为 0.6 | Count the [Gaussian perimeter](1049-member-perimeter.md) where a coordinate first joins the selected set. In parts of the proof the count is restricted to a [slab](1054-relative-perimeter.md). [Merge three directions](1057-four-merging.md) if they nearly coincide. / 计算标签首次入选时的高斯边界测度，必要时只取条带内的部分。三方向极近时一起合并。 |
| Remaining matrices / 其余矩阵 | Average [both orientations](1051-maximum-edge.md) of a pair attaining the largest absolute correlation. For a [near coincidence](1058-four-close.md) change the integration scale or merge the pair and prove a [weighted triple bound](1059-four-weighted.md). / 对最大相关的一对取两个方向的平均。极近时改变积分尺度，或合并两项并证明不等权三项的界。 |

The analytic reductions are separate from the eight [arithmetic checks](1061-four-review.md). Two implementations reproduce the most involved two-direction bounds with different grids and different treatments of the normal tails. Neither checks the analytic proof itself. The work awaits independent review and has no claim of priority.

解析归约与八份[算术核验](1061-four-review.md)分开记录。双方向估计最繁复，另用一份程序更换网格及正态尾概率的算法复算。这些程序没有验证解析证明本身。草稿待独立复核，不主张学术优先权。

**Scope / 范围**　This result concerns exactly four equally weighted tests and equal replication of all four. The proof does not settle arbitrary numbers of tests or all levels for four tests.\
本结论适用于四项等权及其等量复制。任意项数和四项的全部水平尚未解决。
