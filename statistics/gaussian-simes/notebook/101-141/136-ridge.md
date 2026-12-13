# 136　加极小独立噪声的误差，以及少数极小特征值的处理

2026-12-13。证明草稿。为了把 [135](135-flat-kernel.md) 的投影条件放宽，先给出可单独使用的接受概率连续性估计。$\delta=1-\alpha$。本篇不要求原高斯分布有密度。

## 1　所有水平上的连续性

固定 $\eta>0$，设 $R$ 为任意 $m$ 维半正定相关阵，$|R_{ij}|\le1-\eta$ 对 $i\ne j$ 成立。令 $0<u<1$，$R_u=(1-u)R+u I$。则
$$
\boxed{\quad
|F_R(\alpha)-F_{R_u}(\alpha)|\le C_\eta\,\delta m^3\sqrt u .
\quad}\tag{1}
$$
同一估计也适用于其他对称事件，只要该事件是绝对值的这些门槛所划网格单元的并，且要求至少一项 $p_i>\alpha$。对 $F$ 本身我们用其补集，即接受事件。

**一个坐标的比较。** 若 $V,V'$ 为耦合的一维高斯，边际标准差均有固定正下界，且 $E(V-V')^2\le C u$，那么任意实门槛 $d$ 上的穿越概率至多 $C'\sqrt u$。这里耦合要求联合高斯。验证如下。令 $H=V'-V$。当 $u$ 充分小时，对 $s\in[0,1]$ 有 $\operatorname{sd}(V+sH)\ge \operatorname{sd}(V)-\sqrt{E H^2}\ge c'>0$。若 $f$ 是从 0 单调上升到 1 的光滑函数，
$$
E|f(V')-f(V)|\le\int_0^1 E[|H| f'(V+sH)]\,ds\le C'\sqrt u .
$$
最后一步中写 $W=V+sH$，条件均值由高斯回归给出，条件方差不超过 $\operatorname{Var}(H)$，因此
$$
E(|H|\mid W=x)\le C\sqrt u\,(1+|x-E W|/\operatorname{sd}(W)).
$$
乘 $W$ 的密度后对 $x$ 一致至多 $C'\sqrt u$，再用 $\int f'=1$。取光滑逼近半轴指示并用有界收敛即可。较大的 $u$ 直接放大常数。绝对值的一个门槛最多用两个实门槛。

当 $\alpha<1/2$，直接用 $Z'=\sqrt{1-u} Z+\sqrt u\,N$，其中 $N$ 是独立标准高斯向量。对每个位置和每个门槛用上述估计，事件概率差至多 $C m^2\sqrt u$，满足 (1)。

当 $\alpha\ge1/2$，将接受事件按首个 $p_i>\alpha$ 的标签 $i$ 分割。两个模型的第 $i$ 项边际相同，先在原始标准正态坐标上固定 $Z_i=Z'_i=x$，只需 $|x|<\Phi^{-1}(1-\alpha/2)\le1$。写 $r=R_{-i,i}$，取互相独立的
$$
Y\sim N(0,R_{-i,-i}-rr^\top),\qquad \xi\sim N(0,1),\qquad N\sim N(0,I_{m-1}) .
$$
即使 $Y$ 退化也可用。两种条件分布可按如下方式耦合，
$$
Z_{-i}=r x+Y,\qquad
Z'_{-i}=(1-u)r x+\sqrt{1-u}\,Y+
 \sqrt{u(1-u)}\,r\xi+\sqrt u\,N .
$$
右边第二个协方差为 $(1-u)R_{-i,-i}+uI-(1-u)^2 rr^\top$，正是 $R_u$ 的条件协方差。每个边际方差至少 $1-(1-\eta)^2$，每个差的二阶矩至多 $C u$。计算本档是否接受以及更早标签是否已经超过 $\alpha$，只需其余坐标的 $m$ 个绝对值门槛。固定 $x$ 后概率差至多 $C_\eta m^2\sqrt u$。对 $x$ 积分的质量恰为 $\delta$，再按 $m$ 个可能的首标签相加即得 (1)。条件化后重新耦合是允许的，因为每档只用各自的概率差。

另记 $D_2(R)$ 为 [134](134-singular-small.md) 中二元项之和。对每对各自应用 (1)，有
$$
|D_2(R)-D_2(R_u)|\le C_\eta\delta m^5\sqrt u.\tag{2}
$$
以上未追求 $m$ 的最佳幂。

## 2　仅在证明小相关误差时使用微扰

现在固定 $\ell,L,h$ 如 135，设 $\ell(I-P)\preceq R\preceq L I$，$P$ 为秩不超过 $h$ 的正交投影。令 $\omega_m=\max_i P_{ii}$，沿序列假设
$$
\omega_m\log m\ \longrightarrow\ 0 .
\tag{3}
$$
取 $u=m^{-24}$，$\widetilde R=R_u$。仍有 $\widetilde R\succeq\ell(I-P)+uP$，且 $\widetilde R\preceq L I$。在 $\|R-I\|_{\rm op}>1/2$ 时，
$$
\widetilde\mu=(1-u)^2\mu,\qquad \mu\ge 1/(8m),\qquad
\widetilde\mu\ge1/(16m)
$$
对充分大 $m$ 成立。二阶主子阵有一致谱下界 $\ell/2$，因为 $\omega_m\to0$。因此 (1)、(2) 给出的总误差为 $O_\ell(\delta m^{-7})$。若对 $\widetilde R$ 得到 [134 式 (1)](134-singular-small.md) 的估计，在缩小 $\lambda_0\le1$ 后就可直接传回 $R$。

## 3　对 $\widetilde R$ 的条件分解

[133 第 1 节](133-singular-centering.md) 的分解在 (3) 下对 $\widetilde R$ 仍成立，右侧的 $\mu$ 沿用原阵。令 $U$ 为 $P$ 像空间的标准正交基阵，$P=UU^\top$。沿用 [131](131-projected-noise.md) 的规范化，$S=(\widetilde R-c(I-P))/a$，先除以 $s_i$ 得到标准化矩阵 $S_0$，再截谱到 $5/4$ 得 $S_1$。有
$$
\|S_0-I\|_F^2+\operatorname{tr}(S_0-S_1)+\|S_1-I\|_F^2
\le C(m\mu+h)\le C' m\mu .
$$
实际只需控制非对角元素，因为 $S_0$ 对角为 1，非对角按比例缩小，且 $\|P\|_F^2\le h$。

若 $m\mu\ge\log m$，则 $-\log\det S_1\le C m\mu$。理由是 $S\succeq(c/a)(I-P)+(u/a)P$，标准化矩阵相应的对角缩放因子有固定正下界。故 $S_1$ 最小特征值至少 $c' u$，且除至多 $h$ 个以外，特征值至少为固定的 $c'>0$。后一条可在对角缩放后落入 $\ker P$ 的那个余维至多 $h$ 的子空间上检查二次型，再用极小极大原理。对正常特征值使用 $-\log x\le1-x+C'(1-x)^2$，对其余至多 $h$ 个多付 $C'h\log m$，最终由上式吸收。按 133 的规则逐行选取，因末尾未选行继续作 Gram 正交化时每个平方长度至多为 1，选入行数至多 $C m\mu$。

若 $m\mu<\log m$，先只考察大小不超过 $\lfloor K\log m\rfloor$ 的主子阵，$K$ 为任意预先固定的常数。由于 $K(\log m)\omega_m\to0$，这些子阵对应的 $P$ 主子阵迹最终都不超过 $1/2$。故 $S_1$ 的相应主子阵有与 $K$ 无关的统一谱下界。沿用 133 的小主子阵行列式估计，只要所选行数 $p\le\lfloor K\log m\rfloor$ 就有 $p\le C m\mu$，$C$ 独立于 $K$。先把 $K$ 固定得比 $2C+2$ 大，再取 $m$ 充分大，排除达到这么多步的可能。由此同样得到 $O(m\mu)$ 行。

余下投影、补独立虚位及迹估计沿用 133 第 1 节。关键在于对 $\mu$ 最小的那一段不支付 $\log m$ 的损失。只有 (3) 而不假设 $mP_{ii}$ 一致有界时，该篇其余步骤的变化另见 [137](137-weaker-projection.md)。
