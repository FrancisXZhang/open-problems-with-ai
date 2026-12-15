# 684　把双时刻积分中的一阶矩移到局部项

2026-12-15。解析证明草稿待独立复核。返回 $R(t)=A\nu([0,t])$，$H=A+c$，$A,c>0$。固定数据，省略下标，令 $K=K_\nu$，$K_2=K^{(2)}_\nu$ 如 [668](../653-670/668-three-intervals.md)。令
$$
 B=\sup_{t>0}R(t)/\sqrt t,\qquad
 B_t^+=\sup_{0<v\le1-t}\frac{R(t+v)-R(t)}{\sqrt v} .
$$
几乎必然 $B<\infty$ 且对几乎所有 $t$ 有 $B_t^+<\infty$，见 [647 第 2 节](../636-649/647-density-positive.md)。本篇的积分核关系均为时间上几乎处处的结论。常数可依赖 $A,c$，涉及 $\beta$ 时还可依赖 $\beta$。

## 1　一个精确抵消

记 $S(t)=(\partial_c+1/c)K(t)$，$M(t)=\int_t^1 (r-t)K_2(t,r)\,dr$。对区间 $(t,1]$ 使用 [682 式 (1)](682-right-moment.md)，其高度为 $A-R(t)$，长度 $1-t$。由 [668 式 (1)](../653-670/668-three-intervals.md)，$K$ 与 $M$ 有共同因子 $e^{H^2/2}P_0(0,t)/\sqrt{2\pi}$。因此
$$
 \boxed{\qquad
 M(t)=(1-t)S(t)+(Ht-R(t))K(t),\qquad
 0\le M(t)\le (H+1/c)K(t).
 \qquad} \tag{1}
$$
这里 $S$ 中包含总高度指数的导数 $H K$。由此或由 $S\le(H+1/c)K$，
$$
 S(t)-M(t)=tS(t)+(R(t)-Ht)K(t)
            \le (R(t)+t/c)K(t). \tag{2}
$$
特别是，该上界的系数在原点按 $O((1+B)\sqrt t)$ 衰减。

## 2　双时刻核的三个控制

固定 $1/2<\beta<1$。有
$$
 \begin{aligned}
 \int_t^1 (r-t)^\beta K_2(t,r)\,dr
     &\le C(1+B_t^+)K(t),\\
 \int_0^r t^\beta(r-t) K_2(t,r)\,dt
     &\le C(1+B)r^{\beta+1/2}K(r),\\
 \int_{r/2}^r \frac{r-t}{r} K_2(t,r)\,dt
     &\le C\left(\frac1{\sqrt r}+\frac{R(r)}r\right)K(r).
 \end{aligned} \tag{3}
$$
第一式用 [682](682-right-moment.md) 处理右段，第二式用 [683](683-left-moment.md) 处理左段。若 $R_*(v)\le b\sqrt v$ 是段内累计高度，分部积分得
$\int_{(0,h]} v^{\beta-1}\,dR_*(v)\le C_\beta b h^{\beta-1/2}$，也可按二进区间求和。第三式用 [683 式 (1)](683-left-moment.md) 中 $\beta=1$ 和 $t\ge r/2$，保留实际的 $W_1=R(r)$。

## 3　选择在哪些时刻抵消

对某个有界实值 $F$，考虑
$$
 \int_0^1 S(t)\frac{F(t)^2}{t}\,dt
   -\int_{0<t<r<1} K_2(t,r)\,tr(F(t)/t-F(r)/r)^2\,dt\,dr .
$$
假设两项分别绝对可积且 $\int_0^1 K(t)F(t)^2/t\,dt<\infty$。可在只含较小时刻 $t$ 的任意可测范围内，将 $S$ 换成 $S-M$，同时将双积分中含负号的平方差因子换为
$$
 \boxed{\quad
 C(t,r)=-F(t)^2+2F(t)F(r)-\frac t r F(r)^2
       =-(F(t)-F(r))^2+\frac{r-t}{r}F(r)^2 .
 \quad} \tag{4}
$$
确实，原来负的平方差因子加上 $(r-t)F(t)^2/t$ 正好是 (4)，而新增积分等于被减去的那一项。由 (1) 新增积分有限。对随机 $F$ 若上述积分对数据也绝对可积，则同样可再平均。后面在接近零时用 (4)，在较大时刻保留原平方差。

## 4　右段极不规则时的估计

对任意 $0<p<1$，$m\ge0$，有
$$
 \int_p^1 (1+B_t^+)^m K(t)\,dt\le C_m/\sqrt p,\qquad
 \int_p^1 \mathbf1_{\{B_t^+>U\}}(1+B_t^+)^m K(t)\,dt
        \le C_m e^{-U^2/4}/\sqrt p . \tag{5}
$$
右段的 $j_c$ 有界，且右段通过概率由反射原理至多为 $\exp[-(B_t^+)^2/2]$。因此提出相应上界后只需对 $P_0(0,t)$ 积分，使用 [681 式 (2)](681-interval-kernels.md)。对 $B$ 替代 $B_t^+$ 的两式由 [671 式 (2)](../671-675/671-near-unit-tail.md) 成立，可将指数常数保留为 $1/4$。
