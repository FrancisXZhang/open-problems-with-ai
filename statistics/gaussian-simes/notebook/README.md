# 双侧高斯 Simes 猜想研究记录

**2026-12-13，目标进行中。一般证明和严格反例均未得到。** 下列笔记属于本地研究，未经过独立审查，未断言任何一项是首次发现。以证明正确和能被复核为准，不以发表为目标。

## 问题与阅读顺序

**[223，指数 $101/200$ 的局部结论及复核入口](223-halfplus.md)。** 证明草稿覆盖充分小的 $\alpha$ 和 $m\le\alpha^{-0.505}$，也处理每项权重至少为 $\alpha^{0.505}$ 的加权版本。这里允许奇异与任意正负相关。未给出 $\alpha_0$，仍缺少一般结论。[218](218-global-count.md) 估计全矩阵的强边总数，[219](219-three-weights.md) 与 [220](220-selective-triples.md) 分开比较强、弱三元组。[221](221-group-count.md) 和 [222](222-group-loss.md) 将接近重合的方向按组处理。[整数区间检查](halfplus-triples-checks.txt) 与 [实代数检查](halfplus-lemmas.smt2) 仅覆盖若干确定性步骤。

**[217，小水平下的集中证明草稿](217-standalone.md)。** 取 $\gamma=21/50=0.42$，草稿给出当 $\alpha$ 充分小且 $m\le\alpha^{-\gamma}$ 时的原不等式，允许任意正负相关和奇异相关矩阵。加权版本要求每项权重至少为 $\alpha^\gamma$。等权时包含所有充分大的 $m$ 和全部 $0<\alpha\le m^{-50/21}$。尚未给出水平起点，未覆盖一般情形。[215](215-cluster-gain.md) 用合并一组近乎重合的方向所增加的概率排除这种最小反例，[216](216-exponent-042.md) 汇总新参数。[程序](audit_cluster_range.py) 和 [输出](cluster-range-checks.txt) 只检查固定参数与有限组合步骤。

**[214，任意相关下小水平的精确控制](214-two-fifths.md)。** 对每个固定 $0<\gamma<2/5$，草稿给出当 $\alpha$ 充分小且 $m\le\alpha^{-\gamma}$ 时的原不等式，允许奇异及任意正负相关。也覆盖最小权重至少为 $\alpha^\gamma$ 的加权版本。这一版未给出水平起点，不含端点 $2/5$，后续 217 已覆盖该端点。[207](207-minimal-pair.md) 至 [210](210-polynomial-range.md) 为第一版，[211](211-neighbor-count.md) 至 [213](213-sorted-triples.md) 扩大了范围。参见 [首轮检查](polynomial-range-checks.txt) 和 [本轮检查](neighbor-range-checks.txt)。

**[205，合并同一个参考项的积分区间](205-common-end.md)。** 以权重熵控制误差。[206](206-row-scales.md) 为每一行选择不同的截断点，得到适用于较弱相关的余量估计。两篇都允许正误差。

**[204，按相关矩阵的全部条目估计余量](204-pair-bound.md)。** 若有固定正比例的绝对相关落在 $(1/2,1)$ 内某个固定闭区间，草稿给出充分小水平下的严格不等式，并给出假想反例中这部分比例的衰减上界。这里的 $1/2$ 端点未包括。[202](202-moving-tilt.md) 沿随机方向平移同一高斯样本，[203](203-pair-margin.md) 估计局部检验的余量。这条推导仍需独立复核。[有限检查](check_moving_tilt.py) 和 [输出](moving-tilt-checks.txt) 可复算若干路径和常数。

**[201，一致上界的复核入口](201-uniform-audit.md)。** [197](197-uniform-small.md) 去掉 189 中对项数的增长限制。[200](200-constants.md) 进一步试证，若 $0<\alpha\le10^{-12}$，则任意有限项数、任意秩、任意半正定相关矩阵和任意正权重下都有 $F/\alpha\le1+12(\alpha\log(1/\alpha))^{1/3}$。误差仍为正。[程序](check_uniform_bound.py) 和 [结果](uniform-bound-checks.txt) 仅核对若干符号、标量和组合步骤。

**[198，其他检验的位置和数量任意](198-free-outliers.md)。** 若两条不同且夹角小于 $60^\circ$ 的方向附近各有固定正质量，则草稿给出小水平下的严格不等式。第 3 节在固定子空间内投影方向接近均匀且平均平方残差充分小时，试证全部水平严格。[199](199-pair-density.md) 的另一判据只要求绝对相关落在 $(3/4,1)$ 内某个固定闭区间的有序对占固定正比例，适用于充分小的水平。具体门槛未确定。

**[192，记录增量法的核验入口](192-record-audit.md)。** [188](188-records.md)、[189](189-log-scales.md) 给出一般上界草稿。任意相关矩阵下，若 $\alpha\to0$ 且 $\alpha\log(1+\log(1+\log m))\to0$，试证 $\limsup F/\alpha\le1$。该上界允许正误差。[程序](check_record_bounds.py) 和 [结果](record-bounds-checks.txt) 只核对部分有限步骤。

**[191，允许其他检验完全正交](191-partial-witness.md)。** [190](190-retain-margin.md) 保留部分检验的概率余量。191 第 1 节据此试证，若两个夹角小于 $60^\circ$ 的不同方向附近各有固定正质量，且项数满足文中增长条件，则充分小的水平下有严格不等式，不限制总秩。第 3 节将 187 的逐项投影长度下界换成检验数或相关分组条件。尚无具体的水平门槛。

**[187，固定子空间附近的全水平结论](187-uniform-subspace.md)。** 局部证明草稿。若每一项投到给定子空间的长度至少为固定正数，平均平方残差和投影方向对球面均匀分布的双球冠偏差都充分小，则试证全部水平的严格不等式。总秩可以等于检验数。没有算出允许误差的具体数值。[185](185-contracted-circles.md) 压缩部分高斯方向并估计高水平下的接受概率，[186](186-two-direction.md) 在小水平下为每个检验另选辅助方向。

**[183，逐档比较的障碍](183-reverse-step.md)。** 三个等角高斯投影在 5% 水平，倒序计数第一步的期望严格上升，但最终拒绝概率约为 4.6564%。[区间核验程序](certify_reverse_step.py) 与 [记录](reverse-step-checks.txt) 用独立积分核对这两点。[184](184-cone-last.md) 给出三维例子，使从末档直接跳到任意较早一档都反向。两者都是对证明方法的限制。

[182，平面接受份额](182-fiber-mean.md) 在门槛相交处切段，排除两例粗积分的假警报。见 [程序](certify_fiber_mean.py) 与 [记录](fiber-mean-checks.txt)。

**[181，平面下尾条件单调性的判据](181-planar-criterion.md)。** 对每条无向投影直线只计一次。给定参考线 $i$，草稿试证平面上对该项的下尾条件 PRDS 恰好要求 $\sum_{j\ne i}\sqrt{1-\rho_{ij}^2}\le1$。参阅 [179](179-planar-regression.md) 的必要性、[180](180-arc-order.md) 的角度归约和 [181](181-planar-criterion.md) 的剩余情形。[浮点交叉检查](check_planar_order.py) 对 [369,841 个区间](planar-order-checks.txt) 直接求圆弧与直线的交点。通过有限检查不能代替解析证明。该条件的失败也不能推翻 Simes 猜想。

**[178，全水平的具体角度条件](178-explicit-cone.md)。** 若每对绝对相关的平方至少为 $0.9991$，试证所有水平、项数和秩下的 Simes 不等式。[常数核验](certify_cone.py) 和 [160 位和 320 位区间记录](cone-checks.txt) 只涉及标量估计。[174](174-core.md) 至 [177](177-small-anchor.md) 给出更一般的定性局部论证，见 [177 第 5 节](177-small-anchor.md)。

**[173，5% 水平的具体结果及复核入口](173-review.md)。** 在同两个独立标准正态的平面投影中，[171](171-free-tail.md) 试证只要至少 90% 的权重在宽 $25^\circ$ 的同一段无向角内，其余位置任意，双侧 5% Simes 检验仍有控制。[172 的区间核验](172-angle-certificate.md) 已将积分在所有投影排序交换处精确分段。这些是局部结果。

- [170](170-planar-quantiles.md) 给出高斯分位数的分配法和一组有限参数条件。[168](168-planar-anchor.md)、[169](169-planar-two.md) 给出平面靠近两条线的全水平邻域，尚无数值门槛。
- [158](158-merge-angle.md) 至 [165](165-high-residual.md) 研究高水平下可能的反例结构。165 的条件包括最低可能反例秩和正交极限主线。[166](166-high-neighborhood.md) 单独处理至多三条极限主线。[167](167-one-cluster.md) 处理固定秩下集中在一条线附近的情形。

**[157 四项结论和证明复核](157-audit.md)。** [156](156-fixed-rank-small.md) 给出一份固定秩 $d$ 的小水平证明草稿。它试图让同一个 $\alpha_d>0$ 适用于任意多项检验，允许奇异矩阵和任意权重。这个论证没有算出 $\alpha_d$，也没有处理秩随水平一起发散的情形。最需要反查的部分是 [151](151-weak-cost.md) 至 [155](155-rank-layers.md) 中的误差界和取极限次序。[有限恒等式核验](rank-identity-checks.txt) 只涉及证明中的几个有限步骤。

**平面和球面上的全水平子类。** 先读 [147 平面圆弧权重](147-planar-discrepancy.md)。把半圆分成 20 格，每格总权重 5%，格内任意摆放和拆分，就满足其中的条件。一般平面配置还没有解决。

- [142](142-signed-arcs.md) 在单个样本上按定向区间消去。[143](143-near-grid.md) 处理任意 $n\ge3$，要求每个相邻间隔和每个权重各自至多偏离均匀值 5%。[区间核验](near-grid-checks.txt) 覆盖较小项数的中间水平。另见 [Wei 定理 S5.1](https://arxiv.org/pdf/2611.40273#page=31) 对充分多条等间距直线及相应邻域的结论。
- [144](144-compatible-sets.md) 控制存在一次两两成非钝角的定向越线。[145](145-random-circles.md) 利用随机平面上投影的零点控制高水平。[146](146-spherical.md) 将两者与中间水平的半径比较结合，给出任意 $d\ge2$、双球冠质量偏差不超过 $e^{-10d}$ 时所有水平的严格不等式。常数很保守。与 [Wei 定理 S5.7](https://arxiv.org/pdf/2611.40273#page=33) 的范围比较见文首。[146、147 常数核验](cap-checks.txt)。
- [148](148-atomic-limit.md) 允许方向数无界，给出高水平下按极限原子分别计算的接受概率下界。只有第 4 节使用较低秩假设。固定维数下，低水平反例的极限必须支撑于正交直线，高水平反例的极限必须是纯原子的，分别见 144 和 145。均为局部草稿。

**先读 [141 范围、例子与复核顺序](141-reading-guide.md)。** 一条较短的证明路线见 [138](138-low-rank-cutoff.md)、[139](139-weak-pair-expansion.md)。另一条路线的前半段复核顺序见 [130](130-audit.md)，此前阶段的结论见 [114](114-reading-guide.md)。

任意 $m$、任意半正定相关矩阵 $\Sigma$、任意 $0<\alpha<1$，给定 $Z\sim N_m(0,\Sigma)$，令 $p_i=2\Phi(-|Z_i|)$，将 p 值从小到大排列。目标是证明或严格推翻
$$
F_\Sigma(\alpha)=P\{\exists k:p_{(k)}\le k\alpha/m\}\le\alpha .
$$
全局零假设、双侧检验、奇异和混合符号都包含在目标内。额外的等号分类与原不等式分开判断。

**新的局部证明草稿，均未独立审查。** 令 $m$ 个独立标准正态都减去这批观测的样本均值，再除以 $\sqrt{1-1/m}$。这时它们的和恰好为零。对 5% 水平，[139 第 6 节](139-weak-pair-expansion.md) 给出的首项为 $0.05-F_R(0.05)\sim0.007345949916575433\ldots\,\log(m)/m^2$，其中显示的小数为近似值。[区间核对](weak-pair-checks.txt) 针对显式级数，不是有限项数的概率界。

- [138](138-low-rank-cutoff.md)、[139](139-weak-pair-expansion.md) 不限制秩、谱上界或每项相关邻居数。固定任意 $a<1$，在项数充分大且最大两两绝对相关不超过 $c_a/(\log m)^2$ 时，试证所有 $0<\alpha\le a$ 精确控制。另有依赖 $\alpha$ 的首项公式。[140](140-critical-pair.md) 讨论水平趋近 1 时的二次系数和使用范围。
- [131](131-projected-noise.md) 至 [135](135-flat-kernel.md) 允许少量分散的线性约束和奇异矩阵。借助 [136](136-ridge.md) 加少量独立噪声的连续性估计，[137](137-weaker-projection.md) 将投影对角条件放宽至 $c_0/\log m$，覆盖充分大项数后的全部水平。仍要求其余方向有固定的谱控制。各项数门槛均未数值化。

**有界条件数的局部证明草稿。** 给定任意有限条件数上界，试证存在一个只依赖该上界的项数门槛，达到门槛后所有正定相关阵只要满足这个条件数限制，就在全部 $0<\alpha<1$ 下成立。允许正负相关并存，允许每对不同项都有相关。[129 式 (1)](129-bounded-spectrum.md) 给出了严格余量。项数门槛还没有具体数值，不能用它判定任意给定的小矩阵，也未解决一般奇异阵。

- [115](115-local-projection.md) 至 [118](118-spectral-all-levels.md) 处理固定 $\|R-I\|_{\rm op}\le r<1$ 的过渡区，合并得到充分大项数下的全部水平。[有限核对](transition-checks.txt)。
- [119](119-conditional-spectrum.md) 至 [123](123-bounded-critical.md) 允许最大特征值超过 2，先处理 $m(1-\alpha)^2$ 有界的区域。[124](124-physical-projection.md) 至 [128](128-truncate-support.md) 处理其余序列，再由 129 合并。[条件展开核对](conditional-checks.txt)。[130](130-audit.md) 也记录了对 107、109 中次数因子的修正。

**较早的两份结论见 [106 全部项数、全部水平的统一谱条件](106-uniform-all-levels.md) 和 [112 水平趋于 1 时较宽的谱条件](112-critical-spectrum.md)。** 均为尚未独立审查的局部证明草稿。两个范围互有补充，没有得到一般猜想的解答。

- [106](106-uniform-all-levels.md) 给出某个与 $m,\alpha$ 都无关的常数 $\epsilon_0>0$，当 $\|R-I\|_{\rm op}\le\epsilon_0$ 时覆盖全部水平、全部项数，并有严格余量。半径没有数值化。[103](103-symmetric-hermite.md) 估计交换与翻号后的 Hermite 系数，[104](104-ballot-projection.md) 利用均匀点的圆周平移，[113](113-short-projection.md) 用泊松计数另给一份更短的投影证明，[105](105-independent-pair.md) 给出只有一对相关时的下界。[107](107-spectrum-audit.md) 给出另一种二元计算及[有限核对](symmetric-checks.txt)。
- [112](112-critical-spectrum.md) 对任意预先固定的 $r<1$ 和 $B>0$，允许 $\|R-I\|_{\rm op}\le r$，要求 $m$ 充分大且 $m(1-\alpha)^2\le B$。[108](108-poisson-ballot.md) 的泊松过程估计和 [109](109-separated-coefficients.md) 的余项控制用于很弱的总相关。[110](110-gaussian-mixture.md) 与 [111](111-binned-score.md) 比较共同随机扰动均匀密度后的积分，[36 个有理数例子](score-checks.txt) 检查 111 式 (7)。
- [101](101-vector-fourier.md)、[102](102-shared-sums.md) 对多个正交组合共享同一批原始变量给出全水平结论，允许完全无噪声，要求列系数足够小。例如取 $n=2^d$ 个独立标准正态，再同时检验 $h=o(n^{1/6})$ 个标准化 Walsh 和，$n$ 充分大后有严格余量。

**本轮前半段见 [100 阶段总结与复核路线](100-review.md)。** 以下为局部证明草稿，未独立审查。一般猜想仍未解决。

- [97](97-noiseless-star.md) 允许检验许多独立标准正态和它们的标准化总和。即使没有独立噪声，推导也覆盖所有水平。等系数例子当前要求独立项数至少 $10^{14}$，没有生成大矩阵。[96](96-sign-fourier.md) 证明使用的傅里叶密度界。[98](98-independent-stars.md)、[99](99-small-group.md) 还允许多个独立组及不等复制数，有明确的最大系数限制。
- [86](86-truncated-regression.md)、[87](87-regression-simes.md) 通过行列式随机子集建立经过截断的高斯绝对值比较。[90](90-explicit-all-levels.md) 推得任意有限 $m\ge2$ 的全水平充分条件 $\|R-I\|_{\rm op}\le1/[4\log(512m)]$。[91](91-count-explicit.md)、[92](92-uniform-spectrum.md) 在水平至多 99% 时给出与项数无关的半径 $1/2048$。
- [88](88-three-squares.md)、[89](89-three-quarter.md) 处理三条不同方向间绝对相关不超过 $1/4$ 时的任意水平和任意复制比例。[93](93-smoothed-sum.md)、[94](94-hub.md)、[95](95-flat-star.md) 处理带噪声的共享变量。
- [85](85-acceptance-average.md) 给出三项、5% 水平的严格反例，只否定 31 的逐项接受份额加强。总拒绝概率仍小于 5%。

**上一轮见 [83 结论、范围和复核路线](83-energy-review.md)。** 一般猜想仍未解决。以下数值界来自特定模型的解析推导和区间运算。证明草稿尚未独立审查。

- **一个具体例子。** [75](75-reflection.md) 中 100 万个相关统计量和它们关于均值的反射合计 200 万项。每对都有相关，相关矩阵的秩为 100 万。在名义 5% 时，推导给出 $4.968254\%<F<4.968513\%$。[数值核对](reflection-checks.txt)。[76](76-range.md) 另给出一类组内接近重复时的首项公式。[77](77-pair-family.md) 对数量非常大的成对模型给出一个全区间的显式小水平界。
- **允许每对都相关。** [71](71-energy-shares.md)、[72](72-energy-derivative.md)、[73](73-energy-clusters.md)、[74](74-energy-combine.md) 试证当每行非对角相关平方和有固定上界时，所有项数共用一个充分小的水平区间。任给上界 $a_0<1$，项数充分大后也对全部 $0<\alpha\le a_0$ 有效。允许奇异和任意接近重合，门槛未数值化。[78](78-energy-growth.md) 在绝对相关超过 $0.99$ 的伙伴数有界时允许平方和按很小的幂增长。
- **可比实权重。** [68](68-cover-separated.md)、[69](69-cover-core.md)、[70](70-cover-merge.md) 另处理删去固定个数的方向后其余相互独立的情形，无需质量网格。
- **全水平尝试。** [79](79-boundary-shares.md)、[80](80-incoming.md) 用三项高斯反例排除三种逐项非负的加强，原不等式在这些例子中仍严格成立。[81](81-boundary-cancellation.md) 给出分组后的抵消恒等式。[82](82-central-length.md) 在水平趋于 1 时计算接近重合与权重同时消失的首项，前四节不依赖低维猜想。[84](84-coarsened-boundary.md) 给出合并一组方向前后，门槛贡献的全水平误差界。

**此前进展见 [67 星形相关的结论与核验范围](67-star-review.md)。** 设删除一个统计量 $Y$ 后其余 $X_i$ 独立。允许 $Y$ 同时与全部 $X_i$ 相关，甚至完全由它们的标准化总和给出。以下为候选证明，尚待独立审查。

- [64](64-star-comparable.md)、[65](65-star-singular.md)、[66](66-star-anchor.md) 试证全部这类等权模型共用一个充分小的显著性水平区间。任给上界 $a_0<1$，项数充分大后 $0<\alpha\le a_0$ 均成立。允许奇异和任意符号。未定量，不能直接用来判定具体项数。
- [62](62-star-all-levels.md)、[63](63-star-five.md) 对任意复制比例给出可核算的充分条件。在 5% 水平，若额外方向 $Y$ 占至少一半权重，且与其余独立方向的相关系数平方和不超过 $0.0009$，则不等式成立。这里按合并后不同原方向各算一次相关，检验数没有上限。[61](61-coordinate-contraction.md) 另证一个关于绝对值逐坐标向下封闭集合的条件概率比较，给出高水平下的一种应用。
- [59](59-star-entry.md)、[60](60-vanishing-group.md) 研究新增方向质量趋零时的增量。59 的右导数公式无须低维猜想，简化为严格上界时需要更小模型的不等式。60 把多个质量趋零时的增量拆开，限制最少方向反例中某些极限投影。
- [54](54-three-high.md)、[55](55-three-strips.md)、[56](56-three-tails.md) 处理至多三条方向的高水平边界，允许任意正权重。另见 [58](58-three-unified.md) 的统一推导，固定正的显著性水平下界后，对充分小的最小质量有效。这些阈值还没有数值化。三方向的一般中间情形仍未解决。
- [57](57-central-events.md) 构造了一个**非联合高斯**反例。对任意 $m\ge3$、任意给定水平，所有真子系统都可恰好独立标准正态，同时满足中心区间条件概率的单调性，联合密度也可强对数凹、任意接近独立高斯，但 Simes 仍失败。这只排除了辅助推广。

**想先看一条短的推导，可以读 [52 新增一条相关直线](52-entry.md)。** 已有两个独立双侧检验，质量和为 $T$，再加入一条固定且不同的相关直线，质量为 $s$。当 $s\downarrow0$，拒绝概率增量除以 $s$ 的上极限至多 $(2-T)\max(T,1/2)<1$。该篇给出单独的有限质量不等式、五组区间计算和一个覆盖连续参数范围的 5% 界。例子中 $X_1,X_2$ 独立标准正态，各复制 499 次，再复制两次 $(9X_1+\sqrt{19}X_2)/10$。共 1000 项，在水平 5% 的拒绝概率上界小于 4.9998%。这是具体模型的上界。第 4 节还允许原两方向权重之比从 1 比 4 到 4 比 1，第三项总比例至多 0.2%，与第一方向的绝对相关在 0.90 到 0.97 之间。

[53 三方向的权重边界](53-three-boundary.md) 尝试去掉原来两个检验独立的假设。在 $\eta\le\alpha\le1-\eta$ 的固定区间内，拟证对所有三条直线，只要最小权重充分小就能控制。依赖 44 及 52，未给出数值门槛。权重均有正下界的中间情形仍未知。

**两个更一般的局部结论见 [51 结果与复核清单](51-review.md)。** [48](48-all-weights.md) 至 [50](50-comparable.md) 给出一个小水平证明草稿。固定不同投影方向数 $n$，拟得存在 $\alpha_0(n)>0$，对任意正权重、任意相关符号及奇异协方差，只要 $0<\alpha\le\alpha_0(n)$ 就满足 Simes 不等式，除合并复制项后各方向独立外严格。允许各方向出现任意多次。这个结果没有数值化，不能直接代入 5%。[Zhang 定理 2.1](https://arxiv.org/pdf/2611.02513#page=3) 对固定等权检验总数证明了小水平结论。这里尝试使可用的水平区间不随复制次数缩小。

[45](45-separated.md) 至 [47](47-overlap.md) 先处理任意两个不同方向的绝对相关一致远离 1 的情况。48 至 50 用一对检验同时单独越线的最大概率作比较，把权重分为三类，分别处理极小权重与几乎重合的方向。建议重点审查 [46](46-promotion.md) 对门槛变化的带宽估计，以及 [49](49-large-masses.md) 近乎平行时的三项交。

**全显著性水平、弱相关的候选结果见 [44](44-unscaled-all.md)。** 把相同或反号的投影视为一个方向。固定不同方向数 $n$ 后，试证存在只依赖 $n$ 的正常数 $r_n$，只要不同方向间全部绝对相关都不超过 $r_n$，就对所有 $0<\alpha<1$、所有正权重满足 Simes 不等式。有非零的方向间相关时严格。允许一个方向用一次，另一个方向复制任意多次。没有算出 $r_n$，没有覆盖所有相关矩阵，也没有对方向数一致的常数。

[Wei 定理 S5.2](https://arxiv.org/pdf/2611.40273#page=32) 已对固定等权检验数给出独立点附近的全水平结论。44 关注把不同方向数固定后能否让复制数无上限。主要困难在于相关虽然很小，但乘上两项门槛的比值可能非常大。建议依次读 [35](35-weighted-weak.md)、[39](39-independent.md)、[41](41-star.md)、[42](42-unscaled.md)、[43](43-scaled-all.md)、[44](44-unscaled-all.md)。其中 41 把极小质量项第一次单独越线的部分分离，42 处理全部小水平序列。43 和 44 用最大质量补足到水平 1 时的差分，使误差也保留 $1-\alpha$ 因子。

[40](40-independent-blocks.md) 给出两块独立的非高斯反例。每个真子系统满足所有权重下的 Simes 不等式，合起来却在 $4/5$ 处超过 $1/225$。它排除了只靠块内不等式与块间独立作归纳的思路。它不是原题反例。

**任意相关的小水平结果见 [36](36-polynomial.md)、[37](37-tenth-power.md)、[38](38-explicit-tenth.md)。** 三篇合起来的候选定理是，任意有限 $m$、任意秩、任意相关符号，满足下列两个条件中的任一个就有 $F_\Sigma(\alpha)\le\alpha$。

| 充分条件 | 证明位置 |
|---|---|
| $\alpha\le\min\{2\Phi(-100),m^{-100}\}$ | [36 的独立证明](36-polynomial.md) |
| $\alpha\le\min\{2\Phi(-200),m^{-10}\}$ | [37 的推导](37-tenth-power.md) 与 [38 的常数](38-explicit-tenth.md)，需先读 36 |

这个范围允许检验数随水平降低而增长。界中的系数是 1，水平门槛极保守，远低于通常使用的 5%。36 是可独立阅读的基础版本。它先证明反例可以合并过于接近的方向，继而用局部入选位置的集中性，考察把某个高斯残差限制在双侧尾部时，入选质量至少会改变多少。可能的反例被压缩到弱相关模型，再用二元余量和三项联合尾概率排除。37 对未纳入的成员按其权重计算误差，分别处理近乎平行和中等相关，改进项数增长率。38 用更低的局部斜率下限换取显式常数。权重版本见各篇正文。

[Zhang 附录 A 定理 A.1 及随后的说明](https://arxiv.org/pdf/2611.02513#page=27) 对每个给定项数证明存在一个小水平区间，并说明对三项及以上没有从其证明给出数值门槛。上面的两条是本地推导的显式条件。它们未经过独立复核或完整形式化，不能据此认定为首次发现。

**秩二时可先看 [33](33-localization.md) 与 [34](34-low-rank-two.md)，再看 [31](31-acceptance.md) 与 [32](32-high-rank-two.md)。** 当所有统计量都能写成 $X\cos\theta_i+Y\sin\theta_i$，$X,Y$ 为独立标准正态时，四篇笔记合起来给出一个候选结论。存在与项数、角度和权重无关的 $0<\alpha_0<\alpha_*<1$，使 $0<\alpha<\alpha_0$ 或 $\alpha_*<\alpha<1$ 时均满足原不等式。允许任意多个不同方向与任意复制比例。小水平时先用入选位置的集中性和角度合并，在可能的最小反例中依次找出两条主要直线，再排除剩余直线。高水平时把接受概率分给未过末门槛的项，保留对固定坐标的积分。两端常数都还没有数值化，中间区间和更高秩均须继续研究。此处的秩二并不等于只有两个检验。

[28](28-stationarity.md) 与 [29](29-ridges.md) 从全水平极值点出发得到一、二阶必要条件。其中二阶公式使用了相交平面的正则条件。[30](30-curvature.md) 的例子说明，不能只靠权重曲率判定。以上都没有断言文献首次。

**对秩没有限制时，先查 [25 一致小水平不等式](25-vanishing.md) 和 [26 降低绝对相关下界](26-weaker.md)。** 先读 25，再把 26 的几处估计代入。写 $a=z_\alpha$，其中 $P(|N(0,1)|\ge a)=\alpha$。推导得到如下候选结论。存在与检验数、秩、相关矩阵无关的常数 $K,a_0$，使得在
$$
a\ge a_0,\qquad \min_{i<j}|\rho_{ij}|\ge K\sqrt{\log a}/a
$$
时 $F_\Sigma(\alpha)\le\alpha$，除全部双侧 p 值相同外严格。允许任意相关符号及奇异性，也允许按任意正质量累积排名。特别地，如果每对绝对相关至少是预先给定的正数，所有检验数可以共用一个足够小的水平区间。证明先让每个坐标在自己的定向下计算份额，再用高斯等周不等式和随机抽取控制未覆盖的部分。这里没有算出 $K,a_0$ 的数值。某些相关为零、太小或水平较大时，该证明仍无结论。与 [Zhang 的固定检验数小水平结果](https://arxiv.org/abs/2611.02513) 覆盖范围不同。

**有零相关时可读 [27 分组比较](27-groups.md)。** 若能分成若干组，各组已有统一的小水平控制，组间任意标准化线性组合的相关绝对值有小于 1 的统一上界，并且有足够的组内余量，则可合并。第 4 节的例子有任意多个检验，组间只有两条非零相关边，一正一负。第 5 节还允许组数增长。没有证明任意分组都满足条件。

**需要具体水平时可读 [20](20-uniform.md)。** 在所有不同坐标的绝对相关都至少为 $0.75$ 时，推导给出对任意 $m$ 和 $0<\alpha\le0.05$ 的精确控制。允许部分投影重合。第 6 节给出一个手算例子，所有相关都超过 0.85，逐点条件版本的 PRDS 仍不成立。另有 $0.80$ 对应 $0.10$、$0.85$ 对应 $0.15$ 等充分条件。解析推导见该文，端点常数已用区间运算核查。[19](19-signs.md) 针对低秩可降低相关要求。[18](18-coarsening.md) 则允许组间完全不受限制，例如在秩至多 2、水平 5% 时，两等权组各自内部无向夹角至多 11.8° 就足够。

**另一条二维上界见 [17 固定投影方向](17-fixed-directions.md)。** 取独立标准正态 $X,Y$，允许任意有限数量的 $Z_i=X\cos\theta_i+Y\sin\theta_i$。角度可以任取、重复，等价于任意秩至多 2 的相关矩阵。名义水平 5% 时，目前推导给出 $F_\Sigma<0.05353127$。这是概率上界，仍高于要证明的 $0.05$。先读 [16](16-angular.md) 前两节再看 17 的第 2、3 节即可复核这条具体结论。计算的最终区间见 [pair-checks.txt](pair-checks.txt)。

**小水平时的一阶控制。** [15 单坐标回归](15-ray.md) 从拒绝边界的缩放比例构造连续函数，给出小水平时的相对误差上界。设 $\ell=\log(1/\alpha)$，$d$ 为协方差秩。若 $\alpha\downarrow0$ 且 $\log(m+1)=o(\ell)$，拟得 $F_\Sigma/\alpha\le1+O(\log(m+1)/\ell)$，不限制相关结构。若 $d=o(\ell)$，拟得 $F_\Sigma/\alpha\le1+O(d/\ell)$，不限制有限检验数。两者都允许奇异、混合符号和重复检验。这些是一阶结论，未判定误差符号。

[16 角度比较](16-angular.md) 给出对所有有限检验数一致的秩上界。例如任意多个投影 $X\cos\theta_i+Y\sin\theta_i$（$X,Y$ 独立标准正态，$\theta_i$ 任取）在 5% 水平时，拟得 $F_\Sigma<0.053668$。这是上界。若只保留每项角度边际分布及一个共同独立的半径，放宽后的最坏值在 $(0.05366003,0.05366723)$ 内。下界构造没有联合高斯性。原题要求固定的线性投影，17 已利用这一差别把上界压到放宽问题下界以下。

**对全部相关矩阵有效的上界草稿 [12](12-ramps.md)。** 该推导沿用 Wei 的凸集比较，按排名设计同一预算下的截断线性函数。对 $0<\alpha\le1/e$ 和每个有限 $m$ 拟得
$$
F_\Sigma(\alpha)\le m Q_*\le\alpha\,G(a(z_t))/G(z_t)<e\alpha ,
$$
其中 $G=2\overline\Phi$，$t=\alpha/m$，$z_t=G^{-1}(t)$，$a(z)$ 满足 $\phi(a)/\overline\Phi(a)=z$。$Q_*$ 在 12 中用一维极小值定义。例如 100 项、水平 5% 时 $mQ_*<0.13071248$。此处 13.071248% 是上界，实际概率与目标值 5% 的关系仍待证明。[13](13-barrier.md) 给出三条具体条件下的计分预算最优性，使用只固定边际、不要求联合高斯的辅助问题。[14](14-asymptotics.md) 推导简式和渐近展开，表明该方法的系数在固定水平、大维数时又逼近 $e$。要进一步压低上界，需用到这些条件以外的信息。

**想看一个满足目标不等式的特例，可读 [07 三组例子](07-three-groups.md)。** 三组检验中，组内正相关、组间负相关、每对都相关，全部统计量的和恒为零。它还不满足常用的正依赖条件 PRDS。该篇可独立阅读，给出特定模型上误报率比名义水平低多少的首项公式。在 5% 水平下，首项分子中的常数在 $0.001836487479143858$ 与 $0.001836487479143859$ 之间。这个区间只核验了常数，没有把渐近余项数值化，不能直接用来保证某个具体样本规模下的误报率。

**范围更大的候选结果**见 [06 两次谱截断](06-bridge.md) 和 [08 首项常数](08-constant.md)。取 $L=2\log m$，$B=L\Sigma$，$J=m^{-2}\sum_{i\ne j}B_{ij}\sinh B_{ij}$。在任意固定 $0<a_0\le\alpha\le a_1<1$ 及 $\max_{i\ne j}|B_{ij}|\le C$ 下，推导尝试给出
$$
\alpha-F_\Sigma(\alpha)\ge(1-o(1))\alpha^2 g'(\alpha)J/L,\qquad g'(\alpha)>0 .
$$
其中 $g$ 见 07 第 2 节。若推导成立，则上述范围内所有充分大的维数都满足不等式，独立之外严格。维数下界和误差常数尚未数值化。该候选结论不能处理任意强相关、所有小维数、或水平随维数任意接近端点的情况。尤其须核查 06 第 3.3、4.1、5 节。07 的较短证明不依赖 06。

| 笔记 | 范围与状态 |
|---|---|
| [01 稠密弱相关](01-dense.md) | 以高斯插值和二次项为主的局部证明草稿，对水平趋零一致 |
| [02 边界归约](02-boundary.md) | 复制组分裂，条件在更低维强命题成立时的高水平归约。部分与已有结果重合 |
| [03 逐排名非负失败](03-ranks.md) | 解析例子排除一个辅助命题，整个 Simes 不等式在此例中仍成立 |
| [04 临界尺度](04-critical.md) | 平均相关在缩放后仍较大时的严格余量，及一致渐近上界 |
| [05 较小平均相关](05-sparse-energy.md) | 保留全部二元修正，用不交边的计数控制其余误差 |
| [06 剩余范围](06-bridge.md) | 综合 01、04、05，提出 $O(1/\log m)$ 范围内的严格上界 |
| [07 三组模型](07-three-groups.md) | 特定模型的独立推导、PRDS 失败和首项常数证书 |
| [08 首项常数](08-constant.md) | 两条路线的交叉核对和统一下界草稿，沿用相关笔记的待核查步骤 |
| [09 强相关配对](09-matching.md) | 允许每个检验有一位强相关伙伴，仍可与其他所有项弱相关 |
| [10 固定数量强邻居](10-bounded-degree.md) | 拟将 09 扩展到强边有固定最大度，利用平滑比较处理可能奇异的小子阵，仍要求绝对相关统一小于 1 |
| [11 三种归纳的障碍](11-dimension.md) | 合并、删除和单项独立化各有反例。三例均满足原不等式，有解析推导及有限参数区间证书 |
| [12 有限维上界](12-ramps.md) | 任意半正定相关矩阵，给出严格小于 $e\alpha$ 的上界（$\alpha\le1/e$），仍大于目标 |
| [13 计分预算的最优性](13-barrier.md) | 用完全可混合性算出只给定标准正态边际时，前 $k$ 个绝对值之和的精确尾界 |
| [14 上界的渐近行为](14-asymptotics.md) | 有限维简式、系数趋于 $e$ 的速度、决定上界的排名位置 |
| [15 沿射线缩放及高斯回归](15-ray.md) | 允许 $\log m$ 或秩为 $o(\log(1/\alpha))$，一阶系数达到 1。另有可计算的有限参数界 |
| [16 角度比较](16-angular.md) | 任意多项、给定秩的误报率上界，角度只保留边际时的精确最坏值及其区间证书 |
| [17 固定投影方向](17-fixed-directions.md) | 对每个固定秩上限和水平证明放宽造成严格间隔的草稿。二维 5% 水平时给出具体数值差距，检验数不限 |
| [18 小夹角合并](18-coarsening.md) | 对任意开水平和秩给出可按权重随机合并的充分条件，并得到两组情形的精确控制 |
| [19 同号余量和异号代价](19-signs.md) | 给定秩上限时控制强绝对相关，包含若干覆盖整个 5% 以下区间的角度证书 |
| [20 无秩限制的强相关界](20-uniform.md) | 给出七组与检验数和秩无关的精确水平条件，含端点常数证书 |
| [21 沿共同方向平移](21-tilt.md) | 可同时定向且相关下界大于三分之一时的小水平证明，后面有更广的结果 |
| [22 随机抽取引理](22-thinning.md) | 用独立抽取和高斯等周不等式比较窄带质量和高尾质量 |
| [23 可同时定向](23-positive.md) | 固定正相关下界，所有检验数共用小水平区间。建立入选位置恒等式 |
| [24 各坐标独立定向](24-frustrated.md) | 允许任意符号，不要求能同时变号。中位数两端分开处理 |
| [25 绝对相关下界趋零](25-vanishing.md) | 自包含证明草稿，允许最小绝对相关降到 $1/\sqrt a$ |
| [26 更弱的相关下界](26-weaker.md) | 沿用 25 的局部份额和分段，用更精细的并集概率估计把充分条件降至 $K\sqrt{\log a}/a$ |
| [27 分组比较](27-groups.md) | 用组内概率余量和高斯事件乘积界处理组间任意小的相关，含零相关。第 5 节有随组数增长的界 |
| [28 极值点](28-stationarity.md) | 全水平最小反例的驻点、张成条件与秩二时的强连通性 |
| [29 边界相交](29-ridges.md) | 在正则条件下推导权重二阶导、相关一阶导和升维必要条件 |
| [30 负曲率](30-curvature.md) | 三项固定总量的严格区间例子，八项以上的全权重负曲率渐近例子 |
| [31 接受概率](31-acceptance.md) | 任意秩的分配恒等式及秩二条件积分。逐点配对有严格反例 |
| [32 秩二高水平](32-high-rank-two.md) | 任意有限项数的统一高水平证明草稿，不要求方向分离或最小权重 |
| [33 局部比较](33-localization.md) | 在平面上扣除零到两条主要直线后，按剩余总权重控制误差 |
| [34 秩二小水平](34-low-rank-two.md) | 用 33 的比较和 18 的局部合并排除充分小水平的平面反例序列 |
| [35 加权弱相关](35-weighted-weak.md) | 固定直线数，允许复制比例任意，按两项分位数之比限制相关的大小 |
| [36 显式小水平界](36-polynomial.md) | 任意半正定相关阵，给出项数可增长的显式水平条件。主证明不依赖其他笔记 |
| [37 改进增长率](37-tenth-power.md) | 任意相关阵，允许项数增长到 $\alpha^{-1/10}$，要求水平充分小 |
| [38 显式常数](38-explicit-tenth.md) | 37 的定量版本，使用 36、37 的推导并将局部相关下限改为 $1/a^2$ |
| [39 独立项](39-independent.md) | 加入独立均匀项的精确递推。对一对新项给出条件概率公式 |
| [40 两块反例](40-independent-blocks.md) | 非高斯辅助反例，含全权重二元验证与四项精确概率 |
| [41 单独越线](41-star.md) | 原项独立，逐条接通中心相关的单调性。分离一类成功链 |
| [42 任意复制比例](42-unscaled.md) | 固定方向数、充分小水平，将 35 的相关条件改为与权重无关 |
| [43 全水平比较](43-scaled-all.md) | 有分位数比值条件，保留高水平下的比例因子和二次下界 |
| [44 全水平弱相关](44-unscaled-all.md) | 固定方向数，尝试证明任意质量和水平共用同一弱相关条件 |
| [45 小水平比较](45-separated.md) | 绝对相关远离 1 时，按两项共同越线所需的最小高斯向量长度分组 |
| [46 新增拒绝](46-promotion.md) | 估计向原系统添加极小项时的拒绝增量，允许条件协方差奇异 |
| [47 重叠](47-overlap.md) | 比较单独越线的重叠与必须共同越线的概率 |
| [48 任意复制比例与相关](48-all-weights.md) | 固定不同方向数的统一小水平证明草稿。主陈述、角度合并及证明组合 |
| [49 较大质量](49-large-masses.md) | 处理质量远大于最大强对重叠概率的方向，允许相关趋近 1 |
| [50 可比质量](50-comparable.md) | 处理质量与最大强对重叠概率同量级的方向 |
| [51 复核清单](51-review.md) | 44、48 的量词、依赖与核验范围 |
| [52 加入相关项](52-entry.md) | 两条原直线独立，固定新方向，给出增量严格小于 1 的右侧斜率上界和有限参数公式 |
| [53 三方向边界](53-three-boundary.md) | 水平在紧区间内，最小权重趋零时排除反例的证明草稿 |

各篇 $L$ 用法有差异，按篇首定义换算。01、02、05 中常用 $\log(em/\alpha)$，04、06、07、08 中用 $2\log m$。

## 检索与已知工作

- [Xianyang Zhang (2026)，定理 2.1、3.1、4.1、5.2、6.1](https://arxiv.org/pdf/2611.02513v1) 给出固定维小水平、三维 5% 附近、增长维数下的稀疏图和独立小块等精确控制。份额和二元修正与其附录 A、C 相关。
- [Zijian Wei (2026)，定理 2.1 与附录 S5](https://arxiv.org/pdf/2611.40273v1) 对一般情形给出 $e\alpha$ 上界，并处理固定维独立点邻域、部分高水平和球面设计等，本文的凸集比较受其启发。
- 还对照了 GitHub 的 [gaussian-simes-research](https://github.com/Yolanda101/gaussian-simes-research) 与 [simes-four-gaussian](https://github.com/Yu-Jusang/simes-four-gaussian)。网络检索不能证明文献中没有等价定理。稠密本身不足以论证新颖性。

## 本地核验

在本目录逐条运行。下面十个 audit 脚本只用 Python 标准库，guard.py 负责监控，先查工作盘和临时盘，每秒检查一次，结束时再查。任一盘可用空间小于或等于 30,000,000,000 字节时停止计算，退出码 75。

~~~sh
python3 guard.py -- python3 audit_dense.py
python3 guard.py -- python3 audit_critical.py
python3 guard.py -- python3 audit_bridge.py
python3 guard.py -- python3 audit_constant.py
python3 guard.py -- python3 audit_blocks.py
python3 guard.py -- python3 audit_local.py
python3 guard.py -- python3 audit_independent.py
python3 guard.py -- python3 audit_star.py
python3 guard.py -- python3 audit_promotion.py
python3 guard.py -- python3 audit_entry.py
~~~

有限恒等式、图计数、谱矩、泊松导数与有理数区间的核验结果见 [核验记录](checks.txt)。脚本不能证明连续高斯估计、极限交换或一般猜想。[rank2_probe.py](rank2_probe.py) 与 [weight_probe.py](weight_probe.py) 是 NumPy / SciPy 浮点探索工具，后者只用于检查转移检验权重时的曲率假设。二者均不能提供严格反例。

[audit_local.py](audit_local.py) 的[单独输出](local-checks.txt)核验了 25 中的份额比较、入选位置积分恒等式和抽取方差界的有限例子。第一项有 302,144 个四项离散配置，允许任意边符号。第二项采用 800 组单调仿射门槛精确积分，第三项有 160 个有限概率空间。三项均使用有理数，不涉及高斯分布的数值求积。它们没有验证全部极限估计。

[11 的核验](dimension-checks.txt)、[12 的核验](ramp-checks.txt)、[14 的核验](limit-checks.txt)、[15 的核验](ray-checks.txt)、[16 的上界](angular-checks.txt)、[16 的放宽问题下界](relaxed-checks.txt)、[17 的二维改进](pair-checks.txt)、[18 的合并角度](coarsening-checks.txt)、[19 的同号与异号界](sign-checks.txt) 及 [20 的无秩限制界](uniform-checks.txt) 另用 python-flint 0.9.0。此次依赖装在临时目录，不改变系统解释器。若临时目录已清除，可先在工作目录执行第一行，已有依赖时从第二行开始。certify_relaxed.py 还用 NumPy 2.2.6 与 SciPy 1.15.3 选取整数候选，后续核验不依赖浮点选择的精度。certify_pair.py 使用 NumPy 做有界整数加总，程序对溢出界有显式检查。

~~~sh
python3 guard.py -- python3 -m pip install --no-cache-dir -r ../requirements.txt
python3 guard.py -- env python3 certify_dimension.py
python3 guard.py -- env python3 certify_ramps.py
python3 guard.py -- env python3 certify_limit.py
python3 guard.py -- env python3 certify_ray.py
python3 guard.py -- env python3 certify_angular.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_relaxed.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_pair.py
python3 guard.py -- env python3 certify_coarsening.py
python3 guard.py -- env python3 certify_signs.py
python3 guard.py -- env python3 certify_uniform.py
~~~

整数与区间计算只验证各篇列明的有限步骤和数值。文件名含 probe、screen、merge 或 polar_hessian 的脚本属于浮点探索。polar_hessian.py 对二维按角度分段的概率计算梯度和二阶导数，只用于探索非退化切换点。

新笔记的局部核验如下。[ridge-checks.txt](ridge-checks.txt) 是独立路径间的浮点比较。[ridges-certificate.txt](ridges-certificate.txt) 与 [acceptance-checks.txt](acceptance-checks.txt) 分别是 30 三项曲率样本、31 逐点亏损样本的区间核验。[endpoint-checks.txt](endpoint-checks.txt) 用标准库有理数核验了 31 式 (3)、32 式 (3) 的 12,660 个离散配置，33 式 (3) 在四个坐标和对称局部关系下的 467,200 个非空配置，以及 34 的数值常数间隔。各配置按脚本所列有限网格和不同主要直线选择计数。这些核验不覆盖全部实际局部规则、高斯积分或渐近证明。

~~~sh
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 ridge_probe.py
python3 guard.py -- env python3 certify_ridges.py
python3 guard.py -- env python3 certify_acceptance.py
python3 guard.py -- python3 audit_endpoints.py
python3 guard.py -- python3 audit_polynomial.py
python3 guard.py -- python3 audit_tenth.py
python3 guard.py -- python3 audit_explicit.py
~~~

[audit_polynomial.py](audit_polynomial.py) 以标准库有理数检查 36 的 12 个指数余量，枚举 35 中至多五项的嵌套集合链和导数配对，并对 4,721 个离散配置检查容斥、强制入选和二元修正。计算结果不覆盖连续论证。


[audit_tenth.py](audit_tenth.py) 核对 37 的指数比较、40,392 个计数配置、79,625 个权重组合及 66,825 个五项配置，见 [输出](tenth-checks.txt)。[audit_explicit.py](audit_explicit.py) 核对 38 的有限常数和指数比较，见 [输出](explicit-checks.txt)。均只需 Python 标准库。

[audit_independent.py](audit_independent.py) 核对独立递推与非高斯反例，见 [输出](independent-checks.txt)。[audit_star.py](audit_star.py) 在 17,920 个含零质量和并列的配置中核验链分解，另检查五项时 130,150 个分母指派、449,750 个附加导数指派及两次独立插入，见 [输出](star-checks.txt)。这些检查不验证解析极限。[independent_probe.py](independent_probe.py) 与 [pair_compose_probe.py](pair_compose_probe.py) 为启发式浮点搜索。

[audit_promotion.py](audit_promotion.py) 检查了 412,765 个配置、12,960 个边界指派以及 10,100 个有理数指数比较，见 [输出](promotion-checks.txt)。有限检查的解释与未验证部分详见 [51](51-review.md)。

[audit_entry.py](audit_entry.py) 检查了 52、53 中的事件分解和最后的长度恒等式，见 [输出](entry-event-checks.txt)。52 的五组参数及连续范围用下列命令运行 [certify_entry.py](certify_entry.py)，见 [区间验证](entry-checks.txt)。

~~~sh
python3 guard.py -- env python3 certify_entry.py
~~~

[audit_three_high.py](audit_three_high.py) 按 13 种含并列质量次序检查 1,414 格事件，见 [输出](three-high-checks.txt)。[audit_central.py](audit_central.py) 用有理数复算 57，见 [输出](central-checks.txt)。[audit_vanishing_group.py](audit_vanishing_group.py) 核对增量的有限配置和部分缩放常数，见 [输出](vanishing-group-checks.txt)。61 至 66 的验证及局限详见 [67 第 4 节](67-star-review.md)。

~~~sh
python3 guard.py -- python3 audit_three_high.py
python3 guard.py -- python3 audit_central.py
python3 guard.py -- python3 audit_vanishing_group.py
python3 guard.py -- python3 audit_star_levels.py
python3 guard.py -- env python3 certify_star_five.py
python3 guard.py -- python3 audit_star_singular.py
~~~

[68 至 84 的总结](83-energy-review.md)所用核验脚本如下。前三项只用标准库。中间两项用 python-flint 0.9.0，临时目录安装命令见本节前文。最后三项依赖 NumPy、SciPy，[boundary_probe.py](boundary_probe.py) 提供有向边界的浮点求积。

~~~sh
python3 guard.py -- python3 audit_cover.py
python3 guard.py -- python3 audit_energy.py
python3 guard.py -- python3 audit_clusters.py
python3 guard.py -- env python3 certify_reflection.py
python3 guard.py -- env python3 certify_pair_family.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_boundary.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_balance.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_coarsened.py
~~~

[85 至 99 的总结](100-review.md)所用脚本如下。区间计算用 python-flint 0.9.0，临时目录安装命令见本节前文。有理数区间核验只用标准库，符号代数核对使用 SymPy。最后两项是 NumPy、SciPy 的浮点交叉检查。

~~~bash
python3 guard.py -- env python3 certify_acceptance_average.py
python3 guard.py -- env python3 certify_regression.py
python3 guard.py -- python3 certify_three_odds.py
python3 guard.py -- python3 audit_determinants.py
python3 guard.py -- env python3 certify_spectrum.py
python3 guard.py -- env python3 certify_fourier.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 audit_three_squares.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 check_hub_flux.py
~~~

[107](107-spectrum-audit.md) 与 [112](112-critical-spectrum.md) 的整数、有理数核对只用 Python 标准库。

~~~sh
python3 guard.py -- python3 audit_symmetric.py
python3 guard.py -- python3 audit_score.py
~~~

[130](130-audit.md) 的新增核对中，后一项使用 SymPy。

~~~sh
python3 guard.py -- python3 audit_transition.py
python3 guard.py -- python3 audit_conditional.py
~~~

[141](141-reading-guide.md) 的四项新增核对，最后一项使用 python-flint。

~~~sh
python3 guard.py -- python3 audit_projection.py
python3 guard.py -- python3 audit_ridge.py
python3 guard.py -- python3 audit_cutoff.py
python3 guard.py -- env OPENBLAS_NUM_THREADS=1 python3 certify_weak_pair.py
~~~

## 仍须推进

- 优先反查 [138](138-low-rank-cutoff.md) 对小子阵的截断和 [139](139-weak-pair-expansion.md) 的常数。研究水平趋于 1、精确线性约束很多时，能否按 [140](140-critical-pair.md) 的临界尺度控制三元以上项。检查 [137](137-weaker-projection.md) 允许的投影是否能再放宽。一般猜想仍须处理任意给定的有限维数。

- 优先反查 [129](129-bounded-spectrum.md) 的量词、截断后补回的有限支撑项和 [120](120-real-mixture.md) 的积分极限。推进一般有限维、强相关和奇异情形。尤其要研究谱下界在哪些步骤可以去掉。早期的核验清单见 [107](107-spectrum-audit.md) 和 [112 第 3 节](112-critical-spectrum.md)。
- 复核 [100](100-review.md) 第 4 节列出的关键步骤。101 和 102 处理多条正交组合同时出现的情形，还需复核维数增长时的常数及二阶差分。

- 复核 71 至 74 的行平方和条件，尤其是只对弱主对暂时移除其余近邻组的步骤、第三个门槛处的翻号抵消和奇异极限。单独复核 75 的有限算例。继续攻克大批方向相关很强、行平方和无界增长的情形。
- 79、80 的反例使得同一项或同一对贡献非负性不足以作为路线。研究 81 的列和能否直接控制。82 只给出接受概率的一阶展开，还需研究恰处于等号边界的高阶影响。

- 复核 64 至 66，优先反查接近奇异时的分部积分、跳跃项计数和几乎平行时的损失。68 至 70 已覆盖多个额外方向的情形，仍需复核可比实权重下的各步一致性。
- 复核 62 的条件加权矩和 63 的数值比较。研究用实际最大成功集的分布代替 $s$ 的负幂。61 的概率移动需要区分比较固定中心值和比较两个中心值。
- 复核 54 至 56、58 的双重极限，尤其是 56 的截断分布耦合、58 的式 (4)、(5)。58 式 (1) 四项非负，剩余项 $W$ 在中间水平仍需控制。59、60 尚未涵盖一般的非独立极限。


- 52 可以先独立核查。53 需复核式 (1)、(4) 中不等质量的误差，以及 4.2 节的尾部控制。与 58 的另一条论证交叉核对。

- 优先复核 45 至 50，尤其是 46 的门槛微扰、49 的不同误差尺度、50 的严格性。再研究水平不趋零而某些权重趋零的情况。

- 复核 41 至 44。重点是 41 的零质量面、43 的参数三阶导数和 44 的补足质量校正。研究与极小权重项相关很强时，能否先把影响限制到一组可比较的权重，再处理其余项。

- 首先反查 36 的角度合并、例外概率、入选位置恒等式、条件反集中以及在极小相关处使用的二阶导数。权重下界在三处起作用，需要改成可由局部质量控制的量。37 已将极接近平行的方向单列，重点复核 37 式 (3)、(6)、(7)、(9) 和 38 的重新定量。进一步探索用真实入选质量代替全局最小权重，以及如何在任意权重下处理接近正交的多个方向。
- 校验 35 中的乘积抵消和混合偏导积分。分位数比例因子在极端不等权下可能很大，42 与 44 拟将其去掉。

- 复核 33 式 (3) 到 (8) 中主要直线的重叠概率和角度积分，特别是第二条主要直线权重任意小的情况。检查 34 的局部合并、两次改变主要直线与所有一致性条件。考虑将垂线替换为高维正交补时，需要处理多条近乎正交的主要直线。
- 复核 32 式 (2)、(5)、(9) 的一阶消去，式 (12) 的单项积分，寻找中间水平可用的估计。31 的有理数和区间证书已排除逐点非负的加强，85 还排除了一般模型下平均后的加强。秩二全水平仍值得研究。

- 27 需要检查组内水平随着全局权重变小时的一致性，以及当最大典型相关接近 1 时的损失。寻找能处理组间线性关系很强而单项相关很小的比较。
- 25 和 26 优先核查。重点是 25 式 (4)、(7)、(9)、(17) 以及 26 第 4 节分两类抽取后的相对误差。尝试把相关接近零的坐标留在双侧规则中，研究条件概率单调性损失。直接按最小绝对相关取零会使现有论证失效。
- 20 的端点证书只覆盖该文七行条件。需要检查所有方向几乎相同、部分完全重合以及混合触发集合随纵坐标改变时的估计。不要把小水平结论的存在常数直接换成 5%。
- 对 15 复核被选中坐标的导数估计、边界切换、条件积分和余量。尝试对未被选入份额的区间给出可抵消正误差的下界。
- 复查 17 的紧性论证和聚集、分散两类的常数。第 2 节把每个检验的误差分给所有配对时只保留了最小可能贡献，考虑保留每个排名实际入选的比例。单独优化边际已由 16 的下界排除。
- 以逐段反驳为目的，复核 06 的条件高阶矩和稀有越线概率的相对误差。07 可作为独立核对特例。
- 核查 09、10 中平滑和高阶密度导数的代价，特别是同时趋近多个奇异方向时。继续处理近乎完全相同的观测及强相关伙伴数随维数增长的情况。
- 寻找与维数无关的比较方法，继续任意相关和有限维全水平目标。仅得到局部结果时将一般命题标为待证。
