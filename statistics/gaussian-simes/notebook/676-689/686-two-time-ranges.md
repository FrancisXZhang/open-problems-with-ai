# 686　只在较小的时刻采用抵消，并保留一项非负积分

2026-12-15。条件定理，解析证明草稿待独立复核。沿用 [685](685-uniform-origin.md) 的最小元、$\eta$ 和内部范数支撑点 $x$。取 [676](676-linear-noise.md) 的 $F$，令
$$
 l=\log(1/\tau),\quad a=e^{-l^2},\quad b=\sqrt\tau,\quad
 L=H+1/c,\qquad
 T_a=\mathbb E\int_0^a(1+B+B_t^+)t^{-1/2-\eta}F(t)^2 K(t)\,dt .
$$
下文只考虑充分小的 $\tau$，使 $a<b<1/4$。使用 [671](../671-675/671-near-unit-tail.md) 的 $d\Pi$，其中 $t=t_s,\ z=y-s$。对 $0<t<r<1$ 定义
$$
 N(t,r)=
 \begin{cases}
 (F(t)-F(r))^2,& a\le t<b,\ r\le2t,\\
 F(t)^2,& a\le t<b,\ r>2t,\\
 tr(F(t)/t-F(r)/r)^2,& t\ge b,\\
 0,& t<a.
 \end{cases}
$$
则存在固定 $C_1,C_2$ 使
$$
 \boxed{\begin{aligned}
 \mathbb E\iint_{t<r} K_2(t,r)N(t,r)\,dt\,dr
 \le{}& C_1(T_a+e^{-1/\tau})\\
 &+C_2\int_{\{a\le t<b\}}(1+B)\frac{F(t)^2}{\sqrt t}\,d\Pi\\
 &+\int_{\{t\ge b\}}(C_2+L-c/z)\frac{F(t)^2}t\,d\Pi .
 \end{aligned}} \tag{1}
$$

## 1　相距至少一倍的时间

对 $r>2t,\ r\ge a$，有
$$
 \mathbb E\iint_{\{r>2t,\ r\ge a\}}
              K_2(t,r)|F(t)F(r)|\,dt\,dr\le C e^{-1/\tau}. \tag{2}
$$
事实上 $|F(t)|\le\phi((z_t-|X|)/\tau)$，故乘积至多
$C\exp[-(z_t-z_r)^2/(4\tau^2)]$。若 $t\ge a^4$，有 $z_t\le\sqrt8\,l$，由 [678 第 2 节](678-narrow-levels.md) 的尾概率比值估计得 $z_t-z_r\ge c_1/l$。由 [684 式 (1)](684-cancel-first-moment.md)，
$$
 \int_{2t}^1 K_2(t,r)\,dr\le L K(t)/t\quad(t<1/2).
$$
在 $t\ge a^4$ 上积分至多 $C a^{-6}$，使用 [671 式 (2)](../671-675/671-near-unit-tail.md)。乘上 $C e^{-c_2/(\tau^2 l^2)}$ 已足够。

若 $t<a^4$，用 $t\ge c_3 e^{-z_t^2}$，$z_r\le\sqrt{2}\,l$，可得 $z_t-z_r\ge c_4\sqrt{\log(1/t)}$。此时乘积至多 $C t^{c_5/\tau^2}$，对充分小的 $\tau$ 又至多 $C t^2 e^{-1/\tau}$。同样的核上界及 $\int tK(t)\,dt\le C$ 即得 (2)。

## 2　按较小时刻拆开

在 [676 式 (1)](676-linear-noise.md) 中，将右侧减去左侧，结果非负。仅对较小时刻 $t<b$ 使用 [684 第 3 节](684-cancel-first-moment.md) 的抵消。

* 局部项在 $t<b$ 由 [684 式 (2)](684-cancel-first-moment.md) 控制为 $(B+1/c)F(t)^2 K(t)/\sqrt t$。其中 $t<a$ 的部分至多 $C T_a$。在 $t\ge b$ 保留路径系数 $L-c/z$。
* 当 $t<b,\ r<a$ 时，未保留负项。由 [685 第 2 节](685-uniform-origin.md) 证明 (3) 时各上界之和，正部至多 $C T_a$。
* 当 $t<b,\ r\ge a,\ r>2t$ 时，由 [684 式 (4)](684-cancel-first-moment.md) 保留 $t\ge a$ 时的 $-F(t)^2$。交叉项用 (2)，其余负项舍去。
* 当 $t<b,\ r\ge a,\ r\le2t$ 时，由同一式保留 $t\ge a$ 时的 $-(F(t)-F(r))^2$。余项 $(r-t)F(r)^2/r$ 按 [684 式 (3)](684-cancel-first-moment.md) 最后一式积分。对 $a\le r<b$ 用 $R(r)\le B\sqrt r$，对 $b\le r<2b$ 只用 $R(r)\le A$，所以系数分别至多为 $C(1+B)/\sqrt r$ 及 $C(1+A)/r$。这里包括 $t<a\le r$ 以及 $t<b\le r$ 的贡献。
* 在 $t\ge b$ 保留原负平方差。

以上各局部积分可把时间边际 $K(t)\,dt$ 和对数据的期望换成 $d\Pi$。把保留的负项移到另一边，得到 (1)。
