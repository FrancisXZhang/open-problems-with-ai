# 468　乘上其他组的条件得分后，单个门槛如何变化

2026-12-14。解析证明草稿，待独立复核。用 [467 第 3 节](467-residual-scores.md) 的当前组、外部组和 $D_i$。本篇的常数可依赖 $A,p$。记 $C\epsilon^{-C}$ 表示只损失固定次幂，具体次数可以逐行变动。

## 1　参数与结论

取 $0<\epsilon\le1/256$，令 $\eta=1-\epsilon,\ \eta'=1-\epsilon/2,\ r_0=\epsilon/1000$。取指数
$$
 1/16\le\lambda<\nu\le1/4,\qquad
 \nu(1-2r_0)\eta^4\ge\lambda .\tag{1}
$$
假定 $s^2\ge C_0\epsilon^{-4}(1+\log L)/\tau$，$C_0$ 为充分大的绝对常数。固定当前组的参考项 $l$，可逐项翻号使 $r_i=\langle a_i,a_l\rangle\ge0$。沿 $Y_x=V+x a_l$，其中 $V\in E'=E\cap a_l^\perp$。对固定门槛 $z\in[s,A s]$ 写
$$
 y_i=\langle a_i,Y_x\rangle,\quad q_i=xR(z)r_i,\quad
 F_i=f_{\eta,z}(y_i),\qquad S_z(x)=\sum_i w_i F_i D_i(Y_x).
$$
对 $r_i<1$ 写 $a_i'=(a_i-r_i a_l)/\sqrt{1-r_i^2}$，$u_i=\langle a_i',V\rangle$。若 $r_i=1$ 则置 $u_i=0$。记
$$
 M(V)=\sup_{t\ge0}\frac{\sum_i w_i\mathbf1_{\{|u_i|\ge t\}}}{G(t)} .
$$
对 $r_i<r_0$ 令 $P_{li}$ 为向 $E'\cap(a_i')^\perp$ 的正交投影，并令
$$
 W(V)=\max_{z\ \text{在当前网格}}
       \sum_{i:r_i<r_0} w_i f_{\eta',z}(u_i)\,
                           \mathbb E_B m_{\eta'}(P_{li}V)^\nu .
$$
空集取零。$W$ 使用降一维后的同类输入，只改变两个指数、平滑参数和当前组中的部分项。记 $Q(V)=1+L M(V)+W(V)$。把 $S_z$ 在 $[h/2,h]$ 内截断为 $P_z=\min(h/2,(S_z-h/2)_+)$，$h\ge1$。当 $3z/4\le x\le 2A s$ 时，几乎处处有
$$
 \boxed{\quad x[-P_z'(x)]_+\le C\epsilon^{-C}h(1+\log Q(V)) .\quad}\tag{2}
$$

## 2　投影绝对值在下降的项与大相关项

$F_i$ 的对数导数在 $y_i>0$ 时至少为 $\eta q_i/x$，在 $y_i<0$ 时绝对值至多为 $q_i/(\eta x)$。若 $r_i\ge r_0$，由 $s$ 的下界有
$$
 \sqrt{2\log L/\tau}\le \eta r_0 s\le\eta q_i/x .
$$
所以 467 式 (5) 保证在 $y_i>0$ 时整个乘积不减，在 $y_i<0$ 时乘积下降速率乘 $x$ 至多为 $2q_i F_iD_i/\eta$。

对所有 $y_i<0$ 的项，$|u_i|\ge |y_i|+r_i x$，故 $F_i\le e^{-\eta q_i} f_{\eta,z}(u_i)$。因此
$$
 \sum_{y_i<0}w_i q_i F_i D_i
 \le \int_0^\infty \min\{S_z,e^{-\eta t} L C_\eta M(V)\}\,dt
 \le C\epsilon^{-C} S_z(1+\log_+(Q/S_z)).\tag{3}
$$
这里用了 467 式 (1)。这也控制下文小相关项中由 $F_i$ 本身下降所产生的部分。

## 3　小相关项的正交投影

先取 $r_i<r_0,\ |y_i|\le2x$。把 $P_i Y_x$ 分解为
$$
 P_iY_x=P_{li}V+v_i P_i a_l,\qquad
 v_i=\frac{x-r_i y_i}{1-r_i^2}\ge(1-2r_0)x,\qquad v_i'=1 .
$$
这一步投掉两个方向后，$P_{li}$ 与 $x,z$ 都无关。记 $m=m_\eta(P_i Y_x)$，$m_0=m_{\eta'}(P_{li}V)$，两者使用同一份 $B$。因为 $f_{\eta,z}$ 随 $\eta$ 不减，在直线的起点可用 $m_0$ 作上界。由 467 式 (4)，置 $c_1=\lambda/((1-2r_0)\eta^2)$，则
$$
 x[-(D_i(Y_x))']_+
 \le c_1\,\mathbb E_B\left[m^\lambda\mathbf1_{\{m^\lambda<L\}}
                         (1+\log_+(m_0/m))\right] .
$$
可先对固定噪声沿直线积分，再用 Fubini。有限系统和有限网格下，在任意紧区间内导数有界于有限个高斯线性函数绝对值的指数之和乘有限常数，可积。截断处导数几乎处处为零。

令 $d_0=\eta/c_1$。若 $y_i\ge0$，用 $F_i$ 增加的部分抵去括号中至多 $d_0 q_i$ 的对数项。若 $y_i<0$，则为作同样的截断，只需另加 $\eta q_i F_i D_i$，由 (3) 支付。$r_i=0$ 时 $q_i=0$，两式都适用。除了 $c_1 S_z$ 和 (3) 的固定倍数外，待估项至多为
$$
 c_1\int_0^\infty
 \sum_{i} w_i F_i\,\mathbb E_B\left[
 m^\lambda\mathbf1_{\{m^\lambda<L,\ m_0>m\exp(t+d_0 q_i)\}}\right]\,dt ,
$$
此处只在本节的下标中求和。被积和至多为 $S_z$。在指示事件上 $m^\lambda\le m_0^\nu e^{-\nu(t+d_0 q_i)}$。又因 $|y_i|\le|u_i|+r_i x$，
$$
 F_i\le e^{q_i/\eta} f_{\eta',z}(u_i),\qquad
 \nu d_0\ge 1/\eta
$$
由 (1) 成立。因此被积和还至多为 $e^{-\nu t}W(V)$。将两个界取小后积分，得到 $C S_z(1+\log_+(Q/S_z))$。这里保留 (1) 中的指数系数很重要，否则重复投影可能使所需的矩阶数无界。

## 4　小相关项中的异常大投影

剩下 $r_i<r_0,\ |y_i|>2x$。由 $x\ge3z/4$ 及定义，
$$
 |y_i|>3z/2,\qquad
 (1-r_0/2)|y_i|\le |u_i|\le 2|y_i| .
$$
记 $y=|y_i|,\ u=|u_i|$。由 $R(v)\le v+1/v$ 在 $v\ge1$ 及 $R(v)\ge v$，
$$
 T(y)-T(u)\le r_0 y^2,\qquad T(y)-T(z)\ge5y^2/18 .
$$
所以 $F_i\le e^{T(y)-\epsilon(T(y)-T(z))}\le e^{(1-c_2\epsilon)T(u)}$，其中可取 $c_2=1/100$，用了 $T(u)\le2u^2$ 对 $u\ge 2$ 成立。又 $T(u)\ge c_3 s^2$，其中 $c_3>0$ 为绝对常数。对 $e^{(1-c_2\epsilon)T(u)}\mathbf1_{\{T(u)\ge c_3s^2\}}$ 用层集积分即得这批项的总得分 $S_{\rm tail}$ 满足
$$
 S_{\rm tail}\le C L\epsilon^{-1}e^{-c_4\epsilon s^2}M(V)
 \le C\epsilon^{-1}e^{-c_4\epsilon s^2/2} M(V),
$$
末步由 $s^2$ 的下界，$C_0$ 取得足够大。由 467 式 (5) 及 $x\le 2A s$，乘积的对数导数绝对值乘 $x$ 至多为 $C_A s^2$。故这一部分至多损失 $C_A s^2 S_{\rm tail}$。

为得到 (2)，在 $P_z$ 未截断处还可用 $S_{\rm tail}\le S_z\le h$。对 $a>0,\ B\ge0$ 有
$$
 a\min(1,B e^{-a})\le 1+\log_+ B
$$
（$B=0$ 时右边取 1），可分 $a\le\log_+ B$ 与其余部分证明。令 $a=c_4\epsilon s^2/2$，$B=C\epsilon^{-1}M(V)/h$，则 $s^2 S_{\rm tail}\le C\epsilon^{-C}h(1+\log Q(V))$。结合前两节并用 $h/2\le S_z\le h$ 即得 (2)。
