# 755　星形高斯密度的任意阶混合导数

2026-12-15。解析证明草稿，待独立复核。以下至 758 的目标是处理不限制质量比的星形模型，允许新增项的质量趋零。本篇给出与参与的相关条数有关的常数，后面要对全部子集求和。

## 1　记号与三种界

有 $k\ge2$ 个相互独立的标准正态 $X_i$，另有
$Y=u\cdot X+dN$，其中 $N$ 为独立标准正态，$|u_i|\le r_i$，
$\sum r_i^2\le R^2$，$d^2=1-\sum u_i^2$。设 $R$ 至多为充分小的绝对常数。记
$$
 p(x,y)=\phi_d(y-u\cdot x)\prod_i\phi(x_i),\qquad
 P(x)=\prod_i\phi(x_i)\prod_{i\in J}(1+x_i^2),
 \qquad D_J=\prod_{i\in J}\partial_{u_i}^2 .
$$
$\phi_d$ 为标准差 $d$ 的正态密度，$\phi=\phi_1$。取 $J$ 为全体或去掉一个指标，$m=|J|\in\{k,k-1\}$。记 $\mu=u\cdot x$。有绝对常数 $C$，使
$$
 \int_{\mathbb R}|D_J p(x,y)|\,dy\le C^k k!\,P(x), \tag{1}
$$
$$
 \int_{|y|\ge z_b}|D_J p(x,y)|\,dy
       \le C^k k!\,P(x)b^{1/8}e^{C\mu^2},\qquad 0<b\le G(4), \tag{2}
$$
$$
 |D_J p(x,y)|\le C^k k!\,P(x)\phi(y)
   e^{\|x\|^2/64+C R^2 y^2}
   (1+|y|/\sqrt k)^{2m}. \tag{3}
$$
此处 $G=2\bar\Phi$，$z_b=G^{-1}(b)$。式 (1) 允许某个 $x_i$ 极大，式 (2) 保留对 $Y$ 的尾部限制，式 (3) 用于 $Y$ 的 p 值在窄区间内的情形。

## 2　直接微分

由 $\partial_{d^2}\phi_d=\tfrac12\phi_d''$，直接得到
$\partial_{u_i}p=\partial_{x_i}\partial_y p$。各偏导可交换，所以
$$
 D_Jp=\partial_y^{2m}\left(\prod_{i\in J}\partial_{x_i}^2\right)p .
$$
令 $v=y-\mu$。对 $n\le4k$，用半径 $k/(\sqrt k+|v|)$ 的复圆作 Cauchy 估计，得到
$$
 |\phi_d^{(n)}(v)|\le e^{Ck}(\sqrt k+|v|)^n\phi_d(v).
$$
确实半径至多 $\sqrt k$，与 $|v|$ 的乘积至多 $k$，而 $d^2\ge1/2$，故圆上密度模与中心值之比至多 $e^{Ck}$。再用 $n!\le(4k)^n$ 即得。

展开各 $\partial_{x_i}^2$，落到 $\phi(x_i)$ 的因子至多为 $(1+x_i^2)\phi(x_i)$，每次落到 $\phi_d$ 产生 $|u_i|$ 和一次额外导数。因此
$$
 |D_Jp|\le C^k P(x)\phi_d(v)(\sqrt k+|v|)^{2m}
          \prod_{i\in J}(1+|u_i|(\sqrt k+|v|))^2 .
$$
末尾乘积至多 $\exp(Ck+C R^2v^2)$，用 $\sum|u_i|\le\sqrt k R$。由 $k^m\le e^k k!$，得到
$$
 |D_Jp|\le C^k k! P(x)\phi_d(v)e^{CR^2v^2}
                       (1+|v|/\sqrt k)^{2m}. \tag{4}
$$

## 3　保留不同尾因子

式 (4) 中最后一项至多为 $\exp(2\sqrt k|v|)\le\exp(Ck+v^2/8)$。缩小容许的 $R$，含 $v$ 的全部因子至多为 $C^k e^{-v^2/4}$。全轴积分得 (1)。在尾部用
$(y-\mu)^2\ge y^2/2-\mu^2$，故尾积分至多 $C e^{\mu^2/4-z_b^2/8}$。Mills 界给 $e^{-z_b^2/8}\le C b^{1/8}$，得到 (2)。

为证 (3)，保留式 (4) 的幂次。把 $|v|$ 改为 $|y|$ 丢失的比值至多为 $\exp(2\sqrt k|\mu|)\le\exp(Ck+C R^2\|x\|^2)$。再用
$$
 \phi_d(v)\le C\phi(y)e^{|y|R\|x\|},\qquad
 |y|R\|x\|\le\|x\|^2/128+32 R^2 y^2,\qquad
 v^2\le2y^2+2R^2\|x\|^2 .
$$
取 $R$ 足够小，得到 (3)。整个证明只产生一个 $k!$，这是后面按标签集合求和所需的增长率。
