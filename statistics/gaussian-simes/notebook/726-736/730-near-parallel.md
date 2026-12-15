# 730　二元系数在两条直线靠近时的精确极限

2026-12-15。解析证明草稿待独立复核。用 [729](729-small-height.md) 的 $J_{c,h},D_c$，记 $G=2\bar\Phi,\ g=2\phi,\ z_t=G^{-1}(t)$，$r$ 为绝对相关，$\sigma=\sqrt{1-r^2}$。先固定 $c>0$。

## 1　把门槛比例积掉

令 $t=G(z)$，对 $z>0,\ 0<r<1$ 定义
$$
 B(r,z)=\int_0^1\frac{\Delta_r(tx,t(1-x))}{t[x(1-x)]^{3/2}}\,dx .
$$
在 $r=0,1$ 时定义为零。由 $\Delta_r\le t\min(x,1-x)$ 一致有界。变元 $(v,w)=(tx,t(1-x))$ 的雅可比为 $t$，故
$$
 J_{c,0}(r)=\frac1{2\pi}\int_0^\infty
 \frac{g(z)}{G(z)}D_c(1-G(z))B(r,z)\,dz . \tag{1}
$$
将右端积分上限换成 $z_h$ 时，与 $J_{c,h}(r)$ 的差非负且至多为 $O_c(1)$，对 $r,h$ 一致。事实上在 $h<t<2h$ 用 $B$ 有界，在 $t\ge2h$ 被多计的两个端段总贡献至多 $C\sqrt{h/t}$，再按 $dt/t$ 积分即可。

给定第一项绝对投影 $y$，写
$$
 H(y)=\Pr(|ry+\sigma N|\ge z),\qquad
 H'(y)=\frac r\sigma
 [\phi((z-ry)/\sigma)-\phi((z+ry)/\sigma)] .
$$
则对 $0<r<1$，
$$
 \boxed{\quad B(r,z)=8\int_z^\infty
 \sqrt{\frac{G(y)}{G(z)}\left(1-\frac{G(y)}{G(z)}\right)}\,H'(y)\,dy .\quad} \tag{2}
$$
为验证，置 $F(x)=C_r(tx,t)/t$，则 $F'(x)=H(z_{tx})$。用 $x,1-x$ 的对称性，$B$ 等于 $2\int_0^1(F(x)-xF(1))[x(1-x)]^{-3/2}dx$。依次用
$$
 \left(\frac{2x-1}{\sqrt{x(1-x)}}\right)'=
 \frac1{2[x(1-x)]^{3/2}},\qquad
 (\sqrt{x(1-x)})'=\frac{1-2x}{2\sqrt{x(1-x)}}
$$
分部积分两次得到 $-8\int_0^1\sqrt{x(1-x)}\,dF'(x)$。首个边界项为零因为 $F$ 是 1-Lipschitz，第二个因 $F'$ 有界。代入 $tx=G(y)$ 即得 (2)。

## 2　共同的尺度

有绝对常数 $C$ 使
$$
 0\le B(r,z)\le C e^{-\sigma^2 z^2/8}. \tag{3}
$$
由 $g/G\ge z$ 得 $G(y)/G(z)\le e^{-(y^2-z^2)/2}$。对 (2) 去掉第二个正态密度后配方，
$$
 \frac{(z-ry)^2}{2\sigma^2}+\frac{y^2-z^2}{4}
 =\frac{1+r^2}{4\sigma^2}\left(y-\frac{2rz}{1+r^2}\right)^2
 +\frac{\sigma^2 z^2}{4(1+r^2)} .
$$
将余下的正态积分扩到整条实线得到 (3)。

对任意固定 $u>0$ 有
$$
 \lim_{\sigma\downarrow0}B(\sqrt{1-\sigma^2},u/\sigma)
 = b(u):=8\phi(u/2)\int_0^\infty
       e^{-s^2/2}\sqrt{1-e^{-us}}\,ds>0 . \tag{4}
$$
取 $z=u/\sigma,\ y=z+\sigma s$。由 $z\le g(z)/G(z)\le z+1/z$，
$G(y)/G(z)\to e^{-us}$。$H'(y)dy$ 中第一个密度给出 $r\phi(u/(1+r)-rs)ds$，第二个趋零。小 $\sigma$ 时可用 $C_u e^{-s^2/16}$ 支配。用
$e^{-us/2}\phi(u/2-s)=\phi(u/2)e^{-s^2/2}$ 得 (4)。证明也给出 $u$ 在任一紧正区间内的一致收敛。

## 3　在相关为 1 的位置不连续

对 $0<r<1$，$J_{c,0}(r)$ 有限且严格正，并且
$$
 \boxed{\quad\lim_{r\uparrow1}(1-r^2)J_{c,0}(r)
 =\frac1{2\pi}\int_0^\infty u\,b(u)\,du=2.\quad} \tag{5}
$$
事实上在 (1) 令 $z=u/\sigma$，乘 $\sigma^2$ 后风险率因子变成 $\sigma g(u/\sigma)/G(u/\sigma)\to u$。它至多为 $C(1+u)$，$D_c(1-G(u/\sigma))\to1$ 且一致有界，故由 (3)、(4) 和支配收敛得证。$r=1$ 本身两项 p 值相同，恰有 $J_{c,0}(1)=0$。把重合情形与靠近重合的极限互换会改变答案。

最后的常数能算尽。令 $u=2x,\ s=y$，得
$$
 \int_0^\infty u b(u)\,du
 =\frac{32}{\sqrt{2\pi}}\int_{x,y>0}
 x\,e^{-(x^2+y^2)/2}\sqrt{1-e^{-2xy}}\,dx\,dy .
$$
对称性允许把 $x$ 换成 $(x+y)/2$。令 $p=(x+y)/\sqrt2,\ q=(x-y)/\sqrt2$，新区域为 $p>|q|$。对固定的 $q$ 再取 $h=e^{-(p^2-q^2)/2}$，得到
$$
 \int_0^\infty u b(u)\,du=
 \frac{16}{\sqrt\pi}
 \left(\int_{\mathbb R}e^{-q^2}dq\right)
 \left(\int_0^1\sqrt{1-h^2}\,dh\right)=4\pi .
$$
这就证明了 (5) 中的常数 2，与 $c$ 无关。

## 4　任意固定高斯参数测度的极限

对 [621](../615-629/621-bridge-compactness.md) 的任意固定 $\mu$，$X,Y$ 独立服从 $\mu$，$r=|\langle X,Y\rangle|$，有扩展实数意义下的极限
$$
 \boxed{\quad \lim_{A\downarrow0}\frac{Q_\mu(A,c)-1}{A^2}
 =\tfrac12\mathbb E J_{c,0}(r).\quad} \tag{6}
$$
右侧有限当且仅当 $\mathbb E[\mathbf1_{\{r<1\}}/(1-r^2)]<\infty$，在 $r=1$ 处按零计。判据由 (3)、(5) 得到。无穷情形只用 [729](729-small-height.md) 的下极限。

有限情形要检查该篇的 $U_h\to0$。对任意 $r<1$，令 $P_i=G(|Z_i|)$ 为该绝对相关下的两个 p 值。用非负积分换序，有
$$
 \int_{(0,1)^2} C_r(v,w)\lambda(v)\lambda(w)\,dv\,dw
 \le C\,\mathbb E(P_1P_2)^{-1/2}\le C'/(1-r^2).
$$
第二步用 $G(x)\ge C_0 e^{-x^2/2}/(1+x)$，将被积式放到
$C(1+\|Z\|)e^{\|Z\|^2/4}$。在协方差特征方向上，$Z$ 的两个分量可取为 $\sqrt{1+r}\,N_1,\sqrt{1-r}\,N_2$，其中两个 $N$ 独立标准正态。乘密度后指数为 $-[(1-r)N_1^2+(1+r)N_2^2]/4$，线性因子至多花费一个额外的 $(1-r)^{-1/2}$，得上界。于是用支配收敛得 $U_h\to0$，由 [729](729-small-height.md) 完成 (6)。

只要 $\Pr(0<r<1)>0$，固定该 $\mu,c$ 后就有 $Q_\mu(A,c)>1$ 对所有充分小的 $A$ 成立。若此概率为零，[622 式 (3)](../615-629/622-critical-minimum.md) 给出恒等于 1。这里没有得到对所有 $\mu$ 统一的正高度区间。
