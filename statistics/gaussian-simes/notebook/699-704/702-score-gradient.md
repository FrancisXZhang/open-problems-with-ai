# 702　对方向分数求导等于与整份模型的平移导数配对

2026-12-15。解析证明草稿待独立复核。续 [701](701-mean-shift.md)，继续假定球面质量为零。取 $L_\xi,B_\xi$ 如 [699 式 (1)](699-positive-derivative.md)，$J$ 如 [645 式 (2)](../636-649/645-split-density.md)。对 $0<\|x\|<1$ 和单位向量 $a$，
$$
 \boxed{\quad DJ(x)[a]=-\mathbb E B_\xi(M_a,U_x)
       =-A\int \langle a,w\rangle\,C(x,w)\,d\mu(w),\qquad
 C(x,w)=\mathbb E B_\xi(U_x,U_w).
 \quad} \tag{1}
$$
这里前三个测度都用同一组公共正态，$C$ 对称。注意 $B_\xi$ 对总质量为零的测度等于原二次型极化的两倍，没有再乘 2。

## 1　分数与公共正态平移

由 $J$ 的密度公式和 $L_\xi$ 的定义，$J(x)=-\mathbb E L_\xi(R_x-T)$，$T$ 是均匀概率测度。虽然 $|T|_1$ 无限，$|T|_{1/2}$ 有限，这里只用 [699 式 (2)](699-positive-derivative.md)，求导时 $T$ 消掉。由 [701 式 (1)](701-mean-shift.md) 在均方下的收敛，
$$
 -DJ(x)[a]=\mathbb E L_\xi(Y_a U_x-\langle a,x\rangle V_x). \tag{2}
$$

固定 $b>0$，考虑
$$
 D_{h,b}=\frac1h\mathbb E\left[
 L_{(1+bh)\xi(Y+h a)}(U_x(Y))
 -L_{(1+bh)\xi(Y)}(U_x(Y))\right]\qquad (h>0).
$$
只对第一项平移积分变量。沿 $a$ 的一维正态密度比给出
$$
 D_{h,b}=\mathbb E L_{(1+bh)\xi(Y)}
 \left(\frac{e^{hY_a-h^2/2}U_x(Y-h a)-U_x(Y)}{h}\right).
$$
括号内在 $|\cdot|_{1/2}$ 的一阶平均下趋于 $Y_a U_x-\langle a,x\rangle V_x$，由 [701 第 2 节](701-mean-shift.md) 的均方导数和正态指数的均方导数得到。由 [699 第 3 节](699-positive-derivative.md) 对固定输入的连续性和线性泛函统一界，
$$
 \lim_{h\downarrow0}D_{h,b}=-DJ(x)[a]. \tag{3}
$$
极限与固定的 $b$ 无关。

## 2　另一种计算，先使用非负增量

把 $D_{h,b}$ 第一项中的基点换成 $\xi+h(b\xi+M_{a,b})$，第二项不变，记此差商为 $\widetilde D_{h,b}$。截断后有 $b\xi+M_{a,b}\ge0$。由 [700 第 3 节](700-gradient-control.md) 逐样本得到极限，且由该篇式 (3)，被积差商绝对值至多 $C|M_{a,b}|_{1/2}|U_x|_{1/2}$。对固定 $b$ 在 $0<h<1/(1+b)$ 上，总质量至多 $2A$。所以
$$
 \lim_{h\downarrow0}\widetilde D_{h,b}=\mathbb E B_\xi(M_{a,b},U_x).
$$
再次使用 [700 式 (3)](700-gradient-control.md)，原差商与所替换差商的差的绝对值至多
$$
 C\,\mathbb E\left[
 |U_x|_{1/2}
 \left|(1+bh)\frac{\xi(Y+h a)-\xi(Y)}h-M_{a,b}\right|_{1/2}
 \right].
$$
由 [701 式 (2)、(3)](701-mean-shift.md)，先令 $h\downarrow0$ 再令 $b\to\infty$，上界趋于零。由 [699 式 (2)](699-positive-derivative.md) 和 Cauchy 不等式，配对极限也是 $\mathbb E B_\xi(M_a,U_x)$。结合 (3) 得第一等式。最后用 [701](701-mean-shift.md) 的统一二次矩界和 Fubini 得 (1) 的积分形式。本证明没有以同一个 $b$ 同时控制所有未截断的符号变化。
