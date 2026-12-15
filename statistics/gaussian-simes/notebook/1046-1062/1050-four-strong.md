# 1050　四个检验每对相关绝对值至少为 0.325 时的 5% 界

2026-12-15。计算机辅助证明草稿，待独立复核。用 [1049](1049-member-perimeter.md) 的边界测度，处理与 [1048](1048-four-triangles.md) 不同的一侧。

## 1　结果

设 $Z\sim N_4(0,R)$，$R$ 半正定，每对相关绝对值至少为 $13/40$。令 $p_i=2\bar\Phi(|Z_i|)$。对任意 $0<\alpha\le1/20$，
$$
  \boxed{\quad \Pr(\exists k:\ p_{(k)}\le k\alpha/4)\le\alpha.\quad} \tag{1}
$$
等号恰好在所有 p 值完全相同时成立。无须假定可调号成非负相关，也不要求逆阵存在。结合 [1048](1048-four-triangles.md)，四项在这段水平上若有反例，必同时有相关绝对值小于 0.325 和大于 0.5 的边。

先假定正定。写 $t=\alpha/4,\ z=l_4,\ b=l_2$，用常数
$$
 d_2=b_0=2.23,\quad d_3=2.06,\quad d_4=a=1.95,\qquad c=0.34 .
$$
则 $l_k\ge d_k,\ b-z<0.305,\ c<r/\sqrt{1-r^2}$ 对一切 $r\ge13/40$、$r<1$ 成立。第一个不等式由双侧尾概率核验，第二个用 $\log(2)/\lambda(a)$，$\lambda=g/G$。对每行采用 1049 式 (2) 的同一个 $c$。下文证明每条有向边的积分除以 $t$ 后严格为正。

## 2　统一控制尾部间距

令 $l\ge d>0,\ G(l+\delta)=pG(l)$，$0<p\le1$。有
$$
   \delta\le D_d(p)=\sqrt{d^2+2\log(1/p)}-d,\qquad
   l\delta\ge M_d(p)=d\left(\sqrt{\lambda(d)^2+2\log(1/p)}-\lambda(d)\right).
$$
第一式用 $\lambda(x)\ge x$。对第二式，$\lambda'(x)<1$ 由给定标准正态超过 $x$ 时的条件方差 $1+x\lambda(x)-\lambda(x)^2>0$ 得到。在 $l=d$ 时积分 $\lambda(d+s)\le\lambda(d)+s$ 给出结论。固定 $p$，由 $x/\lambda(x)$ 随 $x$ 递增，见 [962](../961-967/962-paired-density.md)，
$$
 \frac{d}{dl}(l\delta)=\delta+l\left(\frac{\lambda(l)}{\lambda(l+\delta)}-1\right)
          \ge\delta-l\delta/(l+\delta)\ge0.
$$

## 3　每条边的两个积分

写 $r=|R_{ij}|,\ \sigma=\sqrt{1-r^2},\ v=r/\sigma$。在正项中用 $p=G(x)/(2t)$，$x\ge b$。此时
$$
 J=\min(p/6,1-p),\qquad -dx=dp/(p\lambda(x)).
$$
$x<b$ 时 $J=0$。记 $D=D_{b_0}(p),\ M=M_{b_0}(p)$。正项除以 $t$ 后至少为
$$
  P(r)=c\int_0^1 \min(1/6,1/p-1)
                  \frac{\exp(\min(A,B))}{1+D/\lambda(b_0)}\,dp, \tag{2}
$$
$$
 A=\frac{r}{1+r}(b_0^2+M)-\frac{r^2 D^2}{2\sigma^2},\qquad
 B=\frac{b_0^2}2-\frac{[rD+0.305-(1-r)b_0]_+^2}{2\sigma^2}.
$$
因为 $t=\phi(b)/\lambda(b)$ 且 $\lambda(x)\le\lambda(b)+D$。若 $b-rx$ 控制 (1) 中的远侧距离（这里指 1049 式 (1)），直接展开 $b^2/2-(b-rx)^2/(2\sigma^2)$，得到下界 $A$。若 $rx-z$ 控制距离，用 $rx-z\le rD+0.305-(1-r)b_0$ 得到 $B$。两者较大的距离一定非负。

负项按每个 $k$ 取 $p=G(x)/(kt)$，$x\ge l_k$。负项绝对值除以 $t$ 后至多为
$$
 \begin{aligned}
 N(r)=\sum_{k=2}^4\frac k2\int_0^1&
 \exp\left[-\frac r{1-r}\big(d_k^2+M_{d_k}(p)\big)\right]\\
 &\ \cdot\left[
 v(\min(1/p,k)-1)+
 c(k-2)\max(0,\min(1/p-k/2,k/12))
 \right]\,dp .
 \end{aligned} \tag{3}
$$
这是因为 $\phi(l_k)=kt\,\lambda(l_k)/2$，且 $\lambda(l_k)\le\lambda(x)$。指数来自
$$
 \frac{(l_k+rx)^2}{2\sigma^2}-\frac{l_k^2}2
 =\frac r{1-r}(l_k^2+l_k(x-l_k))+\frac{r^2(x-l_k)^2}{2\sigma^2}.
$$
括号中最后一项使用 $J=\max(0,\min(1-kp/2,kp/12))$。

## 4　全区间核验和极限

在 $13/40\le r\le0.85$，[程序](../checks/check_four_surface.py) 对 $r$ 作区间二分。每段将 $p$ 在 $[0,1]$ 等分。式 (2) 中 $M$ 和权重取右端点，$D$ 取左端点，首段正项直接丢弃。$A$ 中第一项取 $r$ 下端点，负项和 $B$ 中的扣除量取上端点。式 (3) 中指数用 $r$ 下端点和 $p$ 右端点，$v$ 用 $r$ 上端点，其余括号因子用 $p$ 左端点，零点按极限计。用 120 位 Arb，分别取 256 和 321 个等长段，均得到 $P-N>0.003$。见[运行记录](../results/four-surface-checks.txt)。

在 $0.85\le r<1$，式 (2) 只取 $0.6\le p\le0.8$，于是 $D<0.23,\ D/\lambda(b_0)<0.1$，两个指数均大于 $-0.15/\sigma^2$。在 (3) 中丢弃 $M$ 并用 $v,c\le1/\sigma$，方括号积分至多为 $(\log k+(k-2)\log(7/6))/\sigma$。使用 $d_k^2r(1+r)>5$ 得
$$
 P>0.01e^{-0.15/\sigma^2},\qquad N<\frac7{\sigma}e^{-5/\sigma^2}.
$$
前者严格大于后者，因为 $-\log\sigma\le1/(2\sigma^2)$ 且 $\exp(4.35/(1-0.85^2))>700$。

若 $R$ 奇异，先以 $(1-\epsilon)R+\epsilon I$ 代替。充分小时各边仍满足 $c<r/\sigma$，即使有些边刚好在 $13/40$ 上。对原来 $r<1$ 的边，(2)、(3) 的界连续，趋于严格正的净下界。连续性也可对原边附近的紧区间用有界收敛得到。对原来 $r=1$ 的边，逼近时已在第 4 节第二段，净下界非负。拒绝事件的边界具有零概率，故只要有一条边原来 $r<1$，取极限后仍严格。最后所有 $r=1$ 时四项的 p 值完全相同且均匀，给出等号。
