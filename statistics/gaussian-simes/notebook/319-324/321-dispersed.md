# 321　常用显著性水平下允许同组相关趋近 1

2026-12-13。有限维局部证明草稿，待独立复核。给出 [320](320-close-times.md) 第二种起点条件的一个推论。共同因素的维数不受限制，要求这些因素在不同方向上足够分散，残差的加权相关矩阵还要满足更强的上界。[322](322-near-copies.md) 给出奇异模型及全区间例子。

## 1　陈述

取独立的 $Y\sim N_d(0,I)$ 与 $E\sim N_m(0,S)$，$S$ 为半正定相关矩阵。令
$$
 Z_i=\langle v_i,Y\rangle+\sqrt{1-\|v_i\|^2}E_i,\quad
 \|v_i\|\le b=1-\delta,\quad
 0<\delta\le1/4,\quad a=\sqrt{\frac8{3\delta}\log\frac8\delta}.
$$
写 $\sigma^2=1-b^2$，$r=\sigma^2/(2b^2)$。正权重 $w_i$ 合计 1，$W=\operatorname{diag}(w_i)$，定义
$$
 D=\left\|\sum_iw_i v_iv_i^\top\right\|_{\rm op},\quad
 L=\|W^{1/2}SW^{1/2}\|_{\rm op},\quad
 \beta_i=\sum_{j:|\langle v_i,v_j\rangle|\ge1/2}w_j .
$$
$\beta_i$ 仅使用共同因素的协方差。写 $G(t)=2\bar\Phi(t)$，
$N(q)=\sum_i w_i\mathbf1_{\{G(|Z_i|)\le\alpha q\}}$，
$F=\Pr\{\exists q\in(0,1]:N(q)\ge q\}$。

给定 $0<\alpha\le1/4$ 和 $0<w\le1$，设
$$
 h=1/\alpha,\quad \nu=\alpha w/5,\quad x_0=\sqrt{2\log(20/w)},\quad
 x=\sqrt{2\log(1/\nu)},\quad \xi=\sum_{\beta_i<w}w_i .
$$
若
$$
 x_0\ge a,\qquad D+L\le G(a)^2/x_0^4,\qquad
 L\le\nu^{132},\qquad \xi\le\nu^8 ,
 \tag{1}
$$
则
$$
 \boxed{\qquad F\le\alpha(1-\nu^6/2)<\alpha .\qquad} \tag{2}
$$
这是单个给定水平下的显式充分条件。$\nu$ 随 $\alpha$ 变化，不能在 (1) 中只核对最大水平再向下推。

## 2　早期门槛

同一个见证 $q$ 可写成 $q=hG(t)$，对应的过线是绝对值至少 $t$ 的权重达到 $q$。先估计 $q\ge hG(a)$，即 $t\le a$。若 $hG(a)>1$ 这一段为空。否则用 [310 第 3 节](../310-312/310-restricted-ranks.md) 的指数矩估计，直接作用于 $Z$ 的无条件相关矩阵。其加权算子范数至多为 $D+L$，因为共同因素部分的非零特征值与 $\sum_iw_i v_iv_i^\top$ 相同，残差两边的对角缩放因子不超过 1。

每项的边际概率为 $\alpha q$。从 $hG(a)$ 开始按公比 2 分段，令 $p=2/h\le1/2$，则指数率满足 $p-1-\log p\ge\log 2-1/2>0.19$。故本段概率至多为
$$
 \frac{e^{-H_1}}{1-e^{-H_1}},\qquad
 H_1=\frac{hG(a)}{D+L}(p-1-\log p)\ge 0.19 h x_0^4/G(a)\ge 5x^2 .
$$
最后用 $x^2=x_0^2+2\log(h/4)$，$h x_0^2\ge4x^2$ 及 $x_0\ge a>6$。以下记 $\Delta=e^{-3x^2}=\nu^6$。因 $\alpha\ge5e^{-x^2/2}$，本段概率至多 $\alpha\Delta/8$。

## 3　后段凸集及余量

取 $U=\sqrt{49x^2+2}$ 和 $q_0=hG(U)<1$，不等式来自 $h\le e^{x^2/2}/5$。令 $K=K_U$ 为 [320](320-close-times.md) 的凸集，$E_t$ 对应该篇的延长后过线事件。由 $x\ge x_0\ge a$ 及 (1)，可用 320 式 (6) 得
$$
 h\Pr(Y\notin K)\le1-e_x\Pr(E_x).
$$

取 $\beta_i\ge w$ 的一行，由 $\xi<1$ 可知存在。若 $|\langle v_i/\|v_i\|,Y\rangle|\ge2x$，其邻居 $j$ 沿此投影的均值绝对值至少为 $x$。按 [318 第 2 节](../313-318/318-growing-factors.md) 将正交补取两个相反值，至少一侧有权重 $\ge w/2$ 达到 $|\langle v_j,Y\rangle|\ge x$。每个达标项由 Jensen 不等式给 $M_x$ 贡献至少为自身权重乘 $1/(2G(x))$。故该侧 $M_x\ge w/(4G(x))\ge5h/4$。由对称性 $\Pr(E_x)\ge G(2x)/2$。用 Mills 下界 $G(2x)\ge(0.38/x)e^{-2x^2}$，以及 $\sigma\le1,\ r\le7/18$，得到
$$
 e_x\Pr(E_x)\ge 0.007 x^{-4}e^{-(2+7/18)x^2}\ge \Delta . \tag{3}
$$

## 4　凸集内的很小排名

考察 $0<q\le q_0$。在 [310 式 (2)](../310-312/310-restricted-ranks.md) 的小排名项中，$s=G^{-1}(eG(U))\ge7x$，这里 $e$ 为自然常数，由 $R(t)\ge t$ 得此界。对好行 $\beta_i\ge w$，给定 $Z_i=z$ 且 $|z|\ge s$，每个邻居的 $\langle v_j,Y\rangle$ 条件均值绝对值至少为 $3.5x$，方差至多为 $1-1/4=3/4$。而在 $K$ 内，达到绝对值 $x$ 的邻居权重不足 $w/2$。因此至少一半邻居权重未达到，按条件期望估计
$$
 \Pr(Y\in K\mid Z_i=z)
 \le G(2.5x/\sqrt{3/4})\le e^{-4x^2}.
$$
310 的小排名积分仅涉及 $|z|\ge s$，每项未限制在 $K$ 内时 $\mathbb E A_i=e$。计入例外质量 $\xi$，本段概率至多
$$
 e\alpha(\xi+e^{-4x^2})\le2e\alpha e^{-4x^2}\le\alpha\Delta/8 .\tag{4}
$$

## 5　凸集内的其余排名

只剩 $q_0\le q\le\min(1,hG(a))$。相应 $t\in[a,U]$，在 $K$ 内由 $B_t\le M_t<h-e_t$ 得
$$
 \mathbb E[N(q)\mid Y]\le(1-\epsilon)q,\qquad \epsilon=e_U/h .
$$
用 310 第 3 节按公比 $\rho=1+\epsilon/2$ 分段，在最后一段将右端截到上述区间的上限。写 $p'=(1-\epsilon)\rho\le1-\epsilon/2$，则
$$
 H_2=\frac{q_0}{L}(p'-1-\log p')\ge \frac{q_0\epsilon^2}{8L}.
$$
由 $U\le7.1x$，$G(U)\ge(0.10/x)e^{-U^2/2}$ 得
$$
 q_0\ge(0.4/x)e^{-24.5x^2-1}\ge e^{-25x^2},
 \quad
 \epsilon\ge\frac{0.20}{(7.1x)^3}
 \exp\left[-\left(\frac{343}{18}+\frac12\right)x^2-\frac79\right]\ge e^{-20x^2}.
$$
由 $L\le e^{-66x^2}$，有 $H_2\ge e^{x^2}/8>25x^2$。因此本段概率至多为
$$
 \frac{e^{-H_2}}{1-e^{-H_2(\rho-1)}}\le4e^{-H_2}/\epsilon
 \le4e^{-5x^2}\le\alpha\Delta/8 .\tag{5}
$$
第 2 节、(3)、(4)、(5) 的概率界相加即得 (2)。涉及 $x\ge6$ 的指数与幂次比较，取对数后求导可知最紧处均为 6。常数刻意留有余量，条件 (1) 所需的规模很大。
