# 667　二阶式等于一项局部积分减去一项平方差积分

2026-12-14。解析证明草稿，待独立复核。续 [666](666-uniform-calibration.md)。几乎每个给定的 $\nu$ 上都得到下面的恒等式。记 $T(t)=t$，$S(F)=\int F(t)(\partial_c+1/c)K_\nu(t)\,dt$，$t_s=\max\{t:m(t)\le s\}$。令 $F$ 为有符号测度 $dF$ 的累积函数，假设对某个 $3/4<\gamma<1$，
$$
 |dF|((0,t])\le C t^\gamma \quad (0<t\le1).
$$
常数 $C$ 可依赖当前的确定数据。允许 $F(1)$ 不为零。

## 1　结果

令 $f(t)=F(t)/t$，有
$$
 \boxed{\quad 2\mathcal A(F,F)=S(F^2/T)-\mathcal E_\nu(f),\quad} \tag{1}
$$
其中
$$
 \mathcal E_\nu(f)=
 \mathbb E\left[\mathbf1_D\int_{0<s<u<y}
  \lambda(s)\lambda(u-s) k_c(y-u)
  t_s t_u\,\big(f(t_s)-f(t_u)\big)^2\,ds\,du\right]\ge0 . \tag{2}
$$
这里 $\lambda(s)=1/(\sqrt{2\pi}s^{3/2})$，$\mathcal A$ 是 [666 式 (4)](666-uniform-calibration.md) 的延拓。对 $F(1)=0$ 的情形，左侧正好是 [665](665-signed-directions.md) 中的二次型乘 2。这个恒等式把前面若干单独可能很大的项合在了一起，仍需比较右端两项的大小。

## 2　可积性

记 $G=F^2/T$，在 0 处置零。它是有限有符号测度的累积函数，且 $|dG|((0,t])\le C' t^{2\gamma-1}$。事实上在 $(t/2,t]$ 上，$F^2$ 的总变差至多为 $2C^2t^{2\gamma}$，用 $1/r$ 在该区间的上界及总变差得到 $G$ 的估计，再作二进求和。故 $\int p^{-1/2}|dG|(p)<\infty$，$F$ 也满足该条件。

由 [654 式 (1)、(3)](654-conditional-boundary.md)，$\Lambda_\nu([t,1])\le C_{A,c}/t$，因而 $\int F^2d\Lambda_\nu<\infty$，可在二进区间上验证。上节涉及的另一个同类积分是 $\int TG\,d\Lambda_\nu$，其值相同。$D_\nu,L_\nu$ 在 $(F,F)$ 及 $(T,G)$ 上的绝对可积性如 [666 第 1 节](666-uniform-calibration.md)。

## 3　将两个位置的次序写为同一条路径上的比较

为区分 $G$ 及其他累积函数，以下对一般一对 $U,V_*$ 写 $U_s=U(t_s),\ V_s=V_*(t_s)$，终点总量为 $U(1),V_*(1)$。只用上一节两对允许输入。由 [659 第 1 节](659-joint-variation.md)，
$$
 \begin{aligned}
 \iint D_\nu\,dU\,dV_* &=
 \mathbb E\left[\mathbf1_D\int_{0<s<u<y}\lambda(s)\lambda(u-s) k_c(y-u)
    \{U_s(V_u-V_s)+V_s(U_u-U_s)\}\,ds\,du\right],\\
 \iint L_\nu\,dU\,dV_* &=
 \mathbb E\left[\mathbf1_D\int_0^y\lambda(s) w_c(y-s)
    \{U_s(V_*(1)-V_s)+V_s(U(1)-U_s)\}\,ds\right].
 \end{aligned}
$$
第一式中 $u=s+v$，一个位置的门槛至多为 $s$，另一个落在 $(s,u]$。第二式只要求另一个门槛大于 $s$。由 $m(p)\le s$ 等价于 $p\le t_s$ 可得到括号中的表达。可先对非负测度取积分，再对正负部分分开计算。

代入 [666 式 (4)](666-uniform-calibration.md) 后，第二式含终点总量的部分与 $W$ 项相消，只剩依赖 $U_s V_s$ 的积分。因此计算
$2\mathcal A(T,G)-2\mathcal A(F,F)$ 时，这个积分和 $\Lambda_\nu$ 项都相消，因为 $TG=F^2$。第一式中余下的括号为
$$
 t_s G(t_u)+G(t_s)t_u-2F(t_s)F(t_u)
  =t_s t_u (f(t_s)-f(t_u))^2 .
$$
最后用 [666 式 (5)](666-uniform-calibration.md)，$2\mathcal A(T,G)=S(G)$。即得 (1)、(2)，包括 (2) 的有限性。

## 4　应用时的限定

在 [665](665-signed-directions.md) 的两类有符号扰动中，几乎必然 $F$ 都满足本篇的增长条件。因为其总变差被少数几个期望测度均匀的测度乘常数控制。在 $t=2^{-j}$ 处用 Markov 不等式，超过 $t^\gamma$ 的概率之和有限，再用总变差不减性推广到任意 $t$。因此 (1) 逐样本适用。由 [665](665-signed-directions.md) 知差值可积。对数据再取平均时，单独把两项拆成两个期望还需检查绝对可积性，不能直接用这个随机增长常数作为统一上界。
