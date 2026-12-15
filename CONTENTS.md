# Manuscript map / 稿件目录

[Overview / 概览](overview.pdf) · [History / 更新](history.md)

## Statistics / 统计学

### 001 · Two-sided Gaussian Simes inequality

[Full paper / 完整论文](preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Source / 正文与附录](preprints/001-gaussian-simes/low-dimensions/) · [Lean / 形式化](statistics/gaussian-simes/formal/) · [Replay / 复算](statistics/gaussian-simes/REPRODUCE.md) · [Earlier drafts / 早期稿件](preprints/001-gaussian-simes/)

The [drafts](statistics/gaussian-simes/) await independent review. For three tests the drafts cover all levels. For four they cover $0<\alpha\le0.05$ and $0.9999\le\alpha<1$. At rank at most two, four tests are covered for every level. The growing row sums result requires sufficiently large $m$. Subsequent rows require sufficiently small $\alpha$.\
三项等权覆盖全部水平，四项等权覆盖 $0<\alpha\le0.05$ 及 $0.9999\le\alpha<1$。四项秩至多二时覆盖全部水平。逐行平方和要求 $m$ 充分大，后续各行要求 $\alpha$ 充分小。草稿待独立复核，一般问题尚未解决。

| Draft / 稿件 | Range / 适用范围 | Extra assumption / 附加条件 |
| --- | --- | --- |
| [Three tests / 三项等权](statistics/gaussian-simes/notebook/573-576/) | $m=3$, $0<\alpha<1$ | Any correlation matrix / 任意相关矩阵 |
| [Four tests in a plane / 平面四项](statistics/gaussian-simes/notebook/1230-1231/1231-planar.md) | $m=4$, $0<\alpha<1$ | Rank at most two / 相关矩阵秩至多二 |
| [Four tests up to 5% / 四项等权至 5%](statistics/gaussian-simes/notebook/1046-1062/1062-four-guide.md) | $m=4$, $0<\alpha\le0.05$ | Any correlation matrix, with equality cases / 任意相关矩阵，含等号条件 |
| [Four tests / 四项等权](statistics/gaussian-simes/notebook/577-582/) | $m=4$, $0.9999\le\alpha<1$ | Any correlation matrix / 任意相关矩阵 |
| [Any number of tests / 任意检验项数](statistics/gaussian-simes/notebook/1063-1073/1073-first-guide.md) | Any weights, levels up to 5% / 任意正权重，水平至 5% | Absolute correlations at least 0.48. Separate bounds allow some zeros / 相关绝对值至少 0.48。另有允许部分零相关的条件 |
| [Two pairs with equal cross correlations / 两对间的相关相等](statistics/gaussian-simes/notebook/1224-1229/1229-shared-guide.md) | Four tests, all levels / 四项等权，全部水平 | Within-pair absolute correlations at most $0.75$. Includes the singular example with all correlations $-1/3$ / 两对内部相关绝对值至多 $0.75$，包括所有相关均为 $-1/3$ 的奇异例子 |
| [Spectral intervals / 谱区间](statistics/gaussian-simes/notebook/1217-1223/1223-dense-guide.md) | Four to six equal weights, all levels / 四至六项等权，全部水平 | Maximum eigenvalue deviation from 1 of $0.85,0.75,0.70$ respectively. No required zero entries / 特征值与 1 的最大偏差分别为 $0.85,0.75,0.70$，允许各对同时相关 |
| [Two groups of Gaussian tests / 两组高斯检验](statistics/gaussian-simes/notebook/1209-1216/1216-blocks-guide.md) | Four to six equal weights, all levels / 四至六项等权，全部水平 | Independent within each group. Cross operator norm up to $0.98$ for two pairs or $0.85$ for five and six tests / 两组各自独立。两对时组间算子范数至多 $0.98$，五、六项时至多 $0.85$ |
| [Nearly equal singular values / 两个相近的奇异值](statistics/gaussian-simes/notebook/1206-1208/1208-rotations-guide.md) | Four equal weights, all levels / 四项等权，全部水平 | Two pairs, independent within each. Equal singular values up to $0.98$ and an explicit tolerance / 每对内部独立。两个奇异值相等时允许达到 $0.98$，并有显式的差距容许量 |
| [Two pairs of Gaussian tests / 两对高斯检验](statistics/gaussian-simes/notebook/1196-1205/1205-pairs-guide.md) | Four equal weights, all levels / 四项等权，全部水平 | Independent within pairs. Largest cross singular value at most $0.9$ or product at most $10^{-4}$ / 每对内部独立，组间最大奇异值至多 $0.9$ 或两个奇异值的乘积至多 $10^{-4}$ |
| [Three independent tests and a fourth / 三个独立检验加一项](statistics/gaussian-simes/notebook/1188-1195/1195-star-guide.md) | Four equal weights, all levels / 四项等权，全部水平 | Unrestricted fourth direction. Also covers a triple with absolute correlations at most $10^{-10}$ / 第四项方向不限。还允许其中三项的三对相关绝对值至多为 $10^{-10}$ |
| [Four tests near a standardized sum / 标准化和附近的四项](statistics/gaussian-simes/notebook/1178-1187/1187-sum-guide.md) | All levels, four equal weights / 四项等权，全部水平 | Three orthogonal directions and their standardized sum, each moving by at most $1/250$ in Euclidean distance / 三个正交方向及其标准化和，每个方向的欧氏移动距离至多 $1/250$ |
| [Fourth test at zero mass / 第四项从零质量开始](statistics/gaussian-simes/notebook/1178-1187/1180-three-insertion.md) | Initial slope below one / 初始斜率严格小于 1 | Three independent tests of equal mass. The added test may lie in their span, excluding exact copies and independence / 原有三项独立等质量，允许新项在原空间内，排除完全复制与独立 |
| [Adding one correlated test / 加入一个相关检验](statistics/gaussian-simes/notebook/1172-1177/1177-insertion-guide.md) | Initial slope below one, with a lower-dimensional premise / 有低维前提时初始斜率严格小于 1 | Independent original tests, sum of squared correlations with new test in $(0,4/5]$ / 原项独立，与新项的相关平方和在 $(0,4/5]$ |
| [Unequal outside weights / 外部权重不等](statistics/gaussian-simes/notebook/1157-1171/1171-unequal-guide.md) | All levels in one case, fixed cap below 1 in the other / 第一种情形覆盖全部水平，第二种须固定小于 1 的上限 | One concentrated group and a lower bound on outside shares, or up to two substantial groups and separated outside directions. Fixed outside count bound and sufficiently small total outside weight / 一个集中组且外部占比有下界，或至多两个大组且外部方向分离。外部项数上限固定，总权重充分小 |
| [A fixed number of exceptions / 固定个数的例外项](statistics/gaussian-simes/notebook/1143-1156/1156-exceptions-guide.md) | All levels for sufficiently many equal-weight tests / 等权且项数充分大，全部水平 | All but a fixed number of directions near one line, constants unspecified / 除固定个数的例外项外，所有方向靠近同一直线，常数未量化 |
| [Two concentrated groups / 两个集中组](statistics/gaussian-simes/notebook/1133-1142/1142-shared-guide.md) | All levels and arbitrary weights / 全部水平，权重任意 | Sufficiently high absolute correlations within groups, threshold unspecified, arbitrary cross-correlations / 组内相关绝对值充分高，门槛未量化，跨组相关任意 |
| [Near one line / 靠近同一直线](statistics/gaussian-simes/notebook/1108-1115/1115-tight-guide.md) | Every level, arbitrary positive weights and any finite number of tests / 全部水平，任意正权重和有限项数 | Every absolute correlation is at least $1-5\cdot10^{-13}$ / 所有相关绝对值均至少为 $1-5\cdot10^{-13}$ |
| [Concentrated groups at small levels / 低水平下的集中组](statistics/gaussian-simes/notebook/1098-1107/1107-low-group-guide.md) | All sufficiently small levels, upper endpoint unspecified / 全部充分小的水平，上端点未量化 | Fixed positive minimum group weight with arbitrary cross-correlations, or more groups with separated representatives / 固定组权重正下限时跨组相关任意，代表分离时组数可增长 |
| [Arbitrary cross-correlations / 跨组相关任意](statistics/gaussian-simes/notebook/1093-1097/1097-means-guide.md) | Two groups, levels from 1% to 95% / 两组，水平 1% 至 95% | Each group weighs at least 1/3, absolute correlations within groups at least 0.99998 / 每组权重至少为 1/3，组内相关绝对值至少为 0.99998 |
| [Two dependent groups / 两个相关组](statistics/gaussian-simes/notebook/1088-1092/1092-bridge-guide.md) | Levels up to 5%, each group has weight at least 1/3 / 水平至 5%，各组权重至少为 1/3 | Absolute correlations at least 0.98 within groups and a small explicit cross-correlation bound / 同组相关绝对值至少 0.98，跨组相关有显式小上界 |
| [Any number and size of groups / 组数和组内项数均不限](statistics/gaussian-simes/notebook/1082-1087/1087-reference-guide.md) | Levels up to 5%, independent groups / 水平至 5%，组间独立 | Equal group weights and absolute correlations at least 0.87 within groups suffice. Unequal weights also covered under stated conditions / 等组权时同组相关绝对值至少 0.87 即可，另有不等组权条件 |
| [Independent Gaussian groups / 独立高斯组](statistics/gaussian-simes/notebook/1074-1081/1081-independent-guide.md) | 48 rank bounds and 22 size bounds / 48 个秩上限和 22 个组大小上限 | Lower bounds on within-group absolute correlations. Includes a growing-size result / 同组相关绝对值有下限，含组大小增长的情形 |
| [All independent Gaussian triples / 任意独立高斯三元组](statistics/gaussian-simes/notebook/976-982/982-triples-guide.md) | Equal weights, levels up to 5% / 等权，水平至 5% | Independent groups of at most three, any positive semidefinite correlation matrix in each group / 组间独立，每组至多三项，组内任意半正定相关阵 |
| [Independent groups of bounded size / 组大小有界的独立分组](statistics/gaussian-simes/notebook/983-990/990-bounded-guide.md) | Sufficiently small levels / 充分小的水平 | Arbitrary correlations within groups, sharp asymptotic coefficient / 组内任意相关，最优渐近系数 |
| [Large systems at fixed levels / 固定水平下的大规模检验](statistics/gaussian-simes/notebook/991-995/995-large-guide.md) | Any fixed level cap below 1 / 水平上限固定且小于 1 | Bounded independent groups, sufficiently many tests / 分组独立且组大小有界，总项数充分大 |
| [Graphs of bounded degree / 最大度有界](statistics/gaussian-simes/notebook/996-1003/1003-degree-guide.md) | Fixed level cap below 1 and sufficiently small individual masses / 水平上限固定且小于 1，每项质量充分小 | Quantitative margin and sharp small-level coefficient, bounded weight ratio / 定量余量和最优小水平渐近系数，权重比有界 |
| [Forests, chains, stars / 森林、链、星形](statistics/gaussian-simes/notebook/788-797/797-forest-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Acyclic correlation graph with absolute row sums off the diagonal at most $1/4$. Larger bounds for chains and stars / 相关图无环，非对角绝对行和至多 $1/4$。链和星形可放宽 |
| [Independent triples / 独立三元组](statistics/gaussian-simes/notebook/798-804/804-triangle-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Three equal correlations in $[-1/5,0]$ per triple after sign flips / 每组可调号使三条相关相同且在 $[-1/5,0]$ 内 |
| [Equal negative correlations / 等负相关](statistics/gaussian-simes/notebook/805-817/816-equal-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Independent groups of size $n\ge3$, each with common correlation $-r$ and $0\le r\le 1/(2^{38}n+n-1)$ / 各组独立，组内相关一致 |
| [Unequal correlations in triples / 相关不等的三元组](statistics/gaussian-simes/notebook/818-824/824-pooled-guide.md) | $0<\alpha<1$ | Independent triples with equal weights within each triple and absolute correlations up to $0.001$ / 各组独立，组内等权，另有不等权判据 |
| [Bounded groups / 组大小有界](statistics/gaussian-simes/notebook/825-832/832-fixed-guide.md) | $0<\alpha<1$ | Independent groups of size at most $N$ with equal weights within each group and weak correlations / 组内等权，相关上限只依赖 $N$ · [Limit / 局限](statistics/gaussian-simes/notebook/833-836/836-conditional-guide.md) |
| [Dependent pairs / 组间相关的成对检验](statistics/gaussian-simes/notebook/837-846/846-contrasts-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Nearly coincident pairs with weakly correlated centers and arbitrary dependence among contrasts. Includes singular matrices / 各对近重合，中心弱相关，差方向任意相关，含奇异阵 |
| [Weighted operator norm / 加权算子范数](statistics/gaussian-simes/notebook/847-852/852-operator-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | After absolute values and logarithmic weighting, operator norm off the diagonal at most $2^{-72}$ / 非对角绝对相关经对数加权后算子范数至多 $2^{-72}$ |
| [Signed spectrum and row sums / 带符号谱与行和](statistics/gaussian-simes/notebook/853-861/861-signed-guide.md) | Any positive weights / 任意正权重 | A signed weighted norm for all levels, or an absolute row sum bound depending on the level / 带符号的加权范数覆盖全水平，另有依赖水平的绝对行和判据 |
| [Triples up to 0.995 / 三元组相关绝对值可至 0.995](statistics/gaussian-simes/notebook/968-974/974-large-guide.md) | Equal weights, levels up to 5% / 等权，水平至 5% | Any positive semidefinite triple with absolute correlations up to 0.995. Independent groups or the stated norm bound / 组内半正定，相关绝对值至多 0.995，组间独立或符合文中的范数条件 |
| [Triples allowing zero correlations / 允许零相关的三元组](statistics/gaussian-simes/notebook/961-967/967-full-guide.md) | Equal weights, levels up to 5% / 等权，水平至 5% | Each correlation within a triple in $[-0.5,0.5]$. Groups independent or subject to the stated norm bound / 组内每条相关均在 $[-0.5,0.5]$，组间独立或满足文中的范数条件 |
| [Either sign within and between triples / 组内与组间的符号任意](statistics/gaussian-simes/notebook/955-960/960-absolute-guide.md) | Absolute correlations from 0.2 to 0.5 within triples / 组内相关绝对值从 0.2 至 0.5 | Equal weights, levels up to 5% and normalized operator norm up to 0.0001 between triples / 等权，水平至 5%，组间归一化算子范数至万分之一 |
| [Equal weights with correlated triples / 组间相关且等权](statistics/gaussian-simes/notebook/949-954/954-equal-guide.md) | Normalized operator norm up to 0.0001 between triples / 组间归一化算子范数至万分之一 | Levels up to 5% and each within-group correlation from −0.5 to −0.2 after sign changes / 水平至 5%，组内调号后每条相关在 −0.5 到 −0.2 之间 |
| [Correlations between triples / 三元组之间有相关](statistics/gaussian-simes/notebook/942-948/948-block-guide.md) | Strong negative correlations within triples, small operator norm between them / 组内强负相关，组间归一化算子范数很小 | Up to 5%, including dense singular examples with arbitrarily many triples / 水平至 5%，允许任意多组的稠密奇异例子 |
| [A wider range of negative correlations / 更宽的负相关范围](statistics/gaussian-simes/notebook/936-941/941-cube-guide.md) | Independent triples, each correlation from −0.5 to −0.2 / 独立三元组，三条相关分别在 −0.5 到 −0.2 之间 | Levels up to 5% with arbitrary positive weights and an explicit margin / 水平至 5%，任意正权重，有显式余量 |
| [Unequal correlations at 5% / 5% 水平下的不等相关](statistics/gaussian-simes/notebook/930-935/935-unequal-guide.md) | Independent triples, all correlations at most −1/3 after sign changes / 独立三元组，调号后三条相关都不大于 −1/3 | Up to 5% with arbitrary positive weights, including singular triples / 显著性水平至 5%，任意正权重，含奇异三元组 |
| [Independent triples up to 10% / 10% 以内的独立三元组](statistics/gaussian-simes/notebook/924-929/929-increments-guide.md) | Equal negative correlations within each triple, including −0.5 / 组内等负相关，含 −0.5 | Arbitrary positive weights and any finite number of independent groups / 任意正权重和任意有限个独立组 |
| [Averaging over other triples / 对其余三元组取平均](statistics/gaussian-simes/notebook/918-923/923-extended-guide.md) | Independent triples with common correlation within each group / 独立三元组，各组内等相关 | All levels down to correlation −0.35 for a largest to smallest weight ratio at most 1.4 / 最大与最小权重之比至多 1.4 时，相关可低至 −0.35，覆盖全部水平 |
| [Singular triples / 奇异三元组](statistics/gaussian-simes/notebook/910-917/917-star-guide.md) | Two independent normals and their standardized sum / 两个独立正态及其标准化和 | Any number of independent triples at levels up to 0.9315 with equal weights within groups, further cases at all levels / 组内等权时，水平至 0.9315 允许任意多独立组，另有全水平范围 |
| [Three equal absolute correlations / 三条相关的绝对值相等](statistics/gaussian-simes/notebook/904-909/909-trace-guide.md) | One triple and independent tests, any positive weights / 一组三项及独立检验，任意正权重 | Every feasible sign pattern and strength / 全部可行的符号与强度 |
| [Conditional shares for triples / 三元组条件份额](statistics/gaussian-simes/notebook/897-903/903-ratio-guide.md) | Independent triples, all levels and positive weights / 独立三元组，全部水平与正权重 | Equal correlations in $[-1/3,0]$ after sign changes in each group / 各组调号后相关相等且在 $[-1/3,0]$ 内 |
| [One radius for all weights / 全部权重共用半径](statistics/gaussian-simes/notebook/889-896/896-uniform-guide.md) | $0<\alpha<1$, any finite dimension and positive weights / 任意有限维数与正权重 | Every eigenvalue of $R$ within $2^{-615}$ of 1 / 所有特征值与 1 相差至多 $2^{-615}$ |
| [Keeping the signs / 保留相关符号](statistics/gaussian-simes/notebook/882-888/888-signed-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Signed spectral bound with logarithmic dependence on dimension / 只按对数收紧的带符号谱界 |
| [Two operator norms / 两种算子范数](statistics/gaussian-simes/notebook/874-881/881-two-radii-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Separate bounds before and after taking entrywise absolute values / 非对角部分保留符号与逐项取绝对值的两种充分条件 |
| [All levels and weights / 全部水平与权重](statistics/gaussian-simes/notebook/869-873/873-all-weights-guide.md) | $0<\alpha<1$, any weights / 任意正权重 | Eigenvalues within $2^{-227}(m+1)^{-3/2}$ of 1 / 特征值偏离 1 不超过所列半径 |
| [Uniform spectral radius / 统一谱半径](statistics/gaussian-simes/notebook/862-868/868-radius-guide.md) | $0<\alpha\le\alpha_0<1$, any weights / 任意正权重 | Each eigenvalue differs from 1 by at most $2^{-199}(1-\alpha_0)^6$ / 每个特征值与 1 的距离至多为所列上界 |
| [Growing row sums / 逐行平方和](statistics/gaussian-simes/notebook/297-300/) | $\alpha\le 1-m^{-1/1500}$ | $\max_i\sum_{j\ne i}\rho_{ij}^2\le m^{1/1500}$ |
| [Two passes / 两轮计数](statistics/gaussian-simes/notebook/262-267/) | $m\le\alpha^{-19/20}$ | None / 无 |
| [Local shares / 局部份额](statistics/gaussian-simes/notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [Unequal groups / 不等组重](statistics/gaussian-simes/notebook/277-282/) | $m\le\alpha^{-L}$, fixed / 固定 $L\ge1$ | Row and eigenvalue bounds after merging / 合并后须满足行与谱条件 |
| [Local weight / 邻域总权重](statistics/gaussian-simes/notebook/262-267/267-two-pass.md) | Any finite $m$ / 任意有限项数 | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{19/20}$ |

[One group / 单组](statistics/gaussian-simes/notebook/770-777/777-star-guide.md) · [Independent groups / 多个独立组](statistics/gaussian-simes/notebook/778-787/787-group-guide.md) · Each group adds one linear combination to independent Gaussian tests. A common small-level interval works if each added weight is at least a fixed fraction of the largest weight. 每组在独立高斯检验上增加一个线性组合检验。若每个新增权重都达到最大权重的固定正比例，各种组数共用一段小水平区间。

[Approximate equality / 近似等号](statistics/gaussian-simes/notebook/737-743/743-coupling-guide.md) · At fixed rank, a single pair statistic controls the distance from equality across all levels and all finite table sizes. 固定秩时，一个成对平均量能控制所有显著性水平和任意有限表长下的等号误差。

[Three regimes near level one / 显著性水平接近 1 时的三个区间](statistics/gaussian-simes/notebook/1040-1045/1045-transition-guide.md) · The remaining two regimes have matching bounds, with two competing constructions at equal exponents. 补齐两个指数相等和反序时的最佳系数，临界线上有两种构造。

[When the level approaches one / 当显著性水平趋于 1](statistics/gaussian-simes/notebook/1035-1039/1039-joint-guide.md) · Matching bounds when row sums grow and the level approaches one at restricted rates. 在速度受限时，同时处理行平方和上限增长与显著水平趋于 1，给出匹配上下界。

[Growing row bounds / 行上限增长](statistics/gaussian-simes/notebook/1029-1034/1034-growing-guide.md) · A finite exchange identity yields sharp margins for slowly growing row bounds. 用有限交换恒等式求出行上限缓慢增长时的最佳渐近余量。

[Dense correlation matrices / 稠密相关矩阵](statistics/gaussian-simes/notebook/1023-1028/1028-row-guide.md) · A sharp limit under a fixed row bound, with a transition at the fourth power. 逐行相关幂和有固定上限时的最佳渐近系数与四次幂分界。

[Sharp asymptotic margins / 最佳渐近余量](statistics/gaussian-simes/notebook/1016-1022/1022-sharp-guide.md) · The limiting smallest normalized gap for a fixed maximum degree and level. 固定最大度和显著性水平时，归一化余量下确界的极限。

[A deletion obstruction at every level / 每个水平都有删项障碍](statistics/gaussian-simes/notebook/1010-1015/1015-any-level-guide.md) · A positive integral rules out the proposed deletion step at each fixed level. 正积分公式排除每一个固定水平下的单项删除归纳式。

[Every single deletion / 任意单项删除](statistics/gaussian-simes/notebook/1007-1009/1009-all-deletions-guide.md) · At 5% even the best deletion can lower the probability. An induction step fails. 在 5% 水平下，删去哪一项都可能降低概率，因而一条归纳思路失效。

[Averaging over deletions / 平均删项](statistics/gaussian-simes/notebook/1004-1006/1006-deletion-guide.md) · A 5% example disproves an induction step while satisfying Simes strictly. 一个 5% 的例子否定平均删项的归纳步骤，同时严格满足原 Simes 不等式。

[Nearly parallel directions / 相近方向](statistics/gaussian-simes/notebook/726-736/736-sphere-guide.md) · A pair integral explains how closely spaced directions affect the auxiliary ratio. A separate estimate restricts possible violations in finite block models. 二元积分给出相近方向对辅助比值的影响。另有直接限制有限分块模型可能反例的估计。

[Adjacent dimensions / 相邻维数](statistics/gaussian-simes/notebook/718-725/725-rank-guide.md) · At fixed positive parameters, the difference between the auxiliary minima in dimensions $r-1$ and $r$ is $o(1/r)$. 固定正参数时，相邻维数的辅助最小值之差为 $o(1/r)$。

[Finite auxiliary models / 有限辅助模型](statistics/gaussian-simes/notebook/705-717/717-finite-guide.md) · A small change to the auxiliary objective forces finite support. The bound grows as the change vanishes. 对辅助目标作小幅修正后，最小元必有有限支撑。修正量趋零时，方向数上界会增长。

[Interior directions / 内部方向](statistics/gaussian-simes/notebook/699-704/704-projected-kernel.md) · A positive semidefinite matrix constraint for the directions with private noise in the selected auxiliary model. 所选辅助模型中，保留私有噪声的方向必须满足一个矩阵半正定条件。

[Unit directions / 单位方向](statistics/gaussian-simes/notebook/690-698/697-dimension-zero.md) · In the selected auxiliary model, the supported unit vectors form a set of Hausdorff dimension zero if present. The set may still be uncountable. 所选辅助模型中的单位支撑方向若存在，就组成豪斯多夫维数为零的集合。零维仍允许不可数集。

[A gap in noise levels / 噪声间隔](statistics/gaussian-simes/notebook/676-689/688-uniform-interior-gap.md) · In the auxiliary minimizer selected from a hypothetical counterexample, all positive private noise levels have a common positive lower bound. 假如存在反例，可选出一个辅助最小模型，使其中所有非零的私有噪声标准差都有共同正下界。

[Near the sphere / 靠近球面](statistics/gaussian-simes/notebook/671-675/) · A necessary concentration bound for interior directions converging in norm to a unit vector. 内部方向按范数趋于单位向量时必须满足的集中条件。

[Second variation / 二阶变化](statistics/gaussian-simes/notebook/653-670/) · At the selected minimum, changes of direction weights must satisfy a weighted inequality comparing pairs of times. 选出的最小模型必须满足一条比较两个时刻的加权不等式。

[Adding one test / 增加一个检验](statistics/gaussian-simes/notebook/650-652/) · Small random masses contribute to the second derivative at a repeated test. 在重合检验处计算二阶导数需要计入任意小的随机质量。

[Identical tests / 完全重合的检验](statistics/gaussian-simes/notebook/636-649/) · In the selected minimizing model a unit atom must be isolated up to sign. 在选出的最小模型中，带正质量的单位方向在忽略正负号后必须孤立。

[Support of a minimizer / 最小元的支撑](statistics/gaussian-simes/notebook/630-635/) · If a strict counterexample exists, one can choose a limiting model with a positive lower bound on every supported direction’s mean squared correlation. 假如存在严格反例，可选出一个极限模型，使每个支撑方向的平均相关平方都有共同正下界。

[Critical scale / 临界规模](statistics/gaussian-simes/notebook/615-629/) · A Brownian bridge formula, an endpoint restriction on minimizers and a bound on the number of tests needed to witness a specified shortfall. 布朗桥极限、最小值的端点限制及从给定超额推算有限项数。一般猜想尚未解决。

[One dependent block / 一个相关分块](statistics/gaussian-simes/notebook/607-614/) · Any fixed finite Gaussian block satisfies the inequality at every level after sufficiently many independent tests are added. 对任意给定的有限高斯分块，加入足够多的独立检验后，全部水平的不等式均成立。草稿待独立复核。

[Sparse matrices / 稀疏矩阵](statistics/gaussian-simes/notebook/603-606/) · An equivalent asymptotic question for positive definite matrices. 一般猜想可归约为一列稀疏正定矩阵上的渐近问题，所需下界仍待证明。

[Projections and limits / 投影与极限](statistics/gaussian-simes/notebook/595-602/) · Six necessary lines when all gains vanish in a component with an edge, and a positive bound at fixed rank. 含边分量的全部增益为零时必需的六条直线，以及固定秩下的正下界。

[Central projection / 中心投影](statistics/gaussian-simes/notebook/583-591/) · Strict gain for triangle-free graphs, with a conditional reduction near level one. 无三角形图上的严格投影增益，及接近 1 时的条件性降维。

[Last three ranks / 最后三档](statistics/gaussian-simes/notebook/567-572/) · $m\ge4$, $1-\alpha\le1/(4096m^4)$. This separate result covers the final three ranks. 这条单独的结论控制最后三档。

[Two factors at 5% / 双因素与明确门槛](statistics/gaussian-simes/notebook/310-312/) · 13 explicit conditions. 13 组条件均有明确门槛。

[5% example / 一页算例](preprints/001-gaussian-simes/five-percent.pdf) · [Derivation / 推导](statistics/gaussian-simes/notebook/268-276/276-five-percent.md) · One model with 1,001 tests and three directions. 仅限一个有三个不同方向的具体模型。

[Initial selections / 初选后再剔除](statistics/gaussian-simes/notebook/553-558/) · The last two crossings under arbitrary correlations and an identity for the remaining loss. 任意相关下的最后两档与损失恒等式。

Three planar lines / 三条平面直线 · [54°–66°](statistics/gaussian-simes/notebook/548-552/) · [60° and a 5% extension / 等角和 5% 推广](statistics/gaussian-simes/notebook/545-547/) · All weights and levels in the stated range of gaps. 间隔在指定范围内时覆盖任意权重和水平。

[Joint changes of mass and direction / 同时改变质量与方向](statistics/gaussian-simes/notebook/536-544/) · A necessary second-order condition for a counterexample and two interval checks. 严格反例须满足的二阶条件及两个区间算例。

[A finite worst case at fixed rank / 固定秩下最坏情形可由有限项达到](statistics/gaussian-simes/notebook/529-535/) · A finite real-weight maximizer and a test for adding any direction. 有限实权重极值表及新增任意方向的必要条件。

[Random representatives under arbitrary correlations / 任意相关下的随机代表](statistics/gaussian-simes/notebook/521-528/) · A local comparison and a counterexample to its stronger form at 5%. 组内足够集中时去掉条件独立假设，另给出 5% 水平下加强式的反例。

[When representatives disagree / 代表的决定不一致时](statistics/gaussian-simes/notebook/512-520/) · A sharp comparison under conditional independence and an error bound for arbitrary correlations. 条件独立下的比较与最优极限系数，另有任意相关下的误差界。

[Nearly repeated tests / 近乎重复的检验](statistics/gaussian-simes/notebook/498-511/) · All levels for two sufficiently tight groups, each with weight bounded below. 两组各占固定正比例、组内足够集中时，组间相关可任意。距离上限未知。

[Early and late crossings / 两段误报概率的合并](statistics/gaussian-simes/notebook/489-497/) · Two strict bounds and an equivalent question at each fixed level. 第 495 篇给出关于两个平均数的充分条件。第 497 篇的归约保持原显著性水平。

[Mean squared correlation / 平均平方相关](statistics/gaussian-simes/notebook/478-488/) · A bound uniform in the testing level as the mean squared correlation tends to zero. 第 478 篇给出渐近界，第 488 篇在一个模型中给出 5% 水平下的严格余量。

[Shared Gaussian inputs / 共用高斯变量](statistics/gaussian-simes/notebook/466-477/) · An asymptotic union bound for many low-level Simes tests. 第 477 篇允许统计量跨组重复使用。

[Crossing at different times / 不同时间的越界](statistics/gaussian-simes/notebook/459-465/) · An asymptotic bound for many small groups with independent noise components. 第 462 篇给出任意相关阵的分段归约。

[Several correlation scales / 多种相关强度](statistics/gaussian-simes/notebook/448-458/) · A bound with variable cutoffs and a sampling argument. 第 458 篇在一个具体模型中允许大组数任意变化。

[Overlapping neighbourhoods / 重叠的相关邻域](statistics/gaussian-simes/notebook/439-447/) · Each test has its own cutoff. 第 440 篇有一个三项算例，第 447 篇用顶点间的差构造一族有严格余量的模型。

[Unequal weights / 权重相差很大的检验](statistics/gaussian-simes/notebook/428-438/) · A bound independent of the smallest weight. 第 438 篇给出一个无重复项的多尺度严格例子。

[Nearly identical tests / 高度相似的检验](statistics/gaussian-simes/notebook/417-427/) · A strict gap under a correlation bound. 第 427 篇的成对模型在 5% 水平下，极限误报率约为 4.0552%。

[Gaussian groups / 多组高斯检验](statistics/gaussian-simes/notebook/406-416/) · A limit formula for a class of large groups. 在一个模型中，增大组间正相关会使极限误报率先升后降。

[First crossings / 首次越界](statistics/gaussian-simes/notebook/398-405/) · A necessary condition for approaching equality under a correlation bound. 在相关分布条件下可用部分检验排除一类反例序列。

[Relative error / 相对误差](statistics/gaussian-simes/notebook/390-397/) · All levels, with an error of order $\max_{i\ne j}|R_{ij}|^{1/9}$. 严格上界仍有附加条件。

[Groups on different scales / 不同尺度的检验组](statistics/gaussian-simes/notebook/383-389/) · A sufficient condition within groups, with arbitrary cross-correlations. 组间只要求联合矩阵半正定。

[Many tests from few Gaussian variables / 少数高斯变量生成大量检验](statistics/gaussian-simes/notebook/377-382/) · A rank condition and a limit for signed sums. 5% 水平下，符号和模型的误报率极限约为 0.7188%。

[A correlation bound independent of dimension / 与维数无关的相关上限](statistics/gaussian-simes/notebook/370-376/) · All finite $m$ with a fixed noise floor and sufficiently weak correlations. 固定水平区间，相关上限未数值化。

[Counting correlated pairs / 数出相关对](statistics/gaussian-simes/notebook/362-369/) · A sufficient condition for $0<\alpha\le0.05$. 允许部分检验完全独立，维数起点未知。

[Correlations of order $1/\log m$ / 对数尺度的弱相关](statistics/gaussian-simes/notebook/355-361/) · Any fixed $C>0$ in $|\rho_{ij}|\le C/\log m$ for $i\ne j$. 固定水平区间，维数起点未知。

[An average over pairs / 对检验对取平均](statistics/gaussian-simes/notebook/340-354/) · All $0<\alpha\le a$ for fixed $a<1$ under a dependence condition. 对角置零，常数和起始维数未知。

[Two averages at 5% / 5% 与两个平均值](statistics/gaussian-simes/notebook/331-339/) · Both sums include the diagonal. 允许正负相关和重复项，维数起点未知。

Dense dependence / 稠密相关 $(i\ne j)$ · [Row counts / 逐行计数](statistics/gaussian-simes/notebook/325-330/) · [5% with $|\rho_{ij}|\le0.60$](statistics/gaussian-simes/notebook/313-318/) · [25% with $|\rho_{ij}|\le0.50$](statistics/gaussian-simes/notebook/305-309/) · Each bound has its own row conditions. 各有逐行条件，维数起点未知。

[Adding tests / 添加检验](statistics/gaussian-simes/notebook/301-304/) · Arbitrary Gaussian extensions of a specified size under subset bounds. 子集相关条件下允许添加限定数量的任意相关高斯检验。

[Correlations approaching one / 组内相关趋近 1](statistics/gaussian-simes/notebook/319-324/) · $\alpha\le1-1/\log g$ for sufficiently many groups in one family. 限特定模型，组数起点未知。 · [Earlier group bound / 早期分组界](statistics/gaussian-simes/notebook/246-group-range.md)

- [Computational checks / 复算](statistics/gaussian-simes/REPRODUCE.md) · [Audit guide / 复核导读](statistics/gaussian-simes/GUIDE.md)
- [Research notes / 研究笔记](statistics/gaussian-simes/notebook/) · [References / 文献](statistics/gaussian-simes/REFERENCES.md) · [Initiator’s prompts / 发起人的提示词](statistics/gaussian-simes/PROMPTS.md)
