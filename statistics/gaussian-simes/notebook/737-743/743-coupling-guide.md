# 743　原问题的全水平耦合界与辅助模型的无维数误差界

2026-12-15。解析证明草稿待独立复核。一般双侧高斯 Simes 猜想尚未解决。

## Main result and limits

Let $R$ be any Gaussian correlation matrix of rank $d$ and let $w_i>0$ sum to 1. Reject when a nonempty subset has every two-sided p-value at most $\alpha$ times its total weight. Equal weights give the ordinary Simes test. Define
$$
 e=\sum_{i,j}w_iw_j R_{ij}^2\sqrt{1-R_{ij}^2}.
$$
The draft constructs a single comparison table of independent groups, using the same underlying Gaussian sample for both tests. The comparison table repeats one uniform p-value within each group. For every $0<\alpha<1$ the draft derives
$$
 |F(\alpha)-\alpha|
 \le \Pr(\text{the two decisions differ at }\alpha)
 \le C d^2\sqrt{\alpha}\,e^{1/4}.
$$
Here $F$ is the original rejection probability and $C$ is an absolute constant. The bound is uniform in the number and weights of the tests. It can be uninformative when the rank is large. It controls the size of a possible violation and leaves its sign open.

A separate bound for the auxiliary model is independent of dimension. It uses the same pair statistic and a different comparison argument.

## 1　原问题中的含义

$e$ 只需要各对的相关系数和权重。每对在完全正交或完全平行时对它的贡献为零。若秩固定而 $e$ 趋于零，则整条拒绝率曲线一致趋于对角线。这里既允许检验数增加，也允许某些检验的权重任意小。

* [735](../726-736/735-orthogonal-groups.md) 选一组正交轴，使原方向到对应轴的平均距离小。
* [740](740-finite-transfer.md) 给出一种提高比较水平的直接方法。由成功集合中移除的总权重控制可能的判定变化，代价含对数。
* [741](741-radial-transfer.md) 直接比较同一水平上两张表的临界半径。小门槛部分用高斯长度的密度估计，在方向积分中保留原投影的限制。
* [742](742-uniform-coupling.md) 处理门槛超过 $1/2$ 的情形。对应的成功集总权重很大。只考察正交表中总权重至少 $1/4$ 的子集，取独立指数变量的最小值来控制其临界值落在窄区间内的概率。两部分合起来得到上面的式子。

比较表的选取对所有水平相同。界针对每个给定水平的判定差异，不能将所有水平的差事件先取并再套用。

## 2　辅助模型中的含义

[737](737-cdf-variance.md) 控制一批 p 值的累计权重偏离均匀分布多少。[738](738-close-data.md) 用近门槛事件比较逐项小转动的影响。[739](739-dimension-free.md) 将两种方法用于不同部分，对固定 $A,c>0$ 的辅助接受比值 $Q$ 推出
$$
 |Q-1|\le C_{A,c}\,e^{1/4}(1+\log(1/e))^{5/4} .
$$
当 $e=0$ 时右边取零。这里 $e$ 是从方向分布中独立抽两次所得同一函数的期望。另有较弱的单侧界允许 $c=0$ 或无上界。这些结果不能把任意阶的原检验直接视为一张固定 $A,c$ 的辅助表。

## 3　复算范围

[程序](../checks/audit_transfer.py)使用 Python 标准库、[求积节点](../checks/audit_finite_directions.py)及[高斯函数](../checks/audit_sphere.py)。[输出](../results/transfer-audit.txt)分为下列两类。

* 整数或有理数检查覆盖 6,561 个二进网格、130,400 个成功子集和 30,375 个大权重判定样本。最后一项直接给定 p 值误差及删去质量的预算，不要求每一组构造数据都能由实际高斯移动产生。
* 浮点检查覆盖 15 个双侧高斯区间协方差、39,284 个正态尾移动和 4,010 个平面方向、水平及扰动组合。尾移动包括门槛恰为 1 时的非零变化。临界半径用所有非空子集直接求最小值，再与删减集合的上界比较。

有限检查没有证明任意维数的角度积分或给出通用常数的区间证书。
