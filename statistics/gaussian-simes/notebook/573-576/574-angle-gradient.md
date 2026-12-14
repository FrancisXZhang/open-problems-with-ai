# 574　从 64 种检验结果到一维条件概率

沿用 [573](573-three-levels.md) 的角度 $A,B,C$。固定一个显著性水平 $\alpha$，写
$$
 D(A,B,C)=\alpha-F_R(\alpha),\qquad
 g_C(A,B,C)=\pi\,\partial_C D(A,B,C).
$$
这里 $D$ 不带下标，区别于后文的二元余量 $D_r$。先假定相关矩阵正定。由于检验等权，交换角度就能得到其他两个导数。

## 1　接受指示的混合差分

记 $t=\alpha/3$，$z_i=G^{-1}(it)$，$i=1,2,3$。按 p 值所在的 $(0,t],(t,2t],(2t,3t],(3t,1]$ 四个区间依次标为 $0,1,2,3$。令 $f(u,v,w)$ 为接受指示。把三个标签升序排列，三个数分别至少是 $1,2,3$ 才接受。设
$$
 M_{ij}(w)=
 f(i,j,w)-f(i-1,j,w)-f(i,j-1,w)+f(i-1,j-1,w).
$$
对角线以下用 $M_{ij}=M_{ji}$。列次序是 $w=0,1,2,3$，得

| $ij$ | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 1 |
| 13 | 0 | 0 | 1 | 0 |
| 22 | 0 | 0 | 0 | $-1$ |
| 23 | 0 | 1 | 0 | 0 |
| 33 | 0 | $-1$ | $-1$ | 0 |

将被求导的边记为 $X,Y$，剩下的变量记为 $W$。其相关分别为
$$
 r=\operatorname{corr}(X,Y)=\cos C,\quad
 u=\operatorname{corr}(X,W)=\cos A,\quad
 v=\operatorname{corr}(Y,W)=\cos B.
$$
设 $\ell=z_i,\ m=z_j,\ \epsilon\in\{1,-1\}$。写
$$
 E_{ij}^\epsilon(C)=
 \exp\left(-\frac{(\ell+\epsilon m)^2}{8\cos^2(C/2)}
           -\frac{(\ell-\epsilon m)^2}{8\sin^2(C/2)}\right).
$$
给定 $X=\ell,Y=\epsilon m$，$W$ 为正态，参数是
$$
 \begin{aligned}
 \mu &= P(\ell+\epsilon m)+Q(\ell-\epsilon m),\\
 P&=\frac{u+v}{2(1+r)},\qquad Q=\frac{u-v}{2(1-r)},\qquad
 \sigma=\frac{\sqrt{\det R}}{\sin C}.
 \end{aligned} \tag{2}
$$
这是二元回归的和差坐标形式。以 $L(W)$ 记剩下的标签，则
$$
 \boxed{\displaystyle
 g_C=-\sum_{i,j=1}^3\sum_{\epsilon=\pm1}\epsilon E_{ij}^\epsilon(C)
 E\big[M_{ij}(L(W))\mid X=z_i,Y=\epsilon z_j\big].} \tag{3}
$$

**证明。** $D$ 是接受概率减去 $1-\alpha$。若 $\varphi_R$ 是三元密度，则 $\partial_r\varphi_R=\partial_X\partial_Y\varphi_R$。两边除以密度后都是 $(R^{-1}Z)_X(R^{-1}Z)_Y-(R^{-1})_{XY}$，这里变动对称的两项。局部正定时密度导数有可积的多项式乘高斯包络。先对 $X,Y$ 分段积分，两次分部积分得到混合跳跃。沿正半轴越过 $z_i$ 时标签从 $i$ 降至 $i-1$，沿负半轴向右越过 $-z_i$ 时相反。因此在 $(s z_i,h z_j)$ 处的系数为 $shM_{ij}$。保留二元边际密度，剩下的积分就是条件期望。整体反号不改变绝对值，合并两种符号，再乘 $\pi\,dr/dC=-\pi\sin C$，得到 (3)。

程序中只需求
$$
 \Pr(|W|<w)=\Phi((w-\mu)/\sigma)+\Phi((w+\mu)/\sigma)-1.
$$
两门槛之间的概率相减得到。对于 $i<j$ 要同时计算两个次序。交换两个门槛后，$\epsilon=1$ 时 (2) 的第二项变号，$\epsilon=-1$ 时第一项变号。由于只用 $|\mu|$，两种情形都可以改成让第二项变号。

## 2　第三项独立时的起点

令 $I(A)=D(A,\pi/2,\pi/2)$，$J_{ij}=\Pr(p_1\le it,p_2\le jt)$，只用角度 $A$ 这一对。写
$$
 D_x=2J_{12}-J_{22},\qquad T_x=J_{13}+J_{23}-J_{33},\qquad x=\cos A .
$$
它们分别是两项检验用质量 $(t,t)$ 与 $(t,2t)$ 的余量，交换两个质量不改期望。由 [39 式 (1)](../001-050/39-independent.md) 有
$$
 I(A)=(1-\alpha)D_x+2tT_x.
$$
本特例也可直接对前两项的 16 种标签核对。令 $R_{uv}$ 表示给两项质量 $ut,vt$ 时的拒绝指示。给定两项，独立加入第三项后的拒绝概率为
$$
 t+(1-3t)R_{11}+t(R_{12}+R_{21}).
$$
两侧是 $t$ 的仿射式，只须比较常数项与一次项。

记 $e_{ij}=E^+_{ij}-E^-_{ij}$。二元密度作同样的分部积分得 $\pi\,dJ_{ij}/dA=-e_{ij}(A)$。独立时 $I(\pi/2)=0$，故
$$
 \pi I(A)=\int_A^{\pi/2}
 \big\{(1-\alpha)(2e_{12}-e_{22})+2t(e_{13}+e_{23}-e_{33})\big\}\,d\theta, \tag{4}
$$
被积函数各项均取角度 $\theta$。这一步可以直接用一维指数函数区间和完成。

## 3　沿两条线积分

固定 $A_1\le B_1\le\pi/2$ 且 $A_1>0$。由对称性，在 $(A_1,\theta,\theta)$ 上沿后两角同时变化的导数为 $2g_C/\pi$。因此
$$
 \begin{aligned}
 \pi D(A_1,B_1,C)={}&\pi I(A_1)
 -2\int_{B_1}^{\pi/2}g_C(A_1,\theta,\theta)\,d\theta\\
 &+\int_{B_1}^C g_C(A_1,B_1,\theta)\,d\theta . \tag{5}
 \end{aligned}
$$
在第一条线上 $v=r$，故
$$
 P=\frac12-\frac{1-u}{2(1+r)},\qquad
 Q=\frac12-\frac{1-u}{2(1-r)},\qquad
 \sigma^2=(1-u)\left(2-\frac{1-u}{1-r^2}\right).
$$
[575](575-angle-cover.md) 证明第二条线在所需的区间内合法，也说明奇异端点以及 $A,B$ 在小矩形内变化时的处理。
