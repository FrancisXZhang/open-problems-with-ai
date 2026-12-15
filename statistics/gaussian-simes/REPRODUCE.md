# Reproduction / 复算

## Three and four tests / 三项与四项

[Article / 论文](../../preprints/001-gaussian-simes/low-dimensions/) · [Lean 4 and Z3 / 形式化](formal/) · [Planar proof / 平面推导](notebook/1230-1231/1231-planar.md)

Run in statistics/gaussian-simes with Python 3.10+, assertions enabled, python-flint 0.9.0 and C++17. The paper option replays 17 distinct records. The planar option selects two of them. The contrast option separately checks [Note 1230](notebook/1230-1231/1230-second-contrast.md) against the stored margins for [Note 1226](notebook/1224-1229/1226-shared-certificate.md). Use the shared-pairs option to recompute those margins.

在统计项目目录执行。需要 Python 3.10 以上、开启断言、python-flint 0.9.0 及 C++17。首条命令核对论文的 17 份记录。第二条只复算其中的平面部分。第三条独立核对第 1230 篇，依赖已有的两对检验余量。最后一条可以重算这些余量。

~~~sh
python3 -B replay.py --paper
python3 -B replay.py --planar
python3 -B replay.py --contrast
python3 -B replay.py --shared-pairs
~~~

The [planar endpoint check](notebook/checks/check_flat_ends.py) verifies the merge and high-level bounds. The [mesh check](notebook/checks/check_flat_mesh.py) uses the [integer enumerator](notebook/checks/flat_mesh.cpp) for the grid sums. [Endpoint log](notebook/results/flat-ends.txt) · [Mesh log](notebook/results/flat-mesh.txt) · [Contrast log](notebook/results/second-contrast.txt). See [formal](formal/) for the separate command to check Lean.

平面部分分别核验合并与高水平界，以及网格与误差界。网格程序调用 C++ 整数枚举器。Lean 另按[形式化说明](formal/)运行。

## Earlier manuscripts / 早期稿件

[001 · Revision 4 / 第四版](../../preprints/001-gaussian-simes/paper.pdf) · [中文证明](notebook/250-fourteen-fifteenths.md) · [Programs / 程序](notebook/checks/) · [Logs / 输出](notebook/results/)

From the repository root, use Python 3 and a C++17 compiler. Set the environment variable `CXX` to the compiler executable if it is not named `c++`. The default run uses Python’s standard library and a temporary directory for the compiled check.\
从仓库根目录执行。基础复算使用 Python 3 标准库与 C++17 编译器。编译器命令默认为 `c++`，也可以用环境变量 `CXX` 指定。临时文件会自动清理。

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

| Check / 检查 | Reference output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_slack_bounds.py) | [Intervals / 区间](notebook/results/slack-bounds-checks.txt) |
| [Triple exponents / 三元组指数](notebook/checks/audit_slack_triples.cpp) | [10,918,199 + 542 boxes / 盒](notebook/results/slack-triples-checks.txt) |
| [Logarithm table / 对数表](notebook/checks/audit_slack_logs.py) | [300,000 enclosures / 区间](notebook/results/slack-logs-checks.txt) |
| [Real algebra with Z3 / 实代数](notebook/slack-lemmas.smt2) | [14 × unsat](notebook/results/slack-lemmas-checks.txt) |
| [Alternative grid with NumPy / 另一网格](notebook/checks/audit_slack_direct.py) | [Direct minimization / 直接取最小值](notebook/results/slack-direct-checks.txt) |

The first three rows run by default. With Z3 installed, use `--z3` for the first four. The full run includes the alternative grid.\
基础复算检查前三项。安装 Z3 后可用 `--z3` 检查前四项。完整复算包含第五项。

## Random mappings and rooted forests / 随机映射与有根森林

From this directory, use Python 3.10 or later with assertions enabled. The [audit](notebook/checks/audit_random_forest.py) uses the standard library.\
在本目录使用 Python 3.10 或更高版本，保留断言。[核验程序](notebook/checks/audit_random_forest.py)仅依赖标准库。

~~~sh
python3 -B replay.py --forest
~~~

The [recorded output](notebook/results/random-forest-audit.txt) covers 181 weight tables and 4,049,676 grid cells. These finite checks test identities and bounds in [Notes 603–604](notebook/603-606/). The analytic reduction and its limiting argument still require independent review.\
[复算记录](notebook/results/random-forest-audit.txt)覆盖 181 张权重表和 4,049,676 个网格单元。这些有限检查核对[第 603–604 篇](notebook/603-606/)中的恒等式与界。解析归约及极限论证仍待独立复核。

The same command also runs the [basin-size audit](notebook/checks/audit_basin_sizes.py). It enumerates 427,904 directed maps and compares the resulting counts with the formulas in [Note 609](notebook/607-614/609-basin-sizes.md). Another 45 tables check the formulas alone. The [output](notebook/results/basin-sizes-audit.txt) covers finite identities. The Gaussian inequalities need separate review.\
同一命令还运行[标签数核验](notebook/checks/audit_basin_sizes.py)。程序直接枚举 427,904 张映射，与[第 609 篇](notebook/607-614/609-basin-sizes.md)的公式核对，另用 45 张表只做公式间的比对。[记录](notebook/results/basin-sizes-audit.txt)只覆盖有限恒等式，高斯不等式仍需另行审查。

Two more standard-library checks accompany the [critical scale drafts](notebook/615-629/). The same command runs both.\
同一命令也运行[临界规模草稿](notebook/615-629/)所附的两项标准库核验。

| Check / 核对 | Scope / 范围 | Record / 输出 |
| --- | --- | --- |
| [Grouped counts / 分组计数](notebook/checks/audit_critical_groups.py) | 238,040 directed maps and 395,825 full grid cells / 随机映射与完整网格单元 | [Counts / 计数](notebook/results/critical-groups-audit.txt) |
| [Resampling / 有放回抽样](notebook/checks/audit_critical_witness.py) | 339,726 ordered samples, 495 direction checks and 760 parameter checks / 顺序样本、方向取整与常数 | [Counts / 计数](notebook/results/critical-witness-audit.txt) |

The last script checks small cases. It does not enumerate the full grid in [Note 629](notebook/615-629/629-finite-grid.md) or certify the limiting arguments.\
最后一项程序只检查小例子。[第 629 篇](notebook/615-629/629-finite-grid.md)的大规模网格未执行，极限论证有待独立复核。

The [barrier variation check](notebook/checks/audit_bridge_variation.py) also runs with this command. Its [output](notebook/results/bridge-variation-audit.txt) covers 263,424 comparisons of maxima, 317,952 perturbed tables and 12,645 ordered triples. These are discrete tests for [630–635](notebook/630-635/). They leave the Brownian and limiting arguments to analytic review.\
同一命令还运行[障碍变化核验](notebook/checks/audit_bridge_variation.py)。[记录](notebook/results/bridge-variation-audit.txt)覆盖 263,424 组最大值比较、317,952 张扰动表和 12,645 个有序三元组。[第 630 至 635 篇](notebook/630-635/)中的布朗运动与极限论证仍需单独审查。

The [score check](notebook/checks/audit_direction_score.py) for [636–649](notebook/636-649/) runs in the same group. Its [output](notebook/results/score-audit.txt) includes exact Hermite products, 26,355 interval checks and 216,000 insertion comparisons. A separate floating-point check compares formulas for one group. The probability bounds and limits need analytic review.\
同一命令还运行[第 636 至 649 篇](notebook/636-649/)的[分数核验](notebook/checks/audit_direction_score.py)。[记录](notebook/results/score-audit.txt)覆盖 Hermite 整系数乘积、26,355 个区间和 216,000 次新增项比较，另有单组模型的浮点计算。概率界与极限论证须单独审查。

The [atom check](notebook/checks/audit_atom_increment.py) for [650–652](notebook/650-652/) also runs here. Its [output](notebook/results/atom-increment-audit.txt) covers 3,900 rational comparisons and 67,680 discrete decisions.\
同一命令也运行[第 650 至 652 篇](notebook/650-652/)的[原子核验](notebook/checks/audit_atom_increment.py)。[记录](notebook/results/atom-increment-audit.txt)覆盖 3,900 次有理数比较和 67,680 次离散判定。

For [653–670](notebook/653-670/), the same command runs the [second variation checks](notebook/checks/audit_margin_variation.py). The [output](notebook/results/margin-variation-audit.txt) includes 60,750 jump comparisons, 65,536 last-prefix decisions and 24 floating-point comparisons. See [670](notebook/653-670/670-variation-checks.md) for the formulas and limitations.\
同一命令运行[第 653 至 670 篇](notebook/653-670/)的[二阶变化核验](notebook/checks/audit_margin_variation.py)。[记录](notebook/results/margin-variation-audit.txt)覆盖 60,750 次跳跃比较、65,536 次前缀判定和 24 次浮点比较，公式与局限见[第 670 篇](notebook/653-670/670-variation-checks.md)。

The [interval checks](notebook/checks/audit_cut_moments.py) for [676–689](notebook/676-689/) also run with this command. The [log](notebook/results/cut-moment-audit.txt) covers the inverse map, jump insertion, an algebraic cancellation and 117 floating-point comparisons. [Note 689](notebook/676-689/689-cut-moment-checks.md) documents the quadrature error and the limits of these checks.\
同一命令运行[第 676 至 689 篇](notebook/676-689/)的[区间核验](notebook/checks/audit_cut_moments.py)。[记录](notebook/results/cut-moment-audit.txt)覆盖逆像、增加跳跃、代数抵消和 117 组浮点比较。[第 689 篇](notebook/676-689/689-cut-moment-checks.md)说明求积误差和核验范围。

The [finite model checks](notebook/checks/audit_finite_directions.py) cover the reward, prefix identities, two-test acceptance and a numerical comparison of two ways to compute a correlation derivative. See the [log](notebook/results/finite-directions-audit.txt) and [scope](notebook/705-717/717-finite-guide.md).\
同一命令运行[有限模型核验](notebook/checks/audit_finite_directions.py)，包括奖励、前缀恒等式、两项接受判定和相关导数的两路数值比较。参见[记录](notebook/results/finite-directions-audit.txt)和[核验范围](notebook/705-717/717-finite-guide.md)。

The [projection checks](notebook/checks/audit_projection_cost.py) test prefix comparisons, boundary integrals and the first derivative of the normalization step. See the [log](notebook/results/projection-cost-audit.txt) and [scope](notebook/718-725/725-rank-guide.md).\
同一命令运行[降维核验](notebook/checks/audit_projection_cost.py)，检查前缀判定、边界积分和标准化的起点导数。参见[记录](notebook/results/projection-cost-audit.txt)和[核验范围](notebook/718-725/725-rank-guide.md)。

The [sphere checks](notebook/checks/audit_sphere.py) compare two Gaussian integral formulas and test counts for the grouping and mass estimates. See the [log](notebook/results/sphere-audit.txt) and [scope](notebook/726-736/736-sphere-guide.md).\
同一命令运行[球面方向核验](notebook/checks/audit_sphere.py)，比较两个高斯积分公式，核对分组及质量估计中的计数。参见[记录](notebook/results/sphere-audit.txt)和[核验范围](notebook/726-736/736-sphere-guide.md)。

The [coupling checks](notebook/checks/audit_transfer.py) test subset changes, shifts in Gaussian tails and radial thresholds. See the [log](notebook/results/transfer-audit.txt) and [scope](notebook/737-743/743-coupling-guide.md).\
同一命令运行[耦合核验](notebook/checks/audit_transfer.py)，检查子集变化、正态尾移动和临界半径。参见[记录](notebook/results/transfer-audit.txt)和[核验范围](notebook/737-743/743-coupling-guide.md)。

The [insertion](notebook/checks/audit_forced.py) and [mixed derivative](notebook/checks/audit_star_mixed.py) checks run with the same command. See the [scope](notebook/744-761/761-star-guide.md) and both logs for [insertion](notebook/results/forced-audit.txt) and [derivatives](notebook/results/star-mixed-audit.txt).\
同一命令运行[新增检验](notebook/checks/audit_forced.py)和[混合导数](notebook/checks/audit_star_mixed.py)两项核验。参见[核验范围](notebook/744-761/761-star-guide.md)、[新增检验记录](notebook/results/forced-audit.txt)和[混合导数记录](notebook/results/star-mixed-audit.txt)。

The [subset check](notebook/checks/audit_star_subsets.py) also compares the two Gaussian integrals in the [extension](notebook/762-769/769-star-extension.md). See the [log](notebook/results/star-subsets-audit.txt).\
同一命令运行[子集检查](notebook/checks/audit_star_subsets.py)，并比较[扩展证明](notebook/762-769/769-star-extension.md)中两种形式的高斯积分。参见[输出](notebook/results/star-subsets-audit.txt)。

The [mass and coupling check](notebook/checks/audit_root_weights.py) uses the same command. Its [log](notebook/results/root-weights-audit.txt) covers the finite identities in the [unequal weight extension](notebook/770-777/777-star-guide.md).\
同一命令运行[质量与耦合核验](notebook/checks/audit_root_weights.py)，[记录](notebook/results/root-weights-audit.txt)覆盖[不等权扩展](notebook/770-777/777-star-guide.md)中的有限恒等式。

The [group check](notebook/checks/audit_group_product.py) runs with the same command. Its [log](notebook/results/group-product-audit.txt) compares the [expansion over groups](notebook/778-787/787-group-guide.md) with direct sorting on integer grids.\
同一命令运行[多组核验](notebook/checks/audit_group_product.py)。[记录](notebook/results/group-product-audit.txt)将整数网格上的[多组展开](notebook/778-787/787-group-guide.md)与直接排序的结果比较。

The [bridge edge check](notebook/checks/audit_bridge_edges.py) uses the same command. It checks constants, kernel values, thresholds and regressions for the [tree criteria](notebook/788-797/797-forest-guide.md). See the [log](notebook/results/bridge-edges-audit.txt).\
同一命令运行[桥边核验](notebook/checks/audit_bridge_edges.py)。它检查[树形相关判据](notebook/788-797/797-forest-guide.md)中的常数、核函数值、门槛和回归系数。详见[记录](notebook/results/bridge-edges-audit.txt)。

The [triangle check](notebook/checks/audit_triangle_cutoff.py) uses the same command to enclose 13 [group thresholds](notebook/798-804/802-triangle-masses.md). The [log](notebook/results/triangle-cutoff-audit.txt) also records a negative local integral.\
同一命令运行[三元组核验](notebook/checks/audit_triangle_cutoff.py)，用有理数夹住 13 个[质量门槛](notebook/798-804/802-triangle-masses.md)。[记录](notebook/results/triangle-cutoff-audit.txt)还包含一个严格为负的局部积分。

The [sign check](notebook/checks/audit_equal_signs.py) uses this command for the [equal negative correlation bounds](notebook/805-817/816-equal-guide.md). Its [log](notebook/results/equal-signs-audit.txt) reports finite moment and interval comparisons.\
同一命令还运行[符号核验](notebook/checks/audit_equal_signs.py)。[记录](notebook/results/equal-signs-audit.txt)覆盖[等负相关判据](notebook/805-817/816-equal-guide.md)中的有限矩比较和区间计算。

The [triple check](notebook/checks/audit_pooled_triples.py) uses the same command for [unequal correlations](notebook/818-824/824-pooled-guide.md). Its [log](notebook/results/pooled-triples-audit.txt) covers the swap identities, selected constants and discrete examples of the conditional shares.\
同一命令还运行[三元组核验](notebook/checks/audit_pooled_triples.py)。[记录](notebook/results/pooled-triples-audit.txt)覆盖[相关不等的三元组](notebook/818-824/824-pooled-guide.md)中的交换恒等式、部分常数和条件份额的离散例子。

The [group check](notebook/checks/audit_fixed_blocks.py) uses the same command for [weak correlations within bounded groups](notebook/825-832/832-fixed-guide.md). Its [log](notebook/results/fixed-blocks-audit.txt) records finite checks of boundary counts, permutations and swaps.\
同一命令还运行[分组核验](notebook/checks/audit_fixed_blocks.py)。[记录](notebook/results/fixed-blocks-audit.txt)覆盖[组大小有界的弱相关判据](notebook/825-832/832-fixed-guide.md)中的门槛计数、排列和交换。

The same command checks the [conditional example](notebook/833-836/836-conditional-guide.md). Its [program](notebook/checks/audit_conditional_obstruction.py) uses exact fractions for the correlation matrix and error estimates. See the [output](notebook/results/conditional-obstruction-audit.txt).\
同一命令还核验[条件份额反例](notebook/833-836/836-conditional-guide.md)。[程序](notebook/checks/audit_conditional_obstruction.py)使用精确分数检查相关矩阵与误差界，见[记录](notebook/results/conditional-obstruction-audit.txt)。

For [dependent pairs](notebook/837-846/846-contrasts-guide.md), the [integer and fraction checks](notebook/checks/audit_shared_contrasts.py) compare decisions, mixed moments, ordered partitions, graph coefficients and selected constants. The [output](notebook/results/shared-contrasts-audit.txt) is part of the same run.\
同一命令在[成对模型](notebook/837-846/846-contrasts-guide.md)中用[整数与分数](notebook/checks/audit_shared_contrasts.py)核验拒绝决定、混合矩、有序分拆、图系数与部分常数，见[输出](notebook/results/shared-contrasts-audit.txt)。

The [operator norm draft](notebook/847-852/852-operator-guide.md) includes [exact checks](notebook/checks/audit_weighted_operator.py) for ordered integrals and closed walks. See the [output](notebook/results/weighted-operator-audit.txt) from the same command.\
[算子范数草稿](notebook/847-852/852-operator-guide.md)附有排序积分和闭路的[精确核验](notebook/checks/audit_weighted_operator.py)，见同一命令生成的[输出](notebook/results/weighted-operator-audit.txt)。

For the [two criteria for unequal weights](notebook/853-861/861-signed-guide.md), the [exact checks](notebook/checks/audit_signed_spectrum.py) include signed Hermite moments, submatrix sampling and 48,000 outside configurations. The same command compares this [record](notebook/results/signed-spectrum-audit.txt).\
[不等权的两个判据](notebook/853-861/861-signed-guide.md)所附[精确核验](notebook/checks/audit_signed_spectrum.py)覆盖带符号 Hermite 矩、子阵抽取和 48,000 个外部配置，同一命令比较这份[记录](notebook/results/signed-spectrum-audit.txt)。

The [spectral radius draft](notebook/862-868/868-radius-guide.md) adds [exact checks](notebook/checks/audit_star_threshold.py) for moments of forced thresholds, marked paths and pivotal intervals. The same command compares the [record](notebook/results/star-threshold-audit.txt).\
[统一谱半径草稿](notebook/862-868/868-radius-guide.md)增加强制门槛矩、路径标记与门槛跨越区间的[精确核验](notebook/checks/audit_star_threshold.py)，同一命令比较这份[记录](notebook/results/star-threshold-audit.txt)。

The [all-level radius](notebook/869-873/873-all-weights-guide.md) uses [exact checks](notebook/checks/audit_normalized_threshold.py) of paths without repeated indices, a complementary threshold recursion and normalized integrals. See the [record](notebook/results/normalized-threshold-audit.txt) from the same command.\
[全水平谱半径草稿](notebook/869-873/873-all-weights-guide.md)用[精确算法](notebook/checks/audit_normalized_threshold.py)核验无重复路径、互补门槛递推与归一化积分，见同一命令生成的[记录](notebook/results/normalized-threshold-audit.txt)。

The [two operator norm bounds](notebook/874-881/881-two-radii-guide.md) use [exact checks](notebook/checks/audit_disjoint_moments.py) of double paths, joint moments and edge markings. See the [record](notebook/results/disjoint-moments-audit.txt) from the same command.\
[两种算子范数界](notebook/874-881/881-two-radii-guide.md)用[精确算法](notebook/checks/audit_disjoint_moments.py)核对双路径、联合矩与边标记，见同一命令生成的[记录](notebook/results/disjoint-moments-audit.txt)。

The [signed spectral bound](notebook/882-888/888-signed-guide.md) adds [series](notebook/checks/audit_signed_series.py) and [hitting time](notebook/checks/audit_hit_times.py) checks. The same command compares the [series output](notebook/results/signed-series-audit.txt) and [mapping output](notebook/results/hit-times-audit.txt).\
[带符号谱界](notebook/882-888/888-signed-guide.md)增加[级数](notebook/checks/audit_signed_series.py)与[命中时刻](notebook/checks/audit_hit_times.py)两项核验。同一命令会比对[级数记录](notebook/results/signed-series-audit.txt)和[映射记录](notebook/results/hit-times-audit.txt)。

For the [uniform radius](notebook/889-896/896-uniform-guide.md), the same command runs the [three-color checks](notebook/checks/audit_three_colors.py) and compares the [output](notebook/results/three-colors-audit.txt). These tests cover threshold partitions, colored maps, cycle probabilities and selected moments.\
对于[统一半径](notebook/889-896/896-uniform-guide.md)，同一命令运行[三色核验](notebook/checks/audit_three_colors.py)，比对[记录](notebook/results/three-colors-audit.txt)。检查范围包括门槛划分、染色映射、环的概率及若干矩。

The [conditional triple bound](notebook/897-903/903-ratio-guide.md) uses the same command for [finite checks](notebook/checks/audit_triple_ratio.py) of the identities, derivatives and the 5% example. See the [output](notebook/results/triple-ratio-audit.txt).\
[三元组条件份额界](notebook/897-903/903-ratio-guide.md)使用同一命令[核验](notebook/checks/audit_triple_ratio.py)有限个恒等式、导数系数和 5% 算例，见[记录](notebook/results/triple-ratio-audit.txt)。

## Gaussian triples and correlations between groups / 高斯三元组与组间相关

For the [mass derivatives](notebook/904-909/909-trace-guide.md), use Python 3.10 or later with python-flint 0.9.0. Run in the project directory.\
[质量导数](notebook/904-909/909-trace-guide.md)的核验使用 Python 3.10 或更新版本和 python-flint 0.9.0。在项目目录运行

~~~sh
python3 -B replay.py --triple-trace
~~~

The [program](notebook/checks/check_triple_trace.py) takes two routes through the derivatives in 24 cases and checks 144 directed bounds. See the [comparison](notebook/904-909/908-trace-checks.md) and [results](notebook/results/triple-trace-checks.txt).\
[程序](notebook/checks/check_triple_trace.py)用两套算法核对 24 个配置的导数和及 144 个有向下界。参见[比较说明](notebook/904-909/908-trace-checks.md)与[记录](notebook/results/triple-trace-checks.txt)。

The same command also checks [Notes 910–917](notebook/910-917/917-star-guide.md). The [curvature example](notebook/checks/check_negative_curvature.py) has [interval bounds](notebook/results/negative-curvature-checks.txt) on three derivatives and a lower bound on acceptance. The [singular triple script](notebook/checks/audit_singular_star.py) uses rational arithmetic to check the level cutoff and the constants. It checks the rescaling map on 24,623 finite inputs. See the [log](notebook/results/singular-star-audit.txt).\
同一命令也核验[第 910 至 917 篇](notebook/910-917/917-star-guide.md)。[曲率算例](notebook/checks/check_negative_curvature.py)给出三个导数及接受概率的[区间界](notebook/results/negative-curvature-checks.txt)。[奇异三元组脚本](notebook/checks/audit_singular_star.py)用有理数核验水平临界值和常数，在 24,623 个有限输入上检查缩放映射。见[记录](notebook/results/singular-star-audit.txt)。

For [Notes 918–923](notebook/918-923/923-extended-guide.md), the [fourth script](notebook/checks/check_negative_extension.py) covers three regions, bounds the same endpoint integrals by two methods, verifies constants, and tests the two choices of pair on 20,566 finite inputs. See the [log](notebook/results/negative-extension-checks.txt). The density comparison and the general change of variables require the written arguments.\
对[第 918 至 923 篇](notebook/918-923/923-extended-guide.md)，[第四个脚本](notebook/checks/check_negative_extension.py)覆盖三个区域，用两种方法核验同一端点的积分，检查常数，并在 20,566 个有限输入上核对两种配对的选择。见[记录](notebook/results/negative-extension-checks.txt)。一般换元及密度比较仍需核对文字证明。

For [Notes 924–929](notebook/924-929/929-increments-guide.md), the [fifth script](notebook/checks/check_forced_increments.py) checks constants using both 128-bit Arb and rational arithmetic. It enumerates 59,729 inputs for the deletion argument. See the [elementary bounds](notebook/924-929/928-increment-checks.md) and [output](notebook/results/forced-increments-checks.txt).\
对[第 924 至 929 篇](notebook/924-929/929-increments-guide.md)，[第五个脚本](notebook/checks/check_forced_increments.py)用 128 位 Arb 和有理数分别核对常数。整组删除的核验枚举 59,729 个输入。见[初等界](notebook/924-929/928-increment-checks.md)和[记录](notebook/results/forced-increments-checks.txt)。

For [Notes 930–935](notebook/930-935/935-unequal-guide.md), the [sixth script](notebook/checks/check_unequal_window.py) bounds the window and the Gaussian tail factors. It enumerates 239,721 finite inputs to the threshold rule. See [arithmetic details](notebook/930-935/934-larger-neighbors.md) and the [output](notebook/results/unequal-window-checks.txt).\
对[第 930 至 935 篇](notebook/930-935/935-unequal-guide.md)，[第六个脚本](notebook/checks/check_unequal_window.py)检验门槛区间与高斯尾部系数。门槛规则核验枚举了 239,721 个输入。见[算术说明](notebook/930-935/934-larger-neighbors.md)和[记录](notebook/results/unequal-window-checks.txt)。

For [Notes 936–941](notebook/936-941/941-cube-guide.md), the [seventh script](notebook/checks/check_negative_cube.py) verifies two tables of lower bounds and compares the gain and loss on 219 intervals. Two subdivisions bound the same loss integral. See the [derivation](notebook/936-941/939-cube-checks.md) and [log](notebook/results/negative-cube-checks.txt).\
对[第 936 至 941 篇](notebook/936-941/941-cube-guide.md)，[第七个脚本](notebook/checks/check_negative_cube.py)核对两张增益下界表，在 219 个区间上比较增益与损失。损失积分使用两种划分。见[推导](notebook/936-941/939-cube-checks.md)与[记录](notebook/results/negative-cube-checks.txt)。

For [Notes 942–948](notebook/942-948/948-block-guide.md), the [eighth script](notebook/checks/audit_block_spectrum.py) checks Hermite coefficients by expanding a generating function, enumerates 62,500 mixed differences and verifies five dense examples. See the [details](notebook/942-948/947-dense-singular.md) and [output](notebook/results/block-spectrum-audit.txt). The reference margin also uses the seventh script.\
对[第 942 至 948 篇](notebook/942-948/948-block-guide.md)，[第八个脚本](notebook/checks/audit_block_spectrum.py)展开生成函数核对 Hermite 系数，枚举 62,500 个混合差分并检查五个稠密算例。见[说明](notebook/942-948/947-dense-singular.md)与[输出](notebook/results/block-spectrum-audit.txt)。参考模型中的余量还依赖第七个脚本。

For [Notes 949–954](notebook/949-954/954-equal-guide.md), the [ninth script](notebook/checks/check_equal_spectrum.py) checks the independent margin, the geometric series and the four error bounds with 144-bit Arb. The sum is checked before rounding. See the [table](notebook/949-954/953-equal-comparison.md) and [log](notebook/results/equal-spectrum-checks.txt).\
对[第 949 至 954 篇](notebook/949-954/954-equal-guide.md)，[第九个脚本](notebook/checks/check_equal_spectrum.py)用 144 位 Arb 核验独立参考余量、几何级数及四项误差。总和在各项取整前核验。见[表格](notebook/949-954/953-equal-comparison.md)与[记录](notebook/results/equal-spectrum-checks.txt)。

For [Notes 955–960](notebook/955-960/960-absolute-guide.md), the [tenth script](notebook/checks/check_positive_triples.py) checks three gain bounds, two subdivisions of the loss integrals and the resulting margin. It uses 128-bit Arb and rational arithmetic. See the [proof](notebook/955-960/958-mixed-sign-margin.md) and [log](notebook/results/positive-triples-checks.txt).\
对[第 955 至 960 篇](notebook/955-960/960-absolute-guide.md)，[第十个脚本](notebook/checks/check_positive_triples.py)用 128 位 Arb 和有理数核验三项增益、两种分割下的损失积分与合并后的余量。见[证明](notebook/955-960/958-mixed-sign-margin.md)与[记录](notebook/results/positive-triples-checks.txt)。

For [Notes 961–967](notebook/961-967/967-full-guide.md), the [eleventh script](notebook/checks/check_full_cube.py) checks the endpoint constants with 144-bit Arb. It checks the parameter range twice, once with Arb and once with rational bounds after tabulating eight gain bounds for each sign. See the [subdivision rules](notebook/961-967/965-sorted-cube.md) and [output](notebook/results/full-cube-checks.txt).\
对[第 961 至 967 篇](notebook/961-967/967-full-guide.md)，[第十一个脚本](notebook/checks/check_full_cube.py)以 144 位 Arb 核验端点常数。连续参数范围核验两次，一次用 Arb，另一次先为每类符号列出八个增益界，再用有理数分盒。见[分割规则](notebook/961-967/965-sorted-cube.md)与[输出](notebook/results/full-cube-checks.txt)。

For [Notes 968–974](notebook/968-974/974-large-guide.md), the [twelfth script](notebook/checks/check_large_triples.py) checks the loss bounds and five cases for triples whose largest absolute correlation lies between 0.5 and 0.995. The integrals use two lower sums with 120 and 193 panels. See the [bounds](notebook/968-974/972-large-checks.md) and [output](notebook/results/large-triples-checks.txt).\
对[第 968 至 974 篇](notebook/968-974/974-large-guide.md)，[第十二个脚本](notebook/checks/check_large_triples.py)核验最大相关绝对值在 0.5 与 0.995 之间的三元组的损失界和五种情形。积分用 120 段和 193 段的两套下和。见[估计](notebook/968-974/972-large-checks.md)与[输出](notebook/results/large-triples-checks.txt)。

[Note 975](notebook/975/975-angular-audit.md) checks six tests directly by angular integration. The [thirteenth script](notebook/checks/audit_polar_pair.py) uses 128-bit Arb and two angular subdivisions. See the [output](notebook/results/polar-pair-checks.txt).\
[第 975 篇](notebook/975/975-angular-audit.md)直接对六项检验做角度积分。[第十三个脚本](notebook/checks/audit_polar_pair.py)采用 128 位 Arb 和两套角度分割。见[输出](notebook/results/polar-pair-checks.txt)。

For [Notes 976–982](notebook/976-982/982-triples-guide.md), the [fourteenth script](notebook/checks/check_near_copy.py) checks 64 local states, 202,997 configurations of ranks and the constants in the comparison for highly correlated pairs. See the [output](notebook/results/near-copy-checks.txt). The result also uses the earlier checks for [Notes 961–967](notebook/961-967/967-full-guide.md) and [Notes 968–974](notebook/968-974/974-large-guide.md).\
对[第 976 至 982 篇](notebook/976-982/982-triples-guide.md)，[第十四个脚本](notebook/checks/check_near_copy.py)核验 64 种组内状态、202997 种完整排序配置与高度相关时的比较常数。见[输出](notebook/results/near-copy-checks.txt)。该结论还用到[第 961 至 967 篇](notebook/961-967/967-full-guide.md)及[第 968 至 974 篇](notebook/968-974/974-large-guide.md)的检查。

For [Notes 983–990](notebook/983-990/990-bounded-guide.md), the [fifteenth script](notebook/checks/check_bounded_groups.py) compares weighted selection rules on 30,101 cells and uses an interval calculation at nine levels for the limiting constant. See the [output](notebook/results/bounded-groups-checks.txt). The asymptotic proof is analytic.\
对[第 983 至 990 篇](notebook/983-990/990-bounded-guide.md)，[第十五个脚本](notebook/checks/check_bounded_groups.py)在 30101 个区间配置上对比加权选择规则，并在九个水平上用区间计算核验极限常数的例子。见[输出](notebook/results/bounded-groups-checks.txt)。渐近定理使用解析证明。

For [Notes 991–995](notebook/991-995/995-large-guide.md), the [sixteenth script](notebook/checks/check_limit_shares.py) checks 88,641 cells for the moment recursion and 63,680 integrals on 13,600 rays. See the [output](notebook/results/limit-shares-checks.txt).\
对[第 991 至 995 篇](notebook/991-995/995-large-guide.md)，[第十六个脚本](notebook/checks/check_limit_shares.py)核验二阶矩递推的 88641 个配置和 13600 条射线上的 63680 个积分。见[输出](notebook/results/limit-shares-checks.txt)。

For [Notes 996–1003](notebook/996-1003/1003-degree-guide.md), the [seventeenth script](notebook/checks/check_graph_expansion.py) checks the connected-set expansion on all 1,024 labeled graphs on five vertices, the support conditions and weighted replacements. See the [output](notebook/results/graph-expansion-checks.txt).\
对[第 996 至 1003 篇](notebook/996-1003/1003-degree-guide.md)，[第十七个脚本](notebook/checks/check_graph_expansion.py)在五个顶点的全部 1024 张带标号简单图上核对连通集展开，另检查支集条件及带权替换。见[输出](notebook/results/graph-expansion-checks.txt)。

For [Notes 1004–1006](notebook/1004-1006/1006-deletion-guide.md), the [eighteenth script](notebook/checks/check_deletion_average.py) uses 448-bit Arb to check a proposed deletion inequality by an identity and by sorting. Both examples satisfy Simes strictly. See the [output](notebook/results/deletion-average-checks.txt).\
对[第 1004 至 1006 篇](notebook/1004-1006/1006-deletion-guide.md)，[第十八个脚本](notebook/checks/check_deletion_average.py)以 448 位 Arb 分别用恒等式与排序法核对平均删项比较。两个例子均严格满足原 Simes 不等式。见[输出](notebook/results/deletion-average-checks.txt)。

For [Notes 1007–1009](notebook/1007-1009/1009-all-deletions-guide.md), the [nineteenth script](notebook/checks/check_all_deletions.py) computes the effect of every single deletion using symmetry, integer counts and 384-bit Arb. It checks the count formula on 37,349 cells by sorting. See the [output](notebook/results/all-deletions-checks.txt).\
对[第 1007 至 1009 篇](notebook/1007-1009/1009-all-deletions-guide.md)，[第十九个脚本](notebook/checks/check_all_deletions.py)用对称性、整数计数与 384 位 Arb 核对所有单项删除，另用排序检查 37349 个配置的计数公式。见[输出](notebook/results/all-deletions-checks.txt)。

For [Notes 1010–1015](notebook/1010-1015/1015-any-level-guide.md), the [twentieth script](notebook/checks/check_deletion_limit.py) checks three polynomial identities and compares the series and integral at four parameter values with 144-bit Arb. See the [output](notebook/results/deletion-limit-checks.txt).\
对[第 1010 至 1015 篇](notebook/1010-1015/1015-any-level-guide.md)，[第二十个脚本](notebook/checks/check_deletion_limit.py)检查三个多项式恒等式，并以 144 位 Arb 在四个参数值上比较级数与积分。见[输出](notebook/results/deletion-limit-checks.txt)。

For [Notes 1016–1022](notebook/1016-1022/1022-sharp-guide.md), the [twenty-first script](notebook/checks/check_sharp_degree.py) checks polynomial identities and encloses each of 20 values by both a series and an integral with 160-bit Arb. See the [output](notebook/results/sharp-degree-checks.txt).\
对[第 1016 至 1022 篇](notebook/1016-1022/1022-sharp-guide.md)，[第二十一个脚本](notebook/checks/check_sharp_degree.py)核查多项式恒等式，并以 160 位 Arb 从级数和积分分别包围 20 组系数。见[输出](notebook/results/sharp-degree-checks.txt)。

For [Notes 1023–1028](notebook/1023-1028/1028-row-guide.md), the [twenty-second script](notebook/checks/check_row_power.py) uses exact rational comparisons for the fourth and fifth powers and 448-bit Arb enclosures of ten finite examples. See the [output](notebook/results/row-power-checks.txt).\
对[第 1023 至 1028 篇](notebook/1023-1028/1028-row-guide.md)，[第二十二个脚本](notebook/checks/check_row_power.py)用有理数核查四次和五次幂约束，用 448 位 Arb 包围十个有限维例子的余量。见[输出](notebook/results/row-power-checks.txt)。

For [Notes 1029–1034](notebook/1029-1034/1034-growing-guide.md), the [twenty-third script](notebook/checks/check_pair_exchange.py) checks the finite two-test identity across 485 mass configurations by exact counting. See the [output](notebook/results/pair-exchange-checks.txt).\
对[第 1029 至 1034 篇](notebook/1029-1034/1034-growing-guide.md)，[第二十三个脚本](notebook/checks/check_pair_exchange.py)在 485 种质量配置上用精确计数检查双项交换恒等式。见[输出](notebook/results/pair-exchange-checks.txt)。

For [Notes 1035–1039](notebook/1035-1039/1039-joint-guide.md), the [twenty-fourth script](notebook/checks/check_joint_rates.py) checks 957 moment cases by exact arithmetic and 16 Laplace transform series using 160-bit Arb. See the [output](notebook/results/joint-rates-checks.txt).\
对[第 1035 至 1039 篇](notebook/1035-1039/1039-joint-guide.md)，[第二十四个脚本](notebook/checks/check_joint_rates.py)用精确算术核查 957 组矩、用 160 位 Arb 核查 16 组 Laplace 变换级数。见[输出](notebook/results/joint-rates-checks.txt)。

For [Notes 1040–1045](notebook/1040-1045/1045-transition-guide.md), the [twenty-fifth script](notebook/checks/check_critical_kernel.py) uses a direct integral and an independent series with 192-bit Arb to enclose the crossover on the critical line. See the [output](notebook/results/critical-kernel-checks.txt).\
对[第 1040 至 1045 篇](notebook/1040-1045/1045-transition-guide.md)，[第二十五个脚本](notebook/checks/check_critical_kernel.py)以 192 位 Arb 用直接积分和独立级数分别包围临界线上的分界点。见[输出](notebook/results/critical-kernel-checks.txt)。

## Two pairs with a shared direction / 两对检验共享方向

Run the two checks for [Notes 1224–1229](notebook/1224-1229/1229-shared-guide.md) from statistics/gaussian-simes. Use Python 3.10+, python-flint 0.9.0 and NumPy with signed 64-bit integer products (tested with 2.2.6). Allow several minutes with six workers. Set SIME_WORKERS=1 for a single process worker. The earlier spectral, low and high level checks are separate.\
在 statistics/gaussian-simes 下运行[第 1224 至 1229 篇](notebook/1224-1229/1229-shared-guide.md)的两项核验。使用 Python 3.10 以上、python-flint 0.9.0 和支持有符号 64 位整数矩阵乘法的 NumPy，测试版本为 2.2.6。默认六个工作进程，通常需要几分钟。设 SIME_WORKERS=1 可改为单工作进程。此前的谱区间和低、高水平核验分别运行。

~~~sh
python3 -B replay.py --shared-pairs
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Single-pair integrals and interpolation / 单对积分和插值](notebook/checks/check_shared_pairs.py) | [Levels / 水平区间](notebook/results/shared-pairs.txt) |
| [Labels, Hermite moments and the singular example / 分档、Hermite 矩及奇异例子](notebook/checks/audit_shared_pairs.py) | [Enclosures / 区间核对](notebook/results/shared-pairs-audit.txt) |

## Spectral intervals / 谱区间

Run the three checks for [Notes 1217–1223](notebook/1217-1223/1223-dense-guide.md) from statistics/gaussian-simes. They use the dependencies and interval routines in the two-group section below. For four tests the low end also uses [Note 1060](notebook/1046-1062/1060-four-low.md) and its separate checks.\
在 statistics/gaussian-simes 下运行[第 1217 至 1223 篇](notebook/1217-1223/1223-dense-guide.md)的三个核验。依赖和区间函数与下方的两组检验相同。四项的低水平部分另用[第 1060 篇](notebook/1046-1062/1060-four-low.md)及其核验程序。

~~~sh
python3 -B replay.py --radial-dense
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Projected coefficients / 投影系数](notebook/checks/check_radial_dense.py) · [C++](notebook/checks/radial_dense.cpp) | [Intervals / 区间](notebook/results/radial-dense-checks.txt) |
| [Gaussian pairings and bins / 高斯配对与分档](notebook/checks/audit_radial_dense.py) | [Comparisons / 交叉检查](notebook/results/radial-dense-audit.txt) |
| [Small levels / 小水平](notebook/checks/check_radial_small.py) | [Four ranges / 四段余量](notebook/results/radial-small-checks.txt) |

## Two groups of Gaussian tests / 两组高斯检验

Run the five checks for [Notes 1209–1216](notebook/1209-1216/1216-blocks-guide.md) from statistics/gaussian-simes with Python 3.10+, python-flint 0.9.0, GNU C++17, signed 128-bit integers and fork support. The grouped-limit argument in Note 1215 is analytic.\
[第 1209 至 1216 篇](notebook/1209-1216/1216-blocks-guide.md) 的五个核验在 statistics/gaussian-simes 下运行。使用 Python 3.10 或更高版本、python-flint 0.9.0、GNU C++17、有符号 128 位整数和 fork。第 1215 篇的集中组极限是解析推导。

~~~sh
python3 -B replay.py --split-transfer
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Two angles / 两个角度](notebook/checks/check_pair_two_angles.py) · [C++](notebook/checks/pair_two_angles.cpp) | [Intervals / 区间](notebook/results/pair-two-angles-checks.txt) |
| [Angular coefficients / 角度系数](notebook/checks/audit_pair_two_angles.py) | [Comparisons / 交叉检查](notebook/results/pair-two-angles-audit.txt) |
| [Small levels / 小水平](notebook/checks/check_small_bipartite.py) | [Three ranges / 三段余量](notebook/results/small-bipartite-checks.txt) |
| [Five and six tests / 五项和六项](notebook/checks/check_blocks.py) · [C++](notebook/checks/block_spectrum.cpp) | [Intervals / 区间](notebook/results/block-spectrum-checks.txt) |
| [Direct bin sums / 直接分档](notebook/checks/audit_split_transfer.py) | [Comparisons / 交叉检查](notebook/results/split-transfer-audit.txt) |

## Nearly equal singular values / 两个相近的奇异值

For [Notes 1206–1208](notebook/1206-1208/1208-rotations-guide.md), use the same dependencies as the two-pair check below on a system supporting fork. Run from statistics/gaussian-simes.\
[第 1206 至 1208 篇](notebook/1206-1208/1208-rotations-guide.md)使用下方两对检验核验所需的依赖，并要求系统支持 fork。在 statistics/gaussian-simes 目录运行。

~~~sh
python3 -B replay.py --pair-rotations
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Rotation formula / 旋转公式](notebook/checks/check_pair_rotations.py) · [C++](notebook/checks/pair_rotations.cpp) | [Interval bounds / 区间界](notebook/results/pair-rotation-checks.txt) |
| [Coefficient comparisons / 系数比较](notebook/checks/audit_pair_rotations.py) | [Finite checks / 有限核对](notebook/results/pair-rotation-audit.txt) |

## Two pairs of Gaussian tests / 两对高斯检验

[Notes 1196–1205](notebook/1196-1205/1205-pairs-guide.md) use Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers. Run from statistics/gaussian-simes. The integer recurrences build in a temporary directory. Two longer checks use up to six workers by default. Set SIME_WORKERS=1 to run them serially. Allow several minutes or more.\
[第 1196 至 1205 篇](notebook/1196-1205/1205-pairs-guide.md)使用 Python 3.10 或以上、python-flint 0.9.0 与支持有符号 128 位整数的 GNU C++17 编译器。在 statistics/gaussian-simes 目录运行。整数程序自动编译到临时目录。两个较长的核验默认各用至多六个工作进程，设 SIME_WORKERS=1 可限制为一个。完整复算需要几分钟或更长时间。

~~~sh
python3 -B replay.py --rank-one-pairs
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Rank-one interior / 秩一内部](notebook/checks/check_rank_one_pairs.py) | [Short certificate / 简版](notebook/results/rank-one-pairs-checks.txt) |
| [Boundary / 奇异边界](notebook/checks/check_pair_extension.py) | [Four-edge integral / 四条边积分](notebook/results/pair-extension-checks.txt) |
| [Repeated leaf / 双份项](notebook/checks/check_pair_merge.py) | [Merge / 合并](notebook/results/pair-merge-checks.txt) |
| [Two singular values / 两个奇异值](notebook/checks/check_pair_spectrum.py) | [Norm bound / 范数界](notebook/results/pair-spectrum-checks.txt) |
| [Cross-checks / 交叉核查](notebook/checks/audit_pair_extension.py) | [Finite checks / 有限核对](notebook/results/pair-extension-audit.txt) |

[Verification notes](notebook/1196-1205/1204-pairs-review.md) explain the analytic dependencies and the checks that reuse parts of earlier implementations. Independent review is pending.\
[核查范围](notebook/1196-1205/1204-pairs-review.md)说明解析依赖及部分实现的复用情况。仍待独立复核。

## Three independent tests and any fourth direction / 三个独立检验加任意第四项

[Notes 1188–1195](notebook/1188-1195/1195-star-guide.md) use Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers. Run in statistics/gaussian-simes. The [C++ recurrence](notebook/checks/star_bernstein.cpp) builds in a temporary directory. The boundary check defaults to at most six workers. To limit it to one, set SIME_WORKERS=1. Allow several minutes.\
[第 1188 至 1195 篇](notebook/1188-1195/1195-star-guide.md)使用 Python 3.10 或以上、python-flint 0.9.0 与支持有符号 128 位整数的 GNU C++17 编译器。在 statistics/gaussian-simes 目录运行。[整数递推](notebook/checks/star_bernstein.cpp)自动在临时目录编译。边界核验默认至多使用六个进程，设 SIME_WORKERS=1 可限制为一个。完整复算需要几分钟或更长时间。

~~~sh
python3 -B replay.py --star-series
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Bernstein coefficients / Bernstein 系数](notebook/checks/check_star_bernstein.py) | [Fixed cutoff / 固定截断](notebook/results/star-bernstein-checks.txt) |
| [Single-edge comparison / 单边积分](notebook/checks/check_star_bridge.py) | [Boundary cover / 边界覆盖](notebook/results/star-bridge-checks.txt) |
| [Merging / 近对合并](notebook/checks/check_star_merge.py) | [Angles and double mass / 角度和双份项](notebook/results/star-merge-checks.txt) |
| [Cross-checks / 交叉核验](notebook/checks/audit_star_bridge.py) | [Tables and recurrence / 差分表与递推](notebook/results/star-bridge-audit.txt) |

[Scope of verification](notebook/1188-1195/1194-star-review.md) lists the finite checks, a correction to an exploratory bound and earlier dependencies. The mathematical arguments await independent review.\
[核查范围](notebook/1188-1195/1194-star-review.md)说明哪些步骤已做有限核验、试算中修正的界以及对早期证明的依赖。数学推导仍待独立复核。

## Three tests and their standardized sum / 三个检验与它们的标准化和

[Notes 1178–1187](notebook/1178-1187/1187-sum-guide.md) include five programs. Run in statistics/gaussian-simes with Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler supporting __int128. The first command checks the new estimates. The next three revisit earlier results used in the drafts.\
[第 1178 至 1187 篇](notebook/1178-1187/1187-sum-guide.md)有五份核验程序。请在 statistics/gaussian-simes 目录使用 Python 3.10 或更高版本、python-flint 0.9.0 和支持 __int128 的 C++17 编译器。第一条命令复算本组，后三条复算本组引用的部分早期结论。

~~~sh
python3 -B replay.py --entry-strips
python3 -B replay.py --three-all
python3 -B replay.py --four-low
python3 -B replay.py --four-high
~~~

| Check / 核验 | Output / 输出 |
| --- | --- |
| [Integer cover / 整数覆盖](notebook/checks/check_entry_strips.cpp) | [Parameter boxes / 参数盒](notebook/results/entry-strips-checks.txt) |
| [Interval audit / 区间复算](notebook/checks/audit_entry_strips.py) | [Second cover / 第二种覆盖](notebook/results/entry-strips-audit.txt) |
| [Finite insertion / 有限步](notebook/checks/check_finite_insertion.py) | [Constants and threshold cases / 常数与门槛组合](notebook/results/finite-insertion-checks.txt) |
| [Four tests / 四项](notebook/checks/check_sum_four.py) | [Clipped volumes, high levels and group constants / 切割体积、高水平与组常数](notebook/results/sum-four-checks.txt) |
| [Quadrature / 数值积分](notebook/checks/audit_sum_four.py) | [Separate middle calculation / 中段另算](notebook/results/sum-four-audit.txt) |

The last two methods share the perturbation estimate and the Arb library. The explicit group tolerances use the stronger bound from clipped volumes. The analytic reductions still need independent review.\
后两套计算共用扰动估计及 Arb。组条件的显式常数使用体积法的较强下界。解析归约仍待独立审查。

## Adding one correlated test / 加入一个相关检验

[Notes 1172–1177](notebook/1172-1177/1177-insertion-guide.md) use an [integer certificate](notebook/checks/check_shift_curvature.py), a [separate interval proof](notebook/checks/audit_shift_curvature.py) and [16 algebra checks](notebook/shift-curvature.smt2). Use Python 3.10 or later, python-flint 0.9.0 and Z3 on the executable path in statistics/gaussian-simes. The first command runs the integer certificate alone with the standard library.\
[第 1172 至 1177 篇](notebook/1172-1177/1177-insertion-guide.md)附有[整数证书](notebook/checks/check_shift_curvature.py)、[另一套区间核验](notebook/checks/audit_shift_curvature.py)和 [16 条实代数检查](notebook/shift-curvature.smt2)。在 statistics/gaussian-simes 目录使用 Python 3.10 或以上和 python-flint 0.9.0，确保能直接运行 Z3。第一条命令单独运行只依赖标准库的整数证书。

~~~sh
python3 -I -B notebook/checks/check_shift_curvature.py
python3 -B replay.py --shift-curvature
~~~

[Integer output / 整数输出](notebook/results/shift-curvature-checks.txt) · [Arb output / 区间输出](notebook/results/shift-curvature-audit.txt) · [Z3 output / 代数输出](notebook/results/shift-curvature-algebra.txt)

The programs cover the bounded part of the interval estimate and selected algebra. The analytic steps and earlier dependencies await independent review.\
程序核验区间估计的有界部分与若干代数推论。解析步骤及早期依赖仍待独立复核。

## Unequal weights outside concentrated groups / 集中组之外的不等权重

[Notes 1157–1171](notebook/1157-1171/1171-unequal-guide.md) include [28 real-algebra checks](notebook/unequal-exceptions.smt2) and [exact finite tests](notebook/checks/check_unequal_exceptions.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.\
[第 1157 至 1171 篇](notebook/1157-1171/1171-unequal-guide.md)附有 [28 条实代数核验](notebook/unequal-exceptions.smt2)和[有限样例的精确检查](notebook/checks/check_unequal_exceptions.py)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --unequal-exceptions
~~~

[Z3 output / Z3 输出](notebook/results/unequal-exceptions-checks.txt) · [Grid output / 网格输出](notebook/results/unequal-exceptions-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.\
核验覆盖部分步骤。概率推导及渐近估计仍待独立复核。

## A fixed number of exceptions / 固定个数的例外项

[Notes 1143–1156](notebook/1143-1156/1156-exceptions-guide.md) include [24 real-algebra checks](notebook/fixed-exceptions.smt2) and [exact finite tests](notebook/checks/check_fixed_exceptions.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.\
[第 1143 至 1156 篇](notebook/1143-1156/1156-exceptions-guide.md)附有 [24 条实代数核验](notebook/fixed-exceptions.smt2)和[有限样例的精确检查](notebook/checks/check_fixed_exceptions.py)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --fixed-exceptions
~~~

[Z3 output / Z3 输出](notebook/results/fixed-exceptions-checks.txt) · [Grid output / 网格输出](notebook/results/fixed-exceptions-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.\
核验覆盖部分步骤。概率推导及渐近估计仍待独立复核。

## Two concentrated groups under one condition / 两个集中组的统一条件

[Notes 1133–1142](notebook/1133-1142/1142-shared-guide.md) include [24 real-algebra checks](notebook/shared-strips.smt2) and [exact finite tests](notebook/checks/check_shared_strips.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.\
[第 1133 至 1142 篇](notebook/1133-1142/1142-shared-guide.md)附有 [24 条实代数核验](notebook/shared-strips.smt2)和[有限样例的精确检查](notebook/checks/check_shared_strips.py)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --shared-strips
~~~

[Z3 output / Z3 输出](notebook/results/shared-strips-checks.txt) · [Grid output / 网格输出](notebook/results/shared-strips-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.\
核验覆盖部分步骤。概率推导及渐近估计仍待独立复核。

## Two groups of arbitrary weights / 两组的权重可以任意不平衡

[Notes 1123–1132](notebook/1123-1132/1132-light-guide.md) include [24 real-algebra checks](notebook/light-groups.smt2) and [exact finite tests](notebook/checks/check_light_groups.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.\
[第 1123 至 1132 篇](notebook/1123-1132/1132-light-guide.md)附有 [24 条实代数核验](notebook/light-groups.smt2)和[有限样例的精确检查](notebook/checks/check_light_groups.py)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --light-groups
~~~

[Z3 output / Z3 输出](notebook/results/light-groups-checks.txt) · [Grid output / 网格输出](notebook/results/light-groups-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.\
核验覆盖部分步骤。概率推导及渐近估计仍待独立复核。

## Two concentrated groups at every level / 两个集中组的全部水平

[Notes 1116–1122](notebook/1116-1122/1122-all-groups-guide.md) include [14 polynomial implications](notebook/upper-groups.smt2) and [their output](notebook/results/upper-groups-checks.txt). In statistics/gaussian-simes use Python 3.10 or later with Z3 on the executable path.\
[第 1116 至 1122 篇](notebook/1116-1122/1122-all-groups-guide.md)附有 [14 条多项式推论](notebook/upper-groups.smt2)和[核验记录](notebook/results/upper-groups-checks.txt)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --upper-groups
~~~

The algebra checks do not verify the asymptotic or probability arguments. Those drafts still need independent review.\
代数核验没有覆盖渐近论证和概率推导，这些草稿仍待独立复核。

## Near one line at all levels / 靠近同一直线的全水平情形

[Notes 1108–1115](notebook/1108-1115/1115-tight-guide.md) use rational scalar checks, 16 Z3 queries and 240 tests of the moving intervals. From statistics/gaussian-simes, use Python 3.10 or later with Z3 on the executable path.\
[第 1108 至 1115 篇](notebook/1108-1115/1115-tight-guide.md)附有有理数常数核验、16 条 Z3 查询和 240 个移动区间测试。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --upper-strips
~~~

The two Python checks use only the standard library. The Z3 file was tested with versions 4.13.4 and 4.8.12. The analytic proof still needs independent review.\
两份 Python 程序只使用标准库。Z3 文件已在 4.13.4 和 4.8.12 上测试。解析证明仍待独立复核。

## Concentrated groups at small levels / 低水平下的集中组

[Notes 1098–1107](notebook/1098-1107/1107-low-group-guide.md) include [21 real-algebra checks](notebook/radial-crossings.smt2) and [their output](notebook/results/radial-crossings-checks.txt). In statistics/gaussian-simes use Python 3.10 or later with Z3 on the executable path.\
[第 1098 至 1107 篇](notebook/1098-1107/1107-low-group-guide.md)附有 [21 条实代数核验](notebook/radial-crossings.smt2)及[输出](notebook/results/radial-crossings-checks.txt)。在 statistics/gaussian-simes 目录用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --radial-crossings
~~~

The queries negate selected polynomial implications. Z3 4.13.4 and 4.8.12 both returned unsat for all 21. The probability comparisons and limiting arguments still need independent review.\
查询取选定多项式推论的否定。Z3 4.13.4 和 4.8.12 对 21 条查询均返回 unsat。概率比较与极限论证仍待独立复核。

## Two groups with arbitrary cross-correlations / 两组之间的相关可以任意

[Notes 1093–1097](notebook/1093-1097/1097-means-guide.md) use two checks of the same 52 parameter choices. In statistics/gaussian-simes, use Python 3.10 or later and python-flint 0.9.0 for the first command. The second command runs the rational audit alone using the standard library.\
[第 1093 至 1097 篇](notebook/1093-1097/1097-means-guide.md)用两套程序核验 52 组参数。在 statistics/gaussian-simes 目录，第一条命令使用 Python 3.10 或以上及 python-flint 0.9.0。第二条单独运行标准库的有理数核验程序。

~~~sh
python3 -B replay.py --group-means
python3 -I -B notebook/checks/audit_group_means.py
~~~

The checks cover entire level intervals. The analytic arguments in these notes still need independent review.\
程序核验完整水平区间的参数界。解析证明仍待独立复核。

## Two groups with weak cross-correlations / 两组之间允许弱相关

For [Notes 1088–1092](notebook/1088-1092/1092-bridge-guide.md), run the following from statistics/gaussian-simes with Python 3.10 or later. Only standard-library rational arithmetic is needed.\
在 statistics/gaussian-simes 目录用 Python 3.10 或以上核验[第 1088 至 1092 篇](notebook/1088-1092/1092-bridge-guide.md)。仅需标准库的有理数运算。

~~~sh
python3 -B replay.py --weak-bridge
~~~

This checks scalar bounds and the six-test example. The comparison of Gaussian probabilities remains an analytic proof draft.\
核验对象包括标量界和六项例子。高斯概率的比较仍为解析证明草稿。

## Moving reference coordinates / 移动参考坐标

[Notes 1082–1087](notebook/1082-1087/1087-reference-guide.md) allow arbitrarily many groups of unbounded size under correlation and weight conditions. Use Python 3.10+ and python-flint 0.9.0 from statistics/gaussian-simes.\
[第 1082 至 1087 篇](notebook/1082-1087/1087-reference-guide.md)在相关和权重条件下同时放开组数及组内项数。在 statistics/gaussian-simes 目录使用 Python 3.10 或以上和 python-flint 0.9.0。

~~~sh
python3 -B replay.py --reference-shift
~~~

This checks the 31 parameter choices in Note 1084 and additional constants used in Notes 1085–1086. The runner compares the two main weight tables with the stated ranges. The probabilistic arguments still require mathematical review.\
核验第 1084 篇的 31 组参数及第 1085 至 1086 篇的附加常数。复算程序也比对正文和导读的权重条件。概率论证仍需数学复核。

## Independent groups / 独立组

[Notes 1074–1081](notebook/1074-1081/1081-independent-guide.md) include three programs. Run from statistics/gaussian-simes using Python 3.10+ with python-flint 0.9.0. The second command uses the standard library alone for the rank table.\
[第 1074 至 1081 篇](notebook/1074-1081/1081-independent-guide.md)有三份程序。在 statistics/gaussian-simes 目录用 Python 3.10 或以上和 python-flint 0.9.0 运行。第二条只用标准库检查秩表。

~~~sh
python3 -B replay.py --independent-groups
python3 -I -B notebook/checks/check_ray_ranks.py
~~~

Two programs check the 48 rank bounds by different integrations. A third checks the 22 size bounds. The runner also checks both tables and the four examples in Note 1081 against program output. The asymptotic result in Note 1080 uses an analytic argument.\
两种积分核验 48 个秩上限，另一份程序核验 22 个组大小上限。复算程序将正文两张表和第 1081 篇四个示例与程序输出比对。第 1080 篇的渐近结论由解析推导得到。

## Bounds for any number of tests / 不限制检验项数的界

[Notes 1063–1073](notebook/1063-1073/1073-first-guide.md) include four programs. With python-flint 0.9.0 and Python 3.10 or later, run the first command from statistics/gaussian-simes. The second command checks only the 5% row with a 0.48 lower bound on absolute correlations. It uses the standard library alone.\
[第 1063 至 1073 篇](notebook/1063-1073/1073-first-guide.md)附四份程序。使用 python-flint 0.9.0 和 Python 3.10 或以上，从 statistics/gaussian-simes 目录运行第一条命令。第二条只核验相关绝对值下限 0.48 对应的 5% 一行，仅用标准库。

~~~sh
python3 -B replay.py --first-level
python3 -I -B notebook/checks/check_first_integer.py
~~~

The runner also compares the two tables with the computed parameters, including the auxiliary constants in Note 1067. Both arithmetic methods leave the mathematical reductions to independent review.\
复算程序也会逐项比对两张表，包括第 1067 篇的辅助常数。两种算术方法均未验证解析推导，仍待独立复核。

## Four tests at levels up to 5% / 四项检验在 5% 及以下

[Notes 1046–1062](notebook/1046-1062/1062-four-guide.md) include eight [checks and logs](notebook/1046-1062/1061-four-review.md). Use Python 3.10 or later with assertions enabled. From statistics/gaussian-simes in a Python environment, run the following commands.\
[第 1046 至 1062 篇](notebook/1046-1062/1062-four-guide.md)附八份[程序和日志](notebook/1046-1062/1061-four-review.md)。使用 Python 3.10 或以上，保持断言开启。请在 Python 环境中进入 statistics/gaussian-simes 目录后执行以下命令。

~~~sh
python3 -m pip install python-flint==0.9.0
python3 -B replay.py --four-low
~~~

The direct check repeats the two-direction estimates with fresh subdivisions and evaluates Gaussian tails without the integer tables. Both versions rely on the same analytic reductions, which still await independent review.\
直接计算版本重新分段，不调用整数尾表，复算两个方向的估计。两个版本都依赖同一数学归约，仍待独立复核。

## Projection and correlation graphs / 中心投影与相关图

Use Python 3.10 or later and python-flint 0.9.0. Run from this directory with assertions enabled.\
在本目录用 Python 3.10 或更高版本及 python-flint 0.9.0 运行，保留断言。

~~~sh
python3 -B replay.py --projection-graph
~~~

| Arithmetic / 算术 | Output / 记录 |
| --- | --- |
| [Arb at 120 bits / 120 位 Arb](notebook/checks/check_projection_graph.py) | [Endpoint and rank comparisons / 端点与排名比较](notebook/results/projection-graph-checks.txt) |
| [Integer intervals / 整数区间](notebook/checks/audit_projection_graph.py) | [103 quantiles / 103 个分位数](notebook/results/projection-graph-audit.txt) |

The second program can also run alone with the standard library. Both check the finite comparisons in the [geometric proof](notebook/583-591/proof.md). The reduction to lower-dimensional Simes inequalities is conditional.\
第二份程序也可仅用标准库单独运行。两者核对[几何证明](notebook/583-591/590-all-triangle-free.md)的有限比较。[降维推论](notebook/583-591/591-high-alternative.md)仍有低维假设。

~~~sh
python3 -I -S -B notebook/checks/audit_projection_graph.py
~~~

## Four tests near level one / 四项检验在接近 1 的水平

Use Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler with pthread support. Run from this directory with assertions enabled.\
需要 Python 3.10 或更高版本、python-flint 0.9.0 和支持 pthread 编译选项的 C++17 编译器。在本目录运行，保留断言。

~~~sh
python3 -B replay.py --four-high
~~~

The command replays both three-test middle-range checks below, then runs [the new check](notebook/checks/check_four_high.py) against [the recorded output](notebook/results/four-high-checks.txt). The final check uses 120-bit Arb arithmetic for the pair integrals and constants and enumerates threshold labels. See [the proof](notebook/577-582/proof.md) for the use of all three outputs and the dependence on the three-test theorem at level $3/4$.\
命令先运行下列三项中段的两份核验，再将[四项程序](notebook/checks/check_four_high.py)与[记录](notebook/results/four-high-checks.txt)比较。新程序用 120 位二进制精度的 Arb 核验二元积分与常数，另枚举门槛标签。[四项证明](notebook/577-582/580-four-high.md)依赖三项在 $3/4$ 处的结论。草稿待独立复核。

## Three tests at every level / 三项检验的全部水平

From this directory, use Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler supporting the pthread flag. Keep assertions enabled.\
在本目录执行。需要 Python 3.10 或更高版本、python-flint 0.9.0 和支持 pthread 编译选项的 C++17 编译器，保留断言。

~~~sh
python3 -B replay.py --three-all
~~~

The command compares six outputs, three from [the lower range](notebook/559-566/), the two below from [the middle range](notebook/573-576/) and one from [the upper range](notebook/567-572/). The angular check builds a temporary executable and tables and runs six threads.\
命令比较六份记录。低水平三份，中段两份，高水平一份。角度检查会生成临时可执行文件和函数表，用六个线程计算。

| Middle range / 中段 | Output / 记录 |
| --- | --- |
| [Merging / 近对合并](notebook/checks/check_three_merge.py) | [Rectangles / 矩形](notebook/results/three-merge-checks.txt) |
| [Tables and checks / 制表与复核](notebook/checks/check_three_angles.py) · [Angular integrals / 角度积分](notebook/checks/audit_three_angles.cpp) | [Angle bands / 角度带](notebook/results/three-angle-checks.txt) |

See the [argument](notebook/573-576/proof.md) and [arithmetic details](notebook/573-576/576-angle-audit.md). The computations rely on the mathematical reductions. Independent review is pending.\
详见[证明](notebook/573-576/573-three-levels.md)与[算术说明](notebook/573-576/576-angle-audit.md)。计算依赖数学推导，仍需独立复核。

## Three tests and the last three ranks / 三项检验与最后三档

Use Python 3.10 or later with python-flint 0.9.0 and assertions enabled. From this directory run\
第 567 至 572 篇用 Python 3.10 或更高版本和 python-flint 0.9.0，保留断言。在项目目录运行

~~~sh
python3 -B replay.py --upper-three
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Three tests / 三项](notebook/checks/check_three_high.py) | [Bin identities and bounds / 事件恒等式与常数](notebook/results/three-high-level-checks.txt) |
| [Last three ranks / 最后三档](notebook/checks/check_last_three.py) | [Counts and bounds / 计数与常数](notebook/results/last-three-checks.txt) |

The [proof](notebook/567-572/proof.md) uses analytic arguments for arbitrary test counts and references the comparison in [Note 553](notebook/553-558/553-joint-tail.md). The two programs verify its finite comparisons.\
[三项推导](notebook/567-572/567-three-overlap.md)与[任意项数的三档推导](notebook/567-572/570-last-three.md)仍待独立复核。后者依赖第 553 篇。程序核对有限部分。

## Three tests up to 5% / 三项与全部不超过 5% 的水平

Use Python 3.10 or later with python-flint 0.9.0 and assertions enabled. From this directory run the [Notes 559–566](notebook/559-566/) checks with\
第 559 至 566 篇用 Python 3.10 或更高版本和 python-flint 0.9.0，保留断言。在项目目录运行

~~~sh
python3 -B replay.py --three-low
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Angular bounds / 角度积分](notebook/checks/check_three_inner.py) | [Ordered cover / 有序覆盖](notebook/results/three-inner-checks.txt) |
| [Density and regression / 密度和回归](notebook/checks/check_three_outer.py) | [Interval cover / 区间覆盖](notebook/results/three-outer-checks.txt) |
| [Coefficients, constants and cross-checks / 系数、常数与抽查](notebook/checks/check_three_audit.py) | [Local results / 局部检查](notebook/results/three-audit-checks.txt) |
| [Separate non-Gaussian examples / 另附非高斯例子](notebook/checks/check_box_obstruction.py) | [Exact arithmetic / 精确计算](notebook/results/box-obstruction-checks.txt) |

The first three programs accompany the [proof](notebook/559-566/proof.md). The fourth is separate. The complete argument still requires independent review.\
前三个脚本用于[三项证明](notebook/559-566/561-three-low.md)，第四个另作他用。完整论证仍需独立复核。

## Initial selections and deletions / 初选与剔除

Run the [Notes 553–558](notebook/553-558/) checks from this directory with Python 3.10 or later, python-flint and Z3.\
复算第 553 至 558 篇使用 Python 3.10 或更高版本、python-flint 和 Z3。在项目目录运行

~~~sh
python3 -B replay.py --pruning
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Finite trees / 有限树](notebook/checks/check_pruning_tree.py) | [Exact counts / 精确计数](notebook/results/pruning-tree-checks.txt) |
| [Three-test bounds / 三项常数](notebook/checks/check_pruning_bounds.py) | [Arb intervals / 区间界](notebook/results/pruning-bounds-checks.txt) |
| [Perturbed examples / 扰动算例](notebook/checks/check_pruning_examples.py) | [Trees for six parameter groups / 六组检查次序](notebook/results/pruning-examples-checks.txt) |
| [Local identities and bounds / 局部恒等式和界](notebook/pruning.smt2) | [9 × unsat](notebook/results/pruning-algebra.txt) |

The finite checks verify the listed identities and constants. They leave the Gaussian comparison and its application to arbitrary trees for independent review.\
有限检查覆盖列出的恒等式与常数。高斯比较和对任意树的论证仍需独立复核。

## Three lines with gaps from 54° to 66° / 直线间隔在 54° 至 66° 之间

Run the [Notes 548–552](notebook/548-552/) checks in the project directory using Python 3.10 or later, python-flint and Z3.\
第 548 至 552 篇的复算使用 Python 3.10 或更高版本、python-flint 和 Z3。在项目目录运行

~~~sh
python3 -B replay.py --angle-window
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Uniform constants / 一致常数](notebook/checks/check_angle_window.py) | [Arb bounds / 区间界](notebook/results/angle-window-checks.txt) |
| [Integrals and second derivatives / 积分与二阶导数](notebook/checks/check_angle_integrals.py) | [Eight examples / 八组算例](notebook/results/angle-integral-checks.txt) |
| [Local polynomial identities and inequalities / 局部代数](notebook/angle-window.smt2) | [13 × unsat](notebook/results/angle-window-algebra.txt) |

The constants enter the proof. The central differences are diagnostics. The programs leave the probability arguments, derivatives, limits and maximum principle for independent review.\
常数界参与证明，中心差分仅用于交叉核验。程序没有形式化验证概率论证、求导、极限和最大值原理。

## Three equiangular lines / 三条等角直线

Run the [Notes 545–547](notebook/545-547/) checks in the project directory with Python 3.10 or later, python-flint and Z3.\
第 545 至 547 篇的局部核验需要 Python 3.10 或更新版本、python-flint 和 Z3。在项目目录运行

~~~sh
python3 -B replay.py --three-lines
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Conditional and radial integrals / 条件积分与径向积分](notebook/checks/check_three_lines.py) | [Intervals / 区间](notebook/results/three-lines-checks.txt) |
| [Local algebra / 局部代数](notebook/three-lines.smt2) | [13 × unsat](notebook/results/three-lines-algebra.txt) |

The ten examples and the 5% perturbation bound supplement the analytic argument. The programs do not verify the global maximum argument or the limit at either endpoint.\
十组算例和 5% 扰动界的核验是对解析证明的补充。程序没有验证最大值论证或两个端点的极限。

## Joint changes of mass and direction / 同时改变质量与方向

Run the [Notes 536–544](notebook/536-544/) checks in the project directory with Python 3.10 or later, python-flint and Z3.\
第 536 至 544 篇的局部核验需要 Python 3.10 或更新版本、python-flint 和 Z3。在项目目录运行

~~~sh
python3 -B replay.py --mixed-curvature
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Three lines / 三条直线](notebook/checks/check_planar_curvature.py) | [Boundary and derivatives / 边界与导数](notebook/results/planar-curvature-checks.txt) |
| [Three dimensions / 三维](notebook/checks/check_ridge_variation.py) | [Density and boundary / 密度与边界](notebook/results/ridge-variation-checks.txt) |
| [Identities and signs / 恒等式和符号](notebook/mixed-curvature.smt2) | [12 × unsat](notebook/results/mixed-curvature-algebra.txt) |

The programs check two specific configurations and local algebra. They do not certify the regularity and extremum arguments or the full moving-boundary calculation.\
程序仅核验两张具体的表及局部代数。正则性、极值论证及一般移动边界推导仍需独立复核。

## A finite worst case at fixed rank / 固定秩下最坏情形可由有限项达到

For [Notes 529–535](notebook/529-535/) run the following in the project directory with Python 3.10 or later, python-flint and Z3.\
第 529 至 535 篇的局部核验需要 Python 3.10 或更新版本、python-flint 和 Z3。在项目目录运行

~~~sh
python3 -B replay.py --finite-extremizer
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Counts, derivatives and bounds / 计数、导数与上界](notebook/checks/check_finite_extremizer.py) | [Integer and interval checks / 整数与区间](notebook/results/finite-extremizer-checks.txt) |
| [Real algebra / 实代数](notebook/finite-extremizer.smt2) | [10 × unsat](notebook/results/finite-extremizer-algebra.txt) |

The checks compare two formulas for the diagonal derivative at eight levels and verify the five conditional integer bounds at 5%. They do not certify the arguments about integration, extrema or limits.\
在八个水平比较两种对角线导数公式，核查 5% 水平下五组带条件的整数上限。程序没有核验积分、极值存在性或极限论证。

## Random representatives under arbitrary correlations / 任意相关下的随机代表

For [Notes 521–528](notebook/521-528/) use Python 3.10 or later with python-flint and Z3. The checks include 46,656 finite tables, all 4,095 nonempty subsets of one grid, rational projection identities, 17 algebraic implications and 33 interval comparisons.\
第 521 至 528 篇的局部核验包括 46,656 张有限表、一张网格的全部 4,095 个非空子集、有理投影算例、17 条代数推论以及 33 个区间比较。

~~~sh
python3 -B replay.py --joint-return
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Finite tables and projections / 有限表与投影](notebook/checks/check_joint_return.py) | [Results / 输出](notebook/results/joint-return-checks.txt) |
| [Real algebra / 实代数](notebook/joint-return.smt2) | [17 × unsat](notebook/results/joint-return-algebra.txt) |
| [Coefficient 1 / 系数端点](notebook/checks/check_endpoint_coefficient.py) | [Intervals / 区间](notebook/results/endpoint-coefficient-checks.txt) |

The scripts do not verify the full Gaussian integrations or limits. To check the revised rectangle in Note 520, also run the next command.\
程序没有验证完整的高斯积分或极限步骤。核验第 520 篇更正后的矩形还需运行下一节的命令。

## When representatives disagree / 代表的决定不一致时

For [Notes 512–520](notebook/512-520/) use Python 3.10 or later with python-flint and Z3. The finite checks cover 20 interval comparisons, 3,375 scores, 17,131 box comparisons, 32 disagreement identities and 13 algebraic implications.\
第 512 至 520 篇的有限核验包括 20 个区间比较、3,375 个余量、17,131 个箱形区域比较、32 个分歧概率恒等式算例和 13 条代数推论。

~~~sh
python3 -B replay.py --pick-gap
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Intervals and finite tables / 区间与有限表](notebook/checks/check_pick_gap.py) | [Results / 输出](notebook/results/pick-gap-checks.txt) |
| [Real algebra / 实代数](notebook/pick-gap.smt2) | [13 × unsat](notebook/results/pick-gap-algebra.txt) |

The scripts do not verify the probability estimates, integrations or limits. Note 519 is analytic.\
程序没有验证概率估计、积分和极限论证。第 519 篇为纯解析推导。

## Nearly repeated tests / 近乎重复的检验

For [Notes 498–511](notebook/498-511/), use Python 3.10 or later with python-flint and Z3. The checks concern specific steps in Notes 498–508. They cover eight one-dimensional loss intervals, 540 dilations, 78 singular Gram matrices and 2,541 finite selection comparisons.\
第 498 至 511 篇中，程序检查第 498 至 508 篇的部分步骤，包括 8 组一维损失区间、540 组缩放、78 个奇异格拉姆矩阵和 2,541 组有限选择比较。

~~~sh
python3 -B replay.py --cluster-transfer
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Interval and rational arithmetic / 区间与有理数](notebook/checks/check_cluster_transfer.py) | [Results / 输出](notebook/results/cluster-transfer-checks.txt) |
| [Real algebra / 实代数](notebook/cluster-transfer.smt2) | [14 × unsat](notebook/results/cluster-transfer-algebra.txt) |

The probability estimates, passage to the limits and random representative argument require separate review.\
概率估计、极限过程与随机代表论证仍需单独复核。

## Early and late crossings / 两段误报概率的合并

For [Notes 489–497](notebook/489-497/), use Python 3.10 or later with python-flint and Z3. The script checks 1,080 Gaussian section comparisons, 72 Gram matrices, 432 noise margins, 19,900 exact probability calculations, 65,536 paired score comparisons and 192 radial tail comparisons.\
第 489 至 497 篇的程序核验 1,080 组高斯截面比较、72 个格拉姆矩阵、432 组噪声余量、19,900 组有理数概率合并公式、65,536 对得分比较和 192 组径向尾概率比较。

~~~sh
python3 -B replay.py --spectral-limit
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Intervals and rational arithmetic / 区间与有理数](notebook/checks/check_spectral_limit.py) | [Results / 输出](notebook/results/spectral-limit-checks.txt) |
| [Real algebra / 实代数](notebook/spectral-limit.smt2) | [17 × unsat](notebook/results/spectral-limit-algebra.txt) |

The convergence of the Gaussian processes at fixed thresholds, the replacement of late crossings and the strict inequalities require separate mathematical review.\
固定门槛的收敛、晚期检验的替换和严格不等式仍需独立数学复核。

## Mean squared correlation / 平均平方相关

For [Notes 478–488](notebook/478-488/), use Python 3.10 or later with python-flint and Z3. The script checks 64 Gram matrices and pairs of Jacobians, 5,000 positive records, 59,049 tables with possible omissions, 128 exponent choices and 38 finite instances of the formulas in Note 488.\
第 478 至 488 篇的复算包括 64 组矩阵与换元因子、5,000 组正长度记录、59,049 张允许跳过记录的表、128 组指数和 38 个有限规模的公式检查。

~~~sh
python3 -B replay.py --late-crossings
~~~

| Check / 检查 | Result / 记录 |
| --- | --- |
| [Rational and interval arithmetic / 有理数与区间](notebook/checks/check_late_crossings.py) | [Results / 输出](notebook/results/late-crossings-checks.txt) |
| [Local algebra / 局部代数](notebook/late-crossings.smt2) | [16 × unsat](notebook/results/late-crossings-algebra.txt) |

The checks cover selected identities and inequalities. Selection at a random crossing, the Gaussian integral comparisons, and uniformity of the limits still need mathematical review.\
检查覆盖局部恒等式和不等式。随机越界时刻的选取、高斯积分比较和极限的一致性仍需数学复核。

## Shared Gaussian inputs / 共用高斯变量

For [Notes 466–477](notebook/466-477/), use Python 3.10 or later with python-flint and Z3. The script checks 564 pairs of Gaussian integrals, 960 slope inequalities, 3,400 projections, 19,683 record configurations, 128 exponent choices and 280 covariance derivative identities. It also checks the constants in the 5% example and 625 cases of independent repetitions.\
检查包括正态积分、沿直线的导数、正交投影、首次越界记录、递推指数、严格例子的常数和独立重复。Z3 单独核对 20 条代数关系。函数估计、条件期望和极限论证仍需独立复核。

~~~sh
python3 -B replay.py --rare-union
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Intervals and rational arithmetic / 区间与有理数](notebook/checks/check_rare_union.py) | [Results / 输出](notebook/results/rare-union-checks.txt) |
| [Local algebra / 局部代数](notebook/rare-union.smt2) | [20 × unsat](notebook/results/rare-union-algebra.txt) |

## Crossing at different times / 不同时间的越界

For [Notes 459–465](notebook/459-465/), use Python 3.10 or later with python-flint and Z3. The script brackets a cutoff for six independent models and checks 800 density derivatives, 9,870 phase counts, 7,776 conditional products, 1,875 exact survival identities and 157,464 ordered pairs. Z3 checks 17 polynomial implications.\
六个独立模型的截止时间各落在一个长度为 $10^{-12}$ 的区间中。其他检查涉及正态密度、分段边界、联合概率、相关对分类及局部代数。高斯积分、一般不动点的存在性和极限论证仍需独立复核。

~~~sh
python3 -B replay.py --cutoffs
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Intervals and exact counts / 区间及精确计数](notebook/checks/check_simultaneous_cutoffs.py) | [Results / 输出](notebook/results/simultaneous-cutoffs-checks.txt) |
| [Local algebra / 局部代数](notebook/simultaneous-cutoffs.smt2) | [17 × unsat](notebook/results/simultaneous-cutoffs-algebra.txt) |

## Several correlation scales / 多种相关强度

For [Notes 448–458](notebook/448-458/), use Python 3.10 or later with python-flint and Z3. The checks cover 961 exponent choices, 102,400 score configurations, 21,870 discrete stopping payments, 1,404 pairs of kernel evaluations, 665,500 ordered pairs in small models, 3,584 retention cases and 22 local algebraic implications.\
有限检查涉及指数、得分分配、离散停止计数、正态核、相关对分类和独立抽样。高斯积分不等式及渐近证明仍需独立复核。

~~~sh
python3 -B replay.py --variable
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Intervals and exact counts / 区间及精确计数](notebook/checks/check_variable_neighbours.py) | [Results / 输出](notebook/results/variable-neighbours-checks.txt) |
| [Local algebra / 局部代数](notebook/variable-neighbours.smt2) | [22 × unsat](notebook/results/variable-neighbours-algebra.txt) |

## Overlapping neighbourhoods / 重叠的相关邻域

For [Notes 439–447](notebook/439-447/), use Python 3.10 or later with python-flint and Z3. The checks cover 6,185 conditional probabilities for three tests, 720 evaluations of the Gaussian kernel identity, 122,880 projection bounds, 387,828 edge classifications and 21 local algebraic implications.\
复算覆盖三项算例的条件概率、正态核恒等式的有限点、投影界、边的分类和局部代数。高斯概率不等式及极限推导仍需独立复核。

~~~sh
python3 -B replay.py --neighbours
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Intervals and exact counts / 区间及精确计数](notebook/checks/check_neighbour_times.py) | [Results / 输出](notebook/results/neighbour-times-checks.txt) |
| [Local algebra / 局部代数](notebook/neighbour-times.smt2) | [21 × unsat](notebook/results/neighbour-times-algebra.txt) |

## Unequal weights / 权重相差很大的检验

For [Notes 428–438](notebook/428-438/), use Python 3.10 or later and Z3. The scripts check selected steps in 428–436, including 51,230 schedules, 219,258 pair bounds, 59,049 record arrays, 26,334 fractional stops, 9,330 backward replacements and 23 local algebraic implications.\
有限检查覆盖第 428–436 篇的部分权重、计数和代数步骤。高斯比较、极限推导以及第 437–438 篇的推广仍需独立审查。

~~~sh
python3 -B replay.py --clocks
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Exact counts / 精确计数](notebook/checks/check_weight_clocks.py) | [Results / 输出](notebook/results/weight-clocks-checks.txt) |
| [Local algebra / 局部代数](notebook/weight-clocks.smt2) | [23 × unsat](notebook/results/weight-clocks-algebra.txt) |

## Nearly identical tests / 高度相似的检验

For [Notes 417–427](notebook/417-427/), use Python 3.10 or later, python-flint 0.9.0 and Z3. The scripts check 208,012 count vectors for a paired example, 254,253 graphs with point states, 95,650 exact insertion integrals, 30,409 interval bounds on chain distances and 22 local algebraic implications.\
有限复算覆盖成对算例的系数与尾界、邻域归属、插入一批点时的积分、链上距离及部分代数关系。条件高斯比较、概率生成函数逼近及极限交换仍需独立审查。

~~~sh
python3 -B replay.py --partners
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Paired example / 成对算例](notebook/checks/check_pair_limit.py) | [Results / 输出](notebook/results/pair-limit-checks.txt) |
| [Counting and intervals / 计数与区间](notebook/checks/check_near_partners.py) | [Results / 输出](notebook/results/near-partners-checks.txt) |
| [Local algebra / 局部代数](notebook/near-partners.smt2) | [22 × unsat](notebook/results/near-partners-algebra.txt) |

## Gaussian groups / 多组高斯检验

For [Notes 406–416](notebook/406-416/), run the following command from the project directory with Python 3.10 or later, python-flint 0.9.0 and Z3. The two scripts cover selected steps in 406–415. They check 87,380 cyclic count vectors, 2,080 Poisson coefficients, 11,260 pairs of matchings, 393,732 pairs of polynomial graphs, 90 conditional probability bounds, intervals for a limiting curve and 24 algebraic implications.\
两项程序覆盖第 406–415 篇的部分计数、张量计算、条件概率与区间估计。峰值区间对应第 415 篇的极限函数。高斯积分推导、极限交换和第 416 篇的余量证明仍需独立审查。

~~~sh
python3 -B replay.py --transition
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Counting and intervals / 计数与区间](notebook/checks/check_block_transition.py) | [Results / 输出](notebook/results/block-transition-checks.txt) |
| [Local algebra / 局部代数](notebook/block-transition.smt2) | [24 × unsat](notebook/results/block-transition-algebra.txt) |

The [plot](notebook/406-416/block-transition.svg) uses ordinary floating-point arithmetic for display. The intervals in Note 415 come from the separate Arb check. To regenerate the graphic, run the [plotting script](notebook/checks/plot_block_transition.py).\
图形由标准库浮点计算生成。第 415 篇报告的数值区间另用 Arb 核验。在项目目录运行以下命令重新生成图形。

~~~sh
python3 -B notebook/checks/plot_block_transition.py > notebook/406-416/block-transition.svg
~~~

## First crossings / 首次越界

[Notes 398–405](notebook/398-405/) use Python 3.10 or later, python-flint 0.9.0 and Z3. Run the command below from the project directory. Checks cover 20,832 rational comparisons, 27,328 polynomials, seven interval calculations, 98,304 finite prefix comparisons and 24 local algebraic implications.\
在项目目录运行以下命令。程序检查有限例子的分数比较、多项式计数、区间估计、前缀等式和局部代数。高斯凸性论证和极限推导仍待独立复核。

~~~sh
python3 -B replay.py --retained
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Finite examples / 有限例子](notebook/checks/check_retained.py) | [Results / 输出](notebook/results/retained-checks.txt) |
| [Local algebra / 局部代数](notebook/retained.smt2) | [24 × unsat](notebook/results/retained-algebra.txt) |

## Relative error / 相对误差

[Notes 390–397](notebook/390-397/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for the two archived checks. They cover 36 polynomial tests of Gaussian integration by parts, finite comparisons, a singular example and 24 local algebraic implications.\
在项目目录运行以下命令。检查覆盖部分积分、有限输入和代数步骤。完整的高斯积分与渐近论证仍待独立复核。

~~~sh
python3 -B replay.py --energy
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Moments, averaging and pairs / 积分、平均与相关对](notebook/checks/check_count_energy.py) | [Results / 输出](notebook/results/count-energy-checks.txt) |
| [Local algebra / 局部代数](notebook/count-energy.smt2) | [24 × unsat](notebook/results/count-energy-algebra.txt) |

Two additional scripts run separately. The [power comparison](notebook/checks/check_power_max.py) uses integers and fractions. The [quadrature check](notebook/checks/check_energy_direct.py) uses NumPy and SciPy with a tolerance of $2\times10^{-7}$.\
以下两项单独运行。第一项检查 512 个最大值和 4,096 组单侧导数，第二项以浮点积分和差分比较 60 组导数。浮点检查不提供严格误差保证。

~~~sh
python3 -B notebook/checks/check_power_max.py
python3 -B notebook/checks/check_energy_direct.py
~~~

## Groups on different scales / 不同尺度的检验组

[Notes 383–389](notebook/383-389/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for local checks. From the project directory, run the command below to check 73,728 paths, 18,423 product identities, finite moments, interval enclosures and 24 algebraic implications.\
在项目目录运行。复算覆盖有限路径、有理数乘积、有限维矩、极限公式右侧的数值及局部实代数。高斯条件概率和极限的推导仍需独立审查。

~~~sh
python3 -B replay.py --groups
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Enumeration and intervals / 枚举与区间](notebook/checks/check_group_stopping.py) | [Results / 输出](notebook/results/group-stopping-checks.txt) |
| [Local algebra / 局部代数](notebook/group-stopping.smt2) | [24 × unsat](notebook/results/group-stopping-algebra.txt) |

## Many tests from few Gaussian variables / 少数高斯变量生成大量检验

[Notes 377–382](notebook/377-382/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for local checks. Run in the project directory. The code checks 65,534 relative sign vectors, second moments at five dimensions, and 24 algebraic implications.\
在项目目录运行。核对 65,534 个相对符号向量、五个维数下一个固定门槛的二阶矩，以及 24 个局部代数蕴含。程序未计算有限维全程过线概率，也未认证极限证明。

~~~sh
python3 -B replay.py --quadratic
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Relative signs and interval integration / 相对符号与区间积分](notebook/checks/check_quadratic_tail.py) | [Enclosures / 区间](notebook/results/quadratic-tail-checks.txt) |
| [Local algebra / 局部代数](notebook/quadratic-tail.smt2) | [24 × unsat](notebook/results/quadratic-tail-algebra.txt) |

Optional [direct integration](notebook/checks/check_cube_direct.py) uses SciPy and compares the same five dimension choices with the interval midpoints to an absolute tolerance of $10^{-8}$. This floating-point check runs separately.\
另一路积分使用 SciPy，单独运行。仅以浮点数比较五组二阶矩，不提供严格的误差保证。

~~~sh
python3 -B notebook/checks/check_cube_direct.py
~~~

## A correlation bound independent of dimension / 与维数无关的相关上限

[Notes 370–376](notebook/370-376/) use Python 3.9 or later and Z3 for local checks. These cover 19,525 Poisson count profiles, a finite-rank identity, eight finite-field examples and 24 algebraic implications.\
在项目目录运行。核对 19,525 种泊松计数配置、有限排名恒等式、八个有限域算例及 24 个局部代数蕴含。高斯积分、凸性比较与渐近一致性仍需独立复核。

~~~sh
python3 -B replay.py --poisson
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Integer and rational checks / 整数与有理数](notebook/checks/check_poisson_gain.py) | [Counts / 计数](notebook/results/poisson-gain-checks.txt) |
| [Local algebra / 局部代数](notebook/poisson-gain.smt2) | [24 × unsat](notebook/results/poisson-gain-algebra.txt) |

## A count of correlated pairs / 相关对的数量

[Notes 362–369](notebook/362-369/) use Python’s standard library and Z3. The checks cover 125,466 bin profiles, finite sampling and stopping identities, and 24 algebraic implications.\
在项目目录运行。核对 125,466 种分箱配置、有限抽样及停止恒等式和 24 个局部代数蕴含。高斯积分、密度插值及极限估计仍需独立复核。

~~~sh
python3 -B replay.py --residual
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Integer and rational checks / 整数与有理数](notebook/checks/check_residual_ranks.py) | [Counts / 计数](notebook/results/residual-ranks-checks.txt) |
| [Local algebra / 局部代数](notebook/residual-ranks.smt2) | [24 × unsat](notebook/results/residual-ranks-algebra.txt) |

## A bounded exponential average / 有界指数平均

[Notes 355–361](notebook/355-361/) use the Python standard library and Z3. The checks cover finite score paths, regression identities, rank caps and 24 algebraic implications.\
在项目目录运行。核对有限得分路径、回归恒等式、排名上限及 24 个局部代数蕴含。高斯积分、截面估计和渐近一致性仍需独立复核。

~~~sh
python3 -B replay.py --transfer
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Integer and rational checks / 整数与有理数](notebook/checks/check_terminal_transfer.py) | [Counts / 计数](notebook/results/terminal-transfer-checks.txt) |
| [Local algebra / 局部代数](notebook/terminal-transfer.smt2) | [24 × unsat](notebook/results/terminal-transfer-algebra.txt) |

## An average over pairs / 对检验对取平均

[Notes 340–354](notebook/340-354/) use Python 3.10 or later and Z3. The checks cover finite grids, pair contributions, Gram matrices, graphs and 38 algebraic implications.\
在项目目录运行。程序枚举小规模有序网格、单对贡献、Gram 阵及图，并核对 38 条代数关系。概率估计和渐近论证仍需独立复核。

~~~sh
python3 -B replay.py --flat
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Integer checks / 整数检查](notebook/checks/check_flat_density.py) | [Counts / 计数](notebook/results/flat-density-checks.txt) |
| [Local algebra / 局部代数](notebook/flat-density.smt2) | [22 × unsat](notebook/results/flat-density-algebra.txt) |
| [Capped ranks and Gram matrices / 排名上限与 Gram 阵](notebook/checks/check_capped_boundary.py) | [Counts / 计数](notebook/results/capped-boundary-checks.txt) |
| [Additional algebra / 补充代数](notebook/capped-boundary.smt2) | [16 × unsat](notebook/results/capped-boundary-algebra.txt) |

## Weak and mixed correlations / 弱相关与混合相关

[Notes 331–339](notebook/331-339/) use python-flint 0.9.0 and Z3. These checks cover the scalar estimates, finite examples and 31 algebraic implications.\
在项目目录运行。复算检查门槛、幂次、有限构造和局部代数。条件高斯积分、停止比较与渐近一致性仍需独立复核。

~~~sh
python3 -B replay.py --slices
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Bounds and examples / 常数与算例](notebook/checks/certify_window.py) | [Intervals and counts / 区间与计数](notebook/results/window-checks.txt) |
| [Local algebra / 局部代数](notebook/window.smt2) | [31 × unsat](notebook/results/window-algebra.txt) |

## Conditions on the correlation matrix / 从相关矩阵判断

[Notes 325–330](notebook/325-330/) use python-flint 0.9.0 and Z3. The checks include the finite example and 17,493 exact cyclic inner products.\
在项目目录运行。程序复算常数、算例、循环向量内积与 20 项局部代数关系。高斯积分、停止比较和渐近推导仍需独立复核。

~~~sh
python3 -B replay.py --horizon
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Bounds and examples / 常数与算例](notebook/checks/certify_horizon.py) | [Intervals and counts / 区间与计数](notebook/results/horizon-checks.txt) |
| [Local algebra / 局部代数](notebook/horizon.smt2) | [20 × unsat](notebook/results/horizon-algebra.txt) |

## Within-group correlations / 组内相关

[Notes 319–324](notebook/319-324/) use python-flint 0.9.0 and Z3. The finite examples use exact counts and scalar bounds.\
在项目目录运行。程序核对常数、算例与 22 项局部代数关系。算例只用整数和标量区间，无需构建相关矩阵。高斯积分与停止比较待独立复核。

~~~sh
python3 -B replay.py --close
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Constants and example / 常数与算例](notebook/checks/certify_close_times.py) | [Intervals / 区间](notebook/results/close-times-checks.txt) |
| [Local algebra / 局部代数](notebook/close-times.smt2) | [22 × unsat](notebook/results/close-times-algebra.txt) |

## Comparing thresholds / 门槛比较

[Notes 313–318](notebook/313-318/) use python-flint 0.9.0 and Z3. The checks cover scalar bounds and 12 algebraic steps.\
在项目目录运行。程序核对常数与 12 项局部代数关系，条件高斯比较和积分证明仍需独立复核。

~~~sh
python3 -B replay.py --shift
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Scalar bounds / 常数界](notebook/checks/certify_shift.py) | [Intervals / 区间](notebook/results/shift-checks.txt) |
| [Local algebra / 局部代数](notebook/shift.smt2) | [12 × unsat](notebook/results/shift-algebra.txt) |

## Two common factors / 两个共同因素

[Notes 310–312](notebook/310-312/) use python-flint 0.9.0 and Z3. Run from the project directory to check the bounds and the 13 printed rows.\
在项目目录运行。区间程序核对 13 组连续参数界及文中的结果表，实代数检查覆盖十个局部步骤。解析推导仍需独立复核。

~~~sh
python3 -B replay.py --factors
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Interval bounds / 区间上界](notebook/checks/certify_two_factors.py) | [13 cases / 13 组条件](notebook/results/two-factors-checks.txt) |
| [Local algebra / 局部代数](notebook/two-factors.smt2) | [10 × unsat](notebook/results/two-factors-algebra.txt) |

For a finer check, set the working precision to 256 bits and call the same bounds on a different grid. This produces new upper bounds, so compare them with 0.05.\
加密复核可在项目目录下用以下命令。请核对最后一列每个数均小于 5,000,000，计量单位为 $10^{-8}$。

~~~sh
python3 -B notebook/checks/certify_two_factors.py --fine
~~~

## Dense dependence / 稠密相关

[Notes 305–309](notebook/305-309/) use python-flint 0.9.0 and Z3. These checks cover local algebra and a finite grid of scalar functions.\
在项目目录下运行。复算范围为局部代数及一维函数在有限网格上的取值。

~~~sh
python3 -B replay.py --dense
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Tangent extension / 切线延长](notebook/checks/audit_tangent.py) | [Intervals / 区间](notebook/results/tangent-checks.txt) |
| [Scalar implications / 局部代数](notebook/tangent.smt2) | [10 × unsat](notebook/results/tangent-algebra.txt) |

## Growing row sums / 逐行平方和增长

[Notes 292–296](notebook/292-296/), [297–300](notebook/297-300/), and [301–304](notebook/301-304/) use Python 3 and Z3. The first check below also covers earlier steps used in this argument.\
在项目目录中用 Python 3 和 Z3 复算。第一项核验早期引理中的部分步骤。

~~~sh
python3 -B replay.py --rows
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Shares and jumps / 份额与跳跃](notebook/checks/audit_energy.py) | [Earlier checks / 早期复算](notebook/results/energy-checks.txt) |
| [Merging and moving a partner / 合并与残差移动](notebook/checks/audit_moving_partner.py) | [Finite cases / 有限枚举](notebook/results/moving-partner-checks.txt) |
| [Selected inequalities / 局部不等式](notebook/moving-partner.smt2) | [12 × unsat](notebook/results/moving-partner-algebra.txt) |
| [Weighted tuples / 带权元组](notebook/checks/audit_compatible_tuples.py) | [Graphs and exponents / 图与指数](notebook/results/compatible-tuples-checks.txt) |
| [Changing levels / 水平变化](notebook/compatible-tuples.smt2) | [9 × unsat](notebook/results/compatible-tuples-algebra.txt) |
| [Weighted draws / 带权抽样](notebook/checks/audit_active_neighbors.py) | [Finite checks / 有限复算](notebook/results/active-neighbors-checks.txt) |
| [Local counts / 局部计数](notebook/active-neighbors.smt2) | [10 × unsat](notebook/results/active-neighbors-algebra.txt) |

## Growing dimension / 维数增长

[Notes 288–291](notebook/288-291/) use Python 3 and Z3. In the project directory, run the following command.\
在项目目录中用 Python 3 和 Z3 复算。

~~~sh
python3 -B replay.py --growth
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Capped thresholds, ordering and graphs / 截断门槛、排序与图](notebook/checks/audit_growing_degree.py) | [Finite cases / 有限枚举](notebook/results/growing-degree-checks.txt) |
| [Selected inequalities / 局部不等式](notebook/growing-degree.smt2) | [12 × unsat](notebook/results/growing-degree-algebra.txt) |

## Singular and nearly repeated tests / 奇异与近乎重复的检验

[Notes 283–287](notebook/283-287/) use Python 3 and Z3. Run in the project directory.\
在项目目录中运行。使用 Python 3 和 Z3。

~~~sh
python3 -B replay.py --singular
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Pivotal sets / 见证集合](notebook/checks/audit_pivotal_sets.py) | [Finite cases / 枚举](notebook/results/pivotal-sets-checks.txt) |
| [Cone and exponent algebra / 锥与指数的代数关系](notebook/singular-components.smt2) | [12 × unsat](notebook/results/singular-components-checks.txt) |
| [Group replacements / 组内替换](notebook/checks/audit_row_only.py) | [Event comparisons / 事件比较](notebook/results/row-only-checks.txt) |
| [Local inequalities / 局部不等式](notebook/row-blocks.smt2) | [10 × unsat](notebook/results/row-blocks-checks.txt) |

## Repeated tests / 重复检验

For [Notes 277–282](notebook/277-282/), use Python 3.10 or later in the project directory. Both checks use only the standard library.\
在项目目录中运行以下命令。两项检查仅依赖 Python 标准库。

~~~sh
python3 -B replay.py --queries
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Derivatives / 移动门槛求导](notebook/checks/audit_query_derivatives.py) | [Exact integrals / 有理数积分](notebook/results/query-derivatives-checks.txt) |
| [Insertions / 连续插入](notebook/checks/audit_query_geometry.py) | [Finite cases / 枚举](notebook/results/query-geometry-checks.txt) |

The tests cover finite identities and parameter choices. The Gaussian integral estimates still need review.\
程序检查有限恒等式与参数选择。高斯积分及其一致误差界仍需解析复核。

## A finite example at 5% / 5% 算例

In the project directory, use Python 3.10 or later and python-flint 0.9.0 for [Note 276](notebook/268-276/276-five-percent.md). The full set of six checks for [Notes 268–276](notebook/268-276/) also uses Z3. The environment setup below installs both packages.\
在项目目录中运行。第一条命令只复算 5% 的例子，第二条包括这一组笔记的全部六项检查。若尚未安装依赖，先按下文的扩展检查步骤准备环境。

~~~sh
python3 -B replay.py --example
python3 -B replay.py --windows
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [5% example / 5% 算例](notebook/checks/certify_window_example.py) | [Probability intervals / 概率区间](notebook/results/window-example-checks.txt) |
| [Weights / 权重](notebook/checks/audit_window_bounds.py) | [Rational bounds / 有理数比较](notebook/results/window-bounds-checks.txt) |
| [Active sets / 集合分解](notebook/checks/audit_window_sets.py) | [484,736 selections / 次选择](notebook/results/window-sets-checks.txt) |
| [Graphs / 图](notebook/checks/audit_window_graphs.py) | [Graphs and thresholds / 图及门槛](notebook/results/window-graphs-checks.txt) |
| [Threshold algebra / 门槛代数](notebook/window-lemmas.smt2) | [12 × unsat](notebook/results/window-lemmas-checks.txt) |
| [Overlap algebra / 重叠代数](notebook/overlap-lemmas.smt2) | [12 × unsat](notebook/results/overlap-lemmas-checks.txt) |

## Two passes / 两轮计数

To check [Notes 262–267](notebook/262-267/), run the command below from the project directory with Python 3, Z3 on the command path and a C++17 compiler supporting the 128-bit integer extension. See the environment setup below if needed.\
在项目目录运行以下命令。需要 Python 3、可执行的 Z3 和支持 128 位整数扩展的 C++17 编译器。环境安装步骤见下节。

~~~sh
python3 -B replay.py --two-pass
~~~

| Check / 检查 | Output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_two_pass_bounds.py) | [Rational bounds / 有理数界](notebook/results/two-pass-bounds-checks.txt) |
| [Sets / 集合](notebook/checks/audit_two_pass_sets.py) | [1,038,336 cases / 组](notebook/results/two-pass-sets-checks.txt) |
| [Triples / 三元组](notebook/checks/audit_two_pass_triples.cpp) | [Seven edge patterns / 七种边标记](notebook/results/two-pass-triples-checks.txt) |
| [External neighbors / 外部邻居](notebook/checks/audit_two_pass_external.cpp) | [Seven cases / 七个分支](notebook/results/two-pass-external-checks.txt) |
| [Logarithms / 对数](notebook/checks/audit_two_pass_logs.py) | [Two tables / 两份区间表](notebook/results/two-pass-logs-checks.txt) |
| [Real algebra / 实代数](notebook/two-pass-lemmas.smt2) | [16 × unsat](notebook/results/two-pass-lemmas-checks.txt) |

## Extended checks / 扩展检查

Continue in the project directory. The reference run used Linux, CPython 3.10.12, GCC 11.4.0 and Z3 4.13.4.\
留在项目目录执行。参考环境为 Linux、CPython 3.10.12、GCC 11.4.0 和 Z3 4.13.4。

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --supplement
python3 -B replay.py --separated
python3 -B replay.py --anchor
python3 -B replay.py --neighborhood
python3 -B replay.py --all
~~~

The option `--supplement` runs five checks for [Note 238](notebook/238-eleven-twelfths.md). The full run includes them.\
补充稿的五份检查可单独运行，也包含在完整复算中。

| Supplement / 补充检查 | Output / 记录 |
| --- | --- |
| [Scalar bounds / 标量比较](notebook/checks/audit_eleven_twelfths_bounds.py) | [Intervals / 区间](notebook/results/eleven-twelfths-bounds-checks.txt) |
| [Triples / 三元组](notebook/checks/audit_eleven_twelfths_triples.cpp) | [22,776,783 + 1,962 boxes](notebook/results/eleven-twelfths-triples-checks.txt) |
| [Shared neighbors / 共同伙伴](notebook/checks/audit_joint_direct.py) | [Direct computation / 直接复算](notebook/results/joint-direct-checks.txt) |
| [Projections / 投影](notebook/checks/audit_joint_sets.py) | [Finite cases / 有限算例](notebook/results/joint-sets-checks.txt) |
| [Real algebra / 实代数](notebook/tensor-pair.smt2) | [5 × unsat](notebook/results/tensor-pair-checks.txt) |

Use `--separated` for [Note 243](notebook/243-separated.md) and [Note 246](notebook/246-group-range.md). The four outputs are part of the full run.\
第 243 和 246 篇的四份检查可单独运行，也包含在完整复算中。

| Local shares / 局部份额 | Output / 记录 |
| --- | --- |
| [Rational bounds / 有理区间](notebook/checks/audit_local_star_bounds.py) | [Margins / 余量](notebook/results/local-star-bounds-checks.txt) |
| [Real algebra / 实代数](notebook/local-star.smt2) | [10 × unsat](notebook/results/local-star-checks.txt) |
| [Sample decomposition / 样本分解](notebook/checks/audit_local_star_sets.py) | [Finite cases / 有限枚举](notebook/results/local-star-sets-checks.txt) |
| [Group comparisons / 按组比较](notebook/checks/audit_group_shares.py) | [Finite cases and scalar bounds / 枚举与标量界](notebook/results/group-shares-checks.txt) |

Use `--anchor` for [Notes 251–255](notebook/251-255/). The checks cover selected exponents, set comparisons and real algebra.\
第 251 至 255 篇的检查覆盖部分幂次、子集比较和实代数步骤。

| Groups / 分组 | Output / 记录 |
| --- | --- |
| [Rational bounds / 有理区间](notebook/checks/audit_anchor_gap.py) | [Exponents / 幂次](notebook/results/anchor-gap-checks.txt) |
| [Subset comparisons / 子集比较](notebook/checks/audit_anchor_sets.py) | [108,555 cases / 组](notebook/results/anchor-sets-checks.txt) |
| [Real algebra / 实代数](notebook/anchor-lemmas.smt2) | [12 × unsat](notebook/results/anchor-lemmas-checks.txt) |

Use `--neighborhood` for [Notes 256–261](notebook/256-261/). Only Python 3 and Z3 are needed for these three checks.\
第 256 至 261 篇的三项复算只需 Python 3 和 Z3。

| Local weight / 邻域总权重 | Output / 记录 |
| --- | --- |
| [Rational comparisons / 有理数比较](notebook/checks/audit_neighborhood_bounds.py) | [Margins / 余量](notebook/results/neighborhood-bounds-checks.txt) |
| [Finite checks / 有限枚举](notebook/checks/audit_neighborhood_sets.py) | [759,808 threshold cases / 门槛组合](notebook/results/neighborhood-sets-checks.txt) |
| [Real algebra / 实代数](notebook/neighborhood-lemmas.smt2) | [14 × unsat](notebook/results/neighborhood-lemmas-checks.txt) |

[The runner](replay.py) compares 268 outputs, including historical versions. A mismatch prints the differences and returns a nonzero exit code. The analytic argument still needs independent review.\
完整复算比较 268 份记录，包括历史版本。若有差异，程序会显示具体内容并以非零状态退出。解析证明仍待独立复核。
