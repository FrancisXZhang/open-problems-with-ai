# 复现实验的提示词 / Prompts for reproducing the experiment

[项目报告 / Report](README.md) · [复算指南 / Reproduction](REPRODUCE.md) · [研究记录 / Notebook](notebook/README.md)

## 实验的原始意图 / Original intent

以下是发起人的两段公开研究要求摘录。为保护隐私，只选取与研究直接相关、可以单独阅读的原句。英文为译文。  
The following short excerpts capture the initiator's research instructions. Only self-contained, research-related sentences are included. The English versions are translations.

> 我只想体验一下就是前沿数学。  
> I just want to experience what doing mathematics at the frontier feels like.

> 你不要非得追求发表，只是要把它每一步踏实地整出来。  
> There is no need to aim for publication. Just work through each step carefully.

## 使用方法 / How to use this file

下面的提示词根据公开的问题、笔记和检查任务重新编写。可用作复现实验的输入。除上面两句外，均为重写版。想独立尝试时，先使用第 1 条，不给模型看项目结论。想复核现有结果时，选择第 2 至 8 条之一。每轮保存问题、假设、可公开的证明、代码和失败的步骤。

The prompts below were reconstructed from the public problem, notes, and checks. They are inputs for new runs. For a fresh attempt, use prompt 1 before showing the model the proposed results. To examine an existing claim, choose a targeted prompt from 2–8. Save the problem, assumptions, mathematical arguments, code, and failed steps for each run.

### 1　独立研究 / Independent attempt

> 对任意有限正整数 m，给定任意半正定相关矩阵 R，允许奇异和正负相关并存。令 Z 服从均值为零、协方差为 R 的联合高斯分布，令 p_i = 2 Φ(−|Z_i|)，按升序排列。请严格证明对每个 0 < α < 1 都有 P(存在 k 使 p_(k) ≤ kα/m) ≤ α，或给出严格认证的反例。核查已有文献并注明出处。明确区分一般证明、局部结果、带误差界的计算和浮点观察。若尚未解决，给出最小的未证步骤，不要把特例外推到全体。

> For every finite positive integer m and every positive semidefinite correlation matrix R, let Z be centered jointly Gaussian with covariance R. Allow singularity and mixed signs. Set p_i = 2 Φ(−|Z_i|) and sort in ascending order. Prove P(there exists k with p_(k) ≤ kα/m) ≤ α for every 0 < α < 1, or give a rigorously certified counterexample. Check the literature and cite sources. Separate a general proof, partial results, computations with error bounds, and floating-point observations. If unresolved, isolate the smallest unproved step and keep the scope of each result explicit.

### 2　投影与重复方向 / Projections and duplicates

> 从正半定矩阵的 Gram 表示开始，把每个统计量写成标准高斯向量在单位方向上的投影。证明等权有序检验等价于存在一个非空成功子集。引入合计为 1 的正权重，说明为何相同或反号的投影可以合并。逐项写清哪些推导对实权重也成立。检查秩一、独立及完全重复的边界。

> Start from a Gram representation and express each statistic as a projection of a standard Gaussian vector. Prove equivalence between the equal-weight ordered test and existence of a nonempty successful subset. Introduce positive weights summing to one and justify merging identical or sign-reversed projections. State exactly which arguments remain valid for real weights. Check rank one, independence, and duplicate tests.

核对 / Compare with [20 §1](notebook/20-uniform.md) and [39 §1](notebook/39-independent.md).

### 3　寻找高相关证明中的漏洞 / Audit the high-correlation argument

> 尝试推翻以下受限命题。所有成对相关系数平方至少为 0.9991 时，任意有限项数和任意水平下双侧 Simes 均有控制。分别检查末门槛 a 在 0.1 两侧的推导。重点检查导数符号、区域去重、外围质量小于分配时间的情况，以及主要方向恰好重合时的开闭端点。若某步失败，给出具体参数或最早缺口。

> Try to falsify the restricted claim that squared pairwise correlations of at least 0.9991 suffice at every level and every finite dimension. Check both sides of the cutoff a = 0.1. Audit derivative signs, overlap of acceptance regions, small outlier weights relative to the proposed time allocation, and endpoint conventions when the central directions coincide. Give concrete parameters or the earliest gap if a step fails.

核对 / Compare with [20](notebook/20-uniform.md), [175 §3](notebook/175-exterior.md), [178](notebook/178-explicit-cone.md) and [interval code](notebook/certify_cone.py).

### 4　平面条件概率 / Planar conditional probabilities

> 取独立标准正态 X、Y。参考项是 X，其余项是 c_j X + s_j Y，其中 c_j² + s_j² = 1。相同无向直线只计一次。判断对所有 p 值递增事件 D，P(D | p_0 ≤ t) 随 t 不减，是否等价于 ∑ |s_j| ≤ 1。先研究 X = 0 的截面，再研究 X ≥ a 与 X = a 的比较。单独检查圆弧跨过端点、内部中心只有一个以及某个 |s_j| 大于 1/2 的情况。区分这一辅助判据与原猜想。

> Take independent standard normals X and Y. Use X as the reference and c_j X + s_j Y for other tests, with c_j² + s_j² = 1. Count each unoriented line once. Is monotonicity of P(D | p_0 ≤ t) in t for every increasing p-value event D equivalent to ∑ |s_j| ≤ 1? Study the slice X = 0, then compare X ≥ a with X = a. Check clipped arcs, a single internal center, and one |s_j| above 1/2. Distinguish this auxiliary criterion from the main conjecture.

核对 / Compare with [179](notebook/179-planar-regression.md), [180](notebook/180-arc-order.md), [181](notebook/181-planar-criterion.md) and [arc code](notebook/check_planar_order.py).

### 5　独立核算 / Independent computational check

> 不使用已有脚本中的上界公式，直接求事件边界直线与单位圆的交点。排序后在每段中点判断原始事件，比较两边的角长度。保存所有输入生成规则、容差、最坏差值和失败算例。再用区间算术单独核查第 178 篇的标量常数。说明数值工作没有覆盖哪些论证步骤。

> Independently compute intersections between the boundary lines of the events and the unit circle. Sort them and classify each arc at its midpoint using the original events. Compare angular lengths. Keep input generation rules, tolerance, worst discrepancy, and failing cases. Separately check the scalar constants in note 178 using interval arithmetic. Identify all proof steps that these checks leave open.

核对 / Compare with the [reproduction instructions](REPRODUCE.md). The two programs check different claims.

### 6　下一轮 / Next investigation

> 从一条主线附近的结论出发，找出当外围方向近乎垂直且有非零总质量时最先失效的不等式。检查是否暗中使用了低维猜想或固定秩假设。只报告有完整前提和证据的进展，保留不成功的加强命题及其反例。

> Starting from the results near one reference line, identify the first bound that fails when nearly orthogonal outliers have positive total weight. Check for implicit use of a lower-dimensional conjecture or a fixed-rank assumption. Report progress with all hypotheses and evidence. Preserve failed strengthenings and counterexamples to them.

核对 / Compare with [174](notebook/174-core.md)–[177](notebook/177-small-anchor.md) and [85](notebook/85-acceptance-average.md).

### 7　复核小水平证明 / Audit the small-level draft

> 从第 217 篇第 2 节开始。把第 221 篇组外成员落带事件中的残差混合逐项写出。检查是否对所有权重都保留了一致常数。对第 222 篇，假设原规则拒绝而合并后不拒绝，独立推出投影区间限制。检查组外总质量、部分入选以及投影接近重合时的极限。遇到缺口时，给出第一处缺少的蕴含和可能违反它的参数。

> Start with Section 2 of Note 217. Reconstruct the residual mixing argument in Note 221 and check uniformity over the weights. In Note 222 suppose the original test rejects and the merged one does not. Derive the interval restrictions independently. Check partial membership, total external weight and limits as projections coincide. If an implication is missing, isolate the first one and give parameters that could violate it.

### 8　计算和数学的边界 / Audit the computational steps

> 先从第 219 和 223 篇重建三元组的连续参数范围，再读整数区间程序。核对每个取整方向、被剔除的盒子、所有强弱边组合以及极限点。逐项比较 SMT-LIB 与第 221 至 223 篇的代数命题。对奇异三元组重新推导指数倾斜，并明确列出哪些概率论步骤没有被程序覆盖。

> Derive the continuous parameter domain in Notes 219 and 223 before reading the integer interval program. Check every rounding direction, discarded box, edge classification and limiting case. Map each SMT-LIB query to a claim in Notes 221–223. Re-derive the exponential tilt for singular triples. List all probability arguments outside the programs' scope.

## 记录新一轮 / Recording a new run

记录仓库提交号、使用的提示词和改动、模型与可用工具、依赖版本、随机种子或确定性输入、输出和未解决的问题。不同模型运行可能走向不同证明。复算程序与重新生成一段相同的研究对话是两件事。  
Record the commit, prompt and edits, model and tools, dependency versions, seeds or deterministic inputs, outputs, and open issues. Model runs can follow different mathematical paths. Reproducing a computation does not require reproducing the original dialogue.
