# 482　同时平滑一段中尚早的计数

2026-12-14。解析证明草稿，待独立复核。用 [480](480-future-energy.md) 的 $a,b,d,F$。本段内只用一个确定性网格 $\mathcal T\subset[a,b]$，点数至多 $a^2$。固定 $0<\eta\le1/8$，定义
$$
 Q_i(t)=w_i e^t\exp(-R(z(t))(z(t)-|Z_i|)_+/\eta),\qquad
 S_I(t)=\sum_{i\in I}Q_i(t).
$$
令 $L=a^{1-3d/4}$，$\sigma^2=L/a$，$p=\sqrt{1-\sigma^2}$，$P_p f(Y)=\mathbb E_{Y'} f(pY+\sigma Y')$，$Y'$ 为独立标准高斯。用 [442](../439-447/442-moving-width.md) 的构造，令
$$
 B_{I,a}=P_p H_I(a)\le C_{I,a},
$$
其中 $C_{I,a}$ 把条件正态两尾中每个 $\Phi(x)$ 在 $x>0$ 处替换为 $1/2+\phi(0)x$。这是偶凸函数。442 式 (1) 的证明只用 $\sigma^2 z(a)^2\ge L$，故
$$
 0\le C_{I,a}-B_{I,a}\le C e^{-cL}\mathcal M,\qquad
 \mathbb E(C_{I,a}-B_{I,a})\le C e^{-cL}\beta_I .\tag{1}
$$

**结论。** 存在偶事件 $\Omega_a$，$\Pr(\Omega_a^c)\le C a^{-5}$，使得在该事件上
$$
 S_F(t)\le (1+10\eta) C_{F,a}+ 5\eta
 \qquad (t\in\mathcal T).\tag{2}
$$
这里 $a$ 的起点可以依赖 $B,\delta,d,\eta,C_d$，不依赖输入的大小。此事件不需要额外限制 $\mathcal M\le P$。

## 1　矩阵与梯度

写
$$
 U(t)=\int_0^\infty e^{-(1-\eta)v}H_F((t-\eta v)_+)\,dv,\qquad
 q'_i=w_i e^t\exp(-(t-W_i)_+/\eta).
$$
由 $T$ 的凸性及 [391 第 1 节](../390-397/391-log-gradient.md)，$Q_i(t)\le q'_i$，$U(t)-\sum_{i\in F}q'_i$ 是非负常数。记 $f=\log(1+U(t))$。在几乎处处的输入上，由带权柯西不等式，
$$
 \|\nabla f\|^2
 \le\frac{R(z(t))^2}{\eta^2}
    \frac{\|\sum_{i\in F}q'_i a_i a_i^\top\|_{\rm F}}{1+U(t)}
 \le C a/\eta^2 .\tag{3}
$$
事实上沿单位方向的导数绝对值至多是按 $q'_i$ 加权的绝对投影之和乘 $R(z(t))/(\eta(1+U))$。

对任意固定整数 $k\ge1$，480 式 (1) 可在 $\mathcal T$ 以下的全部整数 $s\in[a/3,b]$ 上同时使用，例外概率 $O_k(a^{-2k-10})$。对任意实数 $s\in[a/2,b]$，不能直接把 $\lfloor s\rfloor$ 处的 $H_F$ 换为 $H_F(s)$。这里用以下积分比较来避免这个问题。

按正半定序，(3) 分子中的矩阵至多为
$$
 \eta^{-1}\int_0^t e^{-\nu(t-s)} A_F(s)\,ds
      +(1-\eta)^{-1}e^{-\nu t}\sum_{i\in F}w_i a_i a_i^\top ,
 \qquad \nu=(1-\eta)/\eta .
$$
$s<a/2$ 和最后一项对范数合计为 $O(e^{-a})$，用 $\|A_F(s)\|_{\rm F}\le e^s$。对余下的积分用 $A_F(s)\preceq e A_F(\lfloor s\rfloor)$。若 $n=\lfloor s\rfloor$，则在 $[n-1,n]$ 上有 $H_F(u)\ge e^{-1}H_F(n)$。因此
$$
 \int_n^{\min(n+1,t)} e^{-\nu(t-s)}H_F(n)\,ds
 \le e^{1+2\nu}\int_{n-1}^n e^{-\nu(t-u)}H_F(u)\,du .
$$
合并各整数段并用 480 式 (1)，得 (3) 中的范数至多为
$C_\eta a^{-1+d/8}\log a\,(1+U(t))$。常数允许随固定的 $\eta$ 变化。计入例外后，
$$
 \mathbb E\|\nabla f\|^{2k}\le C_k (a^{d/8}\log a)^k .\tag{4}
$$

## 2　旋转与起点比较

设 $p_t=p z(a)/z(t)$，$\theta_t=\arccos p_t$。由 $b-a=O_d(a^{1-d})$，$\theta_t^2\le C L/a$。沿标准高斯旋转 $Y\cos u+Y'\sin u$，在每个角度输入与速度都是独立标准高斯。对路径积分用 Jensen 不等式，再对 $Y'$ 平均，可得
$$
 \mathbb E|f-P_{p_t}f|^{2k}
 \le C_k\theta_t^{2k}\mathbb E\|\nabla f\|^{2k}
 \le C_k(a^{-5d/8}\log a)^k .
$$
这里 $f$ 是 Lipschitz 函数，沿旋转几乎处处的导数可用链式法则和 Fubini 定理。由对数凹性 $P_{p_t} f\le\log(1+P_{p_t} U(t))$。取 $k>32/d$，再对所有网格点取并集，除去概率 $O(a^{-6})$ 后有
$$
 U(t)\le e^\eta P_{p_t}U(t)+e^\eta-1 .
$$

利用 [451 第 1–3 节](../448-458/451-relative-kernel.md) 的正态核比较，得到
$$
 P_{p_t}U(t)\le\frac{1+o(1)}{1-\eta} B_{F,a}+O(a^{-12})\mathcal M .
$$
为核对参数，积分中 $\eta v\le\log^2 a$ 时，$s=t-\eta v$ 满足
$$
 (1-p_t^2)/\sigma^2=1+O_d(a^{-d/4}),\qquad
 |p_t z(s)-p z(a)|/\sigma=O(\log^2 a/\sqrt L).
$$
在 442 式 (3) 中，宽度 $\sigma\log a$ 的中心区域内，两个主密度的比为 $1+o(1)$，因为对数差为 $O_d(a^{-d/4}\log^2 a+\log^3 a/\sqrt L+\log^4 a/L)$。反号密度可忽略，前因子之比趋于 1。外部积分和零点项用 $\mathcal M$ 乘任意负幂估计。其余 $v$ 用 $P_{p_t}H_F(s)\le\mathcal M$ 和积分尾。再排除 $\mathcal M>a^7$，由 [479 式 (1)](479-convex-deadline.md) 得到 (2)，取上述偶事件的交即可。
