# 968　最大相关超过一半时的密度比

2026-12-15。解析证明草稿，待独立复核。沿用 [961](../961-967/961-forced-moments.md) 和 [963](../961-967/963-triple-gains.md) 的分组。$0<\alpha\le1/20$，等权，$t=\alpha/m$，所有组相互独立，均至多三项。本组为高斯三元组，先假设正定，最大相关绝对值为
$$
               1/2\le h\le199/200,\qquad \sigma=\sqrt{1-h^2}.
$$
本篇对最大边从密度直接推导，不使用 [962](../961-967/962-paired-density.md) 只在 $r\le1/2$ 证明的导数估计。写 $a=1.95,\ G=2\bar\Phi,\ \lambda=2\phi/G$。

## 1　两个门槛共用的尺度

只在 961 的事件 $E_0=\{d=3t\}$ 上保留正贡献，$\Pr(E_0)\ge0.675$。此时 $u=t,\ v=2t$，记
$$
 z=z_*=G^{-1}(3t),\qquad y=G^{-1}(2t),\qquad
 x_l(p)=G^{-1}(pG(l)),\quad l\in\{y,z\},\quad 0<p<1.
$$
由 $\lambda(s)\ge s$，
$$
 0\le\delta_l=x_l(p)-l\le \sqrt{a^2-2\log p}-a=:\delta(p).
$$
$\lambda$ 递增，故 $\delta_y\le\delta_z$，这也可由 $\partial_l x_l(p)=\lambda(l)/\lambda(x_l(p))\le1$ 得到。特别 $y-z\le\delta(2/3)<0.2$。

记 $f_\pm(x,l)=\phi((l\mp hx)/\sigma)/\sigma$，以及
$$
  D_h(l,p)=\frac{h(f_+(x_l(p),l)-f_-(x_l(p),l))}
                        {G(l)\lambda(x_l(p))},\quad
  B_h(l)=\frac{h}{2\sigma}\exp\left(\frac h{1+h}l^2\right)
                         (1-e^{-2hl^2/\sigma^2}).
$$
则 $B_h(l)$ 是 $p=1$ 时的端点值。直接相除，写 $x=x_l(p)$，
$$
 \frac{D_h(l,p)}{B_h(l)}
  =\frac{\lambda(l)}{\lambda(x)}
    \exp\left(\frac{hl}{1+h}\delta_l-\frac{h^2\delta_l^2}{2\sigma^2}\right)
       \frac{1-e^{-2hxl/\sigma^2}}{1-e^{-2hl^2/\sigma^2}}.
$$
最后一项至少为 1。由 $s/\lambda(s)$ 递增，见 [962 第 1 节](../961-967/962-paired-density.md) 的尾积分表示，第一项至少为 $l/x\ge e^{-\delta_l/a}$。设 $1/2\le r\le h\le R<1$，令
$$
 \Psi_{r,R}(p)=\exp\left(\min\left\{0,
   \left(\frac{ar}{1+r}-\frac1a\right)\delta(p)
            -\frac{R^2\delta(p)^2}{2(1-R^2)}\right\}\right).
$$
指数中的二次式关于位移为凹函数，故在 $[0,\delta(p)]$ 的最小值在端点。于是
$$
                       D_h(l,p)\ge B_h(l)\Psi_{r,R}(p). \tag{1}
$$
$\Psi_{r,R}(p)$ 随 $p$ 不减，因为上述区间随 $p$ 增大而缩小。

## 2　门槛增长

写
$$
   E(h)=B_h(a)/a^2,\qquad \eta(h)=5h/(3(1+h)),\qquad
   U(h)=(3/2)^{\eta(h)} .
$$
按公式 $E,U$ 随 $h$ 递增，$U(1/2)>5/4$。对 $l^2$ 求导，$\partial_{l^2}\log B_h(l)\ge h/(1+h)\ge1/3>1/a^2$，故 $B_h(l)/l^2$ 随 $l\ge a$ 递增。另由 $\lambda(l)/l\le6/5$，
$$
 \frac{B_h(l_2)}{B_h(l_1)}\ge
       \left(\frac{G(l_1)}{G(l_2)}\right)^{\eta(h)}
                  \qquad(l_2\ge l_1\ge a).
$$
这可将两侧对数分别对 $l_2^2/2$ 求导比较。于是
$$
 B_h(y)\ge U(r)B_h(z_*),\qquad
 B_h(z_*)\ge E(h)\max\left\{z_*^2,\
                    a^2(G(a)/(3t))^{\eta(h)}\right\}. \tag{2}
$$
以下用 $\mathcal B=B_h(z_*)/E(h)$ 作为共同尺度。它是固定量，与 $E_0$ 是否发生无关。后文的损失界在所有组外配置上取期望，使用 $z_*^2\le\mathcal B$。常数见[程序](../checks/check_large_triples.py)。
