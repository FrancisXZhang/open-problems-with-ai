# 990　Independent groups of bounded size / 组大小有界的独立分组

2026-12-15 · Analytic proof draft, independent review pending / 解析证明草稿，待独立复核

[Theorem / 定理](989-bounded-groups.md) · [Checks / 核验](../checks/check_bounded_groups.py) · [Output / 记录](../results/bounded-groups-checks.txt)

For every fixed maximum group size $d$, the draft gives a level $\alpha_d>0$ for which the ordinary two-sided Gaussian Simes inequality holds simultaneously for **any finite number of independent groups**, with arbitrary positive semidefinite correlation matrices within groups. Singular groups and mixed signs are allowed.\
对任意固定的组大小上限 $d$，草稿给出一个正数 $\alpha_d$。只要水平不超过它，普通双侧高斯 Simes 不等式对**任意有限个独立组**同时成立。组内允许任何半正定相关阵，可以奇异，相关可正可负。

$$
 0<\alpha\le\alpha_d
 \quad\Longrightarrow\quad
 \Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}\le\alpha,\qquad
 p_i=2\Phi(-|Z_i|).
$$

The proof gives existence. For groups of size four or more it does not establish a 5% cutoff. For size at most three see the [separate 5% result](../976-982/981-all-independent-triples.md). The general conjecture with unrestricted dependence and levels remains open in this project.\
这里证明的是上限存在。四项及以上的组还不能据此用 5%。每组至多三项可查阅[另一份 5% 证明](../976-982/981-all-independent-triples.md)。本项目尚未解决依赖结构和显著性水平均不受限的一般猜想。

## A sharp coefficient / 一个最优系数

The weighted version assumes that each weight is at least a fixed positive fraction of its own group weight. Different groups may have completely different total weights. With the normalization $L$ in [989](989-bounded-groups.md), the smallest possible ratio $(\alpha-F)/L$ for $L>0$ tends to $4\log 2$. Here $F$ is the rejection probability. An equal-weight pair with correlation $\alpha$ attains this limit.\
加权版本要求每项权重占本组权重的比例有固定正下界，组与组之间的总权重之比不限。用[第 989 篇](989-bounded-groups.md)定义的 $L$ 归一化后，在 $L>0$ 情形，$(\alpha-F)/L$ 的下确界趋于 $4\log 2$，其中 $F$ 为拒绝概率。相关系数为 $\alpha$ 的等权二元组就能达到这个极限。

| Step / 步骤 | Argument / 论证 |
| --- | --- |
| [983](983-exterior-window.md) | Control how much mass is newly selected outside one group / 控制外部增选质量 |
| [984](984-pair-constant.md) | Obtain the pair lower bound and a matching example / 两项下界和匹配例子 |
| [985](985-separated-tails.md) · [986](986-weak-separation.md) | Bound the contributions involving at least three separated directions, including correlations tending to zero / 控制至少三个分离方向的贡献，包含相关趋零的情形 |
| [987](987-extreme-directions.md) | Evaluate the limit when the angle times the normal quantile has a positive finite limit / 夹角乘正态分位数趋于有限正数时求极限 |
| [988](988-merging-directions.md) | Keep the leading change when almost coincident directions merge / 保留几乎重合的方向合并时的首阶变化 |
| [989](989-bounded-groups.md) | Assemble the bounds for one group and sum over the system / 先对一组组合各界，再对整个系统求和 |

## Independent calculations / 另一路计算

The [script](../checks/check_bounded_groups.py) uses integers to compare the conditional share rule against sorting the entire system on 30,101 cells. It also bounds the two-variable example using a derivative of the bivariate density at nine levels. These finite checks do not establish the asymptotic theorem.\
[脚本](../checks/check_bounded_groups.py)用整数在 30101 个区间配置上对比条件份额和全局排序法，另在九个水平上用二元密度的导数核验匹配例子。有限检查不能证明渐近定理。

权重和外部 p 值均以 $1/64$ 为单位。对三个组内质量向量和九种外部配置，按 $Q(h(J))$ 切分每一项的区间。每格取右端点，按格长的乘积对独立均匀分布精确积分。另检查 [985](985-separated-tails.md) 的支集及两种逐点上界，(1) 中取 $C=2^{|B|+1}$，(2) 中取 $C=2^{|B|}$。

在 [984 式 (6)](984-pair-constant.md) 的例子里，令 $a=z_t,\ b=z_{t/2}$，$J_r$ 表示相关为 $r$ 的联合 p 值分布函数。二元标准高斯密度 $f_r$ 满足 $\partial_r f_r=\partial_x\partial_y f_r$，可直接求导。对四个象限积分给出
$$
 \frac{\partial_r J_r(G(x),G(y))}{r}
 =\frac{2xy}{\pi(1-r^2)^{3/2}}
       e^{-(x^2+y^2)/(2(1-r^2))}
       \frac{\sinh v}{v},\qquad v=\frac{rxy}{1-r^2}.
$$
在 $0\le r\le t$ 上逐因子取端点界，$v=0$ 时最后因子取 1。对 $(x,y)=(a,b),(a,a)$ 的两式分别包围，用两倍第一式减第二式，再乘 $\int_0^t r\,dr=t^2/2$，得到 $t-F$ 的区间。脚本用 192 位 Arb 做有向包围，九个水平的结果见[输出](../results/bounded-groups-checks.txt)。
