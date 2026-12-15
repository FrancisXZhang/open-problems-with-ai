# 926　负相关直到奇异端点的两个统一界

2026-12-15。解析证明草稿，附有限常数的区间核验，待独立复核。沿用 [897](../897-903/897-triple-ratio.md) 的三元组和两种尾部平均。令三条相关系数均为 $-r$，其中
$$
    1/3\le r\le1/2,\qquad 0<u<v<d\le 1/10,\qquad
    b=G^{-1}(u),\quad y=G^{-1}(v),\quad z=G^{-1}(d).
$$
令 $z_0=1.64$，则 $b>y>z>z_0$。设
$$
 \begin{aligned}
 H(x)&=\Pr(\min(|Z_2|,|Z_3|)\ge z\mid Z_1=x),\\
 K_y(x)&=\Pr(\min(|Z_2|,|Z_3|)\ge z\ \lor\
                      \max(|Z_2|,|Z_3|)\ge y\mid Z_1=x),\\
 \langle f\rangle_l&=G(l)^{-1}\int_l^\infty g(x)f(x)\,dx .
 \end{aligned}
$$
本篇将证
$$
 \boxed{\quad L(v)=\langle H\rangle_z-\langle H\rangle_y
                          \le 0.205(d-v).\quad} \tag{1}
$$
$$
 \boxed{\quad J(u,v)=\langle K_y\rangle_b-\langle K_y\rangle_y
                          \ge 0.29(v-u).\quad} \tag{2}
$$
与 [920](../918-923/920-negative-tail.md) 相比，这里没有 $v\ge d/3$ 的条件。两个常数的选择是为了与 [925](925-block-maxima.md) 配合。

## 1　只估计第一条边界的负贡献

先取 $r<1/2$，写 $\sigma^2=1-r^2$。给定 $Z_1=x$ 后，另外两项的均值均为 $-rx$，方差为 $\sigma^2$。对 $H$ 用 [897 式 (4)](../897-903/897-triple-ratio.md) 的平移求导。绝对值门槛 $z$ 的负端点贡献非负，正端点贡献的绝对值至多为该点的条件密度乘 $r$。合计两个标签，对 $x\ge z$ 有
$$
                   H'(x)\ge-\frac{2r}{\sigma}\phi((z+rx)/\sigma).
$$
因此对 $s\ge x\ge z$，
$$
 H(x)-H(s)\le G((z+rx)/\sigma)
                \le G(\sqrt2 z).
$$
第二步用 $(1+r)/\sigma\ge\sqrt2$。对 $z\le x\le y$，在 $s\ge y$ 上取尾部平均，得
$$
 L(v)=\frac1d\int_z^y g(x)\big[H(x)-\langle H\rangle_y\big]\,dx
             \le\frac{G(\sqrt2 z)}{G(z)}(d-v).
$$
比值 $G(\sqrt2 z)/G(z)$ 对 $z>0$ 递减，因为 $\lambda=g/G$ 严格递增，由 $\lambda'=\lambda(\lambda-z)>0$ 得到。在 $z_0$ 处比值小于 $0.205$，故有 (1)。

## 2　第二条边界的正贡献

以下 $x\ge y$。由 897 式 (4)，$K_y'(x)$ 非负。只保留其中门槛为 $y$ 且另一项的绝对值小于 $z$ 的积分，另一积分非负。记
$$
 f_\pm=\phi((y\pm rx)/\sigma)/\sigma,\qquad
 C_\pm=\Pr(|Z_3|<z\mid Z_1=x,Z_2=\pm y).
$$
负端点使用 $f_-$，故
$$
                        K_y'(x)\ge2r(f_- C_- - f_+ C_+).
$$
只考察 $G(x)\ge G(y)/5$ 的部分。由 $\lambda(s)\ge s$ 积分，
$$
 x\le X(y):=\sqrt{y^2+2\log5},\qquad
 x-y\le X(z_0)-z_0<0.8 .
$$
这里 $X(y)-y$ 递减。因此 $rx<y$，$x\ge y$ 给出
$$
 f_-\ge\phi(y/\sqrt2)/\sigma,\qquad
 \frac{f_+}{f_-}=e^{-2rxy/\sigma^2}\le e^{-3z_0^2/4}.
$$
其中 $(1-r)/\sigma\le1/\sqrt2$。给定前两项后第三项的均值和方差为
$$
                 -\frac{r}{1-r}(x\pm y),\qquad
                 1-\frac{2r^2}{1-r}\le2/3 .
$$
在 $-y$ 处，均值介于 $-0.8$ 与 0 之间。在 $+y$ 处，均值至多为 $-y\le-z$，故 $C_+\le1/2$。从而
$$
 C_--\frac{f_+}{f_-}C_+
 \ge 1-\bar\Phi((z_0-0.8)\sqrt{3/2})
       -\bar\Phi(z_0\sqrt{3/2})-\tfrac12 e^{-3z_0^2/4}>0.75 .
$$
由于 $2r/\sigma\ge1/\sqrt2$，在 $G(x)\ge G(y)/5$ 且 $x\ge y$ 时
$$
                     K_y'(x)\ge\frac{0.75}{\sqrt2}\phi(y/\sqrt2). \tag{3}
$$

## 3　对任意两个尾部起点的比较

令 $q=u/v\in(0,1)$。对递增函数 $K_y$，将它写成起点值加导数积分，两种尾部平均之差恰为
$$
 J(u,v)=\int_y^\infty K_y'(x)
             \left[\min\left(1,\frac{G(x)}u\right)-\frac{G(x)}v\right]dx .
$$
只取 $p=G(x)/v\in[1/5,1]$。此时 $-dx=dp/[p\lambda(x)]$。对 $y\ge z_0$ 有
$$
 \lambda(x)\le x+1/x\le X(y)+1/X(y)\le (7/4)y.
$$
第二步因为 $x>1$。最后一步两边除以 $y$，左侧两项均递减，在 $z_0$ 核验即可。又
$$
 \int_{1/5}^1[\min(1,p/q)-p]\frac{dp}p
                      \ge \tfrac45(1-q). \tag{4}
$$
若 $q\le1/5$，左侧为 $\log5-4/5>4/5$。若 $q\ge1/5$，两侧之差为
$$
 D(q)=-\log q-(1-q)(4/5+1/(5q)),\qquad
 D'(q)=(q-1)(4q-1)/(5q^2).
$$
该差的最小值在端点，$D(1/5)>0$ 且 $D(1)=0$。

用 (3)、(4) 并写 $v=G(y)$，可得
$$
 J(u,v)\ge
 \frac{0.75}{\sqrt2}\frac{4/5}{7/4}
       \frac{\phi(y/\sqrt2)}{yG(y)}(v-u).
$$
最后的函数比值递增，因为其对数导数为 $\lambda(y)-y/2-1/y>0$，这里 $y\ge z_0>\sqrt2$。在 $z_0$ 处整个系数大于 $0.29$，得到 (2)。所有有限常数见[核验程序](../checks/check_forced_increments.py)及[结果](../results/forced-increments-checks.txt)。

## 4　奇异端点

让 $r$ 从下方趋于 $1/2$，三元高斯向量依分布收敛到三项和为零的高斯向量。每个尾部平均均可写成固定门槛的联合事件概率除以固定正数。所有事件的边界都包含于有限个单坐标等于固定值的超平面之并，极限分布也给这些超平面零概率。故 (1)、(2) 由连续性延伸到 $r=1/2$。此处没有对奇异分布求密度导数。
