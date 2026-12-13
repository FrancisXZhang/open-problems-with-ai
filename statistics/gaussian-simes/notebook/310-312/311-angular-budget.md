# 311　两个共同因素的方向和半径

2026-12-13。解析证明草稿，待独立复核。沿用 [310](310-restricted-ranks.md) 的记号和参数限制，取 $d=2$，$0<c\le b_i^2\le B<1$。本篇将 310 式 (2) 的前两项放在同一条射线上计算。[312](312-two-factors.md) 给出覆盖连续区间的数值上界。

## 1　条件尾概率

记 $a=G^{-1}(\alpha)$，选择 $R>a$。取 $b\in[\sqrt c,\sqrt B]$，$\sigma=\sqrt{1-b^2}$，$0\le x\le R$，$z\ge a$。需要常数 $C$ 使
$$
 \frac{\bar\Phi((z-bx)/\sigma)+\bar\Phi((z+bx)/\sigma)}{G(z)}
 \le C e^{x^2/2}. \tag{1}
$$
取 $b_*=\sqrt B,\ \sigma_*=\sqrt{1-B}$。以下值或其任意上界均可用作 $C$，
$$
 \max_{a\le z\le R/b_*}
 e^{-R^2/2}\frac{\bar\Phi((z-b_*R)/\sigma_*)}{G(z)}
 +\frac{G(a/\sqrt{1-c})}{2\alpha}. \tag{2}
$$

**风险率的两个性质。** 对实数 $z$ 写 $h(z)=\phi(z)/\bar\Phi(z)$，于是 $h'=h(h-z)>0$。正半轴上 $h(z)<z+1/z$，故 $h(z)/z$ 递减。还需要 $h'$ 在实轴严格递增。给定标准正态 $X>z$，其超出量 $D=X-z$ 的均值为 $h(z)-z$，方差为 $1-h'(z)$，由一次分部积分可得。由于 $h$ 递增，超出量的尾函数满足 $Q(u+v)<Q(u)Q(v)$，$u,v>0$。在正象限积分即得 $\mathbb E D^2/2<(\mathbb E D)^2$，所以
$$
 h''(z)=h(z)\big[(h(z)-z)^2-(1-h'(z))\big]>0 .
$$

**证明 (2)。** 负侧乘上 $e^{-x^2/2}$ 后至多为 $G(z/\sqrt{1-c})/(2G(z))$，随 $z$ 递减。正侧记为
$$
 J=e^{-x^2/2}\bar\Phi(y)/G(z),\qquad y=(z-bx)/\sigma .
$$
当 $z\to\infty$ 时 $J$ 一致趋零，这是因为分子至多为 $\bar\Phi((z-R)/\sqrt{1-c})$（$z>R$）。故最大值可取到。在任一最大点，
$$
 \partial_z\log J=h(z)-h(y)/\sigma\le0
$$
且 $z>a$ 时等于零。令 $h(y_0)=\sigma h(z)$，由风险率的值域为 $(0,\infty)$ 可知 $y_0$ 存在唯一。于是 $y\ge y_0$，$y_0<z$，且
$$
 h'(z)>h'(y_0)\quad\Longrightarrow\quad
 b^2h(z)>z-\sigma y_0\ge bx .
$$
因此 $\partial_x\log J=-x+b h(y)/\sigma>0$，最大点必有 $x=R$。若 $z>a$，则 $h(y)=\sigma h(z)<h(\sigma z)$，故 $y<\sigma z$，即 $R>bz$。若 $z=a$，也有 $R>bz$。而 $\partial_b y=(bz-R)/\sigma^3<0$，故最大点必有 $b=b_*$，此时 $z<R/b_*$。这就证明了 (2)，包括 $c=B$ 时的退化区间。

## 2　凸集与小排名积分

令 $D_0=\alpha C/t<1$，
$$
 K=\left\{y:\ \|y\|\le R,\quad
 D_0\sum_i w_i\exp(\langle v_i,y\rangle^2/2)\le1\right\}.
$$
这是中心对称凸集。对任意 $0<q\le1$，用 (1) 及 $z=G^{-1}(\alpha q)$，就有 310 式 (1)。假设 $r_*=\sqrt{2\log(1/D_0)}<R$，则 $K$ 含半径 $r_*$ 的闭圆盘。

回到 $s=G^{-1}(e\alpha q_0)>0$。对 $x\in[0,R]$，取
$$
 \sigma_0=\sqrt{1-c},\quad
 \beta(x)=\min(\sqrt B,\max(\sqrt c,x/s)),\qquad
 u(x)=\frac{s-\beta(x)x}{\sqrt{1-\beta(x)^2}} .
$$
对实数 $v$ 写
$$
 J_1(v)=\phi(v)-v\bar\Phi(v),\qquad
 J_2(v)=(1+v^2)\bar\Phi(v)-v\phi(v),
$$

$$
 D(v)=(s+1/s)\sigma_0 J_1(v)+\sigma_0^2 J_2(v)/2,\qquad
 A(x)=\frac{D(u(x))+D(s/\sigma_0)}{\alpha q_0}. \tag{3}
$$
则 $A$ 非负不减，且 $A_i(y)\le A(|\langle v_i,y\rangle|)$，$y\in K$。

事实上，对任意实数 $w$，对 $h(z)\le z+1/s$ 在 $z\ge s$ 上积分可得
$$
 (T(w)-T(s))_+\le (s+1/s)(|w|-s)_+ + (|w|-s)_+^2/2 .
$$
右边可分成两侧正部之和，因为它们不同时为正。对标准正态 $N$，$J_j(v)=\mathbb E (N-v)_+^j$，$j=1,2$，所以均为非负递减函数。正侧标准化门槛 $(s-bx)/\sqrt{1-b^2}$ 关于 $b$ 的导数符号为 $bs-x$，因此最小值是 $u(x)$，随 $x$ 不增。负侧标准化门槛至少为 $s/\sigma_0$。两侧的剩余标准差均不超过 $\sigma_0$。代入即得 (3) 的比较。

## 3　将两笔概率合在一条射线上

取平面单位方向 $\theta$，令 $r=r(\theta)$ 为射线在 $K$ 中的最大半径。记 $p_i^\theta=|\langle v_i,\theta\rangle|$，$U(r)=e^{-r^2/2}$。取任意连续函数 $\ell\ge0$ 满足 $\ell(R)=0$。在 $r\in[r_*,R]$ 及 $0\le p\le1$ 上定义
$$
 V(r,p)=
 \frac{(1-\ell(r))U(r)+D_0\ell(r)e^{-r^2(1-p^2)/2}}{\alpha}
 +\int_0^r A(vp)\,v e^{-v^2/2}\,dv .
$$
则对任意多个方向和权重，
$$
 \boxed{\quad
 \frac F\alpha\le
 \frac2\pi\int_0^{\pi/2}\max_{r_*\le r\le R}V(r,\cos\gamma)\,d\gamma
 +\frac{e^{-H}}{\alpha(1-e^{-H(\rho-1)})} .\quad} \tag{4}
$$

给定 $Y$ 的方向，半径的尾概率为 $U$。若 $r<R$，必须有 $D_0\sum_i w_i\exp(r^2(p_i^\theta)^2/2)=1$。若 $r=R$，有 $\ell(r)=0$。两种情形都给出恒等式
$$
 \sum_i w_i\big[(1-\ell(r))U(r)+D_0\ell(r)e^{-r^2(1-(p_i^\theta)^2)/2}\big]=U(r).
$$
这一步允许 $\ell>1$。故 310 式 (2) 的前两项除以 $\alpha$，在此方向上的贡献合计至多为 $\sum_i w_i V(r(\theta),p_i^\theta)$。每项可分别对半径取上确界。对均匀方向积分时，每个 $p_i^\theta$ 都与 $\cos\gamma$ 同分布，其中 $\gamma$ 在 $[0,\pi/2]$ 上均匀。相加得到 (4)。最大值在积分之前取，保留了同一项中集合 $K$ 外的概率与 $K$ 内的小排名贡献对半径的共同依赖。这里没有把不同 $p_i^\theta$ 当作独立随机变量。
