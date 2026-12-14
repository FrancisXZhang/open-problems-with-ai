# 453　先在原样本中去掉移动代价大的项

2026-12-14。解析推导，待独立复核。用 [450](450-simultaneous-pairs.md) 到 [452](452-uniform-scores.md) 的全部记号。写
$$
 \epsilon=P^{-1/8},\quad\eta=\epsilon^2,\quad
 k=(1-5\epsilon)h,\quad l=(1-4\epsilon)h,\quad
 l_0=(1-3\epsilon-2\eta)h .
$$
令 $D_0$ 是包含于 $\{C_{I,a}<k\}$ 的中心对称开凸集，其中 $I=J\cup R$。以下用 $C_1,C_2,\ldots$ 作常数。记 $S_B(t)=\sum_{i\in B}Q_i(t)$，这里 $B$ 可取 $I,J,R$。

## 1　按得分选择下标

固定网格点 $t$ 及实际样本 $Y\in D_0\cap\Omega_a$。定义
$$
 L_i(t,Y)=\sum_{j\in R:r_{ij}>\rho}Q_j(t,Y),\qquad
 J'(t,Y)=\{i\in J:L_i(t,Y)\le a^{-9p}\}.
$$
由 450 式 (2)，
$$
 \sum_{i\in J\setminus J'(t,Y)}Q_i(t,Y)
 \le a^{9p}\sum_{i\in J} Q_i(t,Y)L_i(t,Y)\le a^{-11p} .\tag{1}
$$
保留集合随时间、样本而变。它仅在一次分配中使用，不进入以后的凸集限制。

由 452 式 (1) 及 $C_{R,a}<k$，在充分大 $P$ 时
$$
 l_0-S_R(t,Y)\ge \epsilon h .\tag{2}
$$
当 $S_I(t,Y)\ge(1-3\epsilon-\eta)h$，(1) 给出
$$
 \sum_{i\in J'(t,Y)}Q_i(t,Y)\ge l_0-S_R(t,Y) .\tag{3}
$$
因为 $a^{-11p}\le\eta h$。整个过程使用同一档真实输入上的两批软门槛得分。

## 2　沿一个保留下标移动

取 $i\in J'(t,Y)$，按 $Z_i$ 翻正后 $Y=Y_x=V+x a_i$。令 $Y_r=V+r a_i$，其中 $|r-x|\le C_1 L/\sqrt a$。在 $Y_r\in D_0\cap\Omega_a$ 时，
$$
 \boxed{\qquad
 l_0-S_R(t,Y_x)\ge l-C_{R,a}(Y_r)\ge\epsilon h .
 \qquad}\tag{4}
$$
为证此式，只对 $r_{ij}\le\rho$ 的邻项使用
$$
 \left|\log\frac{Q_j(t,Y_x)}{Q_j(t,Y_r)}\right|
 \le \frac{R(z(t))}{\eta} r_{ij}|x-r|
 \le C_2 L\rho/\eta\le C_3\eta .
$$
第一步用绝对值和正部的 Lipschitz 性，最后由 $L\rho=a^{-\gamma/4}$。其余邻项在原位置的总得分至多 $a^{-9p}$，这是选择 $J'$ 的条件。于是由 452 式 (1)，
$$
 S_R(t,Y_x)\le a^{-9p}+e^{C_3\eta}S_R(t,Y_r)
       \le C_{R,a}(Y_r)+C_4\eta h .
$$
由 $l_0-l=(\epsilon-2\eta)h$ 和 $l-k=\epsilon h$ 得到 (4)。这里没有对移到 $Y_r$ 后的邻项总质量作同样假设。

## 3　对首次达到某个高度的记录使用此式

与 [431 第 2 节](../428-438/431-last-window.md) 相同，$u$ 独立均匀分布于 $[(1-3\epsilon)h,(1-2\epsilon)h]$，早期所有段都用同一个 $u$。本段的得分改为全部 $S_I(t_n)$，网格 $t_n$ 递增。令
$$
 A_*=\{\max_n S_I(t_n)\ge u\},\quad
 P_n=\min\{\eta h,(S_I(t_n)-u+\eta h)_+\},\qquad
 a_n=(P_n-\max_{m<n}P_m)_+/(\eta h).
$$
空最大值取零。$A_*$ 上 $\sum_n a_n=1$，有贡献的档位满足 (3) 的条件。因此在 $D_0\cap\Omega_a$ 上
$$
 \mathbf1_{A_*}\le
 \sum_{i\in J}\sum_n
 \frac{a_n(Y)Q_i(t_n,Y)\mathbf1_{\{i\in J'(t_n,Y)\}}}
      {l_0-S_R(t_n,Y)} .\tag{5}
$$
分母由 (2) 控制。与 431 相比，记录的定义始终用完整的 $S_I$，只在右边决定由哪些项承担该次得分。这样不会因集合 $J'$ 的跳变而产生新的记录下降量。
