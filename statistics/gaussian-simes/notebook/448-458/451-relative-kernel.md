# 451　把平滑误差写成起点得分的一小部分

2026-12-14。解析推导，待独立复核。在后面的条件积分中，移动后的位置有不同的分布。这里给出相对估计，避免把原样本上的最大值界直接用于移动后的样本。

## 1　噪声和核

取 [450](450-simultaneous-pairs.md) 的 $a,e_0$，$I'$ 为任意确定性下标集。令
$$
 L=a^{1/2+\theta+3\gamma/4},\qquad
 \sigma^2=L/a,\quad b=\sqrt{1-\sigma^2},\quad \mu=b z(a),
 \qquad b_t=\mu/z(t),\qquad \sigma_t^2=1-b_t^2
 \quad(a\le t\le e_0).
$$
用 $P_b f(Y)=\mathbb E_{Y'}f(bY+\sqrt{1-b^2}Y')$，$Y'$ 独立标准高斯。记 $B_{I',a}=P_bH_{I'}(a)$，用 [442](../439-447/442-moving-width.md) 的切线延长得到偶凸函数 $C_{I',a}$。因 $\sigma^2 z(a)^2\ge L$，该篇式 (1) 仍适用。这里 $L/a\to0$，$(e_0-a)/L\le C a^{-\gamma/4}$。

对任意固定 $D>0$，$u\in[t-\log^2 a,t]$，有
$$
 P_{b_t}H_{I'}(u)\le (1+C a^{-\gamma/8})B_{I',a}
                +C_D a^{-D}\mathcal M .\tag{1}
$$
这对任意确定的输入成立。写 $\phi_s$ 为标准差 $s$ 的中心正态密度，$w(I')=\sum_{i\in I'}w_i$。由 442 式 (3)，
$$
 \begin{aligned}
 P_{b_t}H_{I'}(u)
 &= w(I')e^u G(z(u)/\sigma_t)\\
 &\quad + b_t R(z(u)) \int_0^\infty\frac{H_{I'}(T(x))}{R(x)}
 \big[\phi_{\sigma_t}(x-b_t z(u))-\phi_{\sigma_t}(x+b_t z(u))\big]\,dx .
 \end{aligned}
$$
核非负。起点对应 $t=u=a$。

## 2　比较密度

有 $\sigma_t^2/\sigma^2=1+O(a^{-\gamma/4})$，因为 $0\le z(t)^2-z(a)^2\le2(t-a)$。另有
$$
 \frac{|b_t z(u)-\mu|}{\sigma}\le C\log^2 a/\sqrt L,\qquad
 \frac{b_t R(z(u))}{b R(z(a))}
   =1+O\big((e_0-a+\log^2 a)/a\big).
$$
后一式用 $0\le(R(z(t))^2)'\le2$ 和 $z(t)^2\ge t$。

在 $|x-\mu|\le\sigma\log a$ 内，用 $y=(x-\mu)/\sigma$，$\delta=(b_t z(u)-\mu)/\sigma$，$c=\sigma_t/\sigma$。两正中心密度之比的对数为
$$
 -\log c+\tfrac12\big(y^2-(y-\delta)^2/c^2\big).
$$
其绝对值至多
$C(a^{-\gamma/4}\log^2a+\log^3a/\sqrt L+\log^4a/L)\le C' a^{-\gamma/8}$。
起点负中心密度和正中心密度之比为 $e^{-2x\mu/\sigma^2}\le e^{-c_1 a}$。故本段括号中的密度差连同前因子至多为起点的 $1+C a^{-\gamma/8}$ 倍。

其余 $x$ 的积分用 $R(x)\ge R(0)$、$H_{I'}\le\mathcal M$，以及正中心密度的正态尾，至多 $C\sqrt a e^{-c_2\log^2 a}\mathcal M$。零点项因 $\sigma_t=o(1)$ 至多 $C e^{-c_3 a}\mathcal M$。代回得到 (1)。

## 3　单向平滑

写 $\eta=P^{-1/4}$。令
$$
 U_{I'}(t)=\int_0^\infty e^{-(1-\eta)v}
                    H_{I'}((t-\eta v)_+)\,dv .
$$
则
$$
 P_{b_t}U_{I'}(t)\le
 \frac{1+C a^{-\gamma/8}}{1-\eta}B_{I',a}
       + C_D a^{-D}\mathcal M .\tag{2}
$$
在 $\eta v\le\log^2 a$ 用 (1)，其余用 $P_{b_t}H_{I'}(s)\le\mathcal M$ 和指数尾。后一个逐点比较由经验尾界对非负递增函数逐层积分得到，见 [430 第 1 节](../428-438/430-frozen-scores.md)。本篇把 $\mathcal M$ 的系数降到任意指定的负幂，代价是保留一个相对误差。
