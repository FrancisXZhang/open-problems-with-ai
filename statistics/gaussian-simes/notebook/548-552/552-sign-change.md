# 552　为什么不能直接把等角情形的二阶导数符号推广到所有水平

2026-12-14。解析证明草稿及区间核验，待独立复核。本文的负号针对 [549](549-angle-trace.md) 的算子，所有例子都满足 Simes 不等式。

## 1　任意靠近等角配置的失效族

任取 $0<\delta\le\pi/30$。第 1 条线与第 2、3 条线各相隔 $A=\pi/3-\delta/2$，其余间隔是 $B=\pi/3+\delta$。令
$$
 a\downarrow0,\qquad \alpha=G(a),\qquad
 t_1=\alpha-2a,\quad t_2=t_3=a .
$$
对一切充分小的 $a$，三项质量严格为正。记 $\nu=(\sin B-\sin A)/\sin A>0$。则
$$
 \boxed{\quad\lim_{a\downarrow0}\mathcal L F
     =-2(\cot A+\cot B)\nu^2<0 .\quad} \tag{1}
$$
$\mathcal L$ 在每个给定的 $\alpha$ 下对质量求导，求导后才沿上述参数族取极限。

**最小投影为第 1 项。** 两侧对称，$x_0=0$。$b_1=z_{2a}\to\infty$。单项门槛 $u=z_a$ 与 $b_1$ 满足 $u-b_1\ge a/g(b_1)$，故两侧 $d/a\to\infty$。由 [550](550-angle-sign.md) 式 (3)，记 $h=\tan(B/2)$，有
$$
 2T_1^*=2\cot A\,e^{(1-h^2)b_1^2/2}
     \left[1-\exp\left(-\frac{hb_1 a}{\sin A}
                           -\frac{a^2}{2\sin^2 A}\right)\right]\to0 .
$$
这是因为 $1-e^{-x}\le x$ 且 $2a=G(b_1)\le g(b_1)/b_1$，剩余指数因子至多为常数乘 $e^{-h^2 b_1^2/2}$。

**最小投影为第 2 或 3 项。** 令 $j=1$。有 $b=z_{\alpha-a}$，由 $H(b)=H(a)+a$ 得 $b/a\to1+1/g(0)$。于是 $0<x_0=\nu b<a$ 对充分小的 $a$ 成立，因为第 548 篇的 $n(1+1/g(0))<1$。朝向第 1 项的接点满足
$$
 d=x_0+\frac{\sin B}{\sin A}(z_{\alpha-2a}-b)
 \ge x_0+\frac{\sin B}{\sin A}\frac{a}{g(0)}>a .
$$
另一侧单项门槛 $z_a$ 趋于无穷，接点也超出积分区间。故第 550 篇式 (3) 仍适用，此时 $D_b\to1,\ \Delta_A,\Delta_B\to0$。两个最小投影各贡献 $-(\cot A+\cot B)\nu^2$ 的极限。合计得 (1)。

这说明即使在任意小的非零角度邻域，也不能只用 $\mathcal L F\ge0$ 处理任意水平与质量。[551](551-high-angles.md) 的接受概率证明避开了这一限制。

## 2　区间积分与二阶公式交叉核验

[程序](../checks/check_angle_integrals.py) 取 256 位 Arb 和 acb，在 [548](548-three-sectors.md) 式 (2) 中直接枚举六条仿射直线的全部非平行交点，在相邻切点之间按严格次序选择整函数积分。这样求接受概率的过程无需第 549 篇的端点表。另一路按端点表算 $\mathcal L F$，并核对删去的端点总和。

对每个算例再以 $h_0=10^{-12}\min_i t_i$ 计算
$$
 \sum_{i<j}\frac{F(t+h_0(e_i-e_j))-2F(t)+F(t-h_0(e_i-e_j))}{h_0^2}.
$$
八组中该值与表给出的二阶导数和之差的绝对值都小于 $10^{-16}$。这些是有限步长的复算，不是一般导数公式的证明。

[记录](../results/angle-integral-checks.txt) 中另一个不对称例子取三个连续间隔 $56^\circ,66^\circ,58^\circ$ 和 $a=10^{-8},\ t_2=t_3=a$。结果为
$$
 -0.016626<\mathcal L F<-0.016625,\qquad
 1.979\cdot10^{-16}<\alpha-F<1.980\cdot10^{-16}.
$$
这两个符号可以同时出现。第 548 篇的余量来自解析估计，未用算例排除其他参数。
