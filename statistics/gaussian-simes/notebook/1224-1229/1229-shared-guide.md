# 1229　两个和方向可完全重合 / Two pairs with a shared Gaussian direction

2026-12-15 · 计算机辅助证明草稿，待独立复核。一般猜想仍未在本项目解决。\
Computer-assisted drafts awaiting independent review. The general conjecture remains unresolved here.

## 结论 / Result

取四个联合高斯检验，边际均为标准正态，使用双侧 $p_i=2\Phi(-|Z_i|)$。允许重排和单独调号。若相关矩阵为
$$
 R_0=\begin{pmatrix}
  1&a&d&d\\ a&1&d&d\\ d&d&1&b\\ d&d&b&1
 \end{pmatrix},
 \qquad |a|,|b|\le0.75,\qquad 4d^2\le(1+a)(1+b),
$$
则所有 $0<\alpha<1$ 均有
$$
            \Pr\{\exists k\le4:\ p_{(k)}\le k\alpha/4\}\le\alpha .
$$
结论也适用于满足 $\sum_{i<j}|R_{ij}-(R_0)_{ij}|\le2\cdot10^{-6}$ 的任意四阶相关阵 $R$。等号恰在独立时成立。这里 $a=-r,b=-s$，与证明中的符号相对应。\
For four jointly Gaussian tests with standard normal margins and two-sided p-values, the two correlations within pairs may vary separately in $[-0.75,0.75]$. If the four correlations across the pairs are equal, their entire feasible range is covered. The conclusion extends to any correlation matrix within the displayed sum of absolute differences. Equality holds exactly at independence. Coordinate permutations and sign changes are allowed.

**奇异例子 / Singular example**　四个变量两两相关均为 $-1/3$ 时，它们的和恒为零。该矩阵有一个零特征值，[此前的谱区间](../1217-1223/1223-dense-guide.md) 无法覆盖。现在可以取 $a=b=d=-1/3$。例如在 $\alpha=0.5$，另行积分得拒绝概率属于 $[0.455570660468,0.455570660469]$。\
With every correlation equal to $-1/3$, the four variables sum to zero. The zero eigenvalue puts this case outside the [earlier spectral intervals](../1217-1223/1223-dense-guide.md). Taking $a=b=d=-1/3$ covers it at every level. A separate integration at level $0.5$ gives the displayed enclosure for the rejection probability.

## 证明与复算 / Proof and checks

1. [1224](1224-shared-direction.md) 给定每对的和方向，两个差方向独立。用 Hermite 系数把任意两个和方向的相关归入同一判据。\
   Conditional on the two sum coordinates, the differences are independent. A Hermite expansion bounds the full range of correlations between the sums, including both singular endpoints.
2. [1225](1225-shared-interpolation.md) 与 [1226](1226-shared-certificate.md) 用解析插值、区间积分和 320 个连续水平区间控制中段。小水平及高水平分别依赖 [1060](../1046-1062/1060-four-low.md) 和 [580](../577-582/580-four-high.md)，部分矩阵依赖 [1222](../1217-1223/1222-dense-levels.md)。\
   Analytic interpolation and interval quadrature cover 320 adjoining level intervals. The proof uses the earlier low, high and spectral bounds linked above.
3. [1227](1227-local-comparison.md) 给出适用于任意项数的概率变化界，要求二阶及三阶主子式具有正下界。[1228](1228-shared-levels.md) 给出定理、扰动范围、例子和四个紧密组的推广。\
   A comparison bound works in any dimension given positive lower bounds for principal minors of orders two and three. The theorem, perturbation radius, examples and extension to four tight clusters appear in Note 1228.

[主程序 / Main check](../checks/check_shared_pairs.py) · [输出 / Output](../results/shared-pairs.txt) · [交叉核验 / Cross-check](../checks/audit_shared_pairs.py) · [记录 / Log](../results/shared-pairs-audit.txt)

四个交叉相关任意变化的情形还缺统一论证。没有完成形式化验证，也不作首创声明。\
A uniform proof for unrestricted cross correlations is still missing. No formal verification or priority claim is made.
