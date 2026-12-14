# 652　已有单位原子时，单点增加的二阶系数

2026-12-14。解析证明草稿，待独立复核。用 [650](650-one-point-increment.md) 的记号。假设 $P$ 是原表已有的一个跳点，$a=A\nu(\{P\})>0$ 为确定常数。典型例子是 $P=P_u$，$u$ 为 $\mu$ 的单位原子，此时 $a=A\mu(\{u,-u\})$。记
$$
 Q_a(h,c)=Q_P^+(h,c),\qquad N=N_P .
$$
这里 $h$ 只改变这个跳点的高度，其他参数不变。允许负的 $h>-a$，仍以增量后的总高度归一化。空余参数用 $c$ 表示。

## 1　余量在零处的密度

给定数据，用 [648 第 1 节](../636-649/648-atom-coefficient.md) 的 $W(t)$ 表示删去该原子后的累计时间。仍记
$$
 D_-=\{W(t)<t,\ 0<t<P\},\qquad z=\min_{P\le t\le1}(t-W(t)),\qquad
 y_0=1-W(1).
$$
则 [651 第 4 节](651-mass-boundary.md) 的极限存在且有限，并有
$$
 \boxed{\quad
 \ell_P=\lim_{h\downarrow0}\frac{R_P(h)}h
 =\mathbb E[\mathbf1_{D_-}\mathbf1_{\{z>0\}} f_a(z)\, k_c(y_0-z)] .
 \quad} \tag{1}
$$
证明。在 $D_-$ 且 $z>0$ 时，令 $v$ 为该原子的时间，$D$ 等价于 $v<z$，且 $m(P)=z-v$。给定数据和剩余过程，积分后得到
$$
 \frac1s\int_{(z-s)_+}^z f_a(v)k_c(y_0-v-s)\,dv .
$$
该式有共同上界 $\|f_a\|_\infty\|k_c\|_\infty$，且趋于 $f_a(z)k_c(y_0-z)$。在非正自变量上延拓为零的 $k_c$ 连续，即使 $z=y_0$ 也适用。其余情形贡献为零。支配收敛再用 [651 第 4 节](651-mass-boundary.md) 即得 (1)。

注意 [648 式 (4)](../636-649/648-atom-coefficient.md) 中还要求 $D_+$，即最小剩余位置严格出现在 $P$。在此事件上 $z=P-W(P)$。所以
$$
 \ell_P\ge \frac{\sqrt{2\pi}}4\mathbb E C_\nu(P) .
$$
若之后的某个时刻先决定了整体最小余量，它也可能贡献到 (1)。这里不要求 (1) 与这个下界相等。

## 2　用另一个二阶导数复核

直接按 $v$ 积分，
$$
 Q_a(h,c)= e^{Hh+h^2/2}\,
 \mathbb E\left[\mathbf1_{D_-}\mathbf1_{\{z>0\}}
     \int_0^z f_{a+h}(v) k_c(y_0-v)\,dv\right].
$$
在 $h=0,c>0$ 的邻域可对两变量任意有限次求导，因为两个高度保持严格为正，积分中负指数控制两端。由 [650 式 (3)](650-one-point-increment.md) 和 (1)，
$$
 \boxed{\quad
 \tfrac12\,\partial_{hh}Q_a(0,c)
  =\tfrac12 Q''(c)+Q'(c)/c-H N+\ell_P .
 \quad} \tag{2}
$$

还可直接核对边界项的符号。将 $Q_a$ 乘 $c\,e^{-(A+h+c)^2/2}/\sqrt{2\pi}$，余下积分的被积函数为 $f_{a+h}(v) f_c(y_0-v)$。由显式密度有 $\partial_b^2 f_b(v)=2\partial_v f_b(v)$。所以对乘积后的函数应用 $\partial_{hh}-\partial_{cc}$，结果为
$$
 2\mathbb E[\mathbf1_{D_-}\mathbf1_{\{z>0\}} f_{a+h}(z) f_c(y_0-z)] .
$$
下端为零，上端为正号。令 $h=0$，展开乘积求导并用 $\partial_h Q_a(0,c)=-J(P)=Q'(c)+Q(c)/c-N$，即得 (2)。

若整表只有这个原子且 $P$ 均匀，$a=A$、$W=0$、$z=P$。此时
$$
 \ell_P=\int_0^1 f_A(v)k_c(1-v)\,dv=H/c
$$
由卷积得到。此时 $Q_a(h,c)=1$，$N=1/c$，(2) 的两项 $-HN$ 和 $\ell_P$ 正好抵消。直接删去 $\ell_P$ 会在这个最简单的取等例中断言错误的负曲率。

## 3　最小元上的条件

对于 [650 第 2 节](650-one-point-increment.md) 的全局斜率最小元，若有单位原子，函数
$Q_a(h,c+d)+\kappa(A+h)$ 在 $(h,d)=(0,0)$ 附近有局部最小值。令 $N'$ 为固定原参数测度和该试探项时 $N$ 对 $c$ 的导数。由 (1)、(2) 及一阶公式，必有
$$
 \begin{pmatrix}
 Q''(c)-2H N+2\ell_P & Q''(c)-b/c^2-N'\\
 Q''(c)-b/c^2-N' & Q''(c)
 \end{pmatrix}\succeq0,\qquad N=b/c+\kappa .
$$
这里用 $Q'(c)=0$。导数 $N'$ 的存在也可由 [650 式 (1)](650-one-point-increment.md) 及 $\partial_h Q_a=-J(P)$ 在 $h=0$ 的恒等式得到。该矩阵限制只针对已有单位原子。若原表中没有这个跳点，负的 $h$ 没有同样的定义，不能沿此论证直接要求双侧极小。

## 4　有限核验

[程序](../checks/audit_atom_increment.py)用有理数在 3,900 组参数上核对了 (2) 展开后的被积函数与时间导数恒等式，另用非空子集枚举核对 67,680 次原子质量的区间判定。其中有 110 张原表的最小剩余量严格出现在该原子之后，另有 342 张原表在原子位置有并列，两类可重叠。见[记录](../results/atom-increment-audit.txt)。这些计算没有验证极限交换或一般最小元的形状。
