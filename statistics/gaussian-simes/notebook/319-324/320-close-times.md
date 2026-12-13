# 320　比较平方相差 $\delta/4$ 的两个门槛

2026-12-13。局部证明草稿，待独立复核。本篇给出条件过线比例的极大不等式。用到 [319](319-thin-noise.md) 的参数和函数，特别是
$$
 h\ge4,\quad 0<\delta\le1/4,\quad b=1-\delta,\quad
 \sigma^2=1-b^2,\quad a=\sqrt{\frac8{3\delta}\log\frac8\delta}.
$$

## 1　结论和起点条件

令 $Y$ 为任意有限维标准正态，$w_j>0$ 合计 1，$\|v_j\|\le b$。置
$$
 D=\left\|\sum_j w_j v_jv_j^\top\right\|_{\rm op},\qquad
 B_t(Y)=\frac{\sum_j w_j
 \Pr_N\{|\langle v_j,Y\rangle+\sqrt{1-\|v_j\|^2}\,N|\ge t\}}{G(t)} .
$$
$N$ 是独立的标准正态。假定下列条件中**至少一个**成立。
$$
 h\ge 1/G(a)\qquad\text{或}\qquad D\le G(a)^2/a^4 .\tag{1}
$$
对 $s\ge a$，令 $A_s=\{\exists t\in[a,s]:B_t\ge h-e_t\}$，$A_\infty$ 为这些事件的并。则
$$
 \boxed{\quad h\Pr(A_\infty)+e_s\Pr(A_s)\le1,\qquad
 e_t=0.04(\sigma t)^{-3}\exp(-\sigma^2 t^2/(2b^2)).\quad}\tag{2}
$$
第一种情形中，$t<a$ 不可能有 $B_t\ge h$。第二种情形中，(2) **仅覆盖 $t\ge a$**。[321](321-dispersed.md) 控制此前的实际人数过线事件。

## 2　偶凸函数与截面

令 $u_j=v_j/b$，$X_j=\langle u_j,Y\rangle+\sqrt{1-\|u_j\|^2}\,N$，置
$$
 M_t(Y)=\sum_j w_j\mathbb E[C_t(X_j)\mid Y],\qquad
 V_t(Y)=\sum_j w_j\mathbb E[U_t(X_j)\mid Y].
$$
再加一个独立标准正态给出 $B_t\le M_t$，且 $\mathbb E V_t=1$。记
$$
 E_s=\{\exists t\in[a,s]:M_t\ge h-e_t\},\qquad
 K_s=E_s^c,\qquad q_{i,s}(z)=\Pr(Y_0+zu_i\notin K_s),
$$
其中 $Y_0$ 为协方差 $I-u_iu_i^\top$ 的中心高斯，依赖 $i$。如 [315 第 1、2 节](../313-318/315-shift-transfer.md)，$K_s$ 是对称凸集，$q_{i,s}$ 是给定 $X_i=z$ 时 $E_s$ 的概率，$1-q_{i,s}$ 偶且对数凹。对 $M_t$ 用未修正积分比较（319 第 2 节）和首次过线的有限网格论证，
$$
 \mathbb E q_{i,s}(X_i)=\Pr(E_s)\le(1+D_a)/(h-0.01)<0.26 .\tag{3}
$$
这里 $D_a$ 是切线延长的期望误差，区别于 (1) 中的算子范数 $D$。对所有 $t\ge a$，有 $\mathbb E M_t(Y_0)\le1+D_t$，因为对独立的标准正态 $X$，$Y_0+Xu_i$ 与 $Y$ 同分布，且 $M_t$ 凸。

## 3　初始短区间

置 $s_0=\sqrt{a^2+\delta/4}$。对 $v\ge a$ 及 $v\le s\le\sqrt{v^2+\delta/4}$，积分 $R(z)\le z+1/z$ 得
$$
 1-\frac{G(s)}{G(v)}\le\log\frac{G(v)}{G(s)}
 \le\frac{\delta}{8}(1+1/v^2)<0.13\delta,\qquad
 \frac{bs}{v}\le b(1+\delta/(8v^2))\le1-0.99\delta .\tag{4}
$$
现证 $a\le s\le s_0$ 时 $q_{i,s}(bs)\le0.80$。

若 $h\ge1/G(a)$，由 $q_{i,s}$ 在正半轴不减及 (3)，
$$
 q_{i,s}(bs)\le1.01G(a)/G(bs) .
$$
因 $a^2-b^2 s^2\ge\sigma^2 a^2-b^2\delta/4>15$，用 $R(z)\ge z$ 即得。

若 $D\le G(a)^2/a^4$，则 $M_a$ 的 Lipschitz 常数至多为 $\phi(0)\sqrt D/(\sigma G(a))$。确实单项两个导数相减后的绝对系数至多 $\phi(0)$，沿任意单位方向 $e$ 再用
$\sum_j w_j|\langle v_j,e\rangle|\le\sqrt D$。于是
$$
 \mathbb E M_a(Y_0+bsu_i)
 \le1+D_a+\frac{\phi(0)s}{\sigma a^2}<1.12 .
$$
对每个输入，$G(t)M_t$ 随 $t$ 不增，因为 $L$ 不减。因此 $E_s$ 要求 $M_a\ge (1-0.13\delta)(h-e_a)$。Markov 不等式给出所需结论。

## 4　将较晚截面移到较早截面

若 $s\ge s_0$，取 $v=\sqrt{s^2-\delta/4}$，则
$$
 q_{i,s}(bs)>0.80\quad\Longrightarrow\quad q_{i,v}(v)\ge0.47 .\tag{5}
$$
对同一个 $Y_0$，假定同时有
$$
 Y_0+vu_i\in K_v,\qquad \sup_{t\in[a,v]} M_t(Y_0)\le0.80h .
$$
第二个条件保证 $Y_0\in K_v$。由 (4) 和凸性，$Y_0+bsu_i\in K_v$，排除了全部较早过线。而在 $v$ 这一个门槛上还能多留出一段距离，
$$
 M_v(Y_0+bsu_i)
 \le h-e_v-(1-bs/v)(0.20h-e_v)
 <(1-0.13\delta)(h-e_v).
$$
若在 $t\in[v,s]$ 过线，由 $G(t)M_t$ 不增，左端至少为 $(G(s)/G(v))(h-e_v)$，矛盾。因此
$$
 q_{i,s}(bs)\le q_{i,v}(v)+\Pr\{\sup_{t\in[a,v]}M_t(Y_0)>0.80h\}
 \le q_{i,v}(v)+\frac{1+D_a}{0.80h}<q_{i,v}(v)+0.32 .
$$
第二步对底层变量 $Y_0$ 用 [315 式 (2)](../313-318/315-shift-transfer.md)。各项输入的方差为 $1-\langle u_i,u_j\rangle^2\le1$，所以同一未修正积分比较适用。这里控制的是整个较早时段的上确界，只控制终点的 $M_v(Y_0)$ 不能保证 $Y_0\in K_v$。这证明 (5)。

## 5　积分与首次过线

取 $J_i(t)=\mathbf1_{\{q_{i,t}(t)\ge0.47\}}$，$L_i(t)=\mathbf1_{\{q_{i,t}(bt)>0.80\}}$。[319 式 (5)](319-thin-noise.md) 给出
$$
 \mathbb E[\mathbf1_{E_t}\dot U_t(X_i)]
 \ge d_t\{A J_i(t)-(A+1.01)L_i(t)\},\qquad A=5/\delta^2 .
$$
由第 3、4 节，$L_i(s)$ 在 $s\le s_0$ 时为零，之后至多为 $J_i(v)$。代换 $s=\sqrt{v^2+\delta/4}$ 有
$$
 \frac{d_s}{d_v}\frac{ds}{dv}
 =(v/s)^3e^{-r\delta/4}\le e^{-\delta^2/4},\qquad
 (A+1.01)e^{-\delta^2/4}\le A ,
$$
最后使用 $A\delta^2/4=1.25$。于是对任意有限 $S\ge a$，积分并按 $w_i$ 相加得到
$\int_a^S\mathbb E[\mathbf1_{E_t}\dot V_t]\,dt\ge0$。

令 $\tau$ 为首次 $M_t\ge h-e_t$ 的时刻。按 [316 第 3 节](../313-318/316-shift-maximal.md) 逐路径积分，$\mathbb E V_{\min(\tau,S)}\le1$。有限区间上的可积控制由 $C_t$ 及其一阶导数至多线性增长得出。过线时用 319 式 (2)，未过线时用趋于零的负下界。固定 $s$ 令 $S\to\infty$ 得
$$
 h\Pr(E_\infty)+e_s\Pr(E_s)\le1 .\tag{6}
$$
由 $A_s\subseteq E_s$ 得 (2)。下篇将直接使用 (6) 中的凸集补事件。
