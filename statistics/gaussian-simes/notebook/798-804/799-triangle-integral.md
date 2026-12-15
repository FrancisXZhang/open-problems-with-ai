# 799　把第三个坐标积掉，允许任意不增权重

2026-12-15。解析证明草稿，待独立复核。设 $d,\tau>0$，$\phi_d(t)=\phi(t/d)/d$。对 $x\ge z>0$，令
$$
 \begin{aligned}
 K(x,z,t)={}&\phi_\tau(x-z-t)+\phi_\tau(x-z+t)\\
             &-\phi_\tau(x+z-t)-\phi_\tau(x+z+t).
 \end{aligned}
$$
本篇证明若 $\tau^2\ge3d^2$，则
$$
 \boxed{\quad
 \int_z^\infty \phi_d(t) K(x,z,t) H(t)\,dt>0
 \quad} \tag{1}
$$
对 $[z,\infty)$ 上任意非负有界不增函数 $H$ 成立，要求 $H$ 在正测度集合上非零。并且 $0\le t\le z$ 时 $K(x,z,t)>0$，这部分甚至不需要方差条件。

## 1　核函数至多变号一次

令 $A_x(s)=\phi_\tau(x-s)-\phi_\tau(x+s)$，这是奇函数，在 $s>0$ 为正。有
$$
 K(x,z,t)=A_x(t+z)-A_x(t-z) .
$$
这给出 $0\le t\le z$ 上的严格正号。对一般 $t\ge0$，核函数的符号与
$$
 1-e^{-2xz/\tau^2}
 \frac{\cosh((x+z)t/\tau^2)}{\cosh((x-z)t/\tau^2)}
$$
相同。双曲余弦之比从 1 严格增至无穷，由对数导数及 $x+z>x-z\ge0$ 即知。因此核在 $t>z$ 恰换一次符号，先正后负。若在 $H=1$ 时 (1) 成立，则对任意上述 $H$ 成立。事实上，把 $H$ 在变号点的值记为 $h$，则 $K(H-h)\ge0$。若 $h>0$，用无权重的正积分；若 $h=0$，权重只可能在正号一侧有正积分。

## 2　最靠近门槛的情况

先令 $x=z$。此时
$$
 K(z,z,t)=2\phi_\tau(t)
       [1-e^{-2z^2/\tau^2}\cosh(2zt/\tau^2)] .
$$
置 $\sigma^2=(d^{-2}+\tau^{-2})^{-1}$，$b=z/\sigma$，
$a=2\sigma^2/\tau^2=2d^2/(d^2+\tau^2)$。两个密度的乘积正比于 $\phi_\sigma(t)$。于是在 $H=1$ 时，无权重积分严格为正恰好等价于
$\mathbb E\cosh(ab X_b)<e^{ab^2}$。由 [798](798-mills-comparison.md) 及 $a\le1/2$ 成立。

## 3　移动另一个坐标

对任意 $x\ge z$，将两项各自换元得
$$
 \int_z^\infty\phi_d(t)K(x,z,t)\,dt
 =\int_0^\infty A_x(s)\left[
 \mathbf1_{\{s\ge 2z\}}\phi_d(s-z)-\phi_d(s+z)\right]ds.
$$
方括号在 $0<s<2z$ 为负，在 $s>2z$ 为正。另一方面
$$
 \frac{A_x(s)}{A_z(s)}=
 e^{-(x^2-z^2)/(2\tau^2)}
 \frac{\sinh(xs/\tau^2)}{\sinh(zs/\tau^2)}
$$
对 $s>0$ 不减，因为 $u\coth u$ 在正半轴递增，其导数的符号为 $\sinh u\cosh u-u>0$。因此上式的积分至少为 $x=z$ 时的积分乘 $A_x(2z)/A_z(2z)>0$。结合第 1、2 节，得到 (1)。

## 4　适用边界

若 $d^2<\tau^2<3d^2$，则 $1/2<a<1$。由 798，在 $H=1$、$x=z$、$z$ 充分大时积分为负。由连续性，固定这样的 $z$ 后在某些 $x>z$ 仍然为负。这是对一项局部积分的判别，不能由此声称完整拒绝率违反 Simes 不等式。
