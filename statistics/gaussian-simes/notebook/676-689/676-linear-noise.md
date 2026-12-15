# 676　只共享很小一部分噪声所得的单方向不等式

2026-12-15。条件定理，解析证明草稿待独立复核。固定 [650 第 2 节](../650-652/650-one-point-increment.md) 的最小元 $(A,c,\mu)$。令 $u$ 为单位弱支撑点，$x$ 为充分靠近 $u$ 的内部范数支撑点。沿用 [671](../671-675/671-near-unit-tail.md) 的记号，令
$$
 X=\langle x,Y\rangle,\quad \tau=\sqrt{1-\|x\|^2}>0,\quad
 F(t)=\phi((z_t-X)/\tau)-\phi((z_t+X)/\tau),\quad T(t)=t .
$$
$\phi$ 是标准正态密度，$z_t=G^{-1}(t)$，$G=2\bar\Phi$。定义
$$
 I_1(x)=\int \frac{F(t_s)^2}{t_s}\,d\Pi
       =\mathbb E\int_0^1 \frac{F(t)^2}{t}K_\nu(t)\,dt .
$$
有 $F(t)^2\le v_x(t)=R_x(t)(1-R_x(t))$，且
$$
 \boxed{\quad
 \mathbb E\mathcal E_\nu(F/T)
 \le \int (H+1/c-c/z)\frac{F(t_s)^2}{t_s}\,d\Pi,
 \qquad z=y-s,\quad H=A+c .
 \quad} \tag{1}
$$
两边分别有限。左侧为 [667 式 (2)](../653-670/667-square-difference.md) 再对数据取平均。$F$ 可以改变整体符号，给定 $Y$ 后可统一用 $|X|$ 替换 $X$。

## 1　共享比例与一阶系数

给定 $Y$，写 $h_t(n)=\mathbf1_{\{|X+\tau n|\ge z_t\}}-R_x(t)$。以独立标准正态 $N,N'$ 定义
$$
 U_a(t,N)=\mathbb E_{N'} h_t(aN+\sqrt{1-a^2}\,N'),\qquad 0<a<1.
$$
给定 $Y,t$ 的条件下，$h_t$ 关于标准正态均值零，平方范数为 $v_x(t)$。按 [637 第 2 节](../636-649/637-score-series.md) 展开为正交归一多项式级数 $\sum_{k\ge1}b_k\psi_k$。条件期望把各项乘 $a^k$，且
$$
 b_1=\mathbb E_N[N h_t(N)]
     =\phi((z_t-X)/\tau)-\phi((z_t+X)/\tau)=F(t).
$$
因此 $F^2\le v_x$，并且
$$
 \mathbb E_N[U_a(t,N)^2/a^2]\le v_x(t),\qquad
 U_a(t,N)/a\longrightarrow N F(t)\quad\text{在 }L^2(N)\text{ 中}.
 \tag{2}
$$
对同一 $N$ 的任意两个固定时间点的线性组合也有此收敛。

## 2　两次极限的次序

先固定 $a$。在 [672 第 2 节](../671-675/672-localized-noise.md) 的小球 $B_j$ 上，将方向 $w$ 的新公共坐标取为 $a\sqrt{1-\|w\|^2}$，其余噪声仍私有。由 [665 第 3 节](../653-670/665-signed-directions.md)，相应的平均变化除以 $\mu(B_j)$ 后仍满足二次型非负。应用 [667](../653-670/667-square-difference.md)，局部项的绝对值在 $t_s\le r$ 上的积分对 $j$ 一致为 $O(r)$，由 Jensen 不等式、(2) 对 $w$ 的版本和 [671 式 (3)](../671-675/671-near-unit-tail.md) 得到。

小球收缩时，对每个固定 $t\in(0,1)$，小球平均在 $L^2(Y,N)$ 中收敛到 $U_a(t,N)$。事实上在同一组正态下投影随 $w\to x$ 均方收敛，阈值等号概率为零，指示量有界，条件期望不放大平方范数。对时间积分后可选几乎处处收敛的子列。由 [668 式 (2)](../653-670/668-three-intervals.md) 的两时刻密度和 Fatou 不等式，平方差一侧可取下极限。局部项在 $t_s\ge r$ 用 [671 式 (2)](../671-675/671-near-unit-tail.md) 及时间边际有密度作支配收敛，再令 $r\downarrow0$。得到 (1) 中 $F$ 换成 $U_a$ 并对 $N$ 取平均的版本。

最后除以 $a^2$。给定数据和路径，先对 $N$ 取平方差期望，再用 (2)，非负侧使用 Fatou 不等式。另一侧由 (2) 和 [671 式 (3)](../671-675/671-near-unit-tail.md) 支配收敛，得 (1)。这里并未从全部噪声共享时一个二次型的符号推断其每个正交分量同号。使用了所有充分小的正 $a$ 都给出合法扰动这一事实。
