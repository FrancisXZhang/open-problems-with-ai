# 442　保持条件正态分布的中心不动

2026-12-14。解析推导，待独立复核。沿用 [441](441-future-matrix.md) 的区间，但本篇的下标集 $I$ 不需要结束时间条件。写
$$
 L=a^{1/2+3\gamma/4},\qquad \sigma^2=L/a,\quad b=\sqrt{1-\sigma^2},
 \qquad B_{I,a}=P_b H_I(a).
$$
$P_b f(Y)=\mathbb E_{Y'} f(bY+\sqrt{1-b^2}Y')$，$Y'$ 是独立标准高斯。与 [430](../428-438/430-frozen-scores.md) 一样，定义
$$
 B_{I,a}=\sum_{i\in I}w_i e^a
 \left[\Phi((bZ_i-z(a))/\sigma)+\Phi((-bZ_i-z(a))/\sigma)\right] .
$$
将括号中各个 $\Phi(u)$ 在 $u>0$ 时换成 $1/2+\phi(0)u$，得到 $C_{I,a}$，它非负、偶、凸。因 $\sigma^2 z(a)^2\ge L$，沿用 430 式 (1) 有
$$
 B_{I,a}\le\mathcal M,\qquad
 0\le C_{I,a}-B_{I,a}\le C e^{-cL}\mathcal M,\qquad
 \mathbb E(C_{I,a}-B_{I,a})\le C e^{-cL}\sum_{i\in I}w_i .\tag{1}
$$

## 1　改变用来比较的噪声

在每个 $a\le t\le e_0$ 处另取
$$
 b_t=b\,z(a)/z(t),\qquad \sigma_t^2=1-b_t^2 .
$$
这里 $b_t$ 只用于本段内部的估计。各段起点真正用来作停止比较的系数 $b=\sqrt{1-a^{-1/2+3\gamma/4}}$ 随 $a$ 递增。主张
$$
 |P_{b_t} H_I(t)-B_{I,a}|
 \le C\mathcal M\, (e_0-a)/L .\tag{2}
$$
设 $\mu=b_t z(t)=b z(a)$，$\phi_u$ 为标准差 $u$ 的一维中心正态密度。把单项函数写成其零点值加上导数的积分。合并权重，利用
$\phi(x)\phi_{\sigma_t}(z(t)-b_t x)=\phi(z(t))\phi_{\sigma_t}(x-b_t z(t))$，得到
$$
 \begin{aligned}
 P_{b_t}H_I(t)
 &=w(I)e^t G(z(t)/\sigma_t)\\
 &\quad+b_t R(z(t))\int_0^\infty
  \frac{H_I(T(x))}{R(x)}
    \big[\phi_{\sigma_t}(x-\mu)-\phi_{\sigma_t}(x+\mu)\big]\,dx ,
 \qquad w(I)=\sum_{i\in I} w_i .
 \end{aligned}\tag{3}
$$
因此两个密度的中心都固定。$z(t)^2-z(a)^2\le 2(t-a)$，且 $z(a)^2\ge a$，所以
$$
 0\le\log(\sigma_t/\sigma)\le C(t-a)/L,\qquad
 |\log(b_t R(z(t))/(b R(z(a))))|\le C(t-a)/a .
$$
后一式用 $0\le(R(z(t))^2)'\le2$。两端零点项都至多 $C e^{-ca}$。为使 (2) 在极短区间也成立，沿 $t$ 求导，$0\le(\log\sigma_t)'\le C/L$，故零点项的导数绝对值也至多 $C e^{-ca}$。

对 $\sigma\le u\le\sigma_t$，
$$
 |\partial_{\log u}\phi_u(v)|\le(1+v^2/u^2)\phi_u(v).
$$
上式右侧在 $v=x\pm\mu$ 时，与 $1/R(x)$ 的乘积在 $x\ge0$ 的积分至多 $C/\sqrt a$。事实上 $x\ge\mu/2$ 时用 $R(x)\ge x$，另一区间用 $R(x)\ge R(0)$ 与正态尾。密度本身也满足相同积分界。由 (3) 即得 (2)。这里保持中心固定使误差取决于段长除以 $L$。

## 2　导数的非减包络

对 $x\ge0$ 令
$$
 g_a(x)=\frac{e^a b}{\sigma\sqrt a}\phi((z(a)-b x)_+/\sigma).
$$
逐项有 $|\partial_{Z_j} C_{I,a}|\le\sqrt a\,w_j g_a(|Z_j|)$。这是两项非负导数大小之差的绝对值不超过较大者。定义非负测度 $\nu_a$，在 0 处有质量 $g_a(0)$，在 $s=T(x)>0$ 处由 $G(x)g_a'(x)\,dx$ 推前得到。于是
$$
 g_a(x)=\int_{[0,\infty)} e^s\mathbf1_{\{T(x)\ge s\}}\,\nu_a(ds),\quad
 \nu_a([0,\infty))\le C,\qquad
 \nu_a([a/2,a]^c)\le C e^{-cL} .\tag{4}
$$
总质量等于 $\mathbb E g_a(|N|)$，$N$ 标准正态。对 $x\le z(a)/b$，$2\phi(x)g_a(x)=b R(z(a))\phi_\sigma(x-\mu)/\sqrt a$。在更大的 $x$ 上用
$e^a G(z(a)/b)\le \exp(-c L)$，故总质量有界。

对下端截断 $x_0=z(a/2)$，该段测度质量至多
$2\int_0^{x_0} \phi(x)g_a(x)\,dx+G(x_0)g_a(x_0)$。
因 $z(a)-z(a/2)\ge c\sqrt a$ 且 $1-b=o(1)$，两项均至多 $C e^{-c a}$，边界项用 $G(x_0)=2\phi(x_0)/R(x_0)$。上端质量至多 $2\int_{z(a)}^\infty\phi(x)g_a(x)\,dx$，此处 $(z(a)-\mu)/\sigma\ge c\sqrt L$。这证明 (4)。特别地 $\sum_j w_j g_a(|Z_j|)\le C\mathcal M$，对任意确定输入也成立。
