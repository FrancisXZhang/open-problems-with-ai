# 838　利用条件方差给合并收益一个下界

2026-12-15。解析证明草稿，待独立复核。用 [837](837-pair-decision.md) 的记号。另假设
$$
 \operatorname{Var}(U\mid V,B)\ge\tau^2>0,\qquad
 \Pr(\mathcal A)\ge1-\alpha+p,\qquad 0<\tau\le1 . \tag{1}
$$
后一个条件就是删除这两项、保留其他原质量时的 Simes 不等式。在最小反例归纳中它自动满足。若 $B$ 为空，则 $\Pr(\mathcal A)=1$。条件方差等于将 $U$ 正交投影到 $V,B$ 所张空间后的残差方差，无须假设 $B$ 非奇异。

记 $L=\log(e/w)$。本篇给出一个指定水平下的界，
$$
 \boxed{\qquad
 s\le\frac{\tau w}{128(A+L+H)}
 \quad\Longrightarrow\quad
 \mathcal D\ge\frac{\delta s w^3}{24}\exp[-98(A+L)/\tau^2]>0 .
 \qquad} \tag{2}
$$

## 1　有利的外部配置

记 $M=\mathbb E(U\mid V,B)$。它是方差至多为 1 的中心高斯。取
$$
 \mathcal E=\mathcal A\cap
 \{w/4\le |V|\le4\sqrt L,\ |M|\le4\sqrt L\}.
$$
由 $\Pr(\mathcal A)\ge1-\alpha+2\alpha w\ge2w$，以及
$\Pr(|V|<w/4)\le w/4$、$2e^{-8L}<w/2$，得 $\Pr(\mathcal E)\ge w$。此处不要求这些事件相互独立。

固定 $\mathcal E$ 中的 $V,B$，记
$$
 z=z_W,\quad d=s|V|,\quad l=\min(z,d).
$$
有 $d\le4s\sqrt L<w/(4\sqrt A)$。因此两项绝对值相差至多 $2d$，由 837 式 (2)，当只有一项达到 $W$ 时这项不可能达到自己的单独门槛。

若 $cU$ 在区间 $[\max(z,d)-l/2,\max(z,d)+l/2]$ 内，两项中恰好一项达到 $W$。事实上两个绝对值为 $cU+d$ 和 $|cU-d|$，前者严格大于 $z$，后者严格小于 $z$。所以此时 $D\ge w$。又 $z\ge z_\alpha\ge\delta$，因为 $\delta=\int_0^{z_\alpha}g(t)\,dt\le z_\alpha$，故 $l\ge\delta s w/4$。

## 2　条件区间概率

给定 $V,B$ 后，$cU$ 正态，均值 $cM$ 的绝对值不超过 $4\sqrt L$，标准差在 $[\tau/2,1]$ 内。由 $W\ge 2\alpha w$ 得
$$
 z\le\sqrt{2\log(1/W)}\le\sqrt{2(A+L)} .
$$
上一节区间的右端至多为 $z+d$，其中 $d<1$。故其中每点距条件均值都不超过 $7\sqrt{A+L}$。条件密度至少为 $\tfrac13 e^{-98(A+L)/\tau^2}$。乘以区间长度、$\Pr(\mathcal E)$ 及正份额下界 $w$，
$$
 \mathbb E D_+\ge \frac{\delta s w^3}{12} e^{-98(A+L)/\tau^2}. \tag{3}
$$

## 3　比较正负部分

设 $r=w/s$，由 (2) 的假设 $r\ge128(A+L+H)/\tau$。令 $B_0=r^2/(32A)$，则
$$
 B_0\ge512(A+L)/\tau^2,\qquad
 B_0\ge256 H^2,\qquad B_0\ge4r .
$$
第二项在 $A\le2$ 时直接成立，在 $A>2$ 时由 $\alpha<1/e$ 得 $H^2<1$。第三项用 $r\ge128A$。从而
$$
 B_0\ge98(A+L)/\tau^2+H^2+\log(24/(sw^3)).
$$
例如 $\log(24/(sw^3))=\log24+\log r+4(L-1)\le r+4L$，右端合计至多为 $(102/512+1/256+1/4)B_0$。由 837 式 (3)，负部至多为 (3) 下界的一半，得到 (2)。
