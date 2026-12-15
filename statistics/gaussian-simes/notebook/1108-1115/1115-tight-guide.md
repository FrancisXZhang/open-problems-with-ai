# 1115　A single correlation bound for all levels near one line / 靠近同一直线时，全部水平共用一个相关下限

2026-12-15 · Analytic proof draft awaiting independent review / 解析证明草稿待独立复核

[Theorem and proof / 总证明](1114-all-levels-tight.md) · [Moving intervals / 移动区间](1112-upper-moving.md) · [High levels / 高水平](1113-upper-direction.md)

## Statement / 结论

Let $Z_1,\ldots,Z_m$ be jointly Gaussian with standard normal marginals. Take positive weights $w_i$ summing to one. Under the condition\
设 $Z_1,\ldots,Z_m$ 联合高斯，边际均为标准正态。正权重 $w_i$ 合计为 1。假定每一对均满足

$$
        |\operatorname{Corr}(Z_i,Z_j)|\ge 1-5\cdot10^{-13}
                          \qquad(i\ne j).
$$

The draft gives, for **every** $0<\alpha<1$,\
则草稿得到，对**全部** $0<\alpha<1$ 有

$$
       \Pr\{\exists S\ne\varnothing:\ 2\Phi(-|Z_i|)
                  \le\alpha\sum_{j\in S}w_j\ \text{for every }i\in S\}
               \le\alpha .
$$

There is no bound on the number of tests or the rank. Singular correlations are allowed. Equality holds exactly when all the p-values coincide almost surely. Equal weights give the ordinary two-sided Simes test.\
不限制检验项数和秩，允许奇异相关矩阵。等号恰在全部 p 值几乎必然相同时成立。等权时即通常的双侧 Simes 检验。

The assumption requires extremely high absolute correlations **across the whole system**. The result describes a neighborhood of the rank-one equality case that does not shrink with dimension or as the level approaches either endpoint. For levels up to 5%, [Note 1067](../1063-1073/1067-first-level-table.md) already allows a much lower bound of $0.48$. The general conjecture remains unresolved here.\
假设要求**全体检验的每一对**都极接近完全相关。意义在于秩一等号情形周围有一个邻域，维数增长或水平趋向任一端点时都不用把邻域缩小。在 5% 及以下，[第 1067 篇](../1063-1073/1067-first-level-table.md)已有宽得多的 $0.48$ 下限。本项目仍未解决一般猜想。

For example, with independent standard normals $Y,N_1,\ldots,N_m$, take any signs $\epsilon_i$ and\
例如，取相互独立的标准正态变量 $Y,N_1,\ldots,N_m$ 和任意符号 $\epsilon_i$，令

$$
       Z_i=\epsilon_i\left(\sqrt{1-\tau^2}\,Y+\tau N_i\right),
                \qquad \tau=5\cdot10^{-7}.
$$

The absolute pairwise correlations are $1-\tau^2$ and the rank is $m$. The draft yields strict inequality for every level when $m\ge2$.\
各对相关绝对值为 $1-\tau^2$，秩为 $m$。当 $m\ge2$ 时，草稿对每个水平都给出严格不等式。

## The high-level issue / 高水平的困难

Write $a=G^{-1}(\alpha)$, where $G=2\bar\Phi$. As $\alpha$ approaches one, the interval $(-a,a)$ collapses. The probability of **no rejection** must still be at least $1-\alpha$. [Note 1108](1108-upper-strips.md) separates two cases using the distance $\sqrt{2(1-|\rho_{ij}|)}$.\
记 $G=2\bar\Phi,\ a=G^{-1}(\alpha)$。当水平趋向 1，中心区间 $(-a,a)$ 越来越窄。此时仍须证明**不拒绝**的概率至少为 $1-\alpha$。[第 1108 篇](1108-upper-strips.md)用距离 $\sqrt{2(1-|\rho_{ij}|)}$ 区分两种情形。

* If no ball of radius $a/200$ around a label holds three quarters of the weight, [Note 1110](1110-upper-spread.md) uses a covering argument. With positive probability, two separated centers contribute extra length to the intervals of no rejection.\
  若没有以某一项为中心、半径 $a/200$ 的球含四分之三的总权重，[第 1110 篇](1110-upper-spread.md)用覆盖论证说明，有正概率出现两个分开的中心，增加不拒绝区间的总长度。
* Otherwise [Note 1109](1109-upper-core.md) conditions on a normalized weighted mean. The preliminary estimate there has a logarithmic restriction. [Notes 1111](1111-upper-variance.md) and [1113](1113-upper-direction.md) remove it by estimating the loss and gain with the same largest eigenvalue of a weighted residual covariance matrix. [Note 1112](1112-upper-moving.md) supplies the required lower bound on area by sorting projected zeros into intervals at different scales.\
  若存在这样的球，[第 1109 篇](1109-upper-core.md)以标准化的加权均值为参考，其中初步估计有对数条件。[第 1111 篇](1111-upper-variance.md)和[第 1113 篇](1113-upper-direction.md)用加权残差协方差矩阵的同一个最大特征值比较损失与增益，从而去掉该条件。[第 1112 篇](1112-upper-moving.md)把投影零点分到不同尺度的区间，给出所需的面积下界。

For $0<\alpha\le0.85$, [Note 1114](1114-all-levels-tight.md) uses the weighted distance quantile in [Note 1098](../1098-1107/1098-group-radius.md). This proof works directly with unbounded Gaussian thresholds.\
对 $0<\alpha\le0.85$，[第 1114 篇](1114-all-levels-tight.md)使用[第 1098 篇](../1098-1107/1098-group-radius.md)的加权距离分位数，直接处理无上界的高斯门槛。

## Checks / 核验

From statistics/gaussian-simes, run the following with Python 3.10 or later and Z3 on the executable path.\
在 statistics/gaussian-simes 目录使用 Python 3.10 或以上，确保能直接运行 Z3。

~~~sh
python3 -B replay.py --upper-strips
~~~

| Check / 项目 | Scope / 范围 | Log / 记录 |
| --- | --- | --- |
| [Rational bounds / 有理数界](../checks/check_upper_strips.py) | Density, tail, area and margin constants / 密度、尾概率、面积和余量常数 | [Output](../results/upper-strips-checks.txt) |
| [Z3](../upper-strips.smt2) | 16 polynomial implications / 16 条多项式推论 | [Output](../results/upper-strips-algebra.txt) |
| [Finite tests / 有限测试](../checks/audit_upper_moving.py) | 240 examples of the interval construction / 240 个区间构造例子 | [Output](../results/upper-moving-audit.txt) |

The rational check brackets $\pi$ using the alternating arctangent series in Machin's formula. For $0\le x<42$ it bounds the tail after degree 40 of the exponential series by $x^{41}/(41!(1-x/42))$. The finite tests use eight sample times per final interval. At each time they check the full proposed strip and all jumps in the omitted weight. These checks do not verify the analytic proof. No priority claim is made.\
有理数程序用 Machin 公式中的交错反正切级数夹住 $\pi$，用 $x^{41}/(41!(1-x/42))$ 控制 $0\le x<42$ 时指数级数 40 次以后的余项。有限测试在每个最终区间取八个时刻，每次核对所给的整条区间及舍弃权重的全部跳变点。解析证明仍待独立复核，不主张学术优先权。
