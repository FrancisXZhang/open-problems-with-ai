# 1030　允许两项质量之比无界的统一二项下界

2026-12-15。解析证明草稿，待独立复核。取 [297](../297-300/297-compatible-tuples.md) 的参数 $t\to0,\ T=\log(1/t),\ T\le K\le t^{-1/200}$。记 $z_x=\Phi^{-1}(1-x/2),\ a=z_t$，
$$
          \eta=\log K/T,\qquad
          \rho_2=\frac{1-48\eta}{1+48\eta},\qquad
          z_*=z_{Kt}.
$$

## 1　双项下界

对双侧标准高斯 p 值、绝对相关 $0\le r\le \rho_2$，令 $d$ 如 [1029](1029-exchange-pair.md)。则一致有
$$
        u,v\ge t,\quad w=u+v\le Kt
        \quad\Longrightarrow\quad
        d(u,v)\ge(4\log2-o(1))uv\,r^2 z_*^2 . \tag{1}
$$
比值 $u/v$ 可以趋于零或无穷。

证明。$r=0$ 时直接成立。其余令 $\sigma=\sqrt{1-r^2}$，$z=z_w$，$f(x)=\Pr(|rx+\sigma N|\ge z)$，$N$ 为标准正态。按 [984 式 (1)](../983-990/984-pair-constant.md)，
$$
 d(u,v)=u\int_0^1\big[f(z_{\ell u})-f(z_{\ell w})\big]\,d\ell
                         +\text{交换 }u,v\text{ 后的项} .
$$
各项非负。只保留 $1/T\le\ell\le1$。由 [298 第 1 节](../297-300/298-moving-scales.md)，$z_*\ge(1-2\eta)\sqrt{2T}$，而 $z_{t/T}\le\sqrt{2(T+\log T)}$。因 $1-\rho_2=96\eta/(1+48\eta)$ 且 $\eta\ge\log T/T$，故
$$
              r z_{t/T}\le z_*\le z .
$$
于是对 $z\le x\le z_{t/T}$，$f'(x)$ 至少为 $f'(z)$。事实上
$$
 f'(x)=\frac r\sigma\left[
    \phi\left(\frac{z-rx}\sigma\right)-\phi\left(\frac{z+rx}\sigma\right)
                          \right]
$$
中第一项不减、第二项不增。进一步，
$$
 \frac{f'(z)}{2\phi(z) r^2 z^2}
    =\frac{e^{r z^2/(1+r)}}{2\sigma r z^2}
                         (1-e^{-2r z^2/\sigma^2})\ge1-o(1).
$$
若 $x_0=rz^2$ 沿子列趋于有限值，则 $r\to0$，右侧极限为 $\sinh(x_0)/x_0\ge1$，零点取 1。若趋于无穷，指数至少为 $e^{x_0/2}$，比值趋于无穷。这一子列论证给出一致性。用 $2\phi(z)\ge wz$，得到 $f'(z)\ge(1-o(1))r^2 z^3 w$。

## 2　两种长度估计

在所取 $\ell$ 上，对数尾概率导数的绝对值至多为 $x+1/x$，故
$$
            z_{\ell u}-z_{\ell w}\ge
                     \frac{\log(w/u)}{z_{\ell u}+1/z}.
$$
一致有 $z/(z_{\ell u}+1/z)\ge 9/10$，因为 $z\ge z_*$，$z_{\ell u}\le z_{t/T}$，$\eta\le1/200$。若 $\log(w/u)\le4$，此比还至少为 $1-o(1)$，因
$$
      0\le z_{\ell u}-z\le(\log T+4)/z
$$
来自对数尾概率导数绝对值至少为 $x$。另一方向有相同估计。

若任一方向的对数大于 4，仅取这一方向就给出
$$
           d(u,v)/(uv\,r^2 z^2)\ge (1-o(1))\,4\cdot9/10>4\log2 .
$$
这里用 $w/v,w/u\ge1$，且保留区间长度 $1-1/T\to1$。否则两方向相加，得下界
$$
      (1-o(1))\left[\frac wv\log\frac wu+\frac wu\log\frac wv\right]
                        \ge 4\log2-o(1).
$$
最后是 [984 式 (4)](../983-990/984-pair-constant.md) 的二元熵不等式。$z\ge z_*$ 即得 (1)。

## 3　加入独立外部后的截断下界

取两项质量 $x,y\ge t$ 和独立外部质量 $s_k$，总和小于 1。记两项余量在 $Q(x+y)\le Kt$ 上的期望为 $P^{\rm cut}$，外部其余样本一律记零。由于两种加入顺序的最终质量同为 $w$，[1029 式 (1)](1029-exchange-pair.md) 对截断仍精确，只留 $w\le Kt$ 的项。由本篇 (1) 和 1029 式 (2)、(4)，
$$
             P^{\rm cut}\ge(4\log2-o(1))xy\,r^2 z_*^2
                      \left[L_I-\frac{\Pr(Q(x+y)>Kt)}y\right]. \tag{2}
$$
这一步也适用于先从独立点只改变一对、再取关于 $r$ 的二次系数，因为下界在 $r>0$ 上一致。若对未截断余量取系数，直接用余量逐配置非负且在零相关处为零即可。

## 4　可转移到相关外部的有界函数

令 $\chi(q)=\min(\log q,3)$ 对 $q\ge1$。外部与这两项联合独立，暂允许外部各坐标之间任意相关。令 $U_x=Q(x),\ U_y=Q(y),\ W=Q(x+y)$，定义
$$
       Y=\mathbf1_{\{W\le Kt\}}
          \left[\frac Wy\,\chi(W/U_x)+\frac Wx\,\chi(W/U_y)\right],
                 \qquad 0\le Y\le6K .
$$
记两项期望份额之和相对 $x+y$ 的亏量为 $P$。则
$$
                       P\ge (1-o(1))xy\, r^2 z_*^2\,\mathbb E Y . \tag{3}
$$
事实上，[295 第 2 节](../292-296/295-two-layers.md) 的条件余量第一方向为 $x$ 乘第 1 节的积分，积分中 $u,w$ 分别换成 $U_x,W$。当 $W\le Kt$，第 2 节的长度估计给出积分至少为 $(1-o(1))r^2 z_*^2 W\chi(W/U_x)$，其中对数大于 4 时用 $0.9\cdot4>3$。另一方向同理。$W>Kt$ 时只用非负性。

若外部各项再相互独立，则
$$
              \mathbb E Y\ge4\log2\left[
                         L_I-\frac{\Pr(W>Kt)}y\right]. \tag{4}
$$
按 [1029 第 1 节](1029-exchange-pair.md) 交换 $A,B$ 两批入选标签。每个 $w\le Kt$ 的配置在两方向的期望中合计贡献
$$
        b_{AB}\left[\frac wv\chi(w/u)+\frac wu\chi(w/v)\right]\ge 4b_{AB}\log2 .
$$
如果任一对数达到 3，仅该方向就够用。否则取二元熵下界。由 1029 式 (2)、(4) 即得。本节的好处是只需把有界随机变量 $Y$ 的期望从独立外部转回真实外部，误差仍带完整的 $r^2$ 因子。
