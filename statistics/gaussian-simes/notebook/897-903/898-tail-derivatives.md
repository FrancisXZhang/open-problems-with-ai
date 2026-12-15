# 898　对称三元尾概率的三次导数

2026-12-15。解析证明草稿，待独立复核。沿用 [897](897-triple-ratio.md) 的 $T,G,g$。本篇在 $1/5\le r\le1/3$ 上推导常微分关系，$r=1/3$ 时一个标准化门槛恰为零。以下 $G$ 在零处取 1。

## 1　记号与一次求导

设
$$
 a=\frac{2r}{1-r},\quad c=\frac{1-r}{1+r}=\frac1{1+a},\quad
 t=\sqrt c,\quad \gamma=1-c,\quad
 k=\sqrt{\frac{1-r}{(1+r)(1-2r)}},\quad
 l=(1-a)k,\quad L=(1+a)k .
$$
于是 $1/2\le a\le1,\ 0\le l<k<L,\ k>1$。写
$$
 h(z)=\Pr(\min(|Z_2|,|Z_3|)\ge z\mid Z_1=z),\qquad
 x=z^2/2,\quad z\ge0 .
$$
有 $T(0)=h(0)=1$ 及 $T'(z)=-3g(z)h(z)$。这里 $h$ 的条件值与两个门槛一起移动，区别于 **固定门槛** 时的 $H$。

## 2　第二层

给定 $Z_1=z$ 后，$Z_2,Z_3$ 各自的均值为 $-rz$，方差为 $1-r^2$，相关为 $-r/(1-r)$。标准化到均值零、方差一的固定二元分布后，各自两条边界为 $-tz,z/t$。给定 $Z_1=z,Z_2=b$ 后，$Z_3$ 的均值与方差分别为
$$
               -\frac r{1-r}(z+b),\qquad k^{-2}.
$$
因此 $b=-z$ 时第三项通过的概率为 $G(kz)$，$b=z$ 时为 $(G(lz)+G(Lz))/2$。把两个坐标的移动边界合计，
$$
 -h'(z)=2t\phi(tz)G(kz)+t^{-1}\phi(z/t)[G(lz)+G(Lz)]
       =\frac{g(z)}{2t}U(z),
$$
$$
 U(z)=2c e^{\gamma x}G(kz)+e^{-ax}[G(lz)+G(Lz)] . \tag{1}
$$
$U(0)=2(c+1)$，且 $U(z)\to0$，因为 $k^2>\gamma$。$h(z)\to0$ 也由标准化的第一条边界直接得到。

## 3　第三层

设 $M(b)=\bar\Phi(b)/\phi(b)$，$u_v(x)=\sqrt{2x}\,M(v\sqrt{2x})$，$v\ge0$。下面的三个指数差满足
$$
 \begin{aligned}
 k^2&=\frac{2+a}{(2-a)(1+a)},\\
 \delta&=1+\gamma-k^2=1-a-l^2
        =\frac{2a(1-a)}{(2-a)(1+a)}\ge0,\\
 D&=L^2-l^2=4ak^2>0,\qquad
 \beta=D-\delta=L^2+a-1>0 .
 \end{aligned} \tag{2}
$$
例如 $\delta/D=(1-a)/(2(2+a))\le 1/10$。定义 $P$ 的自变量为 $x=z^2/2$，使
$$
        U'(z)=-g(z)P(z^2/2).
$$
对 (1) 求导，三处 $G$ 的导数给出 $e^{\delta x}(2ck+l)+e^{-\beta x}L$。两个指数因子的导数贡献
$$
 -2c\gamma e^{\delta x}u_k(x)+
        a e^{\delta x}u_l(x)+a e^{-\beta x}u_L(x),
$$
因为 $G(b)/g(b)=M(b)$。用 $\gamma=ac$ 合并，得
$$
 \boxed{\quad
 P(x)=e^{\delta x}[C+a V(x)]+e^{-\beta x}[L+a u_L(x)],
 \quad C=2ck+l,\quad V=u_l-2c^2 u_k .
 \quad} \tag{3}
$$
特别地 $P(0)=2(c+1)k>U(0)$。若直接以 $q=G(z)$ 为自变量，以上三层等式就是
$$
 \frac{dT}{dq}=3h,\qquad
 \frac{d^2T}{dq^2}=\frac{3U}{2t},\qquad
 \frac{d^3T}{dq^3}=\frac{3P}{2t}.
$$
[899](899-derivative-shape.md) 控制最后一层的导数变号次数，再由 [900](900-ratio-sign.md) 逐层积分。
