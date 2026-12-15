# 717　有限辅助模型的证明路线与核验范围

2026-12-15。一般双侧高斯 Simes 猜想尚未解决。以下是条件推导和有限核验，解析证明待独立复核。

## Main result in this draft

Suppose a finite Gaussian counterexample exists. Choose a positive slope $\kappa$ as in [711](711-line-reward.md). One can then perturb the auxiliary objective by at most $C\epsilon$ so that **every minimizer is supported on at most $M/\epsilon$ unit lines**. Its unperturbed objective is still below 1. This bound applies to the perturbed auxiliary problem. It grows as $\epsilon$ decreases.

The minimizer allows signed changes of its existing weights and comparisons with every correlation matrix of the same size, including singular ones. Its weight Hessian and the matrix of correlation derivatives obey separate positivity conditions. At a tie, the derivative of the acceptance integral jumps. Omitting this contribution can reverse the sign of the derivative with respect to a correlation.

The argument gives necessary conditions. It leaves open whether they can all hold at a value below 1. The finite checks do not verify the variational proof.

## 1　两个问题的关系

原问题给定任意有限个联合标准高斯边际，求双侧 p 值满足 Simes 阈值的概率是否至多为显著性水平。[616](../615-629/616-critical-test.md) 和 [622](../615-629/622-critical-minimum.md) 把这个问题等价地转到辅助接受比值 $Q$ 是否始终至少为 1。假定存在严格反例，选一个很小的正数 $\kappa$，使 $Q$ 加上线性代价 $\kappa A$ 的最小值仍小于 1。

这一步本来已经可以用有限表逼近。新的要求是让有限表本身满足全局比较条件，既能改变已有权重，又能增加从未出现的方向。为此，[711](711-line-reward.md) 只给单位直线上的原子加奖励，控制总误差并证明最小值存在。[712](712-finite-minimum.md) 用一个真实的新检验作比较。新检验的独立噪声可以由扩充的高斯坐标提供。在方向分数足够高的地方，增加权重 $h$ 引起的非线性代价至多为 $Ch^2$。奖励在小质量区间弯曲得更快。故所有留下来的方向都必须有正质量且达到指定下界。

## 2　可直接使用的条件

* [713](713-weight-curvature.md) 给出已有权重的二阶导数下界，用单纯形上的协方差表示它，并排除在固定修正量下两条不同方向任意接近。
* [714](714-tie-derivative.md) 对任意固定有限参数求相关导数。[715](715-correlation-matrix.md) 说明怎样将其放入一个半正定矩阵，该矩阵与相关矩阵的乘积为零。若后者满秩，每个非对角导数都为零。
* [716](716-prefix-balance.md) 把权重二阶条件转化为一个严格正的加权平均。这个正下界可以不依赖 $\epsilon$。每一项的权重是该处 p 值提高时接受积分的增长率。

另外，[705](705-close-cut.md) 至 [710](710-sparse-scales.md) 直接分析原辅助最小元的球面部分。[709](709-many-lines.md) 的结论是，如果这个部分已经在一个有限维子空间里，那么它只含有限多条单位支撑直线。该结果与上面带奖励的构造分别成立，不能由后者推断原极限支撑一定有限。

## 3　复算

[程序](../checks/audit_finite_directions.py)和[输出](../results/finite-directions-audit.txt)使用 Python 标准库。它核对了 2,646 组奖励代数比较、3,267 组前缀恒等式和 9,295 次两项检验的接受判定。前两类使用有理数，最后一类用整数，包含相等的格点。

为复核 [714 式 (3)](714-tie-derivative.md)，取两个方向，质量 $x,y>0$，$s=x+y<1$。记
$$
 B_\rho(u,v)=\Pr_\rho\{|Z_1|<G^{-1}(u),\ |Z_2|<G^{-1}(v)\}.
$$
固定质量时的接受概率为
$$
 B_\rho(x,s)+B_\rho(s,y)-B_\rho(s,s).
$$
前两项的相关导数由二元正态密度在矩形四角的带号和给出。最后一项先将两个高度按卷积合并，再对 $s$ 做一维积分，对应并列项。另一路直接条件于一个正态变量计算三个矩形概率，用步长 $2\times10^{-6}$ 对相关系数取中心差分。质量积分用 $s$ 和 $x/s$，Jacobian 为 $s$。

两组参数 $(a_1,a_2,c)$ 为 $(0.86,1.12,0.91)$ 及 $(1.36,0.97,0.75)$，每组七个相关系数。两轮 Gauss–Legendre 求积分别取每个质量维度 64、92 个节点，条件正态积分取 24、32 个节点。两轮每项之差小于 $2\times10^{-7}$，细网格上两条路线的导数差均小于 $2\times10^{-8}$。例如第一组 $\rho=0.95$ 时，普通项约 $1.540481$，并列项约 $-2.393362$，直接求差约 $-0.852881$。

这些是有限浮点比较，误差阈值只描述两路计算的差异。没有给出导数真值的区间证书，也没有用计算证明高维公式、紧性或一般猜想。
