# 448　强邻项的相关系数也可以趋零

2026-12-14。局部解析证明草稿，待独立复核。给出在多种相关强度同时出现时的一个上界。一般双侧高斯 Simes 猜想仍未解决。

## 1　设置和命题

取任意有限维标准高斯 $Y$、单位向量 $a_i$、有限个合计为 1 的正权重 $w_i$。写
$$
 Z_i=\langle a_i,Y\rangle,\quad r_{ij}=|\langle a_i,a_j\rangle|,\quad
 G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad z=T^{-1},\quad W_i=T(|Z_i|).
$$
$T$ 的定义域为非负实数。允许奇异相关阵、任意符号及完全重复的检验。令
$$
 H_I(t)=e^t\sum_{i\in I} w_i\mathbf1_{\{W_i\ge t\}},\quad
 \mathcal M=\sup_{t\ge0}H(t),\qquad F(\alpha)=\Pr(\mathcal M\ge 1/\alpha),
$$
省略 $I$ 表示取全体。等权时 $F$ 是原猜想中的误报率。固定参数
$$
 0<\theta<1/2,\qquad 0<\gamma<1/2-\theta,\qquad
 \lambda=1/2+\theta+\gamma,\qquad \kappa=1/\theta-1>1 .
$$
对充分大 $P$，令 $A=P^{100(1/\theta+1/\gamma+1/(1-\lambda))}$，$U_i=\lceil\log(P/w_i)\rceil$，$U_{ij}=\min(U_i,U_j)$。取有序对求和，含对角。若
$$
 \boxed{\quad v=\sum_{i,j}w_iw_jr_{ij}^2\le e^{-10A},\qquad
 \sum_{\substack{i,j:\ U_{ij}^{-\lambda}<r_{ij}< A^{-\theta}}}
 w_i w_j\exp\big(3\min\{U_{ij}r_{ij},r_{ij}^{-\kappa}\}\big)\le e^P ,
 \quad}\tag{1}
$$
则存在只依赖 $\theta,\gamma$ 的 $C$ 使
$$
 \boxed{\quad\sup_{0<\alpha<1} F(\alpha)/\alpha\le1+C P^{-1/8} .\quad}\tag{2}
$$
还可在 $1+10P^{-1/8}\le h\le P$ 时，对底层空间上任意中心对称开凸集 $K$ 得到
$$
 h\Pr(Y\in K,\ \mathcal M\ge h)\le\Pr(K)+C P^{-1/8} .\tag{3}
$$
[第 449 篇](449-median-schedule.md) 给出更短的 $U_i$ 选择和分项限制最小 p 值的方法。[第 455 篇](455-variable-gap.md) 在附加条件下给出严格余量。

## 2　为什么只需较小的指数

在时间 $a$ 附近，相关 $r\le a^{-\lambda}$ 的项一起移动时变化很小。对 $r\ge a^{-\theta}$ 的项，给定一项特别极端时，邻项集体达到高分的时间可以用高斯距离估计定位。只有
$$
 a^{-\lambda}<r<a^{-\theta}
$$
这一段还需直接估计联合尾概率。此时 $ar<r^{-\kappa}$。所以即使每个检验的权重非常小，也能将相关对付出的指数限制在 $3r^{-\kappa}$。

在 [439](../439-447/439-neighbour-times.md) 的证明中，强相关的门槛是 $1/P$。直接将它换成 $a^{-\theta}$，会在移动分母时留下随 $a$ 增长的因子。这里改在发生越界的原始门槛上同时观察两批检验，先从当前批里去掉会使另一批的得分变化过大的部分。两批同时过线的总权重可以从另一批反向估计。这个处理不要求任何一项的邻居数有上界。

## 3　可直接使用的推论

考虑 $v\to0$ 的系统序列。若对某个固定 $k>1$ 和 $b>0$ 有
$$
 \sup_{\rm 系统}\ \sum_{i,j:r_{ij}>0}w_iw_j\exp(b r_{ij}^{-k})<\infty ,
$$
则 (2) 的相对误差趋零。取 $1<\kappa<k$，$\theta=1/(1+\kappa)$，再选允许的 $\gamma$。在足够小的正 $r$ 上，$3r^{-\kappa}\le b r^{-k}$。因此对每个充分大的固定 $P$，(1) 最终成立，再令 $P\to\infty$。这一推论仅涉及极少量非零相关对的情形。原始条件 (1) 还允许大量很小的非零相关，它们可能落在求和区间以下。

[第 456 篇](456-three-scales.md) 的例子有大量非零的小相关、正负混合的中间相关以及大小远离零的组内相关。该例也说明新的判据和 439 的区别。[第 458 篇](458-group-counts.md) 再给出对大组数完全没有增长限制的推广。尚未给出实用的常数和规模起点。

## 4　证明顺序

* [449](449-median-schedule.md) 选择结束时间，控制早到和晚到的检验。
* [450](450-simultaneous-pairs.md) 估计同一门槛上两批检验同时超过阈值的总质量。
* [451](451-relative-kernel.md) 和 [452](452-uniform-scores.md) 在调整高斯噪声后，得到仅依赖一个起点得分的相对比较。
* [453](453-charge-selection.md) 和 [454](454-transfer-bound.md) 删去当前得分中移动代价过大的小部分，作条件积分并完成上界。
* [455](455-variable-gap.md) 和 [456](456-three-scales.md) 说明逼近等号的必要条件及新的严格例子。
* [457](457-random-retention.md) 和 [458](458-group-counts.md) 用一次独立抽样保留首次越界，处理大组数较少的情况。
