# 429　下标逐步减少时的一次梯度积分

2026-12-14。解析推导，待独立复核。取 [428](428-weight-clocks.md) 的记号。以下 $C$ 可逐行改变，均为绝对常数。设 $I(t)$ 为随 $t\ge0$ 递减的确定性下标集，只有有限次变化。对任意固定集合 $J$，用原权重定义
$$
 \begin{aligned}
 G(x)&=2\bar\Phi(x),\quad z(t)=G^{-1}(e^{-t}),\quad
 R(x)=\phi(x)/\bar\Phi(x),\quad A(t)=R(z(t))^2,\\
 Q_{J,t}&=e^t\int_t^\infty e^{-s}H_J(s)\,\frac{ds}{A(s)},\\
 U_{J,t}&=\int_0^\infty e^{-(1-d)u}H_J((t-du)_+)\,du,\quad
 D_{J,t}=\frac{\|\nabla\log(1+U_{J,t})\|^2}{A(t)} .
 \end{aligned}
$$
$0<d\le1/8$。在 $D_{I(t),t}$ 中，卷积的全部历史使用当前的集合 $I(t)$。

## 1　与删除次数无关的总量

有
$$
 \int_0^\infty\mathbb E D_{I(t),t}\,dt\le C d^{-2}.\tag{1}
$$
先看 $H=H_J(t),\ Q=Q_{J,t}$。按 [390 第 3 节](../390-397/390-count-energy.md) 固定 $0<b<1$，令 $U=P_bH,\ V=P_bQ$ 为高斯平均，写 $v=\sqrt{A(t)}\nabla V$。有 $\|v\|\le U$。在不删除项的各段上，390 式 (5) 给出
$$
 \frac{d}{dt}\mathbb E\left[
 2U-4(\sqrt{1+U}-1)+\frac{\|v\|^2}{2(1+U)^{3/2}}\right]
 \ge\frac14\mathbb E\frac{\|v\|^2}{(1+U)^{3/2}} .
$$
方括号是锥 $\{(x,y):\|y\|\le x\}$ 上关于 $(U,v)$ 的一致 Lipschitz 函数，各偏导的范数由常数控制。去掉集合 $J'$ 时，第一变量的减少量是 $P_bH_{J'}$，向量变化量的范数也至多是它。故期望跳变的绝对值至多 $C\sum_{i\in J'}w_i$。各次相加至多 $C$，两端势函数的期望在 $[0,5/2]$ 内。分段积分并令 $b\uparrow1$，按 390 的 Fatou 论证得
$$
 \int_0^\infty\mathbb E L_{I(s),s}^2\,ds\le C,\qquad
 L_{J,s}=\frac{\sqrt{A(s)}\|\nabla Q_{J,s}\|}{(1+H_J(s))^{3/4}} .
$$

对 $s\le t$，同一锥上的函数 $\|y\|^2/(1+x)^{3/2}$ 也一致 Lipschitz，因此
$$
 L_{I(t),s}^2\le L_{I(s),s}^2+C H_{I(s)\setminus I(t)}(s).
$$
[391 第 2 节](../390-397/391-log-gradient.md) 的卷积估计经 Cauchy 不等式给出，$\lambda=(1-d)/d$，
$$
 d^2 D_{I(t),t}\le C\left[L_{I(t),t}^2+e^{-\lambda t/2}
 +\int_0^t d^{-1}e^{-\lambda(t-s)/4} L_{I(t),s}^2\,ds\right].
$$
期望后双重积分中，一项在时间 $a$ 被删除只额外贡献至多
$Cw_i\int_{s\le a<t,\ s\ge0}d^{-1}e^{-\lambda(t-s)/4}\,dt\,ds\le C'dw_i$。这就证明 (1)。

## 2　末段以前的高阶矩

置 $d=P^{-1}$，$\rho=P^{-16}$，$T_i=\log(1/w_i)$。假设 $i\in I(t)$ 蕴含 $t\le T_i-P$。在 428 式 (1) 下有
$$
 \int_0^\infty\mathbb E D_{I(t),t}^{10}\,dt
 \le C d^{-20}\left(\rho^9+e^{-P/2}\right).\tag{2}
$$
确实，写 $S_i(t)=e^t\exp(-(t+\log p_i)_+/d)$。由 391 第 3 节，
$$
 d^2D_{I(t),t}\le\min\{1,\rho+N_t\},\qquad
 N_t=\sum_{i,j\in I(t):r_{ij}>\rho}w_i w_j S_i(t)S_j(t).
$$
上式舍掉了分母。用 $S_i\le e^t$ 及 $\mathbb E S_j\le(1-d)^{-1}$，
$$
 \int_0^\infty\mathbb E N_t\,dt
 \le 2\sum_{r_{ij}>\rho} w_iw_j e^{\min(T_i,T_j)-P}
 =2e^{-P}D\le2e^{-P/2}.
$$
若 $d^2D_{I(t),t}\le2\rho$，其十次方至多 $(2\rho)^9 d^2D_{I(t),t}$，否则至多 $2N_t$。代入 (1) 即得 (2)。同一对可能经历任意多次更新，这里的积分仍只用一次结束时间。
