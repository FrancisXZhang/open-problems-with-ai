# 313　允许中心取负值的条件尾概率比较

2026-12-13。证明草稿，待独立复核。[316](316-shift-maximal.md) 的目标是在任意维共同因素下控制条件过线比例。这里先处理一个投影。取 $b^2=3/5$ 后，[305](../305-309/305-tangent.md) 用中心最小值抵消切线延长误差的论证不再适用。下面允许比较函数在中心取负，最后把未过线者的负下界送到零。

## 1　函数及常数

记 $\phi$ 为标准正态密度，$\phi_0=\phi(0)$，$G(t)=2\bar\Phi(t)$，$R(t)=2\phi(t)/G(t)$。取
$$
 b=\sqrt{3/5},\quad \sigma=\sqrt{2/5},\quad a=1.95,\quad h\ge20,\quad t\ge a .
$$
沿用 305 的切线延长
$$
 L(v)=\begin{cases}\Phi(v)&v\le0,\\1/2+\phi_0 v&v>0,\end{cases}
 \qquad
 C_t(x)=\frac{L((bx-t)/\sigma)+L((-bx-t)/\sigma)}{G(t)}.
$$
用 $\Phi$ 代替 $L$ 得 $F_t(x)$。对独立标准正态 $X,N$，有 $F_t(x)=\Pr(|bx+\sigma N|\ge t)/G(t)$，故 $\mathbb E F_t(X)=1$。$C_t$ 非负偶凸且 $C_t\ge F_t$。令
$$
 D_t=\mathbb E C_t(X)-1,\quad f(t)=t^{-3}e^{-t^2/3},\quad
 \delta_t=0.40 f(t),\quad e_t=0.02 f(t),
$$

$$
 l_t=\frac{h-1}{h-1-\delta_t},\qquad
 U_t(x)=1+l_t(C_t(x)-1-D_t),\qquad k_t=-l'_t/l_t .
$$
$\mathbb E U_t(X)=1$。以下用点表示关于 $t$ 求导。记
$$
 d(t)=c(t)t^{-2}e^{-t^2/3},\quad
 c(t)=\begin{cases}0.62&t<4,\\0.30&t\ge4.\end{cases}
$$
需要以下界
$$
 0\le D_t\le0.35 f(t)<0.014,\quad 1\le l_t<1.01,\quad
 0\le-\dot D_t+k_t(1+D_t)\le d(t). \tag{1}
$$
先证这些界。设 $u=(t+\sigma y)/b$。由延长部分的积分表达
$$
 D_t=\int_0^\infty (\phi_0-\phi(y))\,\frac{G(u)}{G(t)}\,dy .
$$
因 $R$ 递增，$\dot D_t\le0$。用 $z<R(z)<z+1/z$，得
$$
 \frac{G(u)}{G(t)}\le e^{-t^2/3-\sigma ty/b^2},
 \qquad
 \frac{G(u)}{G(t)}\le b(1+t^{-2})e^{-t^2/3-\sigma ty/b^2}.
$$
第一式积分风险率的下界，第二式对分子和分母分别用 Mills 界。用 $\phi_0-\phi(y)\le\phi_0 y^2/2$ 积分，得 $D_t\le\phi_0 b^6 f(t)/\sigma^3$。由 305 式 (3) 的超出量论证，在比较 $G(t/b)$ 与 $G(t/\sigma)$ 之前保留 $G(t/b)$，得到
$$
 -\dot D_t\le\frac{\phi_0 b^4}{\sigma^3 t^2}\frac{G(t/b)}{G(t)}
 \le0.57 t^{-2}e^{-t^2/3}.
$$
具体地，求导时忽略分母项，分子的导数绝对值至多为 $\phi_0 b^2\mathbb E(|X|-t/b)_+^2/(2\sigma^3)$。给定 $|X|\ge t/b$ 后的超出量尾概率至多为 $e^{-ty/b}$，即得上式。

另用 $R(u)/b-R(t)\le(2/3)t+\sigma y/b^2+1/t$ 和第二个尾比界，得到
$$
 -\dot D_t\le
 \frac{\phi_0 b^7}{\sigma^3}(1+t^{-2})(2/3+4t^{-2})t^{-2}e^{-t^2/3}.
$$
这里额外的 $3/t$ 来自 $y^3$ 与 $y^2$ 对指数因子的积分比。又
$$
 0<k_t=\frac{-\dot\delta_t}{h-1-\delta_t}
 \le\frac{0.40}{18}(2/3+3t^{-2})t^{-2}e^{-t^2/3}<R(t).
$$
在 $t<4$ 用第一个导数界，$t\ge4$ 用第二个，即得 (1)。所有求导在紧的正参数区间可用可积控制，$C_t$ 及其一阶导数至多线性增长。

对自变量取任意概率平均 $\mathcal A$，立即得到
$$
 \mathcal A C_t\ge h-e_t\quad\Longrightarrow\quad
 \mathcal A U_t\ge h+l_t(\delta_t-D_t-e_t)\ge h+e_t . \tag{2}
$$
全域下界 $U_t(x)\ge-l_t(D_t+\delta_t/(h-1))$ 随 $t\to\infty$ 趋零。

## 2　中心区间与尾积分

对 $z\ge0$，令
$$
 H_t(z)=l_t^{-1}\mathbb E[\dot U_t(X)\mathbf1_{\{|X|\ge z\}}],\quad
 H_t^0(z)=\mathbb E[\dot F_t(X)\mathbf1_{\{|X|\ge z\}}] .
$$
两者在 $z=0$ 均为零。若 $0\le z\le t$，在中心区间内 $C_t=F_t$ 且导数相同。用中心积分的负值及 (1) 可得
$$
 H_t(z)\ge H_t^0(z)-d(t). \tag{3}
$$
具体地，额外两项为 $\dot D_t\Pr(|X|\le z)$ 及 $k_t\mathbb E[(C_t-1-D_t)\mathbf1_{\{|X|\le z\}}]$。

对 $v\ge0$ 写 $P_z(v)=\Pr(|bv+\sigma N|\ge z)$。交换两个相关标准正态的条件次序，
$$
 H_t^0(z)=\frac{d}{dt}\frac{\int_t^\infty 2\phi(v)P_z(v)\,dv}{G(t)}
 =R(t)\int_t^\infty \frac{G(v)}{G(t)}\frac b\sigma
 [\phi((z-bv)/\sigma)-\phi((z+bv)/\sigma)]\,dv\ge0 . \tag{4}
$$

若 $1\le x\le z\le t$ 且 $x/t\le2b-1$，则 $|bv-z|\le bv-x$。两密度之差至少为 $\phi((bv-x)/\sigma)(1-e^{-2ba/\sigma^2})$。令 $v=t+u/t$，则
$$
 G(v)/G(t)\ge(t/v)e^{-(v^2-t^2)/2},\qquad t/v\ge e^{-u/t^2}.
$$
代入 (4)，用 $R(t)/t\ge1$，去掉因子 $\phi_0(b/\sigma)(1-e^{-2ba/\sigma^2})e^{-(bt-x)^2/(2\sigma^2)}$ 后余下积分的下界为
$$
 \int_0^\infty\exp\{-[(1-bx/t)/\sigma^2+t^{-2}]u-u^2/(2\sigma^2 t^2)\}\,du .
$$
按密度 $2e^{-2u}$ 改写，取指数函数的 Jensen 下界。该密度下 $u,u^2$ 的均值均为 $1/2$。用 $0.774<b<0.775$，得到
$$
 H_t^0(z)\ge P(t,x):=0.24\exp\left\{-1.25(0.775t-x)^2-0.25+
 0.9675x/t-1.125/t^2\right\}. \tag{5}
$$

## 3　尾部符号与未修正的单调性

若 $H_t(t)>0$，则 $H_t(z)\ge0$ 对所有 $z\ge t$ 成立。理由是 $\dot U_t(x)$ 在 $x>0$ 上至多先减后增。确实，$\partial_x\dot U_t$ 的符号等于 $\partial_t\log(\partial_x C_t)-k_t$ 的符号。[305 第 3 节](../305-309/305-tangent.md) 的两条导数恒等式对本篇的 $b$ 同样成立。在 $0<bx<t$，对数导数为
$$
 R(t)-t/\sigma^2+(bx/\sigma^2)\coth(tbx/\sigma^2),
$$
随 $x$ 递增。在 $bx\ge t$，它大于 $R(t)>k_t$。又 $\dot U_t$ 在无穷远为正，且总积分为零。因而 $H_t$ 从零出发，至多先降、再升、最后降至零。一旦为正便不能再为负。

后文还用到 $C_t$ 本身的性质。$\dot C_t(0)<0$，同样的导数分析取 $k_t=0$ 得 $\dot C_t$ 在正半轴仅从负变正。其总积分 $\dot D_t\le0$。故对任意有界非负、偶且在正半轴不增的乘子 $m$，
$$
 t\longmapsto\mathbb E[m(X)C_t(X)]\quad\text{不增}. \tag{6}
$$
这个结论对方差不超过 1 的中心正态也成立。正方差时把相对于标准正态的密度比纳入乘子，零方差时直接用 $C_t(0)$ 递减。

## 4　中心处逐时比较确实失效

取 $h=20,t=5.6$，记 $p=F_t(0)=G(t/\sigma)/G(t)$。[区间核对](../results/shift-checks.txt)给出 $p<\delta_t/19$ 及
$$
 k_t(1-p)>(t/\sigma^2+1/t)p .
$$
于是 $U_t(0)<0$。又 $-\dot p=(R(t/\sigma)/\sigma-R(t))p\le(t/\sigma^2+1/t)p$，故
$$
 \dot U_t(0)=l_t[\dot p-\dot D_t+k_t(1+D_t-p)]>0 .
$$
由连续性，在某些很小的中心区间上，$U_t$ 的高斯积分在该时刻严格增加。[314](314-log-slices.md) 至 [316](316-shift-maximal.md) 只需对实际未过线集合做积分，并将不同时刻的贡献合并。
