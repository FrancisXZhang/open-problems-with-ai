# 687　用较窄的等高区间排除中段贡献占优

2026-12-15。条件定理，解析证明草稿待独立复核。沿用 [686](686-two-time-ranges.md)，定义
$$
 I_*=\int F(t_s)^2\,d\Pi .
$$
这里去掉了 [676](676-linear-noise.md) 中的因子 $1/t_s$。存在与内部范数支撑点 $x$ 无关的正常数使得对充分小的 $\tau$，
$$
 \boxed{\quad
 e^{-C_0\tau^{-2/3}}\le I_*
   \le C_1\big(T_a+e^{-c_1\tau^{-7/10}}\big),\qquad
         a=\exp[-\log^2(1/\tau)] .
 \quad} \tag{1}
$$
下界直接由 [677](677-offset-interval.md) 取 $\delta=\tau^{2/3},\ r=1$ 得到。该证明只用 $1/t\ge1$，去掉它不改变下界。以下证明上界。

## 1　平方差和路径上的时间增量

写 $t=t_s,\ z=y-s,\ l=\log(1/\tau),\ b=\sqrt\tau$。用 [686](686-two-time-ranges.md) 中的常数取 $0<\epsilon<1/4$，使 $C_2+L-c/\epsilon\le-1$。考虑以下两个集合
$$
 \begin{aligned}
 E_1&=\{a\le t<b,\ z\ge\tau^{7/10},\ B\le\tau^{-3/8}\},\\
 E_2&=\{t\ge b,\ z>\epsilon,\ |z_t-|X||\le 2\sqrt\tau\}.
 \end{aligned}
$$
由 [668](../653-670/668-three-intervals.md) 的时间换元，对非负的 $N$，
$$
 \mathbb E\iint_{t<r} K_2(t,r)N(t,r)\,dt\,dr
 =\int d\Pi\int_0^z\lambda(v)\frac{k_c(z-v)}{k_c(z)}
              N(t_s,t_{s+v})\,dv . \tag{2}
$$
这一换元对一般非负可测函数也成立，因为该篇直接计算了两个余量变量的联合时间密度。

在 $E_1,E_2$ 上都取 $h=D_0\tau t l$，$v\in[h,2h]$，$D_0$ 为待固定的大常数。对充分小的 $\tau$，均有 $2h<z/2$ 且 $h/z^2=o(1)$。事实上 $E_1$ 上 $h/z^2\le D_0\tau^{1/10}l$，$E_2$ 上用固定 $\epsilon$。由 $k_c(z)=e^{H^2/2}j_c(z)$ 的显式公式，$k_c(z-v)/k_c(z)$ 有共同正下界。

在 $E_1$ 上，若 $r=t_{s+v}>2t$，则 $N(t,r)=F(t)^2$。当 $t\le r\le2t$ 且 $X\ne0$ 时，$\log D_{|X|}(q)$ 的二阶导数至多 $-1/\tau^2$，见 [678 第 1 节](678-narrow-levels.md)。故 $1/2\le |F(r)/F(t)|\le 2$ 的分位数区间总长度至多 $C\tau$。又 $z_t\le\sqrt2\,l$，在 $r\le2t$ 上换元的导数绝对值至多 $C' t l$。由 $v\mapsto t_{s+v}$ 不缩短距离，例外的 $v$ 长度至多 $C''\tau t l$，这里不需要 $|z_t-|X||$ 的限制。$X=0$ 时 $F=0$，下界平凡。

在 $E_2$ 上由 $t\le1-\epsilon$，可直接应用 [678 式 (1)](678-narrow-levels.md) 比较 $F(r)/r$ 与 $F(t)/t$，例外的 $v$ 长度至多 $C\tau t\sqrt l$。两种情形都可取固定 $D_0$，使区间中至少有 $h/2$ 的长度满足 $N(t,t_{s+v})\ge F(t)^2/4$。将 (2) 限制到这些点得到
$$
 \mathbb E\iint_{t<r} K_2(t,r)N(t,r)\,dt\,dr
 \ge c_2\int_{E_1\cup E_2}\frac{F(t)^2}{\sqrt{\tau t l}}\,d\Pi .
 \tag{3}
$$

## 2　吸收两个范围中的局部项

在 $E_1$ 上，(3) 中乘 $F(t)^2/\sqrt t$ 的系数为 $c_2/\sqrt{\tau l}$，最终大于 $C_2(1+\tau^{-3/8})+1$。在 $E_2$ 上，乘 $F(t)^2/t$ 的系数至少为 $c_2\tau^{-1/4}/\sqrt l$，最终大于 $C_2+L+1$。故两处均能吸收 [686 式 (1)](686-two-time-ranges.md) 右端相应项并多出至少 $F(t)^2$。在 $t\ge b,\ z\le\epsilon$ 时，右端自身的系数至多为 $-1$，同样可移到左边。

其余区域作如下控制，同时计入它们对 $I_*$ 本身的贡献。

* $t<a$ 的积分至多 $T_a$。
* $a\le t<b$ 但 $B>\tau^{-3/8}$。用 [684 式 (5)](684-cancel-first-moment.md) 对 $B$ 的版本及 $|F|\le1$，这部分至多 $C a^{-1}e^{-\tau^{-3/4}/4}$。
* $a\le t<b,\ B\le\tau^{-3/8}$ 但 $z<\tau^{7/10}$。有 $k_c(z)\le C e^{-c_3\tau^{-7/10}}$。在 $t_s\ge a$ 处，去掉 $k_c$ 的积分 $\mathbb E[\mathbf1_D\int_{\{0<s<y:t_s\ge a\}}\lambda(s)\,ds]$ 至多 $C/\sqrt a$，来自 [654 第 1 节](../653-670/654-conditional-boundary.md) 的负矩界。故总贡献至多 $C(1+\tau^{-3/8})a^{-1}e^{-c_3\tau^{-7/10}}$。
* $t\ge b,\ z>\epsilon,\ |z_t-|X||>2\sqrt\tau$。此时 $F(t)^2\le C e^{-4/\tau}$，由 [671 式 (2)](../671-675/671-near-unit-tail.md) 贡献至多 $C b^{-3/2}e^{-4/\tau}$。

因为 $\log(1/a)=l^2=o(\tau^{-7/10})$，全部指数误差可被 (1) 中的同一项控制。合并 (3) 和 [686 式 (1)](686-two-time-ranges.md) 即得 (1)。
