# 654　任意固定位置的边界系数，及一个带指数的条件上界

2026-12-14。解析证明草稿，待独立复核。续 [653](653-weighted-time.md)，本篇仍固定 $\nu$，只对零漂移辅助运动取期望。记
$$
 d=\Pr(D),\qquad B=\sup_{0<t\le1}\frac{R(t)}{\sqrt t},\qquad
 I_p=\int_{(0,1]}\frac{dR(r)}{p\vee r},\qquad 0<p\le1 .
$$
$B$ 可为无穷。写 $F_p(s)=\Pr(D,\ m(p)\le s)$。

## 1　用小余量的概率控制它自己的负矩

有
$$
 \boxed{\begin{aligned}
 F_p(s)&\le 128\,\frac{s}{p}\, e^{-B^2/4} &&(s>0),\\
 F_p(s)&\le 48\,\frac{s}{\sqrt p}\,I_p &&(0<s\le p/2).
 \end{aligned}} \tag{1}
$$
先看 $d$。对任意 $t>0$，$D$ 要求 $T_{R(t)}<t$，反射式给出 $d\le2\bar\Phi(R(t)/\sqrt t)\le e^{-R(t)^2/(2t)}$。因而 $d\le e^{-B^2/2}$。若 $d=0$ 直接成立，以下设 $d>0$。由非负积分
$$
 I_p=A+\int_p^1 R(t)t^{-2}\,dt\le 2B/\sqrt p .
$$

在 [653 式 (2)](653-weighted-time.md) 中取 $k=1$。因 $m(r)\le z=m(p\vee r)$，内部积分区间包含在 $[(z-s)_+,z]$。用分母中的 $\tau(p\vee r)-z+v\ge(p\vee r)/2$ 及
$$
 \int_{(z-s)_+}^z v^{-1/2}\,dv\le2s/\sqrt{z\vee s},\qquad z\ge m(p),
$$
得到
$$
 \frac{F_p(s)}s\le 2I_p\,
    \mathbb E[\mathbf1_D(m(p)\vee s)^{-1/2}]
 \qquad(0<s\le p/2). \tag{2}
$$
为避免循环使用待证的可积性，先取 $\epsilon>0$，记 $L_\epsilon=\sup_{s\ge\epsilon} F_p(s)/s<\infty$。当 $s\ge\epsilon$ 时，按水平集积分
$$
 \mathbb E[\mathbf1_D(m(p)\vee s)^{-1/2}]
 \le\int_0^\infty \min(d,L_\epsilon u^{-2})\,du
 =2\sqrt{d L_\epsilon}.
$$
这是因为 $u^{-2}\le s$ 时相应的严格上尾事件为空。$s>p/2$ 直接用 $F_p(s)/s\le2d/p$。从而
$$
 L_\epsilon\le 2d/p+4I_p\sqrt{d L_\epsilon}
 \le 2d/p+\tfrac12 L_\epsilon+8I_p^2 d .
$$
令 $\epsilon\downarrow0$，
$$
 L_0=\sup_{s>0} F_p(s)/s
 \le(4/p+16I_p^2)d
 \le (4+64B^2)e^{-B^2/2}/p .
$$
用 $(4+64u)e^{-u/4}\le128$ 得第一界。再将 $L_0\le128/p$ 代入 (2) 及负矩界，得第二界。特别地
$\mathbb E[\mathbf1_D m(p)^{-1/2}]\le2\sqrt{d L_0}$。

## 2　边界系数是一份正测度的尾部

令 $k$ 为有界连续非负函数。对任意 $p>0$ 有
$$
 \boxed{\quad
 \lim_{s\downarrow0}\frac{B_p(s;k)}s
 =\Lambda_{\nu,k}([p,1]),\quad
 \Lambda_{\nu,k}(E)=\frac1{\sqrt{2\pi}}\,
 \mathbb E\left[\mathbf1_D\int
 \frac{\mathbf1_{\{\tau(r)\in E\}} k(y-m(r))}
      {\tau(r)\sqrt{m(r)}}\,dR(r)\right].
 \quad} \tag{3}
$$
该测度在远离零的紧集上有限，未要求在整个 $(0,1]$ 有限。

证明。固定 $r$ 及一条通过的路径。沿用 [653 式 (2)](653-weighted-time.md) 的 $q=p\vee r$、$z=m(q)>0$。若 $m(r)<z$，当 $s$ 足够小时 $\mathcal I$ 为空。若 $m(r)=z$，则因 $m(p)>0$，最终 $\mathcal I$ 除端点外就是 $[z-s,z]$，除以 $s$ 后积分趋于
$$
 \frac{k(y-z)}{\tau(q)\sqrt z}.
$$
而 $m(r)=m(p\vee r)$ 恰当且仅当 $\tau(r)\ge p$，此时 $\tau(q)=\tau(r)$。第 1 节在取期望前得到的支配函数为
$2\|k\|_\infty\mathbf1_D/((p\vee r)\sqrt{m(p)})$，对 $dR$ 及路径联合可积。故支配收敛给出 (3)，包括 $p$ 为原子或等于 1 的情形。

(3) 在给定数据后是逐点结论。将 $p$ 换成随机试探项后，(1) 中的 $1/p$ 对均匀边际不可积。[下一篇](655-gaussian-boundary.md)证明只要试探项与原表有非零相关，就能利用第一界的指数因子。独立情形另作处理。
