# 685　不用指定极限方向的早段估计

2026-12-15。条件定理，解析证明草稿待独立复核。在 [650](../650-652/650-one-point-increment.md) 的最小元中，采用 [684](684-cancel-first-moment.md) 的记号。下面所有常数可以依赖所选模型，但与范数支撑点 $x$ 无关。

## 1　逐点可积与统一幂次是两件事

取内部范数支撑点 $x$，写 $\tau=\sqrt{1-\|x\|^2}$。当 $\tau$ 充分小时，[676 式 (1)](676-linear-noise.md) 对 $x$ 成立，即使没有指定靠近的单位支撑点。

事实上，在 [671 第 1 节](../671-675/671-near-unit-tail.md) 中取 $M=4,\ b=3/8$ 并固定一个足够接近 1 的 $\theta$。当 $\|x\|^2>\theta$，集合 $\{w:|\langle x,w\rangle|>\theta'\}$ 对某个 $\theta'>\theta$ 有正质量，因为它包含 $x$ 的一个范数邻域。于是对 $x$ 附近的试探方向整套证明仍然成立，给出 [671 式 (3)](../671-675/671-near-unit-tail.md) 中幂次 1 的估计，常数允许依赖 $x$。这正是 [676 第 2 节](676-linear-noise.md) 两次取极限所需。由此可对每个这样的 $x$ 使用 [684 第 3 节](684-cancel-first-moment.md)。

另一方面，由 [634 式 (1)](../630-635/634-active-directions.md)，所有支撑点与原方向之间存在共同的正参数 $\theta_0,\gamma_0$，使 $\mu\{w:|\langle x,w\rangle|\ge\theta_0\}\ge\gamma_0$。故存在固定 $0<\eta<1/8$ 使
$$
 \mathbb E[e^{-B^2/16}R_x(p)]\le C p^{1+4\eta},\qquad 0<p\le1 . \tag{1}
$$
由 [655 第 1 节](../653-670/655-gaussian-boundary.md) 的条件正态估计，上界可取 $C p\exp(-\theta_0^2 z_p^2/8)$，再用 $p\ge c_0 e^{-z_p^2}$。这一处的幂次可能很小，但常数统一。

## 2　对两个时间同时极小的部分取上界

取 $\beta=1/2+\eta$。若 $F(t)^2\le R_x(t)$，则
$$
 \boxed{\quad
 \mathbb E\int_0^a (1+B+B_t^+) t^{-\beta} F(t)^2 K(t)\,dt
 \le C a^{3\eta},\qquad 0<a\le1 .
 \quad} \tag{2}
$$
给定数据，由 [684 式 (5)](684-cancel-first-moment.md) 和 [671 式 (2)](../671-675/671-near-unit-tail.md)，
$$
 \int_{p/2}^p(1+B+B_t^+)K(t)\,dt
 \le C p^{-1/2} e^{-B^2/16}.
$$
其中 $B_t^+$ 项用其二次矩与无权积分做 Cauchy 估计。故在此区间用 $F(t)^2\le R_x(p)$ 后对数据平均，由 (1) 得 $C p^{3\eta}$。二进求和得 (2)。

于是 [684 式 (4)](684-cancel-first-moment.md) 的正部满足
$$
 \mathbb E\int_{0<t<r<a} K_2(t,r)\,C(t,r)_+\,dt\,dr\le C' a^{3\eta}. \tag{3}
$$
对 $t<r\le2t$，用 $(r-t)F(r)^2/r$ 放大及 [684 式 (3)](684-cancel-first-moment.md) 的第三式，所得系数至多 $C(1+B)/\sqrt r$。对 $2t<r$，用
$$
 2|F(t)F(r)|\le (r/t)^\beta F(t)^2+(t/r)^\beta F(r)^2.
$$
由于 $r\le2(r-t)$，第一项对 $r$ 积分后由 [684 式 (3)](684-cancel-first-moment.md) 的第一式控制为 $C(1+B_t^+) t^{-\beta}F(t)^2 K(t)$。第二项对 $t$ 积分时先乘 $2(r-t)/r\ge1$ 再用该篇第二式，得到 $C(1+B)r^{-1/2} F(r)^2 K(r)$。对这些上界使用 (2) 得 (3)。

## 3　保留指数因子的版本

若对某个 $d>0$ 和所有 $p\le a$ 有
$$
 \mathbb E[e^{-B^2/16}R_x(p)]\le C p\,e^{-6d}, \tag{4}
$$
则 (2)、(3) 的右边都可改为 $C' a^\eta e^{-3d}$。证明中只需用 (1) 与 (4) 的几何平均 $C''p^{1+2\eta}e^{-3d}$。这个版本将用于排除极少量的早段贡献仍足以决定变分符号的可能。
