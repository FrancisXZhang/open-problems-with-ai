# 662　双余量积分在原表总高度变化时的稳定性

2026-12-14。解析证明草稿，待独立复核。续 [661](661-moving-base.md)，$\nu$ 确定，$V_\beta=\beta^2 V$，$1/2\le\beta\le1$。取 $p<q$，其中 $q$ 为 [661 第 2 节](661-moving-base.md) 的典型位置。设
$$
 X_\beta=\mathbf1_{D_\beta} U(m_\beta(p),m_\beta(q)),\qquad
 U(a,b)=\frac{\sqrt{b-a}}{b\sqrt a}.
$$
则
$$
 \lim_{\beta\to1}\mathbb E|X_\beta-X_1|=0. \tag{1}
$$
当 $p=q$ 时两边恒为零。在 [657](657-two-margins.md) 中已有期望上界，但该界本身不保证 (1)。

## 1　只需比较很小的前一个余量

几乎必然 $X_\beta\to X_1$。对于 $m_\beta(p)\ge p/2$ 的部分有共同上界 $2/p$。为避免截断点的问题，取连续 $0\le\chi\le1$，在 $[0,p/3]$ 上为 1，在 $[p/2,\infty)$ 上为 0。只需证明 $\mathbb E[\chi(m_\beta(p)) X_\beta]$ 收敛，因为补项可用有界收敛。对非负变量，几乎必然收敛和期望收敛一起推出 $L^1$ 收敛，可直接对与极限的逐点最小值取期望验证。

照 [657 第 2 节](657-two-margins.md)，乘以截至第一个最小值实现点的质量份额，再用 [653 式 (1)](653-weighted-time.md)。积分限制在 $r<q$。记
$$
 z_\beta=m_\beta(p\vee r),\quad
 t_\beta=\tau_\beta(p\vee r),\quad
 \Delta_\beta=m_\beta(q)-z_\beta .
$$
在 $D_\beta$ 上，去掉常数因子 $1/\sqrt{2\pi}$，对 $\beta\,dR(r)$ 积分的内层量是
$$
 \int_0^{z_\beta}
 \mathbf1_{\{v<m_\beta(r),\ z_\beta-v\le m_\beta(p)\}}
 \frac{\chi(z_\beta-v)U(z_\beta-v,z_\beta-v+\Delta_\beta)}
      {(t_\beta-z_\beta+v)\sqrt v}\,dv . \tag{2}
$$
若加跳后第一个最小值的最后实现点不早于 $r$，则其值为 $z_\beta-v$，这一条件等价于 $z_\beta-v\le m_\beta(p)$。因 $r<q$，第二个最小值总是 $m_\beta(q)-v$。若 $\Delta_\beta=0$，贡献为零。式 (2) 中分母第一因子仅在 $\chi$ 非零时需要使用，此时至少为 $(p\vee r)/2$。

## 2　靠近并列时的极限

固定 $r$ 和一条满足 [661](661-moving-base.md) 各收敛结论的路径。若 $D$ 失败，则最终没有贡献。在 $D$ 上，若 $\Delta_1=0$，则 $\tau_1(p\vee r)\ge q$。由 [661 式 (2)](661-moving-base.md) 及其证明对固定左端点 $p$ 的情形，充分接近 1 时仍有 $\tau_\beta(p\vee r)\ge q$，故 $\Delta_\beta=0$。仅有 $\Delta_\beta\to0$ 并不足够，因为 [657 第 2 节](657-two-margins.md) 中那个显式积分在零处有跳跃。

若 $\Delta_1>0$，将 (2) 中的 $v$ 写为 $z_\beta u$。$z_\beta,\Delta_\beta$ 均趋于正数，积分中的指示量除至多两个端点外逐点收敛。分母用上一节的界，剩余部分可由一个依赖所给路径的常数乘 $[u(1-u)]^{-1/2}$ 支配。故 (2) 收敛。

最后由 [657 第 2 节](657-two-margins.md) 的精确积分，(2) 乘通过指示量后至多为
$$
 \frac{2\pi}{p\vee r}\,\mathbf1_{D_\beta}\, m_\beta(q)^{-1/2}.
$$
和 [661 第 3 节](661-moving-base.md) 一样，此式在路径与 $dR$ 的联合测度下一致可积，得 (1)。

## 3　随机成对位置

若给定公共变量后随机位置 $P,Q$ 各自的条件分布均被 $C\nu$ 控制，则两者的较大者也是 [661](661-moving-base.md) 的典型位置。允许它们在给定公共变量后相关。再假设
$$
 \mathbb E\frac{e^{-B^2/16}}{P}<\infty,\qquad
 \mathbb E\frac{e^{-B^2/16}}{Q}<\infty,\qquad
 B=\sup_{0<t\le1} R(t)/\sqrt t .
$$
则 (1) 对排序后的这两个位置在无条件下也成立。由 [657 式 (1)](657-two-margins.md)，对路径取期望后的界为 $C e^{-B^2/16}/\sqrt{PQ}$，用 Cauchy 不等式即可。

特别地，[659](659-joint-variation.md) 的 $D_{ij}$ 中将 $A$ 换成 $\beta A$ 时，若相应的两个位置满足上面条件，则这些积分连续趋于原值。理由是给定路径时双重积分在 $0<a\le b\le y$ 的范围内连续，等号点用 [657 式 (2)](657-two-margins.md) 控制，$a<b$ 时将 $s$ 线性代换到单位区间，用 $(b-s)^{-1/2}$ 型上界。联合一致可积性由 (1) 给出。$L_{ij}$ 用单个负半次矩即可，见 [661 第 3 节](661-moving-base.md) 及上述指数界。
