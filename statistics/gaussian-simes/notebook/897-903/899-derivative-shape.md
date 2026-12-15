# 899　三阶导数的一项凸性

2026-12-15。解析证明草稿，待独立复核。使用 [898](898-tail-derivatives.md) 的记号，$1/5\le r\le1/3$。本篇撇号均对 $x$ 求导。将证
$$
             \boxed{\qquad (e^{\beta x}P'(x))''>0\quad(x>0).\qquad} \tag{1}
$$

## 1　非负积分表示

对 $v\ge0$，有
$$
 u_v(x)=\frac12\int_0^\infty
            \frac{1-e^{-xs}}{(v^2+s)^{3/2}}\,ds. \tag{2}
$$
事实上，令 $z=\sqrt{2x}$。在 $z\int_0^\infty e^{-vz b-b^2/2}\,db$ 中置 $b=z(\sqrt{v^2+s}-v)$，得到 $x\int_0^\infty e^{-xs}(v^2+s)^{-1/2}ds$。以 $1-e^{-xs}$ 作原函数分部积分即可。即使 $v=0$，零端边界项也是 $O(\sqrt{s})$。对 $x>0$ 的任意紧子区间，(2) 可逐次求导。靠近 $s=0$，每次至少有一因子 $s$，在无穷远则有指数衰减。

由于 $l<k$ 且 $2c^2\le8/9$，有
$$
 V(x)=\int_0^\infty (1-e^{-xs})w(s)\,ds,\qquad
 w(s)=\tfrac12[(l^2+s)^{-3/2}-2c^2(k^2+s)^{-3/2}]>0 .
$$
因此 $V,V'$ 严格为正。此处在 $r=1/3$ 时仍成立，$u_0(x)=\sqrt{\pi x}$。

## 2　指数加权后求导

由 898 式 (3)，
$$
 e^{\beta x}P'(x)
 =e^{D x}\{\delta C+a(\delta V+V')\}
                -\beta L+a(u_L'-\beta u_L).
$$
右端最后一项的二阶导数严格为正，因为 (2) 给出 $u_L'''>0$、$u_L''<0$。第一项的二阶导数除以 $e^{D x}$ 等于
$$
 \begin{aligned}
 &D^2\delta(C+aV)\\
 &\quad+a\int_0^\infty s e^{-xs}
       [s^2-(2D+\delta)s+D^2+2D\delta]w(s)\,ds .
 \end{aligned}
$$
方括号是
$$
       (s-D-\delta/2)^2+\delta(D-\delta/4)\ge0 ,
$$
因为 $0\le\delta\le D/10$。由此得到 (1)。特别地，在 $\delta=0$ 端点无需除以 $\delta$。

## 3　变号顺序

当 $x\downarrow0$ 时，$u_v'(x)\sim \sqrt\pi/(2\sqrt x)$，由 $M(0)=\sqrt{\pi/2}$ 及光滑性可知。所以 $P'(x)\sim a(2-2c^2)\sqrt\pi/(2\sqrt x)>0$。当 $x\to\infty$ 时 $P(x)\to\infty$。若 $\delta>0$ 直接用第一项的 $C>0$，若 $\delta=0$ 则 $l=0$，用 $u_0(x)=\sqrt{\pi x}$ 和 $u_k(x)\le1/k$。

还必须有 $P'<0$ 的点。否则 $P$ 不减，由 $U(\infty)=0$ 可得
$$
       U(0)=\int_0^\infty g(z)P(z^2/2)\,dz\ge P(0)>U(0).
$$
于是 $e^{\beta x}P'(x)$ 在正半轴有依次为正、负、正的三处值。严格凸性保证恰有两个零点，其间为负，其余为正。故 $P$ 严格先增、再减、再增。
