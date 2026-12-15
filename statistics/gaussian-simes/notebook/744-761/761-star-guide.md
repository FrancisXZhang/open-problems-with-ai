# 761　Adding one correlated test / 加入一项相关检验

2026-12-15 · Drafts awaiting independent review / 证明草稿待独立复核

## Model / 模型

Start with independent standard normals $X_1,\ldots,X_n,N$. Add a standardized linear combination $Y$. Only this extra test can be correlated with the original tests. Give the original tests positive masses $t_i$ and the new one mass $s$. The masses already include the significance level.\
从相互独立的标准正态变量出发，增加一个标准化线性组合。每条相关都涉及新增项。原检验的质量为 $t_i>0$，新增项的质量为 $s>0$，质量已经乘过显著性水平。

$$
 Y=\sum_i r_i X_i+\sqrt{1-R^2}N,\qquad
 R^2=\sum_i r_i^2\le1,\qquad T=\sum_i t_i,\qquad\alpha=T+s<1 .
$$

With two-sided Gaussian p-values, reject if some nonempty subset has all its p-values at most its total mass. Write $F(s)$ for this probability. Equal masses give the usual Simes rule.\
若有非空子集，其中每个双侧高斯 p 值均不超过子集质量和，就拒绝。记拒绝概率为 $F(s)$。所有质量相等时即通常的 Simes 规则。

## Main claims / 主要结论

**[Small levels / 小水平](760-star-endpoints.md)**　Let $r=\max_i|r_i|$ and $\ell(x)=1+\log(1/x)$. The draft proves that there are absolute constants $a,c>0$ such that\
令 $r$ 为最大绝对相关，$\ell(x)=1+\log(1/x)$。草稿给出绝对常数 $a,c>0$ 的存在性结论，

$$
 0<\alpha\le a,\qquad \min(R^2,1-r^2)\ell(s)\le c\,\ell(\alpha)
 \quad\Longrightarrow\quad F(s)\le\alpha .
$$

Equality in this range requires independence or exact duplication up to sign. The original masses can differ by arbitrarily large factors. The constants have no numerical calibration.\
这个范围内只有独立或完全复制（允许反号）能取等号。旧项质量比可任意大。尚无适合直接代入的数值常数。

**[Initial rate / 初始增速](751-sharp-entry.md)**　For fixed original data laws and masses, take the right derivative at zero. Then take the supremum over all finite tables at fixed $T$, excluding independence and exact duplication. The draft gives\
先固定每张表的联合分布与质量，在新增质量为零处求右导数。再对总质量为 $T$ 的所有有限表取上确界，排除独立和完全复制。草稿得到

$$
 \sup F'(0+)=\frac{1+T}{2}+o(T)\qquad (T\downarrow0).
$$

Two original tests suffice to approach the lower bound. An exact copy has derivative 1. The order of limits matters.\
两个旧检验就能逼近下界。若先设为完全复制，导数为 1。两种极限顺序的区别是实质性的。

## Proof map / 证明索引

| Notes / 笔记 | Role / 内容 |
| --- | --- |
| [744](744-free-arcs.md)–[745](745-orbit-obstruction.md) | A circular representation. Fixing relative positions can amplify the increment without bound. / 圆周表示。固定相对位置后，新增量的放大倍数没有统一上界。 |
| [746](746-forced-membership.md)–[748](748-small-level-insertion.md) | Inclusion probabilities and Gaussian tails given the selected labels. / 强制入选的标签概率和条件高斯尾界。 |
| [749](749-single-pair.md)–[751](751-sharp-entry.md) | A two-variable upper comparison and the derivative bound. / 二元比较与初始增速。 |
| [752](752-weighted-exponential.md)–[754](754-star-range.md) | Exponential moments and the cost of separating nearly identical tests. / 加权指数矩及接近复制时的严格余量。 |
| [755](755-star-density.md)–[758](758-star-logarithms.md) | High-order derivatives, pivotal intervals, pairwise bounds and summation after removing independent tests. / 高阶导数、临界带、二元余量和消去独立项后的求和。 |
| [759](759-unequal-pair.md)–[760](760-star-endpoints.md) | A small original mass in the nearly duplicate pair and the combined criterion. / 近复制对中旧项质量极小的情形与统一判别。 |

## Checks / 核验

[First check](../checks/audit_forced.py) · [Log](../results/forced-audit.txt)　Integer grids and rational sign counts cover 102,426 circular comparisons, 196,405 labelled samples counted across cuts, and 68 merger identities. Floating-point calculations compare 30 finite increments with derivatives, 240 moved cutoffs and 240 pairs of integrals in different coordinates.\
整数网格与有理数符号计数覆盖 102,426 次圆周比较、按不同切分累计的 196,405 个带标签样本和 68 个合并恒等式。浮点计算核对 30 次增量与导数、240 次门槛移动和 240 对不同坐标下的积分。

[Second check](../checks/audit_star_mixed.py) · [Log](../results/star-mixed-audit.txt)　Exact arithmetic compares 27 density derivatives using Taylor coefficients and spatial derivatives. The code also checks 47,727 grids for the support of the mixed difference and 8,290 fixed inputs for independent deletion.\
有理数运算对照 Taylor 系数与空间偏导，检查 27 个密度导数。另核对 47,727 组数据上的混合差分支撑及 8,290 组固定数据上的独立项消去公式。

The checks do not certify the analytic limits or establish a result for arbitrary correlation matrices. The general conjecture remains unresolved in this project.\
有限核验不覆盖解析极限。对一般相关矩阵的猜想，本项目仍未得到完整证明或严格反例。
