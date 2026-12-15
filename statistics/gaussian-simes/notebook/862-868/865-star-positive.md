# 865　不限制绝对行和时的星形正贡献

2026-12-15。解析证明草稿，待独立复核。用 [864](864-two-negative-parts.md) 的模型、记号、两个有向因子和乘子，尤其 $s\le t$，$0<r\le\epsilon\le2^{-16}\delta^2$。记 $\mathcal P$ 为两行取正部并乘回乘子后的合计。证明两个同时成立的下界，
$$
 \boxed{\qquad
 \begin{aligned}
 \mathcal P&\ge 2^{-15}s t r^2\delta^3 p^{1/16},\\
 \mathcal P&\ge 2^{-26}s t r^2\delta^3 B^3 H .
 \end{aligned}
 \qquad} \tag{1}
$$
第一个下界将留作全表余量，第二个下界用来控制负部。两者给出的事件可以重叠，不把两个下界相加。

## 1　两种基本估计

对独立的其余表，存在概率至少 $\delta/2$ 的事件，在这个事件上所有允许的偏移 $b>0$ 同时满足 $Q_b\le2b/\delta$。取该表按质量 $t_i/(1-\delta/2)$ 不拒绝的事件即可。由 [39](../001-050/39-independent.md) 的独立等号，概率至少 $1-(1-\delta)/(1-\delta/2)\ge\delta/2$。若 $Q_b>2b/\delta$，则可选集质量大于 $(1-\delta/2)Q_b$，与所取事件矛盾。此结论亦适用于删除一个指定位置后的其余表。若附加要求相应的部分和 $V_0$ 满足 $|V_0|\le\delta/4$，概率仍至少为 $\delta/4$，因为 $\mathbb E V_0^2\le\epsilon^2$，例外概率至多 $16\epsilon^2/\delta^2$。

对于中心到叶子方向，取 $W/4\le G(x)\le W/2$。则 $x>z\ge\delta$，$x\ge1/2$。如 [859 第 1 节](../853-861/859-star-margin.md) 的直接密度估计所示，
$$
 D_\tau(x,rz,0)
 =\phi_\tau(x-rz)(1-e^{-2xrz/\tau^2})
 \ge (r\delta/2)\phi(x)G(x)^{1/16}. \tag{2}
$$
这用到了 $1-\tau^2\le 2^{-32}$，不需要任何绝对行和假设。又
$$
 K(x)\ge J(x)\ge t/(4W),\qquad
 \int_{W/4\le G(x)\le W/2}\phi(x)\,dx=W/8.
$$
第一步用 $\phi(z)\ge\phi(x)$，第二步若 $G(x)\ge U$ 则 $J\ge1/2$，否则用 $W-U\ge t$。

## 2　保留原始两项的尺度

取 $W\le2p/\delta$ 且 $|V|\le\delta/4$ 的事件，概率至少 $\delta/4$。在上段积分区间内，[864 式 (2)](864-two-negative-parts.md) 给出 $D_\tau(x,rz,V)\ge D_\tau(x,rz,0)/4$。而 $t/(4W)\ge\delta/16$，因为 $t\ge p/2$。用 (2) 并乘回 $sr$，得
$$
 \mathcal P\ge sr\,\frac\delta4\cdot\frac14\cdot\frac\delta{16}
     \cdot\frac{r\delta}2\cdot(p/4)^{1/16}\cdot\frac p8 .
$$
这蕴含 (1) 第一行。下文仍可使用同一方向上的其他正部下界。

## 3　由最大外部质量得到的尺度

考察满足下式的实数据，
$$
 B\le W\le 4B/\delta,\qquad
 |V|\le \delta/4+\epsilon z_{B/2}. \tag{3}
$$
此时 $|V|\le z/2$。事实上 $W\ge e^{-z^2}/4$ 给出
$$
 z_{B/2}^2\le2\log(2/B)\le 2z^2+2\log(32/\delta),
$$
结合 $z\ge\delta$、$\epsilon\le2^{-16}\delta^2$、$\log(32/\delta)\le32/\delta$ 即有 $\epsilon z_{B/2}\le z/4$。又由 $\tau^2\ge1/2$ 及 $z_{B/2}^2\le2\log(2/B)$，
$$
 V^2/(2\tau^2)\le 1/8+4\epsilon^2\log(2/B).
$$
故对 864 的两行及 $x>z$，都有
$$
 D_\tau(q,b,V)\ge (B^{1/32}/8)D_\tau(q,b,0). \tag{4}
$$

(3) 的概率至少为 $\delta B/8$。若 $B=p$，第 2 节的事件足够。若 $B=T>p$，固定一个质量为 $B$ 的外部位置 $l$。将其删去，对剩余数据使用第 1 节包括 $|V_0|\le\delta/4$ 的事件，其中 $V_0=V-c_lX_l$。独立地要求 $B/2\le p_l\le B$，于是 $l$ 达到强制门槛，
$$
 W=Q_{p+B}^{-l}\in[B,2(p+B)/\delta],\qquad |X_l|\le z_{B/2}.
$$
因此 (3) 成立。将事件概率、(2)、(4) 和 $K(x)\ge t/(4W)$ 代入中心到叶子方向的积分，得到
$$
 \mathcal P
 \ge sr\,\frac{\delta B}8\cdot\frac{B^{1/32}}8\cdot
           \frac{t}{32}\cdot\frac{r\delta}2\cdot(B/4)^{1/16}
 \ge 2^{-14}st r^2\delta^2 B^{1+3/32}. \tag{5}
$$
式中 $t/32$ 已包括 $\phi(x)$ 的区间积分。

若 $H\le128\log(16/(\delta B))$，则 $H\le 2^{11}/(\delta B)$。因 $B\le1$，(5) 蕴含 (1) 第二行。

## 4　当叶子方向积分很长

剩下 $H>128\log(16/(\delta B))$。必有 $B=T>p$，否则 $t\ge B/2$ 与 $H\le\log(e/t)$ 矛盾。仍取质量为 $B$ 的位置 $l$。在删除它的其余表上，使用第 1 节包括 $|V_0|$ 限制的事件。给定这部分数据，要求
$$
 Q_{t+B}^{-l}<p_l\le Q_{p+B}^{-l}.
$$
该区间在 $[0,1]$ 内，长度至少为 $s$。按 [862 第 2 节](862-tilted-threshold.md) 的入选等价式，在叶子到中心方向，
$$
 U=Q_t^{-l}\le2t/\delta,\qquad
 W=Q_{p+B}^{-l}\in[B,4B/\delta].
$$
此时 $p_l>B$，故 (3) 仍成立。整个事件概率至少 $\delta s/4$。这里 $U$ 的公式用到了 $l$ 未入选时最大集与直接删除 $l$ 后相同。

取 $\sqrt H/4\le x\le\sqrt H/2$。由 $H$ 的下界和 $t\le e^{1-H}$，有
$$
 G(x)\le e^{-H/32}\le B/2,\qquad
 G(x)\ge e^{-H/4}/4\ge2t/\delta .
$$
因此 $x>z$，$K(x)=J(x)\ge1/2$。又 $rx\le1/2$，故
$$
 \begin{aligned}
 D_\tau(z,rx,0)
 &=2\phi_\tau(z)e^{-r^2x^2/(2\tau^2)}\sinh(zrx/\tau^2)\\
 &\ge \tfrac14 r x\delta B^{1+1/16}.
 \end{aligned}
$$
这里 $e^{-r^2x^2/(2\tau^2)}\ge1/2$，$\phi_\tau(z)\ge\phi(z)e^{-z^2/32}\ge W^{1+1/16}/4$，后者用 $g(z)/G(z)\ge1/2$。乘上 (4) 的因子，并用该区间的 $x$ 积分至少为 $H/16$，得到
$$
 \mathcal P\ge tr\,\frac{\delta s}4\cdot\frac12
      \cdot\frac{B^{1/32}}8\cdot
      \frac{r\delta B^{1+1/16}}4\cdot\frac H{16}
 \ge 2^{-12}st r^2\delta^2 B^{1+3/32}H.
$$
该式也蕴含 (1) 第二行。
