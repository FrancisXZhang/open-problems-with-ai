# 598　四维中两个不同的正交补平面会迫使方向过近

2026-12-14。解析证明草稿，待独立复核。取维数 $d=4$，假设各项 $J_i=0$，且最大绝对相关 $\mu\le2/3$。权重可不同，见 [592](../592-594/592-simultaneous-centres.md)。沿用 [595](595-facet-slopes.md) 的性质 $\mathcal C$ 和 [597 第 2 节](597-plane-reflections.md) 的两个限制。

**引理。** 若一个由原方向生成的平面 $D$ 不满足 $\mathcal C(D)$，则其中恰有两条原方向，且两者正交。

## 1　构造两个平面

若结论失败，可以在 $D$ 中取两条非正交原方向 $u,v$，调号使 $u^\top v=t>0$。已知 $t\le1/3$。取 $D$ 内垂直于 $v$ 的单位向量 $n$，使 $u^\top n=\sqrt{1-t^2}$。由 [593 式 (1)、(2)](../592-594/593-closest-pair.md)，原表含有
$$
 k_\pm=p\pm r n,\quad p\in D^\perp,\quad 0<r<1,\quad
 \mu\ge 1-r^2(1-t).
$$
因此
$$
 a=|u^\top k_\pm|=r\sqrt{1-t^2},\qquad
 \frac13\le(1-\mu)(1+t)\le a^2\le\frac49.
$$
特别地 $a>1/2$。由 [597](597-plane-reflections.md)，两个平面
$$
 W_\pm=\operatorname{span}(u,k_\pm)^\perp
$$
都由原方向张成，且都不满足 $\mathcal C$。所以每个平面内任意两条不同原方向的绝对相关至多为 $1/3$。

两个平面的交恰为直线 $\mathbb R w$，取 $w$ 为其中的单位向量。因为 $t>0$，$u,n$ 张成 $D$，而 $p$ 与它们正交，所以 $\operatorname{span}(u,k_+,k_-)=D\oplus\mathbb R p$ 是三维空间。特别地 $w\perp v$。

## 2　用同一条直线比较两个平面

$v$ 与两个 $k_\pm$ 都正交。在 $\operatorname{span}(u,k_\pm)$ 中取正交基，第一项为 $k_\pm$，第二项是 $u$ 对其正交化后的单位方向。由此
$$
 \|\operatorname{proj}_{W_\pm} v\|^2=1-\frac{t^2}{1-a^2}\ge\frac45.
$$
写 $\operatorname{proj}_{W_\pm} v=q z_\pm$，其中 $q>0$，$z_\pm$ 为单位向量。则 $(w,z_\pm)$ 各自是两个平面的正交基。由 $z_\pm^\top v=q$，将 $z_\pm$ 分解到 $\mathbb R v$ 和 $v^\perp$ 得
$$
 z_+^\top z_-\ge q^2-(1-q^2)\ge3/5 . \tag{1}
$$

在每个平面内选两条不同原方向。由于 $t>0$，$v$ 不属于任一平面。每条选中方向与 $v$ 的绝对内积至多 $2/3$。调号后写成
$$
 h=\sqrt{1-b^2}\,w+b z_\pm,\qquad |b|\le\frac{2}{3q}\le\frac{\sqrt5}{3}.
$$
同一平面的两个 $b$ 必须一正一负。若乘积非负，则内积至少为 $4/9>1/3$。并且每个 $|b|>1/3$。否则一个 $|b|\le1/3$，另一个 $|b|\le\sqrt5/3$，内积至少为
$$
 \sqrt{8/9}\sqrt{4/9}-\frac{\sqrt5}{9}=\frac{4\sqrt2-\sqrt5}{9}>\frac13,
$$
也是矛盾。末式可用 $\sqrt2>7/5$、$\sqrt5<9/4$ 核对。

## 3　矛盾

从两个平面各选出 $b$ 为正的方向 $h_+,h_-$。它们都不在交线 $\mathbb R w$ 内，故代表两条不同的直线。由 (1)，
$$
 h_+^\top h_-\ \ge\
 \sqrt{1-b_+^2}\sqrt{1-b_-^2}+\frac35 b_+ b_- .
$$
右端对两个变量分别为凹函数，在 $[1/3,\sqrt5/3]^2$ 的最小值可在四个角点中取得。去掉对称重复，角点值为
$$
 \frac{43}{45},\qquad
 \frac{4\sqrt2+3\sqrt5/5}{9},\qquad
 \frac79 .
$$
三个数都严格大于 $2/3$，违反 $\mu\le2/3$。所以在 $D$ 中不能有非正交的一对原方向。由于它们张成平面，恰有两条正交直线。

这里必须先排除 $t=0$ 再用交线。$t=0$ 时两个 $W_\pm$ 相同，见[下一篇](599-rank-four.md)。
