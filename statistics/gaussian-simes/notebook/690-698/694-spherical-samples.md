# 694　一个必须保留两边通过条件的切点

2026-12-15。条件定理，解析证明草稿待独立复核。沿用 [690](690-spherical-transfer.md)、[691](691-close-unit-pair.md) 的两个单位方向，$p<q$ 为两个 p 值排序，$\sigma$ 为直线距离，$d=-\log I(u,v)$。设 $\sigma$ 充分小。记 $B_t^+$ 如 [684](../676-689/684-cancel-first-moment.md)。

存在只依赖模型的 $c_0>0$、$C_0<\infty$，使概率至少 $e^{-C_0d}$ 的数据样本上，有某个 $p\le t<q$ 同时满足
$$
 \boxed{\quad
 q-t\ge c_0 t^2,\qquad
 B+B_t^+\le C_0\sqrt d,\qquad
 |X|\le C_0\sqrt{\log d},\qquad
 |W|\le C_0\sqrt d .
 \quad} \tag{1}
$$

## 1　首先只限制区间的剩余宽度

这次使用 [690 式 (2)](690-spherical-transfer.md) 未抵消前的平方差。取 $\epsilon>0$ 使 $H+1/c-c/\epsilon\le-1$。当 $p\le t_s<q,\ z>\epsilon,\ q-t_s<c_0t_s^2$，在 [687 式 (2)](../676-689/687-uniform-localization.md) 中用 $w\in[c_0t_s^2,2c_0t_s^2]$。此时 $r=t_{s+w}\ge t_s+w>q$，平方差因子 $t_s r(1/t_s)^2\ge1$。充分小的固定 $c_0$ 使 $k_c(z-w)/k_c(z)\ge1/2$，并使积分贡献至少 $(H+1/c+1)/t_s$。$z\le\epsilon$ 时原右边系数已至多为 $-1$。因此
$$
 e^{-d}\le \int\mathbf1_{\{p\le t_s<q\}}\,\frac{d\Pi}{t_s}
 \le C_1\mathbb E\int_{\{p\le t<q:\ q-t\ge c_0t^2\}} K(t)\frac{dt}t .
 \tag{2}
$$

## 2　用已知的近邻质量去掉极小时间

由 [691 第 3 节](691-close-unit-pair.md)，$\mu\{d_u(w)\le K_0/d\}\ge c_1/\sqrt d$。对 $v$ 也成立，因为 $I(u,v)$ 对称。对 $r\le d^{-12}$，令 $s=\sqrt r$。当 $r$ 充分小，$z_r-z_s\ge c_2\sqrt{\log(1/r)}$。例如先用 $G(z)\ge c_3 e^{-3z^2/4}$，由 $G(z)\ge2\phi(z+1)$ 可知，再用 $z_s\le\sqrt{\log(1/r)}$ 即得。于是给定 $|X|\ge z_r$ 的具体取值，近邻组内产生 $P_w>s$ 的概率至多 $r^{c_4 d^2}$。如 [680 第 1 节](../676-689/680-no-strong-contact.md)，把组内质量至少一半落在 $[0,s]$ 的情形与其余部分分开，再对 $v$ 同样处理，得
$$
 \mathbb E[e^{-3B^2/8}\mathbf1_{\{p\le r\}}]
    \le C r\big(r^{c_4 d^2}+e^{-c_5/(d\sqrt r)}\big) .
$$
在 $r/2<t\le r$ 上用 [671 式 (2)](../671-675/671-near-unit-tail.md)，(2) 右端这一段的贡献至多 $C r^{-1/2}$ 乘括号。对 $0<r\le d^{-12}$，两项分别至多 $r^2 e^{-2d}$，后者可由 $r^{-1/2}/d\ge d^5$ 及指数压过对数得到。二进求和得 $t\le d^{-12}$ 部分为 $o(e^{-d})$。

## 3　限制数据及切点

在 $t\ge d^{-12}$ 的范围内，由 [684 式 (5)](../676-689/684-cancel-first-moment.md)，对每份数据 $\int K(t)\,dt/t\le C d^{18}$。限制到 $B$ 或 $B_t^+$ 超过 $C_6\sqrt d$ 的部分，此界还可乘 $e^{-C_6^2d/4}$，常数可放大。对 $W$ 同样大小的例外使用标准正态尾界。固定 $C_6$ 足够大，三部分均为 $o(e^{-d})$。在 $B\le C_6\sqrt d$ 时，$|X|>C_7\sqrt{\log d}$ 的概率如 [691 第 3 节](691-close-unit-pair.md) 至多 $2e^{-c_8d^2\log d}$，故也可忽略。

所以 (2) 中同时满足所有限制的期望积分至少为 $c_9 e^{-d}$。每份数据至多贡献 $C d^{18}$，因此积分为正的数据样本概率至少为 $e^{-C_0d}$。在这些样本上必有满足 (1) 的时间。使用积分为正作为数据事件也避免了对所有实数时刻的存在性判定是否可测的问题。
