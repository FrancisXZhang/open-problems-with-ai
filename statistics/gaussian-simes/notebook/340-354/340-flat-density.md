# 340　删去小 p 值区间上的常数密度

2026-12-13。局部恒等式与上界草稿，待复核。这里回到 [138](../101-141/138-low-rank-cutoff.md) 的独立点展开。结论与上一组草稿独立，尚未给出一般的严格概率界。

## 1　常数对比的精确消失

写 $t=\alpha/m$，$\perp$ 表示大于 $\alpha$ 的值。取独立均匀 p 值，在 $I\subset[m]$ 内各坐标把测度改成
$$
 U+\theta_i\nu,\qquad
 \nu=\int_0^\alpha(\delta_p-\delta_\perp)\,dp .
$$
这里 $U$ 已把大于 $\alpha$ 的质量合并到 $\perp$。对充分接近零的各 $\theta_i$，这是概率测度。每项在 $[0,\alpha]$ 的分布函数为 $(1+\theta_i)p$，对 $i\notin I$ 取 $\theta_i=0$。

记 $R$ 为最大的满足 $p_{(k)}\le kt$ 的 $k$，集合为空时记零。$R_i$ 表示把 $p_i$ 固定为零时的最大排名。$i$ 入选等价于 $p_i\le R_i t$，此时 $R=R_i$。确实降低一个入选的 $p_i$ 不改变更大排名门槛的计数，反过来恢复该项而保持其在 $R_i$ 的门槛内时 $R_i$ 仍成功。$R>0$ 时入选数恰为 $R$，否则一个更大的排名也会成功。由独立性及 $R_i\ge1$，
$$
 P(R>0)=\sum_i E\frac{\mathbf1_{\{p_i\le R_i t\}}}{R_i}
 =\sum_i(1+\theta_i)t .
$$
故对 $|I|\ge2$，全部 $I$ 坐标都用 $\nu$、其余仍用 $U$ 时，对完整拒绝或接受事件的有符号积分为零。这里用的是有限多项式的系数恒等式。

## 2　截断排名时的精确替代

令 $g_l$ 为首次过线排名恰为 $l$ 的指示。对 $p\in[0,\alpha]^I$ 记
$$
 D_l(p)=\int g_l\,\prod_{i\in I}(\delta_{p_i}-\delta_\perp)\prod_{j\notin I} U(dx_j).
$$
一旦有 $p_i>lt$，$D_l$ 即为零。若 $k=|I|\ge2$，上节给出
$$
 \sum_{l=1}^m\int_{[0,lt]^I}D_l(p)\,dp=0 .
$$
设 $I$ 上联合 p 值的各子集边际密度为 $c_A(p_A)$，含 $c_\emptyset=1$，令 $c_I^*=\sum_{A\subseteq I}(-1)^{k-|A|}c_A$。则 138 第 1 节的 $D_I$ 作用于前 $J$ 名的拒绝指示 $g$ 时，任意常数 $c$ 均有
$$
 D_I(g)=\sum_{l=1}^J\int_{[0,lt]^I}D_l(p)(c_I^*(p)-c)\,dp
 -c\sum_{l>J}\int_{[0,lt]^I}D_l(p)\,dp . \tag{1}
$$
确实，每个 $\delta_{p_i}-U$ 等于 $(\delta_{p_i}-\delta_\perp)-\nu$，展开取期望就给出 $c_I^*$。再用常数积分的消失即可。

固定 $\alpha\le a<1$，有
$$
 |D_l(p)|\le2^k P(\mathrm{Bin}(m-k,lt)\ge l-k).
$$
因为不论 $I$ 的坐标如何设置，至少要有 $l-k$ 个外部位置过线。若 $l\ge 2k/(1-a)$，取 $\lambda>0$ 足够小使 $\eta=\lambda(1+a)/2-a(e^\lambda-1)>0$，由指数矩得右侧至多 $2^k e^{-\eta l}$。这给出 (1) 末项的尾界。对前一项可取 $c=c_I^*(t,\ldots,t)$，后续仍需控制变化量并对不同的 $I$ 求和。

[有限整数核验](../checks/check_flat_density.py) 对 $m=2,\ldots,6$ 和 $\alpha\in\{1/20,1/4,2/3\}$ 用全部有序网格格子计算第 1 节的有符号积分。[输出](../results/flat-density-checks.txt) 中共 45 个高阶系数为零。这里只利用坐标置换对称性，未核验第 2 节在任意高斯密度下的余项大小。
