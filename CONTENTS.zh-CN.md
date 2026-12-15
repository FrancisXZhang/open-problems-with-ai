[English](CONTENTS.md)　|　**中文**

# 稿件目录

[概览](overview.zh-CN.pdf) · [更新](history.zh-CN.md)

## 统计学

### 001 · 双侧高斯 Simes 不等式

[完整论文](preprints/001-gaussian-simes/low-dimensions/paper.zh-CN.pdf) · [正文与附录](preprints/001-gaussian-simes/low-dimensions/README.zh-CN.md) · [形式化](statistics/gaussian-simes/formal/README.zh-CN.md) · [复算](statistics/gaussian-simes/REPRODUCE.zh-CN.md) · [早期稿件](preprints/001-gaussian-simes/README.zh-CN.md)

三项等权覆盖全部水平，四项等权覆盖 $0<\alpha\le0.05$ 及 $0.9999\le\alpha<1$。四项秩至多二时覆盖全部水平。逐行平方和要求 $m$ 充分大，后续各行要求 $\alpha$ 充分小。草稿待独立复核，一般问题尚未解决。

| 稿件 | 适用范围 | 附加条件 |
| --- | --- | --- |
| [三项等权](statistics/gaussian-simes/notebook/573-576/README.zh-CN.md) | $m=3$, $0<\alpha<1$ | 任意相关矩阵 |
| [平面四项](statistics/gaussian-simes/notebook/1230-1231/1231-planar.md) | $m=4$, $0<\alpha<1$ | 相关矩阵秩至多二 |
| [四项等权至 5%](statistics/gaussian-simes/notebook/1046-1062/README.zh-CN.md) | $m=4$, $0<\alpha\le0.05$ | 任意相关矩阵，含等号条件 |
| [四项等权](statistics/gaussian-simes/notebook/577-582/README.zh-CN.md) | $m=4$, $0.9999\le\alpha<1$ | 任意相关矩阵 |
| [任意检验项数](statistics/gaussian-simes/notebook/1063-1073/README.zh-CN.md) | 任意正权重，水平至 5% | 相关绝对值至少 0.48。另有允许部分零相关的条件 |
| [两对间的相关相等](statistics/gaussian-simes/notebook/1224-1229/README.zh-CN.md) | 四项等权，全部水平 | 两对内部相关绝对值至多 $0.75$，包括所有相关均为 $-1/3$ 的奇异例子 |
| [谱区间](statistics/gaussian-simes/notebook/1217-1223/README.zh-CN.md) | 四至六项等权，全部水平 | 特征值与 1 的最大偏差分别为 $0.85,0.75,0.70$，允许各对同时相关 |
| [两组高斯检验](statistics/gaussian-simes/notebook/1209-1216/README.zh-CN.md) | 四至六项等权，全部水平 | 两组各自独立。两对时组间算子范数至多 $0.98$，五、六项时至多 $0.85$ |
| [两个相近的奇异值](statistics/gaussian-simes/notebook/1206-1208/README.zh-CN.md) | 四项等权，全部水平 | 每对内部独立。两个奇异值相等时允许达到 $0.98$，并有显式的差距容许量 |
| [两对高斯检验](statistics/gaussian-simes/notebook/1196-1205/README.zh-CN.md) | 四项等权，全部水平 | 每对内部独立，组间最大奇异值至多 $0.9$ 或两个奇异值的乘积至多 $10^{-4}$ |
| [三个独立检验加一项](statistics/gaussian-simes/notebook/1188-1195/README.zh-CN.md) | 四项等权，全部水平 | 第四项方向不限。还允许其中三项的三对相关绝对值至多为 $10^{-10}$ |
| [标准化和附近的四项](statistics/gaussian-simes/notebook/1178-1187/README.zh-CN.md) | 四项等权，全部水平 | 三个正交方向及其标准化和，每个方向的欧氏移动距离至多 $1/250$ |
| [第四项从零质量开始](statistics/gaussian-simes/notebook/1178-1187/1180-three-insertion.md) | 初始斜率严格小于 1 | 原有三项独立等质量，允许新项在原空间内，排除完全复制与独立 |
| [加入一个相关检验](statistics/gaussian-simes/notebook/1172-1177/README.zh-CN.md) | 有低维前提时初始斜率严格小于 1 | 原项独立，与新项的相关平方和在 $(0,4/5]$ |
| [外部权重不等](statistics/gaussian-simes/notebook/1157-1171/README.zh-CN.md) | 第一种情形覆盖全部水平，第二种须固定小于 1 的上限 | 一个集中组且外部占比有下界，或至多两个大组且外部方向分离。外部项数上限固定，总权重充分小 |
| [固定个数的例外项](statistics/gaussian-simes/notebook/1143-1156/README.zh-CN.md) | 等权且项数充分大，全部水平 | 除固定个数的例外项外，所有方向靠近同一直线，常数未量化 |
| [两个集中组](statistics/gaussian-simes/notebook/1133-1142/README.zh-CN.md) | 全部水平，权重任意 | 组内相关绝对值充分高，门槛未量化，跨组相关任意 |
| [靠近同一直线](statistics/gaussian-simes/notebook/1108-1115/README.zh-CN.md) | 全部水平，任意正权重和有限项数 | 所有相关绝对值均至少为 $1-5\cdot10^{-13}$ |
| [低水平下的集中组](statistics/gaussian-simes/notebook/1098-1107/README.zh-CN.md) | 全部充分小的水平，上端点未量化 | 固定组权重正下限时跨组相关任意，代表分离时组数可增长 |
| [跨组相关任意](statistics/gaussian-simes/notebook/1093-1097/README.zh-CN.md) | 两组，水平 1% 至 95% | 每组权重至少为 1/3，组内相关绝对值至少为 0.99998 |
| [两个相关组](statistics/gaussian-simes/notebook/1088-1092/README.zh-CN.md) | 水平至 5%，各组权重至少为 1/3 | 同组相关绝对值至少 0.98，跨组相关有显式小上界 |
| [组数和组内项数均不限](statistics/gaussian-simes/notebook/1082-1087/README.zh-CN.md) | 水平至 5%，组间独立 | 等组权时同组相关绝对值至少 0.87 即可，另有不等组权条件 |
| [独立高斯组](statistics/gaussian-simes/notebook/1074-1081/README.zh-CN.md) | 48 个秩上限和 22 个组大小上限 | 同组相关绝对值有下限，含组大小增长的情形 |
| [任意独立高斯三元组](statistics/gaussian-simes/notebook/976-982/README.zh-CN.md) | 等权，水平至 5% | 组间独立，每组至多三项，组内任意半正定相关阵 |
| [组大小有界的独立分组](statistics/gaussian-simes/notebook/983-990/README.zh-CN.md) | 充分小的水平 | 组内任意相关，最优渐近系数 |
| [固定水平下的大规模检验](statistics/gaussian-simes/notebook/991-995/README.zh-CN.md) | 水平上限固定且小于 1 | 分组独立且组大小有界，总项数充分大 |
| [最大度有界](statistics/gaussian-simes/notebook/996-1003/README.zh-CN.md) | 水平上限固定且小于 1，每项质量充分小 | 定量余量和最优小水平渐近系数，权重比有界 |
| [森林、链、星形](statistics/gaussian-simes/notebook/788-797/README.zh-CN.md) | 任意正权重 | 相关图无环，非对角绝对行和至多 $1/4$。链和星形可放宽 |
| [独立三元组](statistics/gaussian-simes/notebook/798-804/README.zh-CN.md) | 任意正权重 | 每组可调号使三条相关相同且在 $[-1/5,0]$ 内 |
| [等负相关](statistics/gaussian-simes/notebook/805-817/README.zh-CN.md) | 任意正权重 | 各组独立，组内相关一致 |
| [相关不等的三元组](statistics/gaussian-simes/notebook/818-824/README.zh-CN.md) | $0<\alpha<1$ | 各组独立，组内等权，另有不等权判据 |
| [组大小有界](statistics/gaussian-simes/notebook/825-832/README.zh-CN.md) | $0<\alpha<1$ | 组内等权，相关上限只依赖 $N$ · [局限](statistics/gaussian-simes/notebook/833-836/README.zh-CN.md) |
| [组间相关的成对检验](statistics/gaussian-simes/notebook/837-846/README.zh-CN.md) | 任意正权重 | 各对近重合，中心弱相关，差方向任意相关，含奇异阵 |
| [加权算子范数](statistics/gaussian-simes/notebook/847-852/README.zh-CN.md) | 任意正权重 | 非对角绝对相关经对数加权后算子范数至多 $2^{-72}$ |
| [带符号谱与行和](statistics/gaussian-simes/notebook/853-861/README.zh-CN.md) | 任意正权重 | 带符号的加权范数覆盖全水平，另有依赖水平的绝对行和判据 |
| [三元组相关绝对值可至 0.995](statistics/gaussian-simes/notebook/968-974/README.zh-CN.md) | 等权，水平至 5% | 组内半正定，相关绝对值至多 0.995，组间独立或符合文中的范数条件 |
| [允许零相关的三元组](statistics/gaussian-simes/notebook/961-967/README.zh-CN.md) | 等权，水平至 5% | 组内每条相关均在 $[-0.5,0.5]$，组间独立或满足文中的范数条件 |
| [组内与组间的符号任意](statistics/gaussian-simes/notebook/955-960/README.zh-CN.md) | 组内相关绝对值从 0.2 至 0.5 | 等权，水平至 5%，组间归一化算子范数至万分之一 |
| [组间相关且等权](statistics/gaussian-simes/notebook/949-954/README.zh-CN.md) | 组间归一化算子范数至万分之一 | 水平至 5%，组内调号后每条相关在 −0.5 到 −0.2 之间 |
| [三元组之间有相关](statistics/gaussian-simes/notebook/942-948/README.zh-CN.md) | 组内强负相关，组间归一化算子范数很小 | 水平至 5%，允许任意多组的稠密奇异例子 |
| [更宽的负相关范围](statistics/gaussian-simes/notebook/936-941/README.zh-CN.md) | 独立三元组，三条相关分别在 −0.5 到 −0.2 之间 | 水平至 5%，任意正权重，有显式余量 |
| [5% 水平下的不等相关](statistics/gaussian-simes/notebook/930-935/README.zh-CN.md) | 独立三元组，调号后三条相关都不大于 −1/3 | 显著性水平至 5%，任意正权重，含奇异三元组 |
| [10% 以内的独立三元组](statistics/gaussian-simes/notebook/924-929/README.zh-CN.md) | 组内等负相关，含 −0.5 | 任意正权重和任意有限个独立组 |
| [对其余三元组取平均](statistics/gaussian-simes/notebook/918-923/README.zh-CN.md) | 独立三元组，各组内等相关 | 最大与最小权重之比至多 1.4 时，相关可低至 −0.35，覆盖全部水平 |
| [奇异三元组](statistics/gaussian-simes/notebook/910-917/README.zh-CN.md) | 两个独立正态及其标准化和 | 组内等权时，水平至 0.9315 允许任意多独立组，另有全水平范围 |
| [三条相关的绝对值相等](statistics/gaussian-simes/notebook/904-909/README.zh-CN.md) | 一组三项及独立检验，任意正权重 | 全部可行的符号与强度 |
| [三元组条件份额](statistics/gaussian-simes/notebook/897-903/README.zh-CN.md) | 独立三元组，全部水平与正权重 | 各组调号后相关相等且在 $[-1/3,0]$ 内 |
| [全部权重共用半径](statistics/gaussian-simes/notebook/889-896/README.zh-CN.md) | 任意有限维数与正权重 | 所有特征值与 1 相差至多 $2^{-615}$ |
| [保留相关符号](statistics/gaussian-simes/notebook/882-888/README.zh-CN.md) | 任意正权重 | 只按对数收紧的带符号谱界 |
| [两种算子范数](statistics/gaussian-simes/notebook/874-881/README.zh-CN.md) | 任意正权重 | 非对角部分保留符号与逐项取绝对值的两种充分条件 |
| [全部水平与权重](statistics/gaussian-simes/notebook/869-873/README.zh-CN.md) | 任意正权重 | 特征值偏离 1 不超过所列半径 |
| [统一谱半径](statistics/gaussian-simes/notebook/862-868/README.zh-CN.md) | 任意正权重 | 每个特征值与 1 的距离至多为所列上界 |
| [逐行平方和](statistics/gaussian-simes/notebook/297-300/README.zh-CN.md) | $\alpha\le 1-m^{-1/1500}$ | $\max_i\sum_{j\ne i}\rho_{ij}^2\le m^{1/1500}$ |
| [两轮计数](statistics/gaussian-simes/notebook/262-267/README.zh-CN.md) | $m\le\alpha^{-19/20}$ | 无 |
| [局部份额](statistics/gaussian-simes/notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [不等组重](statistics/gaussian-simes/notebook/277-282/README.zh-CN.md) | $m\le\alpha^{-L}$, 固定 $L\ge1$ | 合并后须满足行与谱条件 |
| [邻域总权重](statistics/gaussian-simes/notebook/262-267/267-two-pass.md) | 任意有限项数 | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{19/20}$ |

[单组](statistics/gaussian-simes/notebook/770-777/README.zh-CN.md) · [多个独立组](statistics/gaussian-simes/notebook/778-787/README.zh-CN.md) · 每组在独立高斯检验上增加一个线性组合检验。若每个新增权重都达到最大权重的固定正比例，各种组数共用一段小水平区间。

[近似等号](statistics/gaussian-simes/notebook/737-743/README.zh-CN.md) · 固定秩时，一个成对平均量能控制所有显著性水平和任意有限表长下的等号误差。

[显著性水平接近 1 时的三个区间](statistics/gaussian-simes/notebook/1040-1045/README.zh-CN.md) · 补齐两个指数相等和反序时的最佳系数，临界线上有两种构造。

[当显著性水平趋于 1](statistics/gaussian-simes/notebook/1035-1039/README.zh-CN.md) · 在速度受限时，同时处理行平方和上限增长与显著水平趋于 1，给出匹配上下界。

[行上限增长](statistics/gaussian-simes/notebook/1029-1034/README.zh-CN.md) · 用有限交换恒等式求出行上限缓慢增长时的最佳渐近余量。

[稠密相关矩阵](statistics/gaussian-simes/notebook/1023-1028/README.zh-CN.md) · 逐行相关幂和有固定上限时的最佳渐近系数与四次幂分界。

[最佳渐近余量](statistics/gaussian-simes/notebook/1016-1022/README.zh-CN.md) · 固定最大度和显著性水平时，归一化余量下确界的极限。

[每个水平都有删项障碍](statistics/gaussian-simes/notebook/1010-1015/README.zh-CN.md) · 正积分公式排除每一个固定水平下的单项删除归纳式。

[任意单项删除](statistics/gaussian-simes/notebook/1007-1009/README.zh-CN.md) · 在 5% 水平下，删去哪一项都可能降低概率，因而一条归纳思路失效。

[平均删项](statistics/gaussian-simes/notebook/1004-1006/README.zh-CN.md) · 一个 5% 的例子否定平均删项的归纳步骤，同时严格满足原 Simes 不等式。

[相近方向](statistics/gaussian-simes/notebook/726-736/README.zh-CN.md) · 二元积分给出相近方向对辅助比值的影响。另有直接限制有限分块模型可能反例的估计。

[相邻维数](statistics/gaussian-simes/notebook/718-725/README.zh-CN.md) · 固定正参数时，相邻维数的辅助最小值之差为 $o(1/r)$。

[有限辅助模型](statistics/gaussian-simes/notebook/705-717/README.zh-CN.md) · 对辅助目标作小幅修正后，最小元必有有限支撑。修正量趋零时，方向数上界会增长。

[内部方向](statistics/gaussian-simes/notebook/699-704/704-projected-kernel.md) · 所选辅助模型中，保留私有噪声的方向必须满足一个矩阵半正定条件。

[单位方向](statistics/gaussian-simes/notebook/690-698/697-dimension-zero.md) · 所选辅助模型中的单位支撑方向若存在，就组成豪斯多夫维数为零的集合。零维仍允许不可数集。

[噪声间隔](statistics/gaussian-simes/notebook/676-689/688-uniform-interior-gap.md) · 假如存在反例，可选出一个辅助最小模型，使其中所有非零的私有噪声标准差都有共同正下界。

[靠近球面](statistics/gaussian-simes/notebook/671-675/README.zh-CN.md) · 内部方向按范数趋于单位向量时必须满足的集中条件。

[二阶变化](statistics/gaussian-simes/notebook/653-670/README.zh-CN.md) · 选出的最小模型必须满足一条比较两个时刻的加权不等式。

[增加一个检验](statistics/gaussian-simes/notebook/650-652/README.zh-CN.md) · 在重合检验处计算二阶导数需要计入任意小的随机质量。

[完全重合的检验](statistics/gaussian-simes/notebook/636-649/README.zh-CN.md) · 在选出的最小模型中，带正质量的单位方向在忽略正负号后必须孤立。

[最小元的支撑](statistics/gaussian-simes/notebook/630-635/README.zh-CN.md) · 假如存在严格反例，可选出一个极限模型，使每个支撑方向的平均相关平方都有共同正下界。

[临界规模](statistics/gaussian-simes/notebook/615-629/README.zh-CN.md) · 布朗桥极限、最小值的端点限制及从给定超额推算有限项数。一般猜想尚未解决。

[一个相关分块](statistics/gaussian-simes/notebook/607-614/README.zh-CN.md) · 对任意给定的有限高斯分块，加入足够多的独立检验后，全部水平的不等式均成立。草稿待独立复核。

[稀疏矩阵](statistics/gaussian-simes/notebook/603-606/README.zh-CN.md) · 一般猜想可归约为一列稀疏正定矩阵上的渐近问题，所需下界仍待证明。

[投影与极限](statistics/gaussian-simes/notebook/595-602/README.zh-CN.md) · 含边分量的全部增益为零时必需的六条直线，以及固定秩下的正下界。

[中心投影](statistics/gaussian-simes/notebook/583-591/README.zh-CN.md) · 无三角形图上的严格投影增益，及接近 1 时的条件性降维。

[最后三档](statistics/gaussian-simes/notebook/567-572/README.zh-CN.md) · 这条单独的结论控制最后三档。

[双因素与明确门槛](statistics/gaussian-simes/notebook/310-312/README.zh-CN.md) · 13 组条件均有明确门槛。

[一页算例](preprints/001-gaussian-simes/five-percent.pdf) · [推导](statistics/gaussian-simes/notebook/268-276/276-five-percent.md) · 仅限一个有三个不同方向的具体模型。

[初选后再剔除](statistics/gaussian-simes/notebook/553-558/README.zh-CN.md) · 任意相关下的最后两档与损失恒等式。

三条平面直线 · [54°–66°](statistics/gaussian-simes/notebook/548-552/README.zh-CN.md) · [等角和 5% 推广](statistics/gaussian-simes/notebook/545-547/README.zh-CN.md) · 间隔在指定范围内时覆盖任意权重和水平。

[同时改变质量与方向](statistics/gaussian-simes/notebook/536-544/README.zh-CN.md) · 严格反例须满足的二阶条件及两个区间算例。

[固定秩下最坏情形可由有限项达到](statistics/gaussian-simes/notebook/529-535/README.zh-CN.md) · 有限实权重极值表及新增任意方向的必要条件。

[任意相关下的随机代表](statistics/gaussian-simes/notebook/521-528/README.zh-CN.md) · 组内足够集中时去掉条件独立假设，另给出 5% 水平下加强式的反例。

[代表的决定不一致时](statistics/gaussian-simes/notebook/512-520/README.zh-CN.md) · 条件独立下的比较与最优极限系数，另有任意相关下的误差界。

[近乎重复的检验](statistics/gaussian-simes/notebook/498-511/README.zh-CN.md) · 两组各占固定正比例、组内足够集中时，组间相关可任意。距离上限未知。

[两段误报概率的合并](statistics/gaussian-simes/notebook/489-497/README.zh-CN.md) · 第 495 篇给出关于两个平均数的充分条件。第 497 篇的归约保持原显著性水平。

[平均平方相关](statistics/gaussian-simes/notebook/478-488/README.zh-CN.md) · 第 478 篇给出渐近界，第 488 篇在一个模型中给出 5% 水平下的严格余量。

[共用高斯变量](statistics/gaussian-simes/notebook/466-477/README.zh-CN.md) · 第 477 篇允许统计量跨组重复使用。

[不同时间的越界](statistics/gaussian-simes/notebook/459-465/README.zh-CN.md) · 第 462 篇给出任意相关阵的分段归约。

[多种相关强度](statistics/gaussian-simes/notebook/448-458/README.zh-CN.md) · 第 458 篇在一个具体模型中允许大组数任意变化。

[重叠的相关邻域](statistics/gaussian-simes/notebook/439-447/README.zh-CN.md) · 第 440 篇有一个三项算例，第 447 篇用顶点间的差构造一族有严格余量的模型。

[权重相差很大的检验](statistics/gaussian-simes/notebook/428-438/README.zh-CN.md) · 第 438 篇给出一个无重复项的多尺度严格例子。

[高度相似的检验](statistics/gaussian-simes/notebook/417-427/README.zh-CN.md) · 第 427 篇的成对模型在 5% 水平下，极限误报率约为 4.0552%。

[多组高斯检验](statistics/gaussian-simes/notebook/406-416/README.zh-CN.md) · 在一个模型中，增大组间正相关会使极限误报率先升后降。

[首次越界](statistics/gaussian-simes/notebook/398-405/README.zh-CN.md) · 在相关分布条件下可用部分检验排除一类反例序列。

[相对误差](statistics/gaussian-simes/notebook/390-397/README.zh-CN.md) · 严格上界仍有附加条件。

[不同尺度的检验组](statistics/gaussian-simes/notebook/383-389/README.zh-CN.md) · 组间只要求联合矩阵半正定。

[少数高斯变量生成大量检验](statistics/gaussian-simes/notebook/377-382/README.zh-CN.md) · 5% 水平下，符号和模型的误报率极限约为 0.7188%。

[与维数无关的相关上限](statistics/gaussian-simes/notebook/370-376/README.zh-CN.md) · 固定水平区间，相关上限未数值化。

[数出相关对](statistics/gaussian-simes/notebook/362-369/README.zh-CN.md) · 允许部分检验完全独立，维数起点未知。

[对数尺度的弱相关](statistics/gaussian-simes/notebook/355-361/README.zh-CN.md) · 固定水平区间，维数起点未知。

[对检验对取平均](statistics/gaussian-simes/notebook/340-354/README.zh-CN.md) · 对角置零，常数和起始维数未知。

[5% 与两个平均值](statistics/gaussian-simes/notebook/331-339/README.zh-CN.md) · 允许正负相关和重复项，维数起点未知。

稠密相关 $(i\ne j)$ · [逐行计数](statistics/gaussian-simes/notebook/325-330/README.zh-CN.md) · [5% 且 $|\rho_{ij}|\le0.60$](statistics/gaussian-simes/notebook/313-318/README.zh-CN.md) · [25% 且 $|\rho_{ij}|\le0.50$](statistics/gaussian-simes/notebook/305-309/README.zh-CN.md) · 各有逐行条件，维数起点未知。

[添加检验](statistics/gaussian-simes/notebook/301-304/README.zh-CN.md) · 子集相关条件下允许添加限定数量的任意相关高斯检验。

[组内相关趋近 1](statistics/gaussian-simes/notebook/319-324/README.zh-CN.md) · 限特定模型，组数起点未知。 · [早期分组界](statistics/gaussian-simes/notebook/246-group-range.md)

- [复算](statistics/gaussian-simes/REPRODUCE.zh-CN.md) · [复核导读](statistics/gaussian-simes/GUIDE.zh-CN.md)
- [研究笔记](statistics/gaussian-simes/notebook/README.zh-CN.md) · [文献](statistics/gaussian-simes/REFERENCES.zh-CN.md) · [发起人的提示词](statistics/gaussian-simes/PROMPTS.zh-CN.md)
