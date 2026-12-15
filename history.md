# History / 更新记录

[Catalogue / 目录](CONTENTS.md)

## 2026-12-15

**001 · [Two-sided Gaussian Simes tests in dimensions three and four / 三项与四项双侧高斯 Simes 检验](preprints/001-gaussian-simes/low-dimensions/)**

The article brings together the three-test proof, both unrestricted four-test end intervals and the all-level planar argument. It includes 43 supporting notes, [replay instructions](statistics/gaussian-simes/REPRODUCE.md) and [partial Lean verification](statistics/gaussian-simes/formal/). [Notes 1230–1231](statistics/gaussian-simes/notebook/1230-1231/) include a separate extension of the two-pair model. The general problem remains open here.

论文汇集三项全水平、四项任意相关的两端区间及平面四项全水平论证。附 43 篇技术笔记、复算方法和部分 Lean 形式化证明。第 1230 篇另收录两对检验的推广。一般问题尚未解决，草稿待独立复核。

**001 · [Two pairs with a shared direction / 两对检验共享方向](statistics/gaussian-simes/notebook/1224-1229/1229-shared-guide.md)**

All levels are covered when the two within-pair correlations are in $[-0.75,0.75]$ and the four cross correlations are equal. This includes the singular case with all correlations $-1/3$. A comparison estimate gives a small explicit neighborhood. The general conjecture remains unresolved here and the drafts await independent review.\
两对内部相关在 $[-0.75,0.75]$ 内、四个交叉相关相等时覆盖全部水平，包括所有相关均为 $-1/3$ 的奇异情形。概率比较界还给出一个小的显式邻域。一般猜想在本项目尚未解决，草稿待独立复核。

**001 · [Spectral intervals / 谱区间](statistics/gaussian-simes/notebook/1217-1223/1223-dense-guide.md)**

Averaging over signed permutations gives a coefficient bound in every finite dimension. Interval checks cover all levels when the eigenvalues lie in $[0.15,1.85]$ for four tests, $[0.25,1.75]$ for five or $[0.30,1.70]$ for six. Mixed signs are allowed. The general conjecture remains unresolved here and the drafts await independent review.\
对带符号置换取平均，得到适用于任意有限维度的系数界。四项、五项、六项的特征值分别在 $[0.15,1.85]$、$[0.25,1.75]$、$[0.30,1.70]$ 内时，区间核验覆盖全部水平，允许正负相关混杂。一般猜想在本项目尚未解决，草稿待独立复核。

**001 · [Two groups of Gaussian tests / 两组高斯检验](statistics/gaussian-simes/notebook/1209-1216/1216-blocks-guide.md)**

With independence within each group, the two-pair bound now allows any second singular value up to the first, which may reach $0.98$. The bound for five and six tests is $0.85$ for every split. A limiting argument covers tight clusters of unbounded size with restricted representatives. These drafts await independent review.\
两组各自独立时，四项分为两对的最大奇异值可达 $0.98$，较小奇异值不再要求与它接近。五项、六项的任一分法都允许最大奇异值到 $0.85$。代表满足相应条件时可推广到任意大小的集中组。草稿待独立复核。

**001 · [Nearly equal singular values / 两个相近的奇异值](statistics/gaussian-simes/notebook/1206-1208/1208-rotations-guide.md)**

A cosine expansion handles all rotations for two pairs with equal cross singular values up to $0.98$. The draft also gives a small explicit allowance for unequal singular values. Independent review is pending.\
在两对检验中，若每对内部独立且两个组间奇异值相等，余弦展开可处理到 $0.98$，覆盖所有相对旋转。草稿也给出允许两个奇异值略有差距的显式条件。待独立复核。

**001 · [Two pairs of Gaussian tests / 两对高斯检验](statistics/gaussian-simes/notebook/1196-1205/1205-pairs-guide.md)**

For four tests independent within each pair, the new all-level draft covers a largest cross singular value up to $0.9$ or a product of singular values up to $10^{-4}$. It includes rank-one cross-correlation at the singular boundary. The proofs and interval programs await independent review.\
四项等权、每对内部独立时，新的全水平草稿给出两条充分条件。组间最大奇异值至多 $0.9$，或两个奇异值的乘积至多 $10^{-4}$。包含秩一组间相关抵达奇异边界的情形。证明及区间程序待独立复核。

**001 · [Three independent tests and an arbitrary fourth / 三个独立检验加任意第四项](statistics/gaussian-simes/notebook/1188-1195/1195-star-guide.md)**

The all-level draft now allows any fourth direction when the first three tests are independent. The proof uses a Bernstein recurrence, a comparison along one correlation and a separate argument near exact copies. A perturbation bound also permits three pairwise absolute correlations up to $10^{-10}$ within a triple. Independent review is pending.\
前三项独立时，四项等权的全水平草稿现允许任意第四方向。证明使用 Bernstein 递推、单条相关边上的积分比较及近重合方向的合并。扰动界还允许其中三项的三对相关绝对值至多为 $10^{-10}$。待独立复核。

**001 · [Three tests and their standardized sum / 三个检验与它们的标准化和](statistics/gaussian-simes/notebook/1178-1187/1187-sum-guide.md)**

For four equal weights, a neighborhood of three independent normals and their standardized sum now has an all-level draft. Two calculations check the middle range. Separately, for the initial derivative when adding a test to three independent equal masses, the squared projection can reach one. Both arguments await independent review.\
四项等权时，三个独立正态与其标准化和附近已有全水平草稿。两种计算核验中段。另一个结果针对三个独立等质量检验新增一项时的初始导数，投影长度平方可达 1。两份推导均待独立复核。

**001 · [Adding one correlated test / 加入一个相关检验](statistics/gaussian-simes/notebook/1172-1177/1177-insertion-guide.md)**

For the derivative at zero added mass, the sufficient upper bound on the squared projection increases from one third to four fifths. This requires the Simes inequality for the replacement tables. Two programs verify the bounded part of the shifted normal estimate. The analytic argument awaits independent review.\
在新增质量为零处的右导数问题上，投影长度平方的充分上限从三分之一提高到五分之四。仍要求各替换表满足 Simes 不等式。两套程序核验平移正态估计的有界部分，解析证明待独立审查。

**001 · [Unequal outside weights / 外部权重不等](statistics/gaussian-simes/notebook/1157-1171/1171-unequal-guide.md)**

For a fixed bound on the outside count and sufficiently small total outside weight, one draft permits vanishing outside shares at a controlled rate for all levels. A second permits arbitrary shares with one or two substantial concentrated groups, separated outside directions and a fixed level cap below one. Constants are unspecified. Both drafts await independent review.\
固定外部项数上限、外部总权重充分小时，一份草稿允许各项占比按一定速度趋零，适用全部水平。另一份允许任意占比，要求有一个或两个权重有正下限的集中组，外部方向分离，水平上限固定且小于 1。常数未量化，两份证明都待独立复核。

**001 · [A fixed number of exceptions / 固定个数的例外项](statistics/gaussian-simes/notebook/1143-1156/1156-exceptions-guide.md)**

For any fixed number of exceptions, the proof draft allows those directions to be arbitrary. The remaining tests must be sufficiently concentrated and, in the equal-weight version, sufficiently numerous. Both thresholds depend on the number of exceptions and remain unquantified.\
对任意预先固定的例外项数，证明草稿允许这些方向任意。其余检验须充分集中，等权情形还要求项数充分多。两项门槛都依赖例外个数，均未量化。

**001 · [Two concentrated groups at all weights and levels / 两个集中组的任意权重和全部水平](statistics/gaussian-simes/notebook/1133-1142/1142-shared-guide.md)**

The new draft handles the simultaneous limit of one group weight tending to zero and the level tending to one. A single within-group condition now covers all weights and levels. Its numerical threshold is unknown. The analytic proof awaits independent review.\
新增草稿处理一组权重趋零且水平同时趋于 1 的极限。同一个组内条件可覆盖任意权重和全部水平。相关门槛数值未知，解析证明待独立复核。

**001 · [Two groups of arbitrary weights / 两组权重任意](statistics/gaussian-simes/notebook/1123-1132/1132-light-guide.md)**

The draft removes the minimum group weight for two sufficiently concentrated groups at levels up to any fixed upper limit below one. The correlation threshold is unknown. Twenty-four algebra checks and finite examples cover selected steps. The proof awaits independent review.\
两组内部充分集中且水平上限预先固定为小于 1 的常数时，草稿去掉了组权重下限。相关门槛数值未知。24 条代数核验及有限样例覆盖部分步骤，证明待独立复核。

**001 · [Two concentrated groups at every level / 两个集中组的全部水平](statistics/gaussian-simes/notebook/1116-1122/1122-all-groups-guide.md)**

With weights bounded below for both groups, a single within-group condition covers every level with unrestricted cross-correlations. The draft gives existence of the threshold. Its value is unknown. Fourteen polynomial implications were checked, and the proof still needs independent review.\
两组各自的总权重有固定正下限时，同一组内条件覆盖全部显著性水平，允许任意跨组相关。草稿只证明门槛存在，具体数值未知。已核验 14 条多项式推论，解析证明仍待独立复核。

**001 · [Near one line at all levels / 靠近同一直线的全水平情形](statistics/gaussian-simes/notebook/1108-1115/1115-tight-guide.md)**

For every finite number of tests and all positive weights, the same lower bound $1-5\cdot10^{-13}$ on all absolute correlations covers the entire level interval. The draft includes rational checks, real-algebra queries and finite tests of the interval construction. The argument awaits independent review.\
在任意有限项数和任意正权重下，全部相关绝对值共用下限 $1-5\cdot10^{-13}$ 的情形覆盖全部显著性水平。草稿附有有理数核验、实代数查询和区间构造的有限测试，证明仍待独立复核。

**001 · [Concentrated groups at small levels / 低水平下的集中组](statistics/gaussian-simes/notebook/1098-1107/1107-low-group-guide.md)**

With group weights bounded below, one within-group condition covers all sufficiently small levels with arbitrary cross-correlations. Under a separation condition the number of groups can grow. These drafts give no numerical level cutoff. Z3 checks 21 polynomial implications. The probability arguments await independent review.\
固定各组权重的正下限后，同一个组内条件覆盖所有充分小的水平，跨组相关任意。在分离条件下，组数也可以增长。草稿没有算出具体水平起点。Z3 核验了 21 条多项式推论，概率论证仍待独立复核。

**001 · [Unscaled group means / 保留组均值的原始方差](statistics/gaussian-simes/notebook/1093-1097/1097-means-guide.md)**

The two-group draft permits arbitrary cross-correlations under strong within-group conditions. Two programs check all 52 parameter choices. A separate extension to more groups uses a finite-dimensional result with its equality cases. The arguments await independent review.\
两组草稿在组内高度相关时允许跨组相关任意。两套程序核验 52 组参数。推广到更多组的论证另依赖有限维结论及其等号分类。证明待独立复核。

**001 · [Two groups with weak cross-correlations / 两组之间允许弱相关](statistics/gaussian-simes/notebook/1088-1092/1092-bridge-guide.md)**

The draft allows small nonzero cross-correlations of either sign between two groups under explicit conditions on their weights and internal correlations. A six-test example has canonical correlation one. The argument still needs independent review.\
在明确的组权重与组内相关条件下，草稿允许两组之间存在很小的正负相关。一个六项例子的最大典型相关为 1。论证仍待独立复核。

**001 · [Any number and size of independent groups / 独立组数和组内项数均不限](statistics/gaussian-simes/notebook/1082-1087/1087-reference-guide.md)**

At levels up to 5%, the proof draft covers arbitrarily many independent groups of any finite size and rank when their total weights agree and within-group absolute correlations are at least 0.87. Other conditions allow unequal group weights. Independent review is pending.\
证明草稿允许任意多个独立组，组内项数和秩均可任意大。水平不超过 5%、各组总权重相同时，组内相关绝对值至少为 0.87 即可。另有允许组权重不等的充分条件。草稿待独立复核。

**001 · [Independent Gaussian groups / 独立高斯组](statistics/gaussian-simes/notebook/1074-1081/1081-independent-guide.md)**

Two proof drafts treat arbitrarily many independent groups. One bounds the rank of each group. The other averages over outside observations and bounds group size. For equal weights at levels up to 5%, absolute correlations of at least 0.60 within each group suffice for groups of up to 100 tests. The general conjecture remains unresolved.\
两条证明草稿允许任意多个独立组。一条限制组内秩，另一条对外部数据取平均后限制组内项数。等权且水平不超过 5% 时，每组至多 100 项、同组相关绝对值至少为 0.60 即可。一般猜想仍未解决。

**001 · [Row bounds for any number of tests / 任意检验项数的逐行界](statistics/gaussian-simes/notebook/1063-1073/1073-first-guide.md)**

At levels up to 5%, a proof draft allows arbitrary weights if all absolute correlations are at least 0.48. Other sufficient conditions permit some zeros. Two programs check the 0.48 case using interval and integer arithmetic respectively. The general conjecture remains unresolved here.\
在 5% 及以下，证明草稿允许任意正权重，要求每对相关绝对值至少为 0.48。另有允许部分零相关的充分条件。0.48 一行已分别用区间和整数算术核验。一般猜想仍未解决。

**001 · [Four Gaussian tests at levels up to 5% / 四项高斯检验在 5% 及以下](statistics/gaussian-simes/notebook/1046-1062/1062-four-guide.md)**

A computer-assisted proof draft covers arbitrary correlations, including singular matrices. Equality requires that the distinct groups of identical p-values be independent. Eight scripts accompany the draft. The analytic argument awaits independent review.\
计算机辅助证明草稿覆盖任意相关，包括奇异阵。等号恰在合并相同 p 值后各组独立时成立。附八份程序，解析论证待独立复核。

**001 · [Three regimes near level one / 显著性水平接近 1 时的三个区间](statistics/gaussian-simes/notebook/1040-1045/1045-transition-guide.md)**

A distributional limit gives the other two regimes under the existing growth restrictions. On the critical line, the best asymptotic coefficient can differ between the maximum-degree and row sum of squares constraints.\
在原有增长速度限制下，用分布极限补齐另外两个区间。临界线上，最大度与行平方和约束下的最佳渐近系数可以不同。

**001 · [When the level approaches one / 当显著性水平趋于 1](statistics/gaussian-simes/notebook/1035-1039/1039-joint-guide.md)**

A product distribution and the quadratic term of an entropy bound sharpen the estimated gap when the level approaches one. Matching examples require an additional relation between the two growth rates.\
结合乘积分布和熵下界的二次项，改进显著性水平趋于 1 时的余量估计。匹配构造还要求两个增长指数之间满足额外关系。

**001 · [Growing row bounds / 行上限增长](statistics/gaussian-simes/notebook/1029-1034/1034-growing-guide.md)**

An exact identity pairs the two possible orders of adding two tests. The draft uses it to determine the best asymptotic coefficient for slowly growing row bounds. The finite identity was checked on 485 mass configurations.\
交换两项加入的先后顺序，得到一条精确恒等式。草稿用它确定行上限缓慢增长时的最佳渐近系数。有限恒等式已对 485 种质量配置核查。

**001 · [Dense correlation matrices / 稠密相关矩阵](statistics/gaussian-simes/notebook/1023-1028/1028-row-guide.md)**

The new draft permits every correlation to be nonzero under a fixed bound on the sum of powers of absolute correlations in each row. At integer bounds the sharp limiting coefficient drops when the power increases past four.\
新草稿允许所有相关均非零，要求每行非对角相关绝对值的幂和有固定上限。上限为整数时，幂次超过四后，最佳极限系数下降。

**001 · [Sharp asymptotic margins / 最佳渐近余量](statistics/gaussian-simes/notebook/1016-1022/1022-sharp-guide.md)**

The draft derives the best asymptotic coefficient at each fixed level for bounded-degree correlation graphs. Matching examples use one weakly correlated pair with copies and an independent exterior. The starting dimension is unknown.\
草稿给出有界度相关图在各固定水平下的最佳渐近系数。匹配例子用一对弱相关变量、它们的副本与独立外部构成。维数起点未知。

**001 · [A deletion obstruction at every level / 每个水平都有删项障碍](statistics/gaussian-simes/notebook/1010-1015/1015-any-level-guide.md)**

At each fixed level between zero and one, positive definite examples defeat every single deletion with equal redistribution. An integral with a positive integrand determines the sign. The examples satisfy the original Simes inequality.\
对 0 与 1 之间每个固定水平，都有正定例子使单项删除并重新均分权重的归纳式失效。一个被积函数为正的积分决定比较方向。这些例子满足原 Simes 不等式。

**001 · [Every single deletion / 任意单项删除](statistics/gaussian-simes/notebook/1007-1009/1009-all-deletions-guide.md)**

In a 512-test positive definite example at 5%, deleting any one test and redistributing the same level equally lowers the rejection probability. Every probability stays below 5%. This rules out the proposed induction step even when the correlation matrix is known.\
在 512 项检验的正定例子中，删去任何一项并重新均分同一总水平，拒绝概率都下降。各概率均低于 5%。即使已知相关矩阵，也不能普遍用这种方式归纳。

**001 · [Averaging over deletions / 平均删项](statistics/gaussian-simes/notebook/1004-1006/1006-deletion-guide.md)**

Deleting a uniformly chosen test and redistributing the same total level need not increase the rejection probability on average. The examples satisfy Simes strictly. The draft includes a positive definite example at 5% and an analytic family starting at 16 tests.\
随机等概率删去一项并重新均分原总水平，平均拒绝概率可能下降。例子均严格满足原 Simes 不等式。草稿给出一个 5% 水平的正定例子，以及从 16 项开始的一族解析例子。

**001 · [Graphs of bounded degree / 最大度有界](statistics/gaussian-simes/notebook/996-1003/1003-degree-guide.md)**

A connected-set expansion gives a quantitative bound for graphs of bounded degree and weights with bounded ratio. The sharp small-level coefficient is $4\log 2$. Note 300 already gives a qualitative equal-weight conclusion for a broader class of large systems.\
连通集展开给出相关图最大度有界且权重比有界时的定量余量。最优小水平渐近系数为 $4\log 2$。第 300 篇已给出更广泛的大样本等权定性结论。

**001 · [Large systems at fixed levels / 固定水平下的大规模检验](statistics/gaussian-simes/notebook/991-995/995-large-guide.md)**

With independent groups of bounded size, the proof draft covers all levels up to any fixed cap below 1 once the number of tests is sufficiently large. It gives no numerical starting size.\
固定组大小上限且组间独立时，只要总项数充分大，草稿覆盖所有不超过给定上限的显著性水平，该上限可取任意小于 1 的正数。总项数起点尚未数值化。

**001 · [Independent groups of bounded size / 组大小有界的独立分组](statistics/gaussian-simes/notebook/983-990/990-bounded-guide.md)**

For each fixed maximum group size, the draft gives a positive level cutoff uniform in the number of independent groups and their internal correlation matrices. Under the normalization of Note 989 the sharp asymptotic coefficient is $4\log 2$. The cutoff is not numerical.\
对每个固定的组大小上限，草稿给出一个正的显著性水平上限，对独立组的数量及其内部相关阵一致有效。按第 989 篇的归一化，最优渐近系数为 $4\log 2$。尚未得到水平上限的具体数值。

**001 · [All independent Gaussian triples / 任意独立高斯三元组](statistics/gaussian-simes/notebook/976-982/982-triples-guide.md)**

For equal weights and levels up to 5%, the draft removes the last restriction on correlations within independent groups of size at most three. It characterizes equality and treats correlations arbitrarily close to 1 by comparing a pair with two copies of one member.\
等权且水平至 5% 时，草稿覆盖所有独立分组、每组至多三项的高斯相关阵，并刻画等号情形。对接近 1 的相关，将一对检验与其中一项的两个副本比较。

**001 · [A direct six-test check / 六项检验的直接核验](statistics/gaussian-simes/notebook/975/975-angular-audit.md)**

For one family of two independent singular triples at level 5%, angular integration gives a rejection probability below 0.0495 as the largest absolute correlation runs from 0.995 to 1.\
在一族由两个独立奇异三元组构成的六项检验中，最大相关绝对值从 0.995 遍历至 1。显著性水平取 5% 时，角度积分给出拒绝概率小于 0.0495。

**001 · [Triples up to 0.995 / 三元组相关绝对值可至 0.995](statistics/gaussian-simes/notebook/968-974/974-large-guide.md)**

At levels up to 5%, the draft extends the equal-weight result to independent Gaussian triples with absolute correlations up to 0.995. The proof pairs two directions of the most correlated pair. A separate bound permits limited dependence between groups.\
水平至 5% 时，独立高斯三元组的等权结果允许组内相关绝对值至 0.995。证明将最大相关边的两个方向配对。另一个界允许有限的组间相关。

**001 · [Correction to the paired density estimate / 更正两个端点的密度估计](statistics/gaussian-simes/notebook/961-967/962-paired-density.md)**

Two substitutions in the first version of Note 962 missed a factor. Section 1 now splits the derivative estimate into three cases. Section 2 gives the complete substitution. The script checks the additional endpoints. The statement of Note 966 is unchanged.\
第 962 篇首版有两处代入漏掉因子。第 1 节现分三种情形控制导数，第 2 节给出完整代入式。脚本增加了对应的端点核验。第 966 篇的命题不变。

**001 · [Triples allowing zero correlations / 允许零相关的三元组](statistics/gaussian-simes/notebook/961-967/967-full-guide.md)**

For equal weights and levels up to 5%, each correlation inside independent triples may range from −0.5 to 0.5. The bound for dependence between groups uses the root mean square of the largest absolute correlation in each triple.\
等权且显著性水平不超过 5% 时，独立三元组内每条相关可以从 −0.5 到 0.5 任取。组间允许的相关强度由各组最大相关绝对值的均方根控制。

**001 · [Either sign within and between triples / 组内和组间均允许任意符号](statistics/gaussian-simes/notebook/955-960/960-absolute-guide.md)**

The draft removes the sign restriction within triples. The same margin holds with equal weights, levels up to 5%, absolute correlations between 0.2 and 0.5 within groups and normalized operator norm at most 0.0001 between groups.\
草稿去掉了组内相关的符号限制。等权且显著性水平不超过 5% 时，只要组内相关绝对值从 0.2 至 0.5，组间归一化算子范数至多万分之一，原有余量就仍然成立。

**001 · [A larger range of dependence between triples / 放宽三元组间的相关限制](statistics/gaussian-simes/notebook/949-954/954-equal-guide.md)**

For equal weights, the sufficient bound on the normalized operator norm between groups increases to 0.0001. The draft treats the two-group terms and the first triangle term separately before estimating the remaining series.\
等权时，组间归一化算子范数的充分上界放宽至万分之一。草稿单独估计两组的贡献与三角形首项，再处理剩余级数。

**001 · [Correlations between triples / 三元组之间有相关](statistics/gaussian-simes/notebook/942-948/948-block-guide.md)**

The draft gives a small operator norm bound for correlations between triples at levels up to 5%. For equal weights and correlations within each triple from −0.5 to −0.2, the bound is independent of the number of groups. The examples include singular matrices with all entries nonzero.\
在显著性水平不超过 5% 时，草稿允许三元组之间的归一化相关矩阵有很小的算子范数。等权且组内相关在 −0.5 到 −0.2 之间时，界不随组数改变。例子包括所有元素非零的奇异矩阵。

**001 · [Three unequal correlations from −0.5 to −0.2 / 三条相关分别从 −0.5 到 −0.2](statistics/gaussian-simes/notebook/936-941/941-cube-guide.md)**

For independent triples at levels up to 5%, the draft compares the gain and loss at the same threshold ratio. This covers three unequal correlations in the stated range with arbitrary positive weights.\
对水平不超过 5% 的独立三元组，草稿在同一个门槛比上比较增益与损失，覆盖上述范围中三条相关不相等的情形，允许任意正权重。

**001 · [Unequal negative correlations / 不等负相关](statistics/gaussian-simes/notebook/930-935/935-unequal-guide.md)**

At levels up to 5%, the draft covers independent Gaussian triples whose three correlations can all be made at most −1/3 by sign changes. This includes singular triples with three distinct correlations.\
显著性水平不超过 5% 时，草稿处理各组经调号后三条相关都不大于 −1/3 的独立高斯三元组，包含三条相关不同的奇异情形。

**001 · [Independent triples including the singular endpoint / 含奇异端点的独立三元组](statistics/gaussian-simes/notebook/924-929/929-increments-guide.md)**

At levels up to 10%, the draft covers independent triples with arbitrary positive weights and equal correlations from −0.5 to 0 within each group. Deleting whole groups avoids inverting a singular correlation matrix.\
显著性水平不超过 10% 时，草稿覆盖任意正权重的独立三元组，允许各组内等相关从 −0.5 到 0。整组删除避免了对奇异相关阵求逆。

**001 · [Averaging over outside tests / 对组外数据取平均](statistics/gaussian-simes/notebook/918-923/923-extended-guide.md)**

The draft covers arbitrarily many independent triples at all levels with equal within-group correlations from −0.35 to 0 and a weight ratio of at most 1.4. It uses a change of variables on the outside tests where the conditional argument can fail.\
对任意多个相互独立的三元组，组内等相关从 −0.35 到 0，最大权重至多为最小权重的 1.4 倍，草稿覆盖全部显著性水平。在条件份额法可能失效的区域，证明对组外数据换元。

**001 · [Singular triples / 奇异三元组](statistics/gaussian-simes/notebook/910-917/917-star-guide.md)**

For two independent standard normal variables and their standardized sum, the draft gives a conditional cutoff near 0.9315. In the equal-weight model it covers all levels up to 10,000 tests from independent groups. A density comparison covers a single such group plus any finite number of independent single tests at all levels.\
对两个独立标准正态及其标准化和，草稿给出约为 0.9315 的条件份额临界水平。在等权模型中，独立分组的检验总数不超过一万时覆盖全部水平。密度比较还处理一组和任意多个独立单项在全部水平的等权情形。

**001 · [Three equal absolute correlations / 三条相关的绝对值相等](statistics/gaussian-simes/notebook/904-909/909-trace-guide.md)**

A second derivative comparison gives a proof draft for a single triple with equal absolute correlations, arbitrary positive weights and all levels. A circle average includes the singular endpoint. Two interval computations agree on 24 cases.\
草稿通过二阶导数比较，处理三条相关绝对值相等的一组三项，允许任意正权重和全部水平。用圆周平均处理奇异端点。两套区间运算在 24 个配置上相符。

**001 · [Conditional shares for triples / 三元组条件份额](statistics/gaussian-simes/notebook/897-903/903-ratio-guide.md)**

In a Gaussian triple with common correlation $-r$, the draft gives a sharp cutoff of $r=1/3$ for the conditional share bound. It proves the Simes inequality for independent groups in that range. At $r=1/2$ a 5% example separates conditional failure from unconditional rejection control.\
在相关均为 $-r$ 的高斯三元组中，草稿得到条件份额界的精确临界值 $r=1/3$，并证明范围内多个独立组的 Simes 不等式。$r=1/2$ 时的 5% 算例说明条件界失效仍能与无条件误报受控并存。

**001 · [One radius for all weights / 全部权重共用半径](statistics/gaussian-simes/notebook/889-896/896-uniform-guide.md)**

A three-color representation of two nested thresholds gives the star margin and the signed error estimate a common scale. The draft obtains an explicit radius of $2^{-615}$ for all dimensions, levels and positive weights. The radius is extremely small and the proof awaits independent review.\
两个嵌套门槛的三色表示使星形余量与带符号误差界采用同一个尺度。草稿得到适用于所有维数、水平和正权重的显式半径 $2^{-615}$。半径极小，证明待独立复核。

**001 · [Keeping the signs / 保留相关符号](statistics/gaussian-simes/notebook/882-888/888-signed-guide.md)**

A determinant series and a random mapping estimate remove dimension dependence from the relative error in the star expansion. The bound on individual stars still depends on dimension. The draft awaits independent review.\
行列式级数与随机映射估计去掉了星形展开相对误差界中的维数依赖。单个星形的下界仍依赖维数，草稿待独立复核。

**001 · [Two operator norms / 两种算子范数](statistics/gaussian-simes/notebook/874-881/881-two-radii-guide.md)**

Counting disjoint paths gives explicit bounds that decay more slowly with dimension. One uses the signed matrix and the other takes absolute values entry by entry. Both cover all positive weights and levels. Independent review is pending.\
用互不相交的路径计数，得到随维数增加而收紧得较慢的两种显式界。一种保留相关符号，另一种先逐项取绝对值。两种界都允许任意正权重和全部水平，待独立复核。

**001 · [All levels and weights / 全部水平与权重](statistics/gaussian-simes/notebook/869-873/873-all-weights-guide.md)**

At fixed dimension, one explicit spectral radius now covers all positive weights and all levels. A separate bound uses the sum of squared weights. The constants are extremely small and independent review is pending.\
固定项数后，同一个显式谱半径覆盖所有正权重与全部水平，另有使用权重平方和的判据。常数极小，待独立复核。

**001 · [Uniform spectral radius / 统一谱半径](statistics/gaussian-simes/notebook/862-868/868-radius-guide.md)**

For any prescribed upper level below 1, the draft gives a spectral bound independent of the weights and the number of tests. It allows absolute row sums to grow without bound. The radius is very small and the proof awaits independent review.\
对任意给定的小于 1 的水平上限，草稿给出不依赖权重和检验数的谱界，允许绝对行和发散。半径很小，待独立复核。

**001 · [Two criteria for unequal weights / 不等权检验的两个判据](statistics/gaussian-simes/notebook/853-861/861-signed-guide.md)**

A weighted spectral bound preserves correlation signs at every level. A separate row sum criterion is uniform in the weights and dimension up to any prescribed level below 1. Both bounds are very small and await independent review.\
加权谱条件在所有水平下保留相关符号。另一个行和条件对任意预定的小于 1 的水平上限，统一覆盖所有权重与维数。两个范围都很小，待独立复核。

**001 · [Weighted operator norm / 加权算子范数](statistics/gaussian-simes/notebook/847-852/852-operator-guide.md)**

The all-level draft allows unequal weights and a growing sum of squared correlations. It needs a very small operator norm after taking absolute values and applying logarithmic weights. Independent review is pending.\
全水平草稿允许不等权及随项数增长的相关平方和，要求对非对角相关取绝对值并作对数加权后的算子范数很小。待独立复核。

**001 · [Dependent pairs / 组间相关的成对检验](statistics/gaussian-simes/notebook/837-846/846-contrasts-guide.md)**

The drafts cover nearly coincident pairs with arbitrary correlations among their differences, including a singular family of rank $N+1$ for $2N$ tests. A separate criterion uses a logarithmically weighted sum of squared correlations. Independent review is pending.\
成对检验的两个方向足够接近时，在中心满足所列条件下，各对的差可以任意相关。例子包括 $2N$ 项、秩 $N+1$ 的奇异族。另给出相关平方和的对数加权条件。待独立复核。

**001 · [A limit of conditioning / 条件比较的局限](statistics/gaussian-simes/notebook/833-836/836-conditional-guide.md)**

In a 32-test example the expected share of a triple exceeds its mass on a rare outside event. The unconditional Simes inequality holds strictly for the very same matrix. The proof draft awaits independent review.\
在 32 项的具体例子中，固定一小部分外部数据时，三元组期望份额超过其质量。同一矩阵仍严格满足无条件 Simes 不等式。证明草稿待独立复核。

**001 · [Bounded groups / 组大小有界](statistics/gaussian-simes/notebook/825-832/832-fixed-guide.md)**

The draft gives a positive correlation bound depending on the maximum group size for any number of independent groups with equal weights within each group. Its proof is nonquantitative and awaits independent review.\
任意多个独立组、每组内部等权时，草稿给出只依赖组大小上界的正相关范围。一般常数尚未数值化，待独立复核。

**001 · [Unequal correlations in triples / 相关不等的三元组](statistics/gaussian-simes/notebook/818-824/824-pooled-guide.md)**

Pooling six directions gives an all-level draft for independent triples with equal weights within each triple and absolute correlations at most $0.001$. A separate condition allows unequal weights. Independent review is pending.\
合计六个方向后，草稿覆盖组内等权、绝对相关至多 $0.001$ 的独立三元组及所有水平。另有允许不等权的条件。待独立复核。

**001 · [Equal negative correlations / 等负相关](statistics/gaussian-simes/notebook/805-817/816-equal-guide.md)**

The draft covers a fixed fraction of the admissible negative correlation interval for every group size at every level, with arbitrary weights. The fraction is very small. Independent review is pending.\
对组内等负相关的独立分量，草稿在每个组大小下覆盖可行相关区间的一段固定比例，适用所有水平和任意正权重。比例很小，待独立复核。

**001 · [Independent triples / 独立三元组](statistics/gaussian-simes/notebook/798-804/804-triangle-guide.md)**

The draft handles equal negative correlations of magnitude at most $1/5$ within each triple for all levels and weights. A separate mass condition allows stronger correlations. Independent review is pending.\
组内三条负相关相同且绝对值至多 $1/5$ 时，草稿覆盖所有水平和权重。另有允许更强负相关的组质量判据。待独立复核。

**001 · [Correlation trees / 树形相关](statistics/gaussian-simes/notebook/788-797/797-forest-guide.md)**

A draft for every level and arbitrary positive weights covers acyclic correlation graphs with off-diagonal absolute row sums at most $1/4$. Chains and stars admit larger bounds. Independent review is pending.\
相关图无环且非对角绝对行和至多 $1/4$ 时，草稿覆盖全部水平及任意正权重。链和星形可放宽该界。待独立复核。

**001 · [Independent groups / 多个独立组](statistics/gaussian-simes/notebook/778-787/787-group-guide.md)**

At sufficiently small levels the draft bounds the combined error from interactions between groups by a multiple of the level times the sum of the individual deficits. Each group adds one Gaussian linear combination with a weight comparable to the largest. Independent review is pending.\
每组增加一个高斯线性组合检验，其权重与最大权重可比。水平充分小时，草稿将组间交互的总误差控制在各组余量之和乘显著性水平再乘一个常数以内。待独立复核。

**001 · [Adding one test / 加入一项检验](statistics/gaussian-simes/notebook/744-761/761-star-guide.md)** · [Unequal weights / 不等权](statistics/gaussian-simes/notebook/770-777/777-star-guide.md)

The drafts give a sufficient condition for unequal masses at small levels and estimate the worst initial increase in rejection probability. The latest extension compares the new weight with the largest original weight and allows all coefficients. Independent review is pending.\
草稿给出不等权星形模型的小水平充分条件，估计新增项引起的最坏初始拒绝率增速。最新扩展稿只把新增权重同最大旧权重比较，允许所有合法系数。待独立复核。

**001 · [Approximate equality / 近似等号](statistics/gaussian-simes/notebook/737-743/743-coupling-guide.md)**

The draft compares both decisions on one Gaussian sample. It bounds the probability of disagreement at any given level in terms of the rank and a weighted pair statistic. This leaves the sign open. Independent review is pending.\
草稿在同一高斯样本上比较两次检验，用秩和一个加权成对平均量控制任意给定水平上判定不同的概率。误差符号仍未确定。证明待独立复核。

**001 · [Nearly parallel directions / 相近方向](statistics/gaussian-simes/notebook/726-736/736-sphere-guide.md)**

The draft gives a small-height limit and an example where every orthogonal projection retaining at least two but fewer than all dimensions increases the auxiliary ratio. A separate argument improves the error bound for a class of finite correlation matrices. Independent review is pending.\
草稿给出小高度极限，并构造一张表，使所有保留至少二维的正交降维都增加辅助比值。另有一条直接改进一类有限相关矩阵误差界的推导。仍待独立复核。

**001 · [Adjacent dimensions / 相邻维数](statistics/gaussian-simes/notebook/718-725/725-rank-guide.md)**

At fixed dimension, the draft obtains finite support from weight variations alone. It then bounds the change of the auxiliary minimum when the dimension drops by one. The bound leaves room for a positive difference. Independent review is pending.\
固定维数时，草稿只用权重变化就推出有限支撑。随后估计降一维对辅助最小值的影响。上界仍允许严格正的差，证明待独立复核。

**001 · [Finite auxiliary models / 有限辅助模型](statistics/gaussian-simes/notebook/705-717/717-finite-guide.md)**

Under the counterexample hypothesis, a small reward for atoms gives finite auxiliary minimizers. The draft derives weight and correlation constraints, including a contribution from ties. The bound on the number of directions depends on the perturbation. The general conjecture remains open here, and the proof awaits independent review.\
假设存在反例，给原子加少量奖励可以得到有限的辅助最小模型。草稿推出了权重与相关矩阵的限制，计入了并列对导数的影响。方向数上界依赖修正量。一般猜想仍未解决，证明待独立复核。

**001 · [Interior directions / 内部方向](statistics/gaussian-simes/notebook/699-704/)**

The draft relates the gradient of the direction score to the second variation. In a model with only positive private noise levels, the resulting positive semidefinite matrix has a rank bound. For mixed models, the bound uses projections orthogonal to the directions with zero private noise. The argument awaits independent review.\
草稿联系了方向分数的梯度和二阶变化。在只有正私有噪声的模型中，所得半正定矩阵的秩有一个上界。对混合模型，上界涉及与零噪声方向正交的投影。论证待独立复核。

**001 · [Unit directions / 单位方向](statistics/gaussian-simes/notebook/690-698/697-dimension-zero.md)**

Transferring weight between two unit directions gives constraints on the mass near them. In the auxiliary minimizer selected from a hypothetical counterexample, the unit directions in the support have Hausdorff dimension zero if present. Their [conditional p-value measure](statistics/gaussian-simes/notebook/690-698/698-singular-marks.md) is singular. This analytic argument awaits independent review. The general inequality is unresolved here.\
在两个单位方向之间转移权重，可限制它们附近的质量。假如存在反例，所选辅助最小模型中的单位支撑方向若存在，其豪斯多夫维数为零。它们产生的[条件 p 值测度](statistics/gaussian-simes/notebook/690-698/698-singular-marks.md)是奇异的。解析论证待独立复核，一般不等式尚未解决。

**001 · [A gap in noise levels / 噪声间隔](statistics/gaussian-simes/notebook/676-689/688-uniform-interior-gap.md)**

The draft derives a common positive lower bound for nonzero private noise standard deviations in a selected auxiliary model, even in infinite dimensions. It still allows directions with zero private noise. The general conjecture remains open here. See the [proof guide and finite checks](statistics/gaussian-simes/notebook/676-689/689-cut-moment-checks.md). Independent review is pending.\
草稿推出所选辅助模型中非零私有噪声标准差的共同正下界，允许无限维。仍可能有私有噪声为零的方向。一般猜想尚未解决，推导待独立复核。参见[证明路线和有限核验](statistics/gaussian-simes/notebook/676-689/689-cut-moment-checks.md)。

**001 · [Near the sphere / 靠近球面](statistics/gaussian-simes/notebook/671-675/)**

Sharing the noise in a small group gives a necessary condition for accumulation at the unit sphere. Two explicit sequences show the scope of this exclusion. The analytic argument awaits independent review.\
让小组内的多个方向共享噪声，得到向单位球面聚集时的一个必要条件。两组显式序列说明该条件能排除的范围。解析论证待独立复核。

## 2026-12-14

**001 · [Second variation / 二阶变化](statistics/gaussian-simes/notebook/653-670/)**

The draft derives a one-sided second derivative for every Gaussian trial direction and a weighted inequality for redistributing mass at a selected minimum. A single group illustrates why taking the correlation limit before differentiation can change the result. The general conjecture remains unresolved here. Independent review is pending.\
草稿给出任意高斯试探方向的单侧二阶导数，及最小模型重配权重时的加权不等式。单组例子说明先取相关系数极限再求导可能改变结果。一般猜想仍未解决，推导待独立复核。

**001 · [Adding one test / 增加一个检验](statistics/gaussian-simes/notebook/650-652/)**

An exact formula identifies a positive contribution from small random masses. For an existing atom, two calculations of the second derivative agree. This local argument awaits independent review.\
新增一项的精确公式给出小随机质量的一项正贡献。对已有原子，两种二阶导数计算结果相符。局部推导待独立复核。

**001 · [Identical tests / 完全重合的检验](statistics/gaussian-simes/notebook/636-649/)**

The draft rules out other supported directions arbitrarily close to a positive-mass unit direction in the selected minimizer, up to sign. It also derives a density for the first variation and gives an example where the leading square-root term vanishes. The general inequality remains open in this project. Independent review is pending.\
在选出的最小模型中，若一个单位方向带正质量，草稿排除了其他支撑方向无限靠近它或其反向的可能。另给出一阶变化的密度分解，以及平方根主项消失的例子。项目仍未解决一般猜想，推导待独立复核。

**001 · [Support of a minimizer / 最小元的支撑](statistics/gaussian-simes/notebook/630-635/)**

A first variation of the bridge barrier gives a conditional restriction. If a strict finite counterexample exists, one can choose a minimizing model in which a common finite-dimensional subspace captures a positive fraction of every supported direction. Orthogonal residuals remain. The proof awaits independent review.\
通过布朗桥障碍线的一阶变化，草稿得到一条必要条件。若存在有限严格反例，可选一个最小元，使同一有限维子空间对所有支撑方向都保留一定比例的长度。仍须处理正交余项，推导待独立复核。

**001 · [Critical scale / 临界规模](statistics/gaussian-simes/notebook/615-629/)**

For a block of order $\sqrt m$, the draft relates normalized acceptance to a Brownian bridge. If its minimum at fixed scale is below one, the minimizing endpoint parameter must be positive. A specified shortfall gives a finite test count that may be enormous. The grid at that count has not been searched. Independent review is pending.\
相关分块与 $\sqrt m$ 同阶时，草稿用布朗桥表示归一化接受概率的极限问题。若固定规模的最小值低于 1，最小元的端点参数必须为正。给定超额可以推算一个很大的充分项数。该规模的网格尚未搜索，推导待独立复核。

**001 · [One dependent block at every level / 一个相关分块的全水平结论](statistics/gaussian-simes/notebook/607-614/)**

The draft gives a strict all-level bound for a block of at most $\kappa\sqrt m$ tests when a fixed fraction of its pair correlations stay away from zero and absolute value one. The remaining tests must be independent of the block and of each other. The constant depends on the correlation condition. Independent review is pending.\
若分块中有固定正比例的相关对远离独立和完全重合，且其余项相互独立并独立于此分块，草稿在分块大小至多 $\kappa\sqrt m$ 时给出全部水平的严格不等式。常数依赖相关条件，尚待独立复核。

**001 · [A sparse sequence / 稀疏矩阵族](statistics/gaussian-simes/notebook/603-606/)**

The draft uses random rooted forests to transfer any strict violation to higher levels. At one explicit sequence of levels, a sparse family of positive definite matrices recovers the global infimum of normalized acceptance in the limit. Whether this infimum equals one remains open here.\
草稿用随机有根森林把任意严格反例转移到更高的显著性水平。沿一列指定水平，稀疏正定矩阵族的最小归一化接受概率趋于全局下确界。这个下确界是否为 1，仍未解决。

**001 · [Projections and limits / 投影与极限](statistics/gaussian-simes/notebook/595-602/)**

The draft develops the six-line argument from Note 594 and gives a positive lower bound for normalized acceptance at each fixed rank. Both arguments await independent review.\
草稿补全第 594 篇的六条直线论证，并给出每个固定秩下归一化接受概率的正下界。两项论证均待独立复核。

**001 · [Simultaneous zeros / 同时固定多项为零](statistics/gaussian-simes/notebook/592-594/)**

Two drafts cover simultaneous conditioning and a projection comparison for components of rank at most three. A six-line configuration is recorded as an unverified outline. The general inequality remains open here.\
两份草稿讨论同时固定多项为零及秩至多三的分量上的投影比较。六条直线的构型只作待核对提纲存档。一般猜想尚未解决。

**001 · [Projection and correlation graphs / 中心投影与相关图](statistics/gaussian-simes/notebook/583-591/)**

The draft proves strict gain in a projection comparison for distinct, equally weighted directions with a nonempty triangle-free graph or a nonempty graph of maximum degree three. Its implication for Simes near level one depends on lower-dimensional inequalities. The general conjecture remains open here.\
草稿给出严格投影增益，适用于方向互异、等权、图有边且无三角形或最大度不超过三的情形。接近 1 时的 Simes 推论仍需低维不等式。待独立复核，一般猜想仍未解决。

**001 · [Four tests near level one / 四项检验在接近 1 的水平](statistics/gaussian-simes/notebook/577-582/)**

The four-test draft covers all four ranks for $0.9999\le\alpha<1$ under any Gaussian correlation matrix. It uses the three-test result at $3/4$. The reduction to lower-dimensional tests at fixed levels is conditional for larger test counts. Independent review is pending.\
四项等权草稿在 $0.9999\le\alpha<1$ 覆盖全部四个排名，允许任意高斯相关矩阵。论证用到三项在 $3/4$ 的结果。更多项时，降维仍需特定水平的低维结论。待独立复核。

**001 · [Three tests at every level / 三项检验的全部水平](statistics/gaussian-simes/notebook/573-576/)**

The new angular calculation covers $0.05\le\alpha\le0.90$. Together the three drafts cover three equally weighted two-sided Gaussian tests for all levels and all correlation matrices. Independent review is pending. The general conjecture remains open here.\
新的角度积分补上 $0.05\le\alpha\le0.90$。三份草稿合起来覆盖三个等权双侧高斯检验的全部水平和所有相关矩阵。待独立复核，任意项数的一般猜想仍未解决。

**001 · [Three tests and the last three ranks / 三项检验与最后三档](statistics/gaussian-simes/notebook/567-572/)**

The new draft covers three equally weighted tests when $0.9\le\alpha<1$. For $m\ge4$ it covers the final three crossings together only when $0<1-\alpha\le1/(4096m^4)$. Independent review is pending.\
三项等权检验的草稿覆盖 $0.9\le\alpha<1$，任意相关。更多项时，在 $0<1-\alpha\le1/(4096m^4)$ 控制最后三档的联合事件。待独立复核。

**001 · [Three tests up to 5% / 三项与全部不超过 5% 的水平](statistics/gaussian-simes/notebook/559-566/)**

A computer-assisted proof draft covers three equally weighted tests at every level $0<\alpha\le0.05$ for arbitrary Gaussian correlations, including singular matrices. The proof and equality cases await independent review.\
计算机辅助证明草稿覆盖三项等权检验、任意高斯相关和所有 $0<\alpha\le0.05$，包括奇异矩阵。推导与等号情形待独立复核。

**001 · [Initial selections and deletions / 初选与剔除](statistics/gaussian-simes/notebook/553-558/)**

A draft bounds the union of the final two Simes crossings for arbitrary Gaussian correlations and isolates the loss from early retention. It also gives six families at high levels. Independent review is pending.\
任意相关下控制 Simes 最后两档的联合事件，分离出过早保留某项引起的损失，另给出六组高水平下的例子。待独立复核。

**001 · [Gaps from 54° to 66° / 间隔在 54° 至 66° 之间](statistics/gaussian-simes/notebook/548-552/)**

A draft extends the three-line result to an interval of angles with no lower bound on positive weights. It also gives a family where the sum of second derivatives changes sign near level one. Independent review is pending.\
三条直线的结果扩展到一段角度范围，允许正权重任意小。另给出接近水平 1 时二阶导数和变号的一族例子。待独立复核。

**001 · [Three equiangular lines / 三条等角直线](statistics/gaussian-simes/notebook/545-547/)**

A proof draft gives an explicit deficit for three equiangular lines with arbitrary weights at every level. A separate bound covers three equal groups near those lines at 5% in arbitrary dimension. Independent review is pending.\
草稿给出三条等角直线在任意权重、任意水平下的显式余量。另一个结果在 5% 水平覆盖任意维度中靠近这些方向的三个等重组。待独立复核。

**001 · [Joint changes of mass and direction / 同时改变质量与方向](statistics/gaussian-simes/notebook/536-544/)**

The draft reduces strict violations to regular configurations with a negative definite Hessian in selected coordinates. In a planar example the two separate blocks are negative definite while a mixed variation has positive curvature. Independent review is pending.\
草稿将严格反例归约到一组指定参数下二阶矩阵严格负定的普通配置。一个平面算例的两个子矩阵分别严格负定，联合变化却有正二阶导数。待独立复核。

**001 · [A finite worst case at fixed rank / 固定秩下最坏情形可由有限项达到](statistics/gaussian-simes/notebook/529-535/)**

Notes 529–532 give an attainment argument for real weights. Notes 533–535 study adding a direction and bound the size of a planar maximizer under an eigenvalue condition. Independent review is pending.\
第 529 至 532 篇给出实权重表达到上确界的证明草稿。第 533 至 535 篇研究新增方向，并在特征值条件下给出平面极值表的项数上限。尚待独立复核。

**001 · [Random representatives under arbitrary correlations / 任意相关下的随机代表](statistics/gaussian-simes/notebook/521-528/)**

Note 521 removes the conditional independence assumption for tight groups on interior level intervals. Note 527 gives examples at 5% and 50% where coefficient 1 fails. The lower-bound event in Note 520 was corrected because its old rectangle could already trigger rejection. Independent review is pending.\
第 521 篇在内部水平闭区间上去掉了组间条件独立的假设，仍要求组内充分集中。第 527 篇说明系数恰取 1 在 5% 和 50% 水平都可能失败。第 520 篇原矩形内可能已经拒绝，现已更正下界使用的事件。待独立复核。

**001 · [When representatives disagree / 代表的决定不一致时](statistics/gaussian-simes/notebook/512-520/)**

Notes 513 and 520 compare the original rejection probability with the average for representatives of tight groups, using the probability that two choices disagree on the same data. The sharp comparison needs conditional independence. Note 519 allows arbitrary correlations with an additive error. Independent review is pending.\
第 513 和 520 篇以两次选代表时的决定分歧衡量误报率之差，最优极限系数在条件独立假设下得到。第 519 篇允许任意相关，但保留误差项。待独立复核。

**001 · [Nearly repeated tests / 近乎重复的检验](statistics/gaussian-simes/notebook/498-511/)**

Notes 507 and 510 compare groups of nearly repeated tests with one representative per group. The number of groups is fixed and each has weight bounded below. The draft covers all levels for two groups. Independent review is pending.\
第 507、510 篇比较组内近乎重复的检验与每组只选一项的代表系统。要求组数固定、每组总权重有正下界。两组的结果覆盖全部水平。证明待独立复核。

**001 · [Early and late crossings / 两段误报概率的合并](statistics/gaussian-simes/notebook/489-497/)**

Notes 494–495 give sufficient conditions based on a Gram matrix fit or two correlation averages. Note 497 preserves the worst-case error probability at each fixed level by taking limits of replicated tests with independent noise. Independent review is pending.\
第 494 至 495 篇用矩阵拟合或两个相关平均数给出充分条件。第 497 篇将原问题归约到带独立噪声的重复检验族。每个固定显著性水平的最坏误报率保持不变。证明待独立复核。

**001 · [Mean squared correlation / 平均平方相关](statistics/gaussian-simes/notebook/478-488/)**

Note 478 gives a proposed asymptotic bound at all testing levels if the mean squared correlation tends to zero. Note 488 gives a strict margin for a family in which only half the tests need a specified correlation pattern. Independent review is pending.\
第 478 篇把渐近上界扩展到平均平方相关趋零的系统，覆盖固定的 5% 水平。第 488 篇给出一类有严格余量的例子。一般有限问题仍未解决，证明待独立复核。

**001 · [Shared Gaussian inputs / 共用高斯变量](statistics/gaussian-simes/notebook/466-477/)**

Note 477 bounds the union of many low-level Simes tests with unrestricted overlap. A conditional estimate gives a strict margin for a family whose layers all span the same Gaussian space.\
第 477 篇讨论任意重叠的多组低水平 Simes 检验。第 472 篇去掉独立噪声条件。第 475 篇的各层张成相同的高斯空间，在充分大时有严格余量。待独立复核。

**001 · [Crossing at different times / 不同时间的越界](statistics/gaussian-simes/notebook/459-465/)**

The draft assigns a time window to each retained test. An additional noise condition controls the union of rare events across many small groups. Note 465 gives an example beyond the criterion of Note 448.\
第 462 篇把不同时间的主要贡献分给互不相交的检验组。第 463 篇在小组和独立噪声条件下给出渐近上界。第 465 篇有一个无法直接通过第 448 篇判据的例子。待独立复核。

**001 · [Several correlation scales / 多种相关强度](statistics/gaussian-simes/notebook/448-458/)**

The draft allows the correlation threshold to vary across p values. A sampling argument preserves the first crossing with controlled error and yields a strict example when combined with the new bound.\
第 448 篇允许相关门槛随 p 值变化。第 457 篇控制抽样错过首次越界的概率。两种方法在一个多层模型中给出严格余量。待独立复核。

**001 · [Overlapping neighbourhoods / 重叠的相关邻域](statistics/gaussian-simes/notebook/439-447/)**

A conditional median sets the time for each test. The bound restricts intermediate correlations and allows large, overlapping neighbourhoods. An extra condition yields a strict gap.\
第 439–447 篇用条件概率选择各项的检查时间。允许大量重叠的强邻项，对中等相关仍有限制。附加判据给出严格余量。待独立复核。

**001 · [Unequal weights / 权重相差很大的检验](statistics/gaussian-simes/notebook/428-438/)**

The draft bounds the relative excess across multiple weight scales. A second condition yields a strict gap, including in a family of positive definite examples.\
第 428 篇给出不依赖最小权重的相对误差界。第 437–438 篇把方法推广到近似重复的检验，并在附加条件下得到严格余量。待独立复核。

**001 · [Nearly identical tests / 高度相似的检验](statistics/gaussian-simes/notebook/417-427/)**

Under a bound on an average of pairwise correlations, a positive fraction of tests with partners at a specified distance gives a strict gap for large systems. The draft allows overlapping neighbourhoods. Note 427 gives an independent calculation for a paired example.\
第 417 篇用近邻占比给出一个充分条件，第 426 篇讨论什么时候能逼近等号。两者都要求相关系数的一个指数平均有界。第 427 篇单独计算一个成对模型的极限。待独立复核。

**001 · [Gaussian groups / 多组高斯检验](statistics/gaussian-simes/notebook/406-416/)**

The draft derives a limit formula for a class of large groups. In one example, stronger positive correlations first raise and then lower the limiting rejection probability.\
第 414 篇用主成分计算多组检验的渐近误报率。第 415 篇的例子反驳一条单调性命题，仍符合 Simes 猜想。待独立复核。

**001 · [First crossings / 首次越界](statistics/gaussian-simes/notebook/398-405/)**

Under a bound on the distribution of correlations, the draft derives a subset criterion and a limit law for the first crossing as the rejection probability approaches the level.\
在相关分布条件下，第 402 篇用部分检验限制总体误报率，第 404 篇推导逼近等号时首次越界的分布，第 405 篇给出一个例子。待独立复核。

**001 · [Relative error / 相对误差](statistics/gaussian-simes/notebook/390-397/)**

A gradient integral leads to a relative error bound uniform in the number of tests and the level. A strict bound requires additional assumptions.\
第 397 篇给出的相对误差只依赖最大非对角绝对相关。第 395–396 篇讨论何时能去掉正误差。待独立复核。

**001 · [Groups on different scales / 不同尺度的检验组](statistics/gaussian-simes/notebook/383-389/)**

A sufficient condition lets groups of tests end their comparisons at different thresholds. A separate limit formula accounts for overlaps between Gaussian subspaces.\
第 386 篇允许各组单独检查秩与相关分布。第 389 篇计算两个符号和模型及加入内部独立检验后的极限。待独立复核。

**001 · [Many tests from few Gaussian variables / 少数高斯变量生成大量检验](statistics/gaussian-simes/notebook/377-382/)**

A rank condition covers some singular matrices. For all signed sums of independent standard Gaussians, the draft derives a limiting Simes rejection probability.\
第 380 篇用二次型控制极小的 p 值。第 382 篇推导符号和模型的极限，并核对五个有限维数下的二阶矩。待独立复核。

## 2026-12-13

**001 · [A correlation bound independent of dimension / 与维数无关的相关上限](statistics/gaussian-simes/notebook/370-376/)**

For fixed $\xi>0$ and $0<\alpha_*<1$, the draft gives a positive correlation bound valid for all finite $m$ and $0<\alpha\le\alpha_*$ when $R\succeq\xi I$. Its value is unknown.\
第 375 篇对任意有限检验数使用同一个弱相关上限。第 376 篇还允许一类奇异矩阵。待独立复核。

**001 · [A count of correlated pairs / 相关对的数量](statistics/gaussian-simes/notebook/362-369/)**

For sufficiently large systems with a noise component, the draft gives a sufficient condition on the total number of correlated pairs. Some rows can be independent of every other test.\
第 368 篇对最小的几个 p 值使用有放回抽样，再估计换回原分布的误差。第 369 篇包含一个奇异矩阵例子。待独立复核。

**001 · [A bounded exponential average / 有界指数平均](statistics/gaussian-simes/notebook/355-361/)**

The draft covers correlations bounded by $C/\log m$ for any fixed $C$ and sufficiently large $m$, uniformly on $0<\alpha\le a<1$ for fixed $a$.\
第 361 篇允许指数平均有任意固定的有限上界。证明区分了平滑计数过线和真实排名过线的样本，保留二者交集中的检验份额。待独立复核。

**001 · [An average over pairs / 对检验对取平均](statistics/gaussian-simes/notebook/340-354/)**

One exponential average suffices for a fixed range of levels in sufficiently large systems. A second bound allows some fixed correlations.\
第 349 篇给出固定水平区间上的充分条件。第 354 篇在平均平方很小时还容许少数不随维数变小的相关。常数和起始维数未知，待独立复核。

**001 · [Weak and mixed correlations / 弱相关与混合相关](statistics/gaussian-simes/notebook/331-339/)**

Two averages over the correlation matrix give a strict bound for sufficiently large systems. Another result allows unrestricted cross-correlations between two sets of tests subject to positive semidefiniteness.\
第 339 篇只用两个全矩阵平均值。第 337 篇让两批检验满足不同条件，允许跨组相关。待独立复核。

**001 · [Conditions on the correlation matrix / 从相关矩阵判断](statistics/gaussian-simes/notebook/325-330/)**

A finite threshold bound leads to conditions on row counts and row mean squares. One low-rank family lies outside the earlier residual condition.\
第 325 至 330 篇从相关矩阵直接给出充分条件，允许邻居比例或每行平均相关平方降到零。待独立复核。

**001 · [Correlations approaching one / 组内相关趋近 1](statistics/gaussian-simes/notebook/319-324/)**

For a family of singular models with $g$ groups, the upper endpoint $1-1/\log g$ and the within-group correlations both tend to one.\
组内相关和显著性水平上限可同时趋近 1，所需组数起点未知。另有覆盖 5% 至 99% 的固定算例。待独立复核。

**001 · [Comparing thresholds / 门槛比较](statistics/gaussian-simes/notebook/313-318/)**

At 5%, the dense-case draft now allows absolute off-diagonal correlations through 0.60 under its row condition. The argument compares two thresholds for the same projection.\
第 313 至 318 篇将同一投影在两个门槛上的概率联系起来，另有因素数可随检验数增长的显式条件。待独立复核。

**001 · [Two common factors / 两个共同因素](statistics/gaussian-simes/notebook/310-312/)**

The new draft gives explicit thresholds for 13 parameter ranges at the 5% level, including singular examples.\
第 310 至 312 篇为 13 组条件给出固定 5% 的有限维上界，含奇异例子。待独立复核。

**001 · [Dense dependence / 稠密相关](statistics/gaussian-simes/notebook/305-309/)**

The new draft compares conditional Gaussian tails and allows a positive lower bound on each row’s mean squared correlation. The example has rank at most $3n+2$ for $6n$ tests.\
第 305 至 309 篇给出条件过线比例的比较，在稠密相关下得到充分大维数的局部结论。待独立复核。

**001 · [Adding tests / 添加检验](statistics/gaussian-simes/notebook/301-304/)**

A draft bound on how many neighbors cross a threshold covers an example with about $\sqrt m$ correlated partners per original test and a small set of arbitrary additional tests.\
第 301 至 304 篇控制邻域内实际过线的指标数，允许在指定模型上加入少量任意相关的高斯检验。仅对充分大的维数，待复核。

**001 · [Significance levels and dependence / 显著性水平与相关性](statistics/gaussian-simes/notebook/297-300/)**

For sufficiently large $m$, the common exponent in the row and level bounds increases from $10^{-6}$ to $1/1500$. The cutoff is unknown.\
第 297 至 300 篇给出逐行平方和与水平范围之间的关系。两者取相同指数时可用 $1/1500$。起点未知，证明待复核。

**001 · [Growing row sums / 逐行平方和可增长](statistics/gaussian-simes/notebook/292-296/)**

The new draft allows both row sums of squared correlations and counts of near copies to grow. Its level ceiling approaches one for sufficiently large dimensions. The cutoff is unknown.\
第 292 至 296 篇允许每行相关平方和与近邻数同时增长，水平上限趋近 1。起点未知，证明待独立复核。

**001 · [Growing dimension / 维数增长](statistics/gaussian-simes/notebook/288-291/)**

With a fixed bound on the sum of squared correlations in each row, the draft reaches $\alpha\le(\log m)^{-20\,000\,000}$ for sufficiently large $m$. The starting dimension is unknown.\
第 288 至 291 篇在第 287 篇的小水平路线中得到对数负幂上限。指数极大，证明待独立复核。

**Correction / 更正**　With equal weights and a fixed row bound, [Notes 73–74](statistics/gaussian-simes/notebook/051-100/73-energy-clusters.md) already include fixed 5% for sufficiently large dimensions.\
固定行上界及等权条件下，早期第 73–74 篇的另一条路线已覆盖充分大维数下的固定 5%。

**001 · [A row bound / 逐行条件](statistics/gaussian-simes/notebook/283-287/)**

For equally weighted tests and any fixed polynomial growth rate, the draft allows singular matrices and arbitrarily close directions under a bound on large correlations in each row.\
第 283 至 287 篇的等权结论允许奇异与任意接近重合。仍要求水平充分小，并限制每行较大相关的平方和。

**001 · [Repeated tests / 重复检验](statistics/gaussian-simes/notebook/277-282/)**

The new draft allows any fixed exponent $L\ge1$ in $n\le\alpha^{-L}$, with arbitrary multiplicities. It retains row and eigenvalue conditions after merging and requires sufficiently small $\alpha$.\
第 277 至 282 篇删去了最大组重与平均组重之比的限制。合并后仍有相关结构条件。水平须充分小，证明待独立复核。

**001 · [Unequal weights / 不等权重](statistics/gaussian-simes/notebook/268-276/) · [5% example / 一页算例](preprints/001-gaussian-simes/five-percent.pdf)**

Notes 268–275 propose a small-level bound under row and eigenvalue conditions after merging identical tests. Note 276 computes one model at 5% independently of the draft.\
第 268 至 275 篇处理合并后组重悬殊的情形，仍有相关结构限制。第 276 篇单独核验一个 5% 例子，逐对相加会把误报概率与名义水平的差距高估约 78.44%。

**001 · [Two passes / 两轮计数](statistics/gaussian-simes/notebook/262-267/) · [PDF](preprints/001-gaussian-simes/two-passes.pdf)**

For sufficiently small $\alpha$, Notes 262–267 propose $m\le\alpha^{-19/20}$ for arbitrary correlations. The argument also extends the local weight condition. Six checks accompany the draft.\
第 262 至 267 篇将任意相关下的维数指数从 $14/15$ 提高到 $19/20$，并放宽邻域总权重条件。仍要求水平充分小，证明待独立复核。

**001 · [Local weight / 邻域总权重](statistics/gaussian-simes/notebook/256-261/)**

Notes 256–261 extend the small-level draft to systems where each test has enough weight nearby. Three checks accompany the argument.\
第 256 至 261 篇将单项权重下界放宽为邻域总权重下界。附三项复算，证明待独立复核。

**001 · [Groups of nearly identical tests / 近重合检验组](statistics/gaussian-simes/notebook/251-255/)**

Notes 251–255 examine a limit of the triple estimate and propose a separate bound for tightly grouped tests with a small total weight outside the groups.\
第 251 至 255 篇给出三元组估计失效的例子，并在特定分组条件下允许任意有限项数。仍要求水平充分小，待独立复核。

**001 · [Gaussian Simes · Revision 4 / 第四版](preprints/001-gaussian-simes/paper.pdf)**

[Note 250](statistics/gaussian-simes/notebook/250-fourteen-fifteenths.md) proposes $m\le\alpha^{-14/15}$ for sufficiently small $\alpha$ and arbitrary correlations. It uses a new count of edges between two sets of neighbors and separates cases by the pair deficit.\
第 248 至 250 篇把任意相关下的维数指数提高到 $14/15$。仍无显式水平起点，证明待独立复核。

**001 · [Local shares / 局部份额](statistics/gaussian-simes/notebook/243-separated.md)**

With a separation condition, the draft reaches $m\le\alpha^{-21/20}$ for sufficiently small $\alpha$. [Note 239](statistics/gaussian-simes/notebook/239-triple-obstruction.md) shows why summing all triples can fail.\
第 240 至 243 篇按中心坐标分配份额，要求 $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$。第 239 篇给出旧估计的反例，原猜想仍未解决。

[Note 246](statistics/gaussian-simes/notebook/246-group-range.md) allows nearly coincident directions within groups of comparable total weight.\
第 244 至 246 篇保留每组内部真实的坐标，在组间仍要求方向间隔。

**001 · [Shared neighbors / 共同伙伴](statistics/gaussian-simes/notebook/238-eleven-twelfths.md)**

The supplement proposes $m\le\alpha^{-11/12}$ for sufficiently small $\alpha$. See the [English guide](statistics/gaussian-simes/GUIDE.md) for the two new counting steps.\
第 236 至 238 篇用共同伙伴之间的弱相关收紧计数。仍无显式水平起点。

**001 · [Gaussian Simes · Revision 3 / 第三版](https://github.com/FrancisXZhang/open-problems-with-ai/blob/b200262aadf30bc8897edc139606e1acea2967ba/preprints/001-gaussian-simes/paper.pdf)**

[Note 235](statistics/gaussian-simes/notebook/235-nine-tenths.md) proposes the same deficit bound up to $m\le\alpha^{-9/10}$ for sufficiently small $\alpha$. Independent review is pending.\
第 235 篇将草稿的维数指数从 $4/5$ 提高到 $9/10$。仍要求显著性水平充分小，尚未解决一般问题。

**001 · [Weak-correlation supplement / 弱相关补充](statistics/gaussian-simes/notebook/230-growing-constants.md)**

[Notes 229–230](statistics/gaussian-simes/GUIDE.md) give a separate draft with an explicit small-level cutoff for equal weights under a correlation restriction.\
第 229、230 篇讨论等权且最大绝对相关受限的情形。显式常数只适用于这项补充结果。

**001 · [Gaussian Simes · Revision 2 / 第二版](https://github.com/FrancisXZhang/open-problems-with-ai/blob/198d45e2dc3c63ee4622e38cdb13ff76d70aa6af/preprints/001-gaussian-simes/paper.pdf)**

- [Note 228](statistics/gaussian-simes/notebook/228-four-fifths.md) extends the proposed small-level range to $m\le\alpha^{-4/5}$ and gives a quantitative deficit and equality criterion. The general problem remains open here.
- 第 228 篇将草稿的维数范围从 $\alpha^{-0.505}$ 扩大至 $\alpha^{-0.8}$，给出余量下界与等号条件。仍要求水平充分小，尚待独立复核。

**001 · [Revision 1 / 第一版](https://github.com/FrancisXZhang/open-problems-with-ai/blob/f23e7b6417ee5a7110816308ceb10c913d3d1e0a/preprints/001-gaussian-simes/paper.pdf)**

- Added a bilingual overview and an English proof outline for the small-level result. Grouped the working notes by number and separated programs from outputs. The mathematical claim is unchanged.
- 新增双语概览和小水平结果的英文证明提纲。历史笔记按编号分组，程序和输出分列。本次整理未改变数学主张。

[First release / 首版](https://github.com/FrancisXZhang/open-problems-with-ai/tree/906c339c86fd3c1672b16c5b3306cf9adb421332) · [Previous index / 旧版索引](https://github.com/FrancisXZhang/open-problems-with-ai/blob/afa7bf8e73b315108fbd8e5399d0492903f45e01/statistics/gaussian-simes/notebook/README.md)

The archive layout draws on [OpenAI’s mathematics collection](https://github.com/openai/math). This is an independent personal project.\
本项目为个人实验，归档方式参考 OpenAI 的数学资料库。
