# 1205　两对高斯检验 / Two pairs of Gaussian tests

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想在本项目尚未解决。\
Computer-assisted drafts awaiting independent review. The general conjecture remains unresolved here.

[命题与证明 / Result and proof](1203-four-pairs.md) · [核查范围 / Verification](1204-pairs-review.md)

## 条件 / Conditions

把四个联合高斯检验分成两对，每对内部独立，以 $C$ 记两对之间的 $2\times2$ 相关矩阵。令 $\rho\ge\lambda$ 为它的两个奇异值。最大的 $\rho$ 表示两对分别取标准化线性组合后可以达到的最大绝对相关。下列任一条件足够。

Split four jointly Gaussian tests into two pairs. Within each pair the coordinates are independent. Write $C$ for the $2\times2$ matrix of correlations between pairs. Its larger singular value $\rho$ is the maximum absolute correlation between standardized linear combinations, one from each pair. Write $\lambda$ for the smaller one. Either condition suffices.
$$
           \rho\le0.9\qquad\text{or}\qquad |\det C|=\rho\lambda\le10^{-4}.
$$
取标准正态边际和双侧 p 值 $p_i=2\Phi(-|Z_i|)$。草稿在全部 $0<\alpha<1$ 上得到\
With standard normal margins and two-sided p-values $p_i=2\Phi(-|Z_i|)$, the draft gives, at every $0<\alpha<1$,
$$
           \Pr\{\exists k\le4:\ p_{(k)}\le k\alpha/4\}\le\alpha .
$$
等号恰在合并相同 p 值后各组相互独立时成立。若每对内部绝对相关至多 $10^{-10}$，对两组分别标准化后检查同样的奇异值条件即可。检验仍用原来的坐标。[1203](1203-four-pairs.md) 给出标准化公式及对四个集中组的推论。

Equality holds exactly when the groups left after merging identical p-values are independent. Within-pair absolute correlations up to $10^{-10}$ are also allowed when the singular values are computed after whitening each pair. The tests still use the original coordinates. [Note 1203](1203-four-pairs.md) gives the formula and a consequence for four concentrated groups.

## 例子 / Examples

取 $C=t\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)/\sqrt2$，则两个奇异值均为 $t$。下表最后一行只表示本判据的适用边界。\
Let $C=t\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)/\sqrt2$, with both singular values equal to $t$. The last row illustrates the limit of these criteria.

| 组间矩阵 / Cross-correlation | 奇异值 / Singular values | 结论 / Outcome |
| --- | --- | --- |
| 四个元素均为 $1/2$ / All entries $1/2$ | $1,0$ | 整体奇异，严格成立 / Singular joint law, strict inequality |
| $t=0.9$ | $0.9,0.9$ | 四条边符号乘积为负，严格成立 / Negative product of edge signs, strict inequality |
| $t=0.98$ | $0.98,0.98$ | 两判据均不适用 / Neither criterion applies |

## 核心步骤 / Proof outline

* [1196](1196-rank-one-block.md) 至 [1200](1200-pairs-certificate.md) 先处理只有一个非零奇异值的情况。双重 Bernstein 递推控制内部区域。沿四条相关边同时积分，延伸到奇异边界。非常接近重合时另行合并。\
  [Notes 1196](1196-rank-one-block.md) through [1200](1200-pairs-certificate.md) treat rank one. A Bernstein recurrence in two sets of variables handles the interior. An integral along all four correlations reaches the singular boundary. Nearly identical directions use a separate merging argument.
* [1201](1201-pairs-modes.md) 按六个接受类别分解事件，给出适用于两个奇异值的余项界。[1202](1202-pairs-spectrum.md) 只删除能证明贡献非负的系数，再控制各阶矩阵范数。\
  [Note 1201](1201-pairs-modes.md) decomposes the event into six acceptance classes and bounds the remainder for two singular values. [Note 1202](1202-pairs-spectrum.md) uses a matrix norm bound after removing selected contributions with provable sign.
* $0<\alpha\le0.05$ 和 $0.9999\le\alpha<1$ 由 [1060](../1046-1062/1060-four-low.md) 和 [580](../577-582/580-four-high.md) 的四项任意相关草稿处理。\
  The two endpoint ranges use earlier drafts for arbitrary four-test correlations in [1060](../1046-1062/1060-four-low.md) and [580](../577-582/580-four-high.md).

在 statistics/gaussian-simes 中运行以下命令。依赖及抽查范围见 [1204](1204-pairs-review.md)。\
Run from statistics/gaussian-simes. See [1204](1204-pairs-review.md) for dependencies and the scope of the checks.

~~~sh
python3 -B replay.py --rank-one-pairs
~~~
