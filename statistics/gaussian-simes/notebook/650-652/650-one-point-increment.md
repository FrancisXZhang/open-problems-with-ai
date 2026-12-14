# 650　单点增量的精确公式与最小元的斜率取等

2026-12-14。解析证明草稿，待独立复核。固定 $A,c>0$、$H=A+c$，$\nu$ 的期望测度均匀，$P$ 为与它任意耦合的均匀 p 值。用 [644](../636-649/644-insertion-mass.md) 中零漂移到达时间的 $D,y,m$。条件于数据，辅助运动仍然独立。记
$$
 Q(c)=\Psi(A,c;\nu),\quad
 Q_P^+(h,d)=\Psi\left(A+h,d;\frac{A\nu+h\delta_P}{A+h}\right)
 \quad(h>0,\ d>0).
$$
每次计算均对数据和辅助随机性全部取期望。以下 $k_c(z)=e^{H^2/2}z^{-3/2}e^{-c^2/(2z)}$ 对 $z\le0$ 置零。定义 $(s,z)$ 上的非负测度
$$
 \int F\,d\omega_P=
 \mathbb E\!\left[\mathbf1_D\int_{m(P)}^y
 F(s,y-s)\frac{k_c(y-s)}{\sqrt{2\pi}\,s^{3/2}}\,ds\right]
 \qquad(F\ge0).
$$
区间端点可忽略。记 $N_P=\omega_P(1)$ 表示总质量。由 [644 式 (3)](../636-649/644-insertion-mass.md)，这是有限量，且 $\int z^{-k}d\omega_P<\infty$ 对每个 $k\ge0$ 都成立，因为 $z^{-k}k_c(z)$ 有界。由 [645](../636-649/645-split-density.md) 与 [646](../636-649/646-density-moment.md)，
$$
 N_P=\mathbb E\int_P^1 K_\nu(t)\,dt
     = Q'(c)+Q(c)/c+J(P) . \tag{1}
$$

## 1　保持空余参数不变

有精确等式
$$
 \boxed{\quad Q_P^+(h,c)=(1+h/c)Q(c+h)
     -h e^{Hh+h^2/2}\int e^{-h^2/(2s)}\,d\omega_P .\quad} \tag{2}
$$
事实上，把新增的高度 $h$ 变成独立时间 $s$，用 [644 式 (2)](../636-649/644-insertion-mass.md) 的独立增量论证，此次不用缩小原障碍。总高度变为 $H+h$，换密度权重变为 $e^{Hh+h^2/2}k_c(y-s)$。在 $D$ 上保留 $s<m(P)$。删掉该限制的全积分由 [646 第 3 节](../636-649/646-density-moment.md) 的卷积得到 $(1+h/c)Q(c+h)$，再减去 $s\ge m(P)$ 的部分，即为 (2)。

特别地
$$
 \lim_{h\downarrow0}\frac{Q_P^+(h,c)-Q(c)}h=-J(P).
$$
若进一步定义
$$
 R_P(h)=\int(1-e^{-h^2/(2s)})\,d\omega_P ,
$$
则 $0\le R_P(h)\le C_{A,c} h^{1/3}$ 对 $0<h\le1$ 成立。这是将 [644 式 (3)](../636-649/644-insertion-mass.md) 代入后对
$C s^{-5/6}\min(1,h^2/s)$ 在 $h^2$ 处分段积分。故 (2) 给出
$$
 Q_P^+(h,c)=Q(c)-hJ(P)+h R_P(h)+
 h^2\left(\tfrac12 Q''(c)+Q'(c)/c-H N_P\right)+o(h^2). \tag{3}
$$
这里 $Q$ 的可微性由 [644 式 (1)](../636-649/644-insertion-mass.md) 在紧正区间上的有界导数得到。不能因 $e^{-h^2/(2s)}$ 在每个固定 $s>0$ 处的导数为零，就把 $hR_P(h)$ 忽略到 $o(h^2)$。

## 2　使全局斜率取等

假设存在一般双侧高斯 Simes 的某个有限严格反例。由 [622](../615-629/622-critical-minimum.md)，存在 $A_0>0$ 有 $b(A_0)<1$。令 $\kappa=(1-b(A_0))/(2A_0)$。这次在整个 $[0,\infty)$ 上最小化 $b(A)+\kappa A$。因为 $b\ge0$，目标在无穷远趋于无穷，且由 [634 第 1 节](../630-635/634-active-directions.md) 的下半连续性论证，最小值存在。其值小于 1，故 $A>0$，$b=b(A)<1$。由 [625](../615-629/625-endpoint-exclusion.md) 可取空余参数 $c>0$ 和高斯测度 $\mu$ 达到 $b$。如 [634](../630-635/634-active-directions.md)，有 $J(x)\le M$，在弱支撑上取等且 $M\ge\kappa$。

对任意试探向量 $x$，令 $P=P_x$。由 [626 第 3 节](../615-629/626-bridge-recursion.md)，在扩展一个公共坐标后，$Q_P^+(h,d)$ 仍是一个合法高斯模型，对任意 $d>0$ 有
$$
 Q_P^+(h,d)\ge b-\kappa h .
$$
取 $d=c$，用 (2) 的右导数即得 $J(x)\le\kappa$。从而所选的最小元满足
$$
 \boxed{\qquad M=\kappa,\qquad N_{P_x}=b/c+\kappa
       \quad(x\in\operatorname{supp}\mu).\qquad} \tag{4}
$$
这里用了 $Q'(c)=0$。全局最小化是必要的一个选择步骤。只在预先截断的区间上取最小，右端点不一定允许增加 $A$。

[下一篇](651-mass-boundary.md)从原表非常接近拒绝的事件得到对 (3) 中剩余项的严格正下界。
