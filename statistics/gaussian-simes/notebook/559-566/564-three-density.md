# 564　强相关区的二元密度界

沿用 [561](561-three-low.md) 和 [563](563-three-angular.md) 的记号。处理 $x\ge0.75,\ u(x)\ge0.8$。本篇的方法也用于 [565](565-three-middle.md)。所有上、下界均关于整块参数同时成立。

## 1　归一化

对 $0\le r<1$ 写
$$
 \lambda_r=\frac r{1+r},\qquad
 N_r=\frac{e^{\lambda_r b^2}}{2\sqrt{1-r^2}},\qquad
 Q_r(v)=e^{-\lambda_r\Delta_v}.
$$
相关为正时，两个 p 值在 $vt,wt$ 处来自同号的密度除以 $N_r$，恰为
$$
 Q_r(v)Q_r(w)\exp\left(-\frac{r(l-m)^2}{2(1-r^2)}\right),
 \qquad l=z_{vt},\ m=z_{wt}.
$$
由二元高斯密度除以 $g(l)g(m)$ 并计入两个同号象限得到。异号项再乘 $e^{-2rlm/(1-r^2)}$。相关为负时两项互换。从 p 值换为 $v,w$ 的面积因子是 $t^2$。

令 $\ell\le r\le R_*$，$h_0\le h\le h_1$，$h_1>0$。记 $\lambda_-=\lambda_\ell,\lambda_+=\lambda_{R_*}$。函数 $Q_r(v)$ 在 $[1,3]$ 凸，因为 $z_s$ 是正、递减的凸函数，平方和正系数指数复合保凸。以 $p,q$ 表示两段积分上界。先用凸性在每半段用梯形求积，再用 $\Delta$ 单调性，得到
$$
 \begin{aligned}
 \int_1^2 Q_r(v)dv&\le p=
 (e^{-\lambda_+\Delta_1(h_0)}+2e^{-\lambda_+\Delta_{1.5}(h_0)}+1)/4,\\
 \int_2^3 Q_r(v)dv&\le q=
 (1+2e^{-\lambda_-\Delta_{2.5}(h_1)}+e^{-\lambda_-\Delta_3(h_1)})/4.
 \end{aligned}
$$
当 $l,m\ge a$ 或 $l,m\ge b$ 时，较小一项相对较大一项的上界分别为
$$
 \eta_a=\exp\left(-\frac{2\ell(1-2h_1\Delta_3(h_0))}{h_1(1-\ell^2)}\right),
 \qquad
 \eta_b=\exp\left(-\frac{2\ell}{h_1(1-\ell^2)}\right).
$$

## 2　$AA$ 的下界

只保留较大符号项 $AA^+$。在 [563](563-three-angular.md) 的 $J^+$ 导数中令两门槛均为 $c$，从 $\arccos r$ 积分到 $\pi$。令 $V=c\tan(\beta/2)$，$u_c=c\sqrt{(1-r)/(1+r)}$。得到
$$
 AA^+=\frac{2c}{\pi}e^{-c^2/2}\int_{u_c}^\infty
 \frac{e^{-V^2/2}}{c^2+V^2}\,dV .
$$
再令 $s=(V^2-u_c^2)/2$，用 $t=G(c)=g(c)m(c)/c$，得到
$$
 \frac{AA^+}{N_rt^2}=\frac{(1+r)^2e^{-2\lambda_r\Delta_1}}{m(c)^2}
 \int_0^\infty
 \frac{e^{-s}\,ds}{\sqrt{1+2s/u_c^2}\,(1+(1+r)s/c^2)} . \tag{7}
$$
取 $G_*\ge h(1+r)/(1-r)$，$H=1-2h_0\Delta_1(h_1)\le c^2/b^2$。在前因子用 $\ell,\Delta_1(h_1),m(c(h_0))$ 代替 $r,\Delta_1,m(c)$ 可得下界，零端的 $m$ 取 1。积分分母用
$$
 1/u_c^2\le G_*/H,\qquad (1+r)/c^2\le h_1(1+R_*)/H.
$$
舍去 $s>10$ 的正贡献。分母倒数是两个正、递减、凸函数之积，二次求导可知其凸。在 50 个等长小段上，用 $e^{-s}$ 的质量乘该段在此权重下的均值位置的函数值，由 Jensen 得下界。如此得到的整个右侧下界记为 $L$。故
$$
 \frac{D_r}{N_rt^2}\ge d=\max\{0,L-(1+\eta_b)p^2\},\qquad
 \frac{W_r}{N_rt^2}\le w=(1+\eta_a)(p+q)^2 . \tag{8}
$$

## 3　相关强度不同的比较

$N_r$ 随 $r$ 不减。若 $r'\le r$，$r'\le R'<1$ 且 $r\ge\ell$，则
$$
 \frac{N_{r'}}{N_r}\le
 \mathcal R(R',\ell;h_1)=\min\left\{1,
 \sqrt{\frac{1-\ell^2}{1-R'^2}}
 \exp\!\left(\frac{\lambda_{R'}-\lambda_\ell}{h_1}\right)\right\}.
$$
若 $R'\ge\ell$，最小值为 1。否则指数的最大值在 $h_1$ 取得。

[区间程序](../checks/check_three_outer.py) 中的 high 函数用 $0.75\le r\le1$ 步长 $0.005$ 与 $0\le h(1+r)/(1-r)\le25/16$ 步长 $1/64$。后一范围来自 $u(r)\ge0.8$。由两个区间的端点解回 $h$，向外取到 $10^{-5}$ 的整数倍，并交 $[0,0.222]$。$r=1$ 只作上端极限。5000 个区间均满足
$$
 d>2.15,\qquad w-d<2.10 .
$$
这适用于 $x$，也适用于 $y\ge0.75$，因为 $u(y)\ge u(x)$。若 $y<0.75$，用 lowY 函数中宽 $0.005$ 的相关区间和宽 $0.006$ 的 $h$ 区间，取 $G_*=h_1(1+R_*)/(1-R_*)$。5550 个区间均有 $\mathcal R(R_*,0.75;h_1)(w-d)<2.10$。$w-d<0$ 时目标自动成立。见[输出](../results/three-outer-checks.txt)。

因此 $D_x>2.15N_xt^2$ 且 $W_y-D_y<2.10N_xt^2$。用 $W_z\le W_y$ 和 [561 式 (2)](561-three-low.md)，得到 $F<3t$。
