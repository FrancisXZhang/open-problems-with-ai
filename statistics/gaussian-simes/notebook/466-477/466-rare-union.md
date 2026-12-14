# 466　许多小组的越界可以允许任意组间相关

2026-12-14。解析证明草稿，待独立复核。本篇去掉 [463](../459-465/463-small-windows.md) 的独立噪声条件。[477](477-many-simes.md) 再去掉门槛区间限制，仍要求每组的显著性水平趋零。一般有限 Simes 猜想尚未解决。

## 1　一个并集上界

设 $Y$ 为任意有限维标准高斯，$Z_i=\langle a_i,Y\rangle$，$\|a_i\|=1$，正权重总和至多 1。将下标分成有限个非空组 $J_j$，令 $\beta_j=\sum_{i\in J_j}w_i$，$\mu=\max_j\beta_j$。记
$$
 G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad R(x)=T'(x),\qquad
 H_j(z)=\frac{1}{G(z)}\sum_{i\in J_j}w_i\mathbf1_{\{|Z_i|\ge z\}} .
$$
**这里用投影门槛 $z$ 编号**，对应第 462 篇的时间 $t=T(z)$。固定 $1\le A<\infty,\ 0<c<C<\infty$。允许各组各自选取 $s_j\ge1$ 和 $l_j\in[c,C]$，令
$$
 E_j=\{\exists z\in[s_j,A s_j]: H_j(z)\ge l_j\} .
$$
当 $\mu\to0$ 时，本组笔记给出
$$
 \boxed{\qquad
 \Pr\left(\bigcup_j E_j\right)
 \le 1-\exp\left(-\sum_j\frac{\beta_j}{l_j}\right)+o(1).
 \qquad}\tag{1}
$$
误差对上述系统一致。各段可以重合。没有组内或组间相关系数的要求，相关阵可以奇异。由于组内只有有限个子集，检验 $E_j$ 只需有限个门槛。若某非空子集权重为 $q$，取区间内使 $G(z)\le q/l_j$ 的最小点，若不存在则略去。以下也可加入任意多个区间内的门槛，或使用闭区间包住半开区间。

## 2　比较两个高斯系统

对每组另取独立标准高斯向量 $N_j$，与 $Y$ 独立。设 $Y_j(b)=\sqrt b\,Y+\sqrt{1-b}\,N_j$。暂时在组 $j$ 用 $Y_j(b)$ 代替 $Y$。原系统对应 $b=1$。每个组的边际分布保持不变。

在组内有限门槛集上，用下述得分放大每个原始计数。对 $0<\eta<1$ 写
$$
 g_\eta(u)=\min\{\eta u,u/\eta\},\qquad
 f_{\eta,z}(x)=\exp\{T(z)+g_\eta(R(z)(|x|-z))\},
$$
$$
 S_{j,\eta}(y)=\max_z\sum_{i\in J_j}w_i f_{\eta,z}(\langle a_i,y\rangle).
$$
取固定 $p>1$，固定 $d_j$ 在 $(0,\infty)$ 的一个紧区间内。令
$$
 D_j(y)=\exp[-(S_{j,\eta}(y)/d_j)^p],\qquad
 P(b)=\mathbb E\prod_j D_j(Y_j(b)).
$$
比较的关键是如下**单向估计**。当 $0<\eta\le1/2$，$0<\tau\le1/2$，有
$$
 \boxed{\qquad P(1)\ge P(1-\tau)-C_*\sqrt{\tau} .\qquad}\tag{2}
$$
$C_*$ 可依赖 $A,\eta,p$ 和 $d_j$ 的共同范围，不能依赖维数、各段的位置、门槛数、各组质量或组数。这里没有声称两边之差的绝对值也小。实际使用时先固定平滑参数，再让 $\mu\to0$，然后让 $\tau\downarrow0$。

## 3　证明顺序

* [467](467-residual-scores.md) 给出沿直线的下降估计，并定义降维后仍可使用的高斯投影。
* [468](468-marked-slope.md) 处理乘上其他组的条件得分后，一个门槛沿直线的变化。
* [469](469-marked-records.md) 沿首次过线记录积分，导出递推式。
* [470](470-log-moment.md) 控制递推中的常数，得出在随机门槛上也适用的估计。
* [471](471-noise-comparison.md) 对高斯协方差求导，证明 (2)。
* [472](472-union-bound.md) 用 (2) 和 [476](476-single-window.md) 的单段小概率界得到 (1)，并代回 [462](../459-465/462-window-reduction.md)。

[473](473-common-span.md) 和 [475](475-strict-shared.md) 分别给出共用高斯空间的例子和严格例子。后者使用 [474](474-conditional-union.md) 的条件形式。第 476 篇第 1–2 节仅依赖 467 及粗尾界，可提前阅读。

仅证明各个 $E_j$ 的小概率上界还不足以得到 (1)。如果用独立噪声先分开各组，联合避开概率容易处理。困难在于移除添加的噪声时，不能按每个组的每个候选门槛分别累积误差。
