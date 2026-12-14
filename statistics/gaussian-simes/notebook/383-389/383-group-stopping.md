# 383　各组可以在不同的门槛停止计数

2026-12-14。局部解析证明草稿，待独立复核。主结果见 [386](386-mixed-bound.md)。这里解决一个拼接问题，即每组可以使用不同的时间网格和平滑强度。组间不需要独立。

## 1　记号和比较对象

令 $Y$ 为有限维标准高斯，$Z_i=\langle a_i,Y\rangle$，$\|a_i\|=1$，$w_i>0$ 合计 1，$p_i=2\bar\Phi(|Z_i|)$。对每组 $g$ 及全体写
$$
 \beta_g=\sum_{i\in g}w_i,\quad
 H_g(t)=e^t\sum_{i\in g}w_i\mathbf1_{\{p_i\le e^{-t}\}},\qquad
 H(t)=\sum_g H_g(t).
$$
各组形成分割。记 $h=1/\alpha>1$。成功指存在 $t\ge0$ 使 $H(t)\ge h$，等权时即双侧高斯 Simes 事件。下文还可以预先限定 $Y\in K$，其中 $K$ 是任意中心对称开凸集，$p=\Pr(K)$。

每组初始的两个得分 $B_g,C_g$ 均为常数 $\beta_g$。以后可在该组自己的有限网格上依次更新。选固定的 $b_g\in(0,1)$，设 $\sigma_g^2=1-b_g^2$。令 $N_i$ 为另加标准正态，独立于 $Y$，$X_i=b_g Z_i+\sigma_g N_i$，$z(t)=G^{-1}(e^{-t}),\ G=2\bar\Phi$。组内第 $t$ 档使用
$$
 B_g(t)=e^t\sum_{i\in g}w_i\Pr(|X_i|\ge z(t)\mid Y).
$$
$C_g(t)\ge B_g(t)$ 为 [377 第 2 节](../377-382/377-free-horizon.md) 的凸延长，按本组原权重计算，即把条件概率中的两项 $\Phi(u)$ 在 $u>0$ 时都换成 $1/2+\phi(0)u$。每个 $C_g(t)$ 都是 $Y$ 的非负偶凸函数。两个得分保持到本组下一次更新。也允许将本组两个得分永久置零，称为删组。

合并各组的网格，时间相同时先更新到该时刻所需的各个新值，再单独执行删组。允许在同一时刻检查多次，包括在删组前后分别检查。每次检查的门槛可以不同，都预先指定。尚未到本组首个更新时间的组保持初始常数。记 $B_j,C_j$ 为第 $j$ 次检查时各组当前得分之和。

## 2　保留每次更新的积分

检查前的初始得分为 $B_0=C_0=1$，$K_0=K$。对门槛 $l_j>0$ 定义
$$
 K_j=K_{j-1}\cap\{C_j<l_j\},\quad A_j=K_{j-1}\setminus K_j,\qquad
 J_{jg}=\mathbb E[\mathbf1_{K_{j-1}}(B_{j-1,g}-B_{j,g})].
$$
这里 $B_{j,g}$ 表示该次检查时组 $g$ 的当前值。$K_j$ 始终为中心对称开凸集。因此
$$
 J_{jg}\ge0 .
$$
确实，给定 $X_i=x$ 时 $Y$ 是协方差固定、均值为 $b_g x a_i$ 的高斯向量。由 [377 第 4 节](../377-382/377-free-horizon.md) 的截面比较，$\Pr(K_{j-1}\mid X_i=x)$ 是偶函数且随 $|x|$ 不增。对 $|X_i|\ge z(t)$ 取平均，概率随 $t$ 不增。从常数变到首档等同于从 $t=0$ 开始。删组时 $J_{jg}$ 正好是删组前剩余区域里该组的得分积分。

记
$$
 e_*=\sum_g\sum_{t\ \mathrm{in\ grid}\ g}
           \mathbb E[C_g(t)-B_g(t)] .
$$
对任意前缀 $1,\ldots,k$ 都有
$$
 \boxed{\quad \sum_{j\le k}l_j\Pr(A_j)+\mathbb E[\mathbf1_{K_k}B_k]
       +\sum_{j\le k,g}J_{jg}\le p+e_* .\quad}\tag{1}
$$
证明是把初始积分在每一步减去 $\sum_g J_{jg}$ 和离开点的 $\mathbb E[\mathbf1_{A_j}B_j]$。后者至少为 $l_j\Pr(A_j)-\mathbb E[\mathbf1_{A_j}(C_j-B_j)]$。同一组的同一档可能保留到其他组的许多次更新，但这些 $A_j$ 互不相交，故每档的误差只计一次。这里没有将各组的网格点数相乘。

## 3　不随其他组更新而丢失的增量

对一组的相邻两次更新 $s<t$，设前者更新后的全体剩余事件为 $K_{\rm old}$，后者更新前为 $K_{\rm pre}$。有 $K_{\rm pre}\subseteq K_{\rm old}$。对固定 $D=K_{\rm pre}$，写
$$
 a_i(v;D)=\Pr(D^c\mid |X_i|\ge z(v)),\qquad
 q_i(x;D)=\Pr(D^c\mid X_i=x).
$$
在后一次更新时，本组的 $J_{jg}$ 精确等于
$$
 \sum_{i\in g}w_i\int_s^t \partial_v a_i(v;D)\,dv,\qquad
 \partial_v a_i(v;D)=a_i(v;D)-q_i(z(v);D)\ge0.\tag{2}
$$
这是因为 $a_i(v;D)=\int_0^\infty e^{-u}q_i(z(v+u);D)\,du$，见 [379 第 2 节](../377-382/379-passage-gain.md)。并且 $a_i(v;D)\ge a_i(s;K_{\rm old})$ 对 $s\le v\le t$ 成立。因此，即使其他组在其间更新了任意多次，一个已经取得的条件概率下界仍可用于本组后面的区间。公式 (2) 只对固定 $D$ 积分。
