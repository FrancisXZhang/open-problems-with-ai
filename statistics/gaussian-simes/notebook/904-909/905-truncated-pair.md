# 905　去掉第三个坐标的限制

2026-12-15。解析证明草稿，待独立复核。沿用 [904](904-triple-trace.md) 的记号。令 $1/4\le r<1/2$，$x>y>z>0$，$E=e^{(x^2-y^2)/2}$。本篇将 904 式 (5) 的右端从带有第三项限制的二元密度化为普通二元密度。

## 1　条件概率的形状

令 $\sigma^2=1-r^2$，$\phi_\sigma(b)=\phi(b/\sigma)/\sigma$。给定 $Z_1=y,Z_2=b$，第三项条件均值为 $-r(y+b)/(1-r)$，方差为 $\eta^2=(1+r)(1-2r)/(1-r)>0$。因此
$$
 \begin{aligned}
 I(w)&=\Pr(|\eta N+rw/(1-r)|<z),\qquad N\sim N(0,1),\\
 f_y^-(s)&=p_y^-(s)I(s-y),\qquad p_y^-(s)=\phi_\sigma(s-ry),\\
 f_y^+(s)&=p_y^+(s)I(s+y),\qquad p_y^+(s)=\phi_\sigma(s+ry).
 \end{aligned}
$$
$I$ 为光滑偶函数，在非负半轴不增，且有限处严格为正。单调性由两个端点的密度差可知。特别地，$I(x+y)>0$。

记 904 式 (5) 右端为 $\mathcal B(I)$，它对函数 $I$ 是线性的。写 $f_y=f_y^-+f_y^+$。有
$$
 \begin{aligned}
 (\partial_y+\partial_s)f_y^-(s)&=-\frac{s-ry}{1+r}f_y^-(s),\\
 (\partial_y-\partial_s)f_y^+(s)&= \frac{s+ry}{1+r}f_y^+(s).
 \end{aligned}
$$
每行左边在作用到 $I$ 时两项相消。把这两式代入
$$
 \mathcal B(I)=f_y(y)-E f_y(x)-\int_y^x\partial_y f_y(s)\,ds
                           +r E^2(f_y^-(x)-f_y^+(x))
$$
再对 $\partial_s$ 积分，得到
$$
 \begin{aligned}
 \mathcal B(I)={}&2 f_y^+(y)+(1-E+rE^2)f_y^-(x)
                      -(1+E+rE^2)f_y^+(x)\\
 &+\frac1{1+r}\int_y^x[(s-ry)f_y^-(s)-(s+ry)f_y^+(s)]\,ds . \tag{1}
 \end{aligned}
$$
现在只用到 $[0,x+y]$ 上 $I$ 的函数值。

## 2　减去区间最小值

固定 $x,y$，在 (1) 中写 $I(w)=I(x+y)+J(w)$。$J\ge0$ 在 $[0,x+y]$ 成立，$J(x+y)=0$，且 $J$ 在该区间不增。常数 $I(x+y)$ 在此处仅是线性组合的系数，不再对它求导。

看 $\mathcal B(J)$。最右端的负系数点值项为零。另一个右端点值的系数
$$
             1-E+rE^2=(1-E/2)^2+(r-1/4)E^2\ge0 .
$$
积分中的正号项非负，因为 $s\ge y>ry$。负号项的绝对值至多为
$$
 \frac{J(2y)}{1+r}\int_y^\infty (s+ry)\phi_\sigma(s+ry)\,ds
       =(1-r)J(2y)p_y^+(y).
$$
所以 $\mathcal B(J)\ge (1+r)J(2y)p_y^+(y)\ge0$。这就给出
$$
           \boxed{\qquad \mathcal B(I)\ge I(x+y)\mathcal B(1).\qquad} \tag{2}
$$
右侧 $\mathcal B(1)$ 只涉及 $Z_1,Z_2$ 的普通二元分布。限定 $r\ge1/4$ 正是为了控制 (1) 的右端点；[906](906-bivariate-trace.md) 的普通二元计算允许更小的 $r$。
