# 963　只按本组最大相关估计保留的增益

2026-12-15。解析证明草稿，待独立复核。使用 [961](961-forced-moments.md) 的设置，先假设各组相互独立。固定一个正定高斯三元组 $B$，设三条相关的最大绝对值为 $h\in(0,1/2]$。外部系统满足 961 的假设。

## 1　按有向边书写

若三条相关乘积非正，可将三条调成非正。零边存在时只需在没有环的非零边上逐个调号。若乘积为正，可都调成正。对单条非零有向边 $i,j$ 再调号，使本篇中
$$
      R_{ij}=r>0,\qquad R_{ik}=s\ge0,\qquad R_{jk}=b .
$$
全非正情形可以取 $b\le0$，全正情形取 $b>0$。绝对值均至多 $h$。写
$$
 \sigma^2=1-r^2,\qquad \Delta=1-r^2-s^2-b^2+2rsb,\qquad
 c=\frac{s-rb}{\sigma^2},\quad e=\frac{b-rs}{\sigma^2},\quad
 \tau^2=\Delta/\sigma^2 .
$$
给定 $Z_i=x,\ Z_j=\pm l$ 时 $Z_k$ 的条件分布为 $N(cx\pm el,\tau^2)$，其概率记作 $P_{\pm,l}$。$x$ 在记号中省去。令 $f_\pm$ 为 [962](962-paired-density.md) 的两个条件密度。沿用 [955](../955-960/955-positive-edge.md) 的最大成功集份额 $S_i$，有
$$
 1-\mathbb E[S_i\mid p_I]/t=D_{ij}+D_{ik}.
$$
零相关边的有向项为零。由 [790 式 (1)](../788-797/790-weighted-boundary.md) 的分部积分，非零边分成 $l=y,z$ 两部分，
$$
 D_{ij}=\sum_{l\in\{y,z\}}r\int_l^\infty
 \left[f_+(x,l)\int J_l(x,w)\,dP_{+,l}(w)
       -f_-(x,l)\int J_l(x,w)\,dP_{-,l}(w)\right]dx. \tag{1}
$$
这里 $A_q(x)=\min(1,G(x)/q)$，$u,v,d,y,z$ 由 961 给出，
$$
 \begin{aligned}
 J_y(x,w)&=(A_u(x)-A_v(x))\mathbf1_{\{|w|<z\}},\\
 J_z(x,w)&=(A_{U(w)}(x)-A_d(x))\mathbf1_{\{|w|\ge z\}},\\
 U(w)&=\begin{cases}v&|w|\ge y,\\ u&|w|<y.\end{cases}
 \end{aligned}
$$
这是 [930 第 1 节](../930-935/930-one-edge.md) 的两个门槛，符号与三元组其余两条相关无关。

## 2　哪些边保留增益

全非正模型中的每条非零边有 $ce\le0$。全正模型若有一条相关小于另两条的乘积，称它为弱边，另两条称为强边。弱边至多一条，且为最小边。由 $c,e$ 的公式，两条强边都有 $ce<0$。其余全正模型称为第一类，按 [933 第 3 节](../930-935/933-mixed-negative.md) 所有有向贡献逐点非负，以下第 4 节另估。

现在设 $ce\le0$。令 $C_\pm=P_{\pm,y}(|Z_k|<z)$。有 $|cx+ey|\le |cx-ey|$，所以 $C_+\ge C_-$，$l=y$ 部分非负，且可以保留 $(f_+-f_-)C_+$。写 $q=u/v$，$W_q(p)=\min(p/q,(1-p)/(1-q))$。在 $G(x)/v=p\ge1/8$ 上由 [962 式 (1)](962-paired-density.md)，$l=y$ 部分至少为
$$
   (v-u)r^2 y^2 L(r,y)\int_{1/8}^1 C_+ W_q(p)\,\frac{dp}p . \tag{2}
$$
此式用 $A_u-A_v=(1-q)W_q(p)$ 和 $-dx=dp/(p\lambda(x))$。

有 $\int_{1/8}^1 W_q(p)dp/p\ge7/8$。当 $q\le1/8$，积分为 $(\log8-7/8)/(1-q)$。当 $q\ge1/8$，积分为 $-\log q/(1-q)-1/(8q)$，减去 $7/8$ 后乘以 $1-q$，所得函数的导数是 $(q-1)(7q-1)/(8q^2)$，故最小值在端点。特别当 $q=1/2$，积分为 $2\log2-1/4>1.136$。

## 3　两种组外事件

在 (2) 的积分范围内，$x-y\le\sqrt{a^2+2\log8}-a<0.88$，所以 $rx<y$。全非正模型下
$$
 |cx+ey|=\frac{|s(x-ry)-|b|(y-rx)|}{1-r^2}
                 \le h\frac{x-ry}{1-r^2}\le hx.
$$
全正模型的强边有 $s+b\le h(1+r)$，因为另两边中较小者低于较大者乘 $r$，故
$$
 |cx+ey|\le (s+b)y/(1+r)+|c|(x-y)\le h(y+\tfrac43\cdot0.88).
$$
分别记 $\ell_-=0.88,\ \ell_+=(4/3)0.88$，下标表示原模型调成非正或全正。若 $y\le jz$，则 $z-|cx+ey|\ge a-h(ja+\ell_\pm)$。对 $j=1.32,1.11$ 该式为正。因 $\tau\le1$，有
$$
 C_+\ge C_\pm^*(j,h)=1-\bar\Phi(a-h(ja+\ell_\pm))-\bar\Phi(a).
$$
在 [961](961-forced-moments.md) 的 $E$ 上，$y\le\sqrt{z^2+2\log4}<1.32z$。在 $E_0$ 上，$y\le\sqrt{z^2+2\log(3/2)}<1.11z$ 且 $q=1/2,\ z=z_*$。令
$$
   A_\pm=\tfrac78 C_\pm^*(1.32,h),\quad
   B_\pm=1.136\, C_\pm^*(1.11,h),\quad
   K_\pm(h)=0.887 A_\pm+0.675(B_\pm-A_\pm).
$$
由 $v-u\ge t,\ y\ge z,\ L(r,y)\ge1$，在 $E$ 上保留 $A_\pm$ 的界，在 $E_0$ 上提高至 $B_\pm$ 并保留 $L(r,z_*)$。用 961 式 (2) 和 $L$ 随第二变量递增，得到 (1) 中 $l=y$ 部分的期望下界
$$
 \boxed{\quad
 t z_*^2 r^2\left[K_\pm(h)+\tfrac14(L(r,z_*)-1)\right].
 \quad} \tag{3}
$$
这里 $B_\pm>A_\pm$ 且 $0.675 B_\pm>1/4$。$l=z$ 的损失另见 [964](964-triple-loss.md)。

## 4　第一类全正模型

取一条最大边 $r=h$。此时 $0\le c\le s\le h$，因为 $b\ge rs$，又 $0\le e$ 且 $c+e\le2h/(1+h)$。将区间 $(-z,z)$ 中第三项的两个符号相加，正态密度中的双曲余弦因子在均值 $cx+ey$ 时不小于在均值 $cx-ey$ 时的值。于是
$$
 f_- C_-\le f_+ C_+\exp(-2(r-sb)xy/\Delta).
$$
这是把 $f_-/f_+=\exp(-2rxy/\sigma^2)$ 与条件密度比合并所得。又
$$
 \frac{(r-sb)\sigma^2}{r\Delta}
 \ge\frac{(1-sb/r)(1+r)}{1+r-2sb}
 \ge\frac{1+r}{1+2r}\ge3/4 .
$$
第一步用 $s^2+b^2\ge2sb$，第二步用中间分式随 $sb$ 递减且 $sb\le r^2$。由 $1-e^{-3w/4}\ge(3/4)(1-e^{-w})$，可保留 $(3/4)(f_+-f_-)C_+$。

只取 $E_0$ 且 $p\ge1/8$。此时 $z-|cx+ey|\ge a(1-1.11\cdot2/3)-0.88/2>0$，所以
$$
 C_+\ge 1-\bar\Phi(a(1-1.11\cdot2/3)-0.44)-\bar\Phi(a)>0.5 .
$$
因此沿这条边的每个方向，由 (2) 同样的积分及 $0.675\cdot1.136\cdot(3/4)\cdot0.5>1/4$，得到
$$
                       \mathbb E D_{ij}\ge\tfrac14 t z_*^2 h^2 L(h,z_*).
$$
所有遗漏部分由第一类的逐点非负性保证。常数见[区间核验](../checks/check_full_cube.py)。
