# 391　软化计数与对数梯度

2026-12-14。局部解析推导，待独立复核。使用 [390](390-count-energy.md) 的全部记号，固定 $0<d\le1/8$ 和 $h>0$。本篇不限制相关矩阵。

## 1　只向较早门槛平均

令 $\lambda=(1-d)/d$，并定义
$$
 \begin{aligned}
 S_i(t)&=e^t\exp(-(t-W_i)_+/d),\\
 U_t&=\int_0^\infty e^{-(1-d)u}H_{(t-du)_+}\,du
 =\frac1d\int_0^t e^{-\lambda(t-s)}H_s\,ds+
   \frac{\omega}{1-d}e^{-\lambda t},\\
 f_t&=\log(h+U_t).
 \end{aligned}
$$
对每个 $W_i\ge0$，在 $u\ge t/d$ 上将 $e^{t-du}$ 换成 1，其余位置不变，就得到
$$
 H_t\le\sum_i w_i S_i(t)\le U_t,\qquad
 U_t-\sum_iw_i S_i(t)=\omega\,d e^{-\lambda t}/(1-d).
$$
特别地对 $0\le s\le t$ 有 $U_t\ge e^{-\lambda(t-s)}H_s$。取梯度，几乎处处有
$$
 \|\nabla S_i(t)\|\le\sqrt{A(t)}S_i(t)/d .
$$
因为在非平坦部分 $|Z_i|\le z(t)$，故 $R(|Z_i|)\le R(z(t))$。置 $D_t=\|\nabla f_t\|^2/A(t)$，则 $0\le D_t\le d^{-2}$。

## 2　对所有门槛的一阶矩积分

存在绝对常数 $C$ 使
$$
 \boxed{\quad \int_0^\infty\mathbb E D_t\,dt\le C\omega/(h d^2) .\quad}\tag{1}
$$
用 [390 式 (2)](390-count-energy.md)，代入 $H_s=A(s)(Q_s-\partial_s Q_s)$，对 $U_t$ 在时间上分部积分，随后取空间梯度，得
$$
 d\nabla U_t=-A(t)\nabla Q_t+e^{-\lambda t}A(0)\nabla Q_0+
 \int_0^t e^{-\lambda(t-s)}
 \big((1+\lambda)A(s)+A'(s)\big)\nabla Q_s\,ds .
$$
这里 $Q_s$ 关于 $s$ 绝对连续。每个有限区间上 $Q_s$ 关于空间变量的 Lipschitz 常数一致有界，故积分可以取弱梯度，再用几乎处处的版本。不需要假设 $\nabla Q_s$ 关于时间连续。

定义
$$
 L_s=\frac{\sqrt{A(s)}\|\nabla Q_s\|}{h^{1/4}(h+H_s)^{3/4}} .
$$
由 [390 式 (1)](390-count-energy.md)，$\int_0^\infty\mathbb E L_s^2\,ds\le10\omega/h$，且 $L_0^2\le\omega/h$。由于 $h+U_t\ge h$ 且 $h+U_t\ge e^{-\lambda(t-s)}(h+H_s)$，对 $s\le t$
$$
 \frac{e^{-\lambda(t-s)}\sqrt{A(s)}\|\nabla Q_s\|}{h+U_t}
 \le e^{-\lambda(t-s)/4}L_s .
$$
用 $A(s)\le A(t)$、$A'/A\le\pi$，得到
$$
 d\sqrt{D_t}\le L_t+e^{-\lambda t/4}L_0+
 \frac{C}{d}\int_0^t e^{-\lambda(t-s)/4}L_s\,ds .
$$
积分核 $d^{-1}e^{-\lambda u/4}\mathbf1_{u\ge0}$ 的积分为 $4/(1-d)$。用 Cauchy 不等式将卷积的平方上界为核的积分乘它与 $L_s^2$ 的卷积，再对 $t$ 和高斯变量积分，即得 (1)。

## 3　强相关对与高次矩

记 $r_{ij}=|\langle a_i,a_j\rangle|$，$g(r)=2r/(1+r)$，对 $0\le V\le B$ 和 $0<\rho\le1$ 写
$$
 M_B=\sum_{i,j}w_iw_j e^{B g(r_{ij})},\qquad
 N_t=\frac{\sum_{r_{ij}>\rho} w_iw_j S_i(t) S_j(t)}{(h+U_t)^2} .
$$
保留真实对角。展开梯度平方，取绝对值，给出
$$
 d^2 D_t\le \rho+N_t,\qquad
 \int_0^V\mathbb E N_t\,dt
 \le C(1+B)^2 h^{-2} e^{-(B-V)\rho} M_B .\tag{2}
$$
为证第二式，让 $E,E'$ 为独立单位指数变量，与投影独立。$S_iS_j$ 是 $e^{2t}$ 乘同时满足 $W_i\ge t-dE,\ W_j\ge t-dE'$ 的条件概率，哪怕 $i=j$ 也这样展开。将两个门槛都降低到 $s=(t-d\max(E,E'))_+$。由 [332 式 (3)](../331-339/332-smoothed-count.md) 的二元高斯尾界，
$$
 \mathbb E S_i(t)S_j(t)\le C(1+t)e^{t g(r_{ij})}
 \mathbb E e^{2d\max(E,E')}\le C'(1+t)e^{t g(r_{ij})}.
$$
最后的指数矩由 $2/(1-2d)$ 控制。用 $g(r)\ge r$ 即得 (2)。

对于任意固定整数 $k\ge2$，若 $d^2D_t\le2\rho$，则 $(d^2 D_t)^k\le(2\rho)^{k-1} d^2D_t$。否则 $d^2D_t\le 2N_t$ 且 $d^2 D_t\le1$。因此 (1)、(2) 给出
$$
 \boxed{\quad \int_0^V\mathbb E D_t^k\,dt
 \le C_k d^{-2k}\left(\frac{\omega\rho^{k-1}}h+
  \frac{(1+B)^2}{h^2} e^{-(B-V)\rho} M_B\right) .\quad}\tag{3}
$$
第一项没有乘以 $V$。这是将高次矩用于很长时间区间的关键。
