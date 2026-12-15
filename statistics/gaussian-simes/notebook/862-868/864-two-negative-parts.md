# 864　星形中两个有向积分的负部上界

2026-12-15。解析证明草稿，待独立复核。记总水平为 $\alpha=1-\delta$，$0<\delta<1$。考虑 [859](../853-861/859-star-margin.md) 的一个星形。中心 $Y$ 质量为 $s$，给定叶子 $X_j$ 质量为 $t\ge s$。其余各项均为独立标准正态 $X_i$，也与 $X_j$ 独立。调号后
$$
 Y=rX_j+V+\tau N,\qquad V=\sum_{i\ne j} c_i X_i,\qquad
 r^2+\sum_{i\ne j}c_i^2\le\epsilon^2,\qquad
 \tau^2=1-r^2-\sum_{i\ne j}c_i^2 .
$$
其中 $N$ 是额外的独立标准正态，$0<r$，可有系数为零的项。本篇及后两篇取
$$
 0<\epsilon\le2^{-16}\delta^2,\qquad
 p=s+t,\quad T=\max_{i\ne j}t_i,\quad B=\max(p,T),\quad
 H=\min(\log(e/t),1/r^2),\qquad L=\delta/(512\epsilon^2).
$$
空的其余表取 $T=0$。有 $H\ge1$，$L\ge16$。不限制 $\sum |c_i|$。

## 1　两个方向及对称化

采用 [790 第 1、2 节](../788-797/790-weighted-boundary.md)。只用其余表定义 $Q_b$，令
$$
 W=Q_p,\qquad z=G^{-1}(W),\qquad
 J(x)=\min(1,G(x)/U)-\min(1,G(x)/W),\qquad\Delta=W-U.
$$
$U$ 依方向而异。以下表的每行对 $x>z$ 积分，$x\le z$ 时 $J=0$。首列乘子包括起点质量和边相关。

| 方向 | 乘子 | $U$ | $a$ | $K(x)$ | $q$ | $b$ |
| --- | --- | --- | --- | --- | --- | --- |
| 中心到叶子 | $sr$ | $Q_s$ | $t$ | $J(x)\phi(z)/\phi(x)$ | $x$ | $rz$ |
| 叶子到中心 | $tr$ | $Q_t$ | $s$ | $J(x)$ | $z$ | $rx$ |

各行的贡献为相应乘子乘以
$$
 \int_0^\infty\mathbb E[K(x)D_\tau(q,b,V)]\,dx,
$$
其中
$$
 D_\tau(q,b,V)=\tfrac12\sum_{\sigma=\pm1}
       [\phi_\tau(q-b+\sigma V)-\phi_\tau(q+b+\sigma V)] .
$$
这是因为同时翻转其余项的符号保持 $K,z$ 不变而把 $V$ 换成 $-V$。正负部均针对这一对称化之后的函数，且不先对 $V$ 积分。令 $\mathcal N$ 为两行取负部的绝对值并乘回乘子后的合计。则
$$
 \boxed{\quad
 \mathcal N\le 2^{44} s t r^2 \delta^{-18}B^3 H
                    \exp[-L\delta^2/2].
 \quad} \tag{1}
$$

## 2　提取负部所需的大偏移

写 $u=\max(q,b)$，$v=\min(q,b)$。由 [788 第 3 节](../788-797/788-shifted-kernel.md) 缩放，若 $|V|\le u$，
$$
 D_\tau(q,b,V)\ge e^{-V^2/(2\tau^2)}
         (1-|V|/u) D_\tau(q,b,0)\ge0 . \tag{2}
$$
这一步使用该篇在放宽指数前的公式，对所有 $u>0$ 都成立。另一方面，用 788 第 2 节的矩形积分，$\tau\ge1/2$ 给出 $|D_\tau|\le2qb\sup|\phi_\tau''|\le16 r x z$。

两个方向都有 $u\ge z\ge\delta$，因此
$$
 \mathbf1_{\{|V|>u\}}\le e^{L V^2}e^{-L\delta^2/2}e^{-8u^2}.
$$
又
$$
 0\le J(x)\le\frac{\Delta}{W}\min(1,G(x)/U).
$$
由 $W=G(z)\ge e^{-z^2/2}/[2(1+z)]\ge e^{-z^2}/4$，有 $W^{-4}\le2^8 e^{4u^2}$。用 $ze^{-u^2}\le1$，得到
$$
 K(x)(-D_\tau)_+
 \le 2^{12}r x \Delta W^3 e^{L V^2} e^{-L\delta^2/2}
 \begin{cases}
 e^{-x^2}&\text{中心到叶子},\\
 e^{-r^2x^2}\min(1,G(x)/t)&\text{叶子到中心}.
 \end{cases} \tag{3}
$$
第一行 $u=x$，密度比至多为 $e^{x^2/2}$。第二行 $u\ge rx$，且 $U\ge t$。

## 3　积分

第一行的 $x e^{-x^2}$ 在正半轴积分为 $1/2$。第二行乘 $x$ 的积分至多为 $H$，因为丢掉最小值因子得到 $1/(2r^2)$，丢掉指数因子则至多为
$$
 \int_0^\infty x\min(1,e^{-x^2/2}/t)\,dx=1+\log(1/t).
$$
用 [863 式 (1)](863-threshold-moments.md) 将 $\mathbb E[\Delta W^3e^{LV^2}]$ 上界为 $2^{31}a\delta^{-18} B^3$。第一行的 $a=t$、第二行的 $a=s$，因此乘回乘子后，两行都保留 $s t r^2$。求和得 (1)。
