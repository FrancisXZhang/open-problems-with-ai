# 550　把三个方向的二阶导数之和控制在正数以上

2026-12-14。解析证明草稿，待独立复核。沿用 [548](548-three-sectors.md) 和 [549](549-angle-trace.md)，本篇处理 $a\ge a_0=0.065$。所有小数是有理数。所需常数由 [Arb 程序](../checks/check_angle_window.py) 的 sign 函数向外取整核验，见[结果](../results/angle-window-checks.txt)。

## 1　要证明的逐项界

记
$$
 s=\sin\theta_-,\quad S=\sin\theta_+,\quad c=\cos\theta_+,\quad c'=\cos\theta_-,
 \quad L=c/S,\quad U_0=c'/s,
$$
$$
 h_-=\tan(\theta_-/2),\quad h_+=\tan(\theta_+/2),\quad
 \lambda=2c/S^2,\quad K=2h_+/(1-n^2),
 \quad n=\sin(\pi/30)/\cos(\theta_+/2).
$$
其中 $\theta_-=54^\circ,\ \theta_+=66^\circ$。固定最小投影 $i$，简写 $b=b_i,\nu=\nu_i,\ h=\tan(C/2)$。在普通点将证
$$
 2T_i^*\ge 0.4\min(ab,0.1)-1.47\nu^2. \tag{1}
$$
反复使用
$$
 L(1-e^{-\lambda y})\ge0.4\min(y,0.1)\qquad (y\ge0), \tag{2}
$$
因为左侧递增且凹，在 $0.1$ 处大于 $0.041$。

## 2　有一侧使用单项门槛，或中心落在积分区间外

先控制第 549 篇表中的相接项。当 $-a<d<a$，由二次函数配方
$$
 J_d\ge -J_* L_b f_B(d),\qquad
 J_*=\frac{1/(4c)-c}{s}<0.258.
$$
若 $C\le60^\circ$ 则 $c_C\ge1/2$，接点项非负。$f_B(x)$ 在 $x\ge x_0$ 递减，因为在 $x_0$ 时密度自变量为 $hb>0$。

**中心在外。** 取有贡献的一侧，$x_0<-a$。若 $d>a$，全段是 $Q$，表给出
$$
 2T_i^*=2 L_b f_B(-a)\cot B\left(1-e^{-2abc_B/s_B^2}\right).
$$
此时 $0<(-a+c_B b)/s_B\le b\cot B<b$，故 $2L_b f_B(-a)\ge1$。由 (2) 得 (1)。若 $d<-a$，全段是 $U$，同式改用 $u,A,f_A(a)$，因为 $0<a<c_Au$ 时 $|a-c_Au|/s_A<u$。这里 $a<|\nu|b\le nb<c_Au$。若 $-a<d<a$，把相接项与 $Q$ 下端合计，得 $2T_i^*\ge L-J_*>0.04$，其余保留的项非负。

**中心在内，至少一个接点也在内。** 令 $D_b=2L_b B_0=\exp((1-h^2)b^2/2)\ge1$。在有接点的一侧，下端与接点合计至少为 $(h-J_*)D_b/2$。另一侧若也有接点，同样估计即足够，因为 $2(h_--J_*)>0.04$。若另一侧止于固定端，则其贡献至少为 $(h-U_0)D_b/2$。当 $C>60^\circ$ 用 $2/\sqrt3-J_*-U_0>0.04$，当 $C\le60^\circ$ 用 $2h_--U_0>0.04$ 以及接点项非负。各情形都有 $2T_i^*>0.04$。

## 3　中心在内，两侧都没有接点

这时两侧都在 $\pm a$ 截断。用 $x_0=\nu b$，记
$$
 \Delta_B=\frac{hb(a-x_0)}{s_B}+\frac{(a-x_0)^2}{2s_B^2},\qquad
 \Delta_A=\frac{hb(a+x_0)}{s_A}+\frac{(a+x_0)^2}{2s_A^2}.
$$
由第 549 篇的表和 $2h=(\cot A+\cot B)(1-\nu^2)$ 得
$$
 \begin{aligned}
 2T_i^*&=D_b\,P,\\
 P&=\cot A(1-e^{-\Delta_A})+\cot B(1-e^{-\Delta_B})
                  -(\cot A+\cot B)\nu^2\\
 &\ge L(1-e^{-2hab/S})-\frac{2h}{1-\nu^2}\nu^2 .
 \end{aligned} \tag{3}
$$
三角恒等式来自 $2s_As_B=\cos(A-B)+\cos C$ 及第 548 篇的 $\nu$。下界用 $\Delta_A+\Delta_B\ge2hab/S$ 和 $(1-e^{-x})+(1-e^{-y})\ge 1-e^{-x-y}$ 对非负 $x,y$ 成立。

若 $P\ge0$，去掉因子 $D_b$ 即得 (1)，因为 $2h_-/S>\lambda$ 且 $K<1.47$。若 $P<0$，必须先限制 $D_b$。令
$$
 X=\frac{K n^2}{L}<1,\qquad
 y=\frac{2h\nu^2}{L(1-\nu^2)}\le X .
$$
由 (3)，$1-e^{-2hab/S}<y$，故 $2hab/S<-\log(1-y)\le y/(1-X)$。从而
$$
 b<b_*=\frac{S n^2}{a_0 L(1-n^2)(1-X)}<0.53,\qquad
 D_b K\le e^{(1-h_-^2)b_*^2/2}K<1.47 .
$$
(3) 中正项乘 $D_b\ge1$，负项系数受上式控制。再用 (2)，得到 (1)。

## 4　合计与最大值

记三间隔对 $\pi/3$ 的偏差为 $q_1,q_2,q_3$，用弧度计。它们和为零且绝对值至多 $\epsilon=\pi/30$，故 $\sum_i q_i^2\le2\epsilon^2$，因为正偏差之和与负偏差绝对值之和都至多为 $\epsilon$。于是
$$
 \sum_i\nu_i^2\le\frac{\sum_{j<k}(q_j-q_k)^2}{4\cos^2(\theta_+/2)}
 \le\frac{3\epsilon^2}{2\cos^2(\theta_+/2)}<0.024 .
$$
$z_t$ 递减且凸，因为 $z_t''=z_t/g(z_t)^2$。由 $\sum_i(\alpha-t_i)=2\alpha$，
$$
 \sum_i\min(ab_i,0.1)\ge\min(3a_0 z_{2G(a_0)/3},0.1)>0.093 .
$$
合计 (1) 和第 549 篇式 (3) 得
$$
 \mathcal L F>0.4\cdot0.093-1.47\cdot0.024=0.00192 .
$$

取 $M=F+(0.00095/\alpha)t_1t_2t_3$。由于 $\mathcal L(t_1t_2t_3)=-2\alpha$，普通点上有 $\mathcal L M>0$。$F$ 在闭三角形上连续，因为边际 p 值命中任何固定门槛的概率为零。在边界删去零质量后至多两项。两项质量 $s_1+s_2=\alpha$ 时，写 $J(x,y)=\Pr(p_1\le x,p_2\le y)$，则
$$
 \alpha-F=J(s_1,\alpha)+J(\alpha,s_2)-J(\alpha,\alpha)\ge0 .
$$
给定第一项绝对投影 $x$，第二项超过绝对门槛 $a$ 的概率随 $x$ 不减，这由均值为 $|\rho|x$、方差为 $1-\rho^2$ 的正态双尾求导得到。因此 $J(s_1,\alpha)\ge(s_1/\alpha)J(\alpha,\alpha)$，另一项同理。单项等号。

若 $M$ 在某内部点大于 $\alpha$，减去任意充分小的线性函数后仍有内部最大点。用两个质量作坐标，第 549 篇给出的局部 Lipschitz 梯度把内部例外零测集映为零测集。这由可数个紧小块上 Lipschitz 映射保零测直接得到。选取像外的充分小斜率，一阶条件保证最大点为普通点，那里三个方向的二阶导数均应非正，矛盾。故 $M\le\alpha$，得到第 548 篇式 (1) 的第一行。
