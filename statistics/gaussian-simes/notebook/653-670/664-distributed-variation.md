# 664　按一整个测度增加参数的二阶展开

2026-12-14。解析证明草稿，待独立复核。取 $A,c>0$ 和随机概率测度 $\nu$，$\mathbb E\nu$ 为均匀分布。记
$$
 R(t)=A\nu([0,t]),\quad B=\sup_{0<t\le1} R(t)/\sqrt t .
$$
假设给定的新增分布 $\eta$ 为随机概率测度，与 $\nu$ 一起独立于辅助运动，且满足
$$
 \mathbb E\eta={\rm Unif},\qquad
 \mathbb E[\eta\mid\nu]\le C\nu,\qquad
 \mathbb E\int_{(0,1]}\frac{e^{-B^2/16}}p\,d\eta(p)<\infty . \tag{1}
$$
中间条件是测度间的不等式，允许给定额外数据后 $\eta$ 本身并不被 $\nu$ 控制。对 [650](../650-652/650-one-point-increment.md) 的最小元，若给定公共变量 $Y$ 后的平均新增分布被 $C\nu$ 控制，且无条件边际均匀，则 (1) 自动成立。事实上 [641](../636-649/641-explicit-score.md) 给出支撑上共同的平均相关平方下界，故每个支撑方向与原表有共同的 [655 第 1 节](655-gaussian-boundary.md) 的 $\theta,\gamma>0$。将该篇式 (2) 中 $e^{-B^2/4}$ 换成 $e^{-B^2/16}$ 仅需放大常数。先对 $x\sim\mu$ 积分得 $\mathbb E\int p^{-1} e^{-B^2/16}\,d\nu(p)<\infty$，再用条件平均的支配即可。

## 1　结论

取 $\beta\to1$、$1/2\le\beta\le1$、$h\downarrow0$，允许 $\beta=1$。令 $Q_\beta(c)=\Psi(\beta A,c;\nu)$，$H_\beta=\beta A+c$。给定 $(\nu,\eta)$ 后独立抽 $P_1,P_2\sim\eta$。沿用 [650](../650-652/650-one-point-increment.md) 的记号，$N_\beta(\eta)$ 为原高度 $\beta A$ 下对位置 $P_1$ 的 $N$，对所有数据都取期望。即
$$
 N_\beta(\eta)=\mathbb E\left[\mathbf1_{D_\beta}
 \int_{m_\beta(P_1)}^{y_\beta}\lambda(s) k_\beta(y_\beta-s)\,ds\right].
$$
写 $N(\eta)=N_1(\eta)$，
$$
 \ell(\eta,\eta)=\mathbb E\int_{(0,1]}\eta([0,t])^2\,d\Lambda_\nu(t),
 \qquad \Lambda_\nu=\Lambda_{\nu,k_c}.
$$
$D_{12},L_{12}$ 用 [659 第 1 节](659-joint-variation.md) 的积分，对两个条件独立的位置和全部数据取期望，原高度为 $A$。则
$$
 \boxed{\begin{aligned}
 &\Psi\left(\beta A+h,c;\frac{\beta A\nu+h\eta}{\beta A+h}\right)\\
 &\quad= Q_\beta(c)+h\big(Q_\beta'(c)+Q_\beta(c)/c-N_\beta(\eta)\big)\\
 &\qquad + h^2\left(
 \tfrac12 Q_1''(c)+Q_1'(c)/c-H_1 N(\eta)
   +\ell(\eta,\eta)+\tfrac12(D_{12}-L_{12})\right)+o(h^2).
 \end{aligned}} \tag{2}
$$
特别注意一次项按实际的 $\beta$ 取值，没有把系数收敛直接替换成一阶精度的误差。

## 2　含指数的部分

用 [663](663-many-increments.md) 的 $F_\beta,L_\beta$，并在 $D_\beta^c$ 或 $s\ge y_\beta$ 上把相关积分项置零。由 [654](654-conditional-boundary.md) 及 (1)，对 $0<s\le1$ 一致有
$$
 s^{-1}\mathbb E[\mathbf1_{D_\beta}
          \mathbf1_{\{m_\beta(P_1)\le s\}}]\le C' .
$$
这里 $\sup_t \beta R(t)/\sqrt t=\beta B$。对任意固定正整数 $j$，
$$
 \frac1s\mathbb E[\mathbf1_{D_\beta} k_\beta(y_\beta-s) F_\beta(s)^j]
 \longrightarrow
 \mathbb E\int \eta([0,t])^j\,d\Lambda_\nu(t)
 \quad(\beta\to1,\ s\downarrow0). \tag{3}
$$
事实上给定数据和路径，幂次是 $j$ 个条件独立的位置均满足 $m_\beta(P_i)\le s$ 的概率。最大位置 $p=\max_i P_i$ 的条件分布给定 $\nu$ 后被 $jC\nu$ 控制，故可用 [661 式 (1)](661-moving-base.md)。可积支配用 $128\|k_c\|_\infty e^{-B^2/16}/P_1$ 即可。对 $\Lambda_\nu([p,1])$ 取期望给出 (3)。

于是将 $F_\beta(s)^j$ 换成 $F_\beta(s)g(F_\beta(s))$ 时，(3) 仍成立，右侧把幂函数换成 $u g(u)$，其中 $g$ 为 $[0,1]$ 上任意连续函数。用多项式一致逼近 $g$ 及上面的共同上界即可。计算 $(hN_\beta(\eta)-B_{\eta,h}^0)/h^2$ 时，令 $s=h^2 v$。所得积分恰是在 (3) 左边使用 $g(u)=1-e^{-u^2/(2v)}$，再乘 $dv/\sqrt{2\pi v}$。可用 $C'\|k_c\|_\infty\min(1,1/(2v))$ 乘该测度作支配。由于
$$
 \int_0^\infty(1-e^{-u^2/(2v)})\frac{dv}{\sqrt{2\pi v}}=u
 \qquad(0\le u\le1),
$$
得
$$
 B_{\eta,h}^0=hN_\beta(\eta)-h^2\ell(\eta,\eta)+o(h^2). \tag{4}
$$
又 $N_\beta(\eta)\to N(\eta)$，由 $m_\beta,y_\beta$ 的收敛和本节的 $C's$ 概率界控制零附近即可。

## 3　后续判定的误差

使用 [661](661-moving-base.md) 的共同缩放 $V_\beta=\beta^2 V$，置
$$
 W_\beta(s)=\mathbf1_{D_\beta}\mathbf1_{\{0<s<y_\beta\}}
              \lambda(s) F_\beta(s)L_\beta(s).
$$
由 [663 式 (2)](663-many-increments.md) 和 [662 第 3 节](662-joint-stability.md)，$W_\beta$ 在数据、路径和 $s\in(0,1)$ 的联合测度下积分趋于 $W_1$ 的积分。这里 (1) 给出所需的两类支配。$W_\beta$ 还依测度趋于 $W_1$。事实上在各条通过路径上，$m_\beta$ 一致趋于 $m$，故 $F_\beta(s)$ 在相应分布函数的连续点趋于 $F_1(s)$。另一方面，
$$
 L_\beta(s)=\int g(m_\beta(p)-s)\,d\eta(p),\qquad
 g(u)=\mathbf1_{\{0<u\le1\}}u^{-1/2}
$$
其中在非正数取零。$g$ 是实线上的可积函数，平移在 $L^1$ 中连续，可先切掉零附近再用连续函数逼近。因此 $L_\beta$ 关于 $s$ 在 $L^1$ 中收敛，且其范数至多为 2。路径指示量则用 [661 第 1 节](661-moving-base.md) 处理。在 $\lambda$ 有界的区间上得到所述依测度收敛，再令被删去的初始时间段长度趋零。

非负函数依测度收敛且积分收敛，故 $W_\beta\to W_1$ 在 $L^1$ 中成立。于是 [663 式 (3)](663-many-increments.md) 右端除以 $h^2$ 后趋零，因两个截断因子有界且依测度趋零。由 [662](662-joint-stability.md)，对应的 $D_{12},L_{12}$ 也收敛。最后用 [644 式 (1)](../636-649/644-insertion-mass.md) 的有界导数和 $D_\beta,y_\beta$ 收敛控制 $Q_\beta$ 关于 $c$ 的前两阶导数和三阶余项。代入 (4) 和 [663](663-many-increments.md) 的定义，得到 (2)。
