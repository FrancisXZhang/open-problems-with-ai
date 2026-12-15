# 682　正空余区间的一阶矩恒等式与分数阶矩上界

2026-12-15。解析证明草稿待独立复核。采用 [681](681-interval-kernels.md) 的确定障碍和区间记号。设 $c>0,\ 0<h\le1$，定义
$$
 W_\beta=\int_{(0,h]}p^{\beta-1}\,dR(p),\qquad
 J_\beta(c)=\frac1{\sqrt{2\pi}}\int_0^h t^\beta P_0(0,t)P_c(t,h)\,dt .
$$
对 $1/2<\beta\le1$，当 $W_\beta<\infty$ 时，
$$
 \boxed{\begin{aligned}
 J_1(c)&=(R(h)+c+h/c)P_c(0,h)+h\,\partial_c P_c(0,h),\\
 J_\beta(c)&\le C_{\beta,c}(1+W_\beta)P_c(0,h).
 \end{aligned}} \tag{1}
$$
第一式中的 $h$ 来自时间缩放。直接证明可避开对截段测度的平均分布作任何要求。

## 1　单个跳跃的积分

对 $0<a\le y\le1$，写
$$
 B(a,y)=\int_0^a g(v)\int_{a-v}^{y-v}\lambda(s)j_c(y-v-s)\,ds\,dv .
$$
则
$$
 \boxed{\quad B(a,y)=j_c(y)+\int_0^a g(v)
                   (1/c-c/(y-v)) j_c(y-v)\,dv .\quad} \tag{2}
$$
令 $l=s+v$，用 $\int_0^a g(v)\lambda(l-v)\,dv=\sqrt a/(\pi l\sqrt{l-a})$，有
$$
 B(a,y)=\int_a^\infty\frac{\sqrt a\,j_c(y-l)}{\pi l\sqrt{l-a}}\,dl
       =\int_1^\infty\frac{j_c(y-ar)}{\pi r\sqrt{r-1}}\,dr .
$$
最后的权重积分为 1，故 $a\downarrow0$ 时极限为 $j_c(y)$。对 $0<a<y$ 在紧子区间内求导，因 $j_c$ 在零点光滑且有效积分范围有界，得到
$$
 \partial_a B(a,y)=-\frac1{\pi\sqrt a}\int_0^{y-a}
            v^{-1/2} j_c'(y-a-v)\,dv .
$$
撇号为时间导数。由 [615 式 (3)](../615-629/615-critical-density.md)，
$(g*j_c)(x)=x j_c(x)/c$。代回并求导，得到 $g(a)(1/c-c/(y-a))j_c(y-a)$。这在两端可积，由连续性即得 (2)，包含 $a=y$ 时左右皆零。另由第一种积分表示
$$
 0\le B(a,y)\le C_c j_c(y),
$$
因为 $j_c$ 在 $0<v\le c^2/3$ 递增，在其余不超过 1 的范围内有正下界。

## 2　按累计时间积分

使用 [681 式 (1)、(4)](681-interval-kernels.md)。第一项对应 $s^\beta$。由 $j_c(y-s)\le C_c j_c(y)$ 和 $\beta>1/2$，积分至多 $C_{\beta,c} j_c(y)$。对 $\beta=1$ 精确为 $y j_c(y)/c$。第二项含 $q^{\beta-1}\,dV(q)$。按 [681 第 3 节](681-interval-kernels.md) 加入跳跃 $v$ 后，对应区间是 $m(q)-v\le s\le y-v$，故这一项为
$$
 \int q^{\beta-1}dR(q)\,\mathbb E[\mathbf1_D B(m(q),y)].
$$
使用 $B$ 的上界得到 (1) 的第二式。

当 $\beta=1$，将 (2) 用于该积分。第一部分为 $R(h)P_c(0,h)$，第二部分按 [653 式 (1)](../653-670/653-weighted-time.md) 反向还原为
$$
 \mathbb E[\mathbf1_D V(h)(1/c-c/y)j_c(y)].
$$
分正负部分合法，因为 $(1+1/y)j_c(y)$ 有界，在 $D$ 上 $V(h)<h$。加上第一项的 $y j_c(y)/c$，用 $V(h)=h-y$ 及 $\partial_c j_c(y)=-(c/y)j_c(y)$，得到 (1) 的第一式。特别地，
$$
 0\le J_1(c)\le (R(h)+c+1/c)P_c(0,h).
$$
这一步使用正空余，不能直接在式中令 $c=0$。
