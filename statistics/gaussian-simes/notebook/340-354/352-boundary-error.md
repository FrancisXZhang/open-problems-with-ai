# 352　先对份额分部积分，再估计至多四个坐标的误差

2026-12-13。局部解析草稿，待独立复核。接 [350](350-averaged-rows.md) 和 [351](351-capped-boundary.md)。先利用份额的分母对一个坐标积分，使下述误差保留 $1/L$。直接对拒绝事件插值的 [346](346-four-labels.md) 在这里会损失这个因子。

## 1　结论

取 $m^{-10}\le\alpha\le a<1,\ t=\alpha/m,\ L=\log(1/t),\ X_{ij}=L|\rho_{ij}|$ 对不同下标，$X_{ii}=0,\ Q(u)=m^{-2}\sum e^{uX_{ij}},\ v=m^{-2}\sum X_{ij}^2$。设
$$
 L^{-24}\le v\le1,\qquad Q(B)\le2,\qquad J\to\infty,\quad J=O(L).
$$
这里 $B$ 为充分大的绝对常数，故 $r_{ij}=X_{ij}/L\le1/100$。记 $F_J$ 如 351，则
$$
 \alpha-F_J\ \ge\ \frac{\alpha^2 v}{L}
 \left(c_a-C J^6(1+\log J)v^{1/8}-o(1)\right).\tag{1}
$$
特别地，对任意固定 $q>0$，若 $J=O(\log L)$ 且 $v\le L^{-q}$，括号最终至少为 $c_a/2$。

由 351 式 (1)、(2)，只需对正定阵估计
$$
 t\sum_{i\ne j} r_{ij}\big| I_{ij}(R)-I_{ij}(S^{ij})\big| .\tag{2}
$$
$S^{ij}$ 是将 $i,j$ 与余下坐标分离的矩阵。原始积分中先去掉 $x>\sqrt{40L}$。每个 $w,s$ 处，余下坐标积分后条件密度至多 $C$，因为 $1-\rho_{ij}^2\ge1-10^{-4}$。因此两端点被去掉的总贡献至多
$$
 C m^2 J\int_{\sqrt{40L}}^\infty G(x)\,dx
 \le C m^2 J e^{-20L}=o(\alpha^2 v/L),
$$
用 $m\le e^L,\ \alpha=mt$。下面只考虑 $z_{Jt}\le x\le\sqrt{40L}$。

## 2　只需一条分离路径

固定 $i,j$，沿线段从 $S^{ij}$ 到 $R$。变化的边为 $hk$，其中 $h=i$ 或 $j$，$k$ 为余下坐标。与 [346 第 3 节](346-four-labels.md) 相同，高斯密度导数为 $\rho_{hk}\partial_h\partial_k\phi_S$。注意在对协方差求导时 $B_{w,x}$ 和分母 $\phi(x)$ 都保持不变。$k$ 是余下坐标，沿这一项分部积分一次，在门槛 $\pm z_{\ell t}$ 取跳跃。设 $D=\{i,j,k\}$，$Z_D$ 为 $D$ 内最大的 $X$，$C_D$ 为路径上的相应子阵，$y=(x,s z_w,\pm z_{\ell t})$。

记 $b_y(u)$ 为给定三项等于 $u$ 时，上述跳跃函数的条件期望，跳跃函数本身固定在原 $w,x$ 和第 $k$ 项的指定门槛。除去路径系数及跳跃约定的整体符号，待估计的项为
$$
 \frac{\phi_{C_D}(y)}{\phi(x)}
 \left[-(C_D^{-1}y)_h b_y(y)+(\partial_h b_y)(y)\right].\tag{3}
$$
当 $h=i$ 时，原高斯密度在第一项有导数，分母和跳跃函数均不参与该导数。正定时可直接对固定函数乘高斯密度的积分求导。

在 $\|u\|_\infty\le\sqrt{40L}$ 内，用 346 式 (3)、(5) 的同一回归估计，得
$$
 \begin{aligned}
 \phi_{C_D}(y)/\phi(x)&\le C (Jt\sqrt L)^2 e^{C Z_D},\\
 |b_y(u)|&\le2A_t(x),\\
 \|\nabla b_y(u)\|&\le C A_t(x) J^2 t\sqrt L
          \sum_{l\notin D} r_{Dl} e^{C Z_{D\cup\{l\}}},\qquad
 r_{Dl}=\sum_{d\in D}r_{dl}.
 \end{aligned} \tag{4}
$$
第一行仅剩两个门槛的一元密度。第三行用同一组条件残差耦合两次平移。第 $l$ 项条件方差至少 $1/2$，均值绝对值至多 $C\sqrt L r_{Dl}$，平移速度至多 $C r_{Dl}$。函数有变化时至少跨过某个门槛，所有 $2J$ 个门槛的条件密度之和至多 $C J^2t\sqrt L e^{C Z_{D\cup\{l\}}}$。这些常数只涉及至多四个下标。

## 3　用未重复微分的门槛抵消

在 (3) 中把 $(C_D^{-1}y)_h$ 换成 $y_h$，误差至多 $C Z_D/\sqrt L$。若 $h=i$，在 $j$ 的两个符号间配对，此时 $s$ 变号，跳跃函数不变。若 $h=j$，在 $k$ 的两个相反门槛间配对，此时 $s$ 不变，跳跃变号。两种情形都保持 $x,y_h$ 不变，配对后的主项都只需估计密度差和条件期望差。

密度因子变号的差至多为 (4) 第一行再乘 $C Z_D$，由对数密度差即可。条件期望差至多为 (4) 第三行乘 $C\sqrt L$。加上 (3) 中的导数项，取 $A\ge100$ 足够大，合计每一组符号的上界为
$$
 C(Jt\sqrt L)^2\sqrt L\, A_t(x)
 \left[ Z_D e^{A Z_D}
 +J^2 t\sum_{l\notin D} X_{Dl}e^{A Z_{D\cup\{l\}}}\right],
 \qquad X_{Dl}=Lr_{Dl} .
$$
所有指数常数在固定 $B\ge300A$ 之前选定。由正态风险率下界，
$$
 \int_{z_{Jt}}^\infty A_t(x)\,dx
 \le z_t-z_{Jt}+1/z_t\le (1+\log J)/\sqrt L.
$$
确实从 $z_t$ 开始 $G(x)/t\le e^{-z_t(x-z_t)}$。$w$ 和 $k$ 的绝对门槛各有至多 $J$ 个。代入 (2) 并乘路径系数，除去第一节的小尾项，所得上界为
$$
 \frac{C J^4(1+\log J)t^3}{L}
 \sum_{i,j,k} X_{ij}(X_{ik}+X_{jk})
 \left[ Z_D e^{A Z_D}
 +J^2t\sum_{l\notin D} X_{Dl} e^{A Z_{D\cup\{l\}}}\right],\tag{5}
$$
外和仅取互异下标。这里 $t$ 来自份额，$t^2 L$ 来自两个门槛，$L^{-2}$ 来自两条边的系数，积分给出的 $1/\sqrt L$ 抵消了剩余导数的 $\sqrt L$。

将 $Z_D$ 上界为三条边之和。展开 (5)，每一项都是连接三个或四个位置的三条边乘指数权重。因此 [350 式 (2)](350-averaged-rows.md) 给出 (5) 至多
$$
 C J^6(1+\log J)\,(\alpha^3+\alpha^4)v^{1+1/8}/L .
$$
正项由 351 式 (2) 求和得 $c_a t^2 L\sum_{i\ne j}r_{ij}^2=c_a\alpha^2 v/L$。这证明 (1)。对奇异阵，沿 $(1-\varepsilon)R+\varepsilon I$ 逼近，误差全用原阵的边作上界，正项多一个 $(1-\varepsilon)^2$。有限网格边界为零概率，令 $\varepsilon\downarrow0$ 即可。
