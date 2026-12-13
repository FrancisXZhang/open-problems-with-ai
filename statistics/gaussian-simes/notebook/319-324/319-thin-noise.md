# 319　剩余方差趋于零时的高斯截面估计

2026-12-13。局部证明草稿，待独立复核。本篇和 [320](320-close-times.md) 将 [316](../313-318/316-shift-maximal.md) 的共同因素比较推广到任意严格小于 1 的载荷上界，代价是从较晚的门槛开始，并需控制起点。这里先证一维估计。

## 1　参数与切线延长

取
$$
 0<\delta\le1/4,\qquad b=1-\delta,\qquad \sigma^2=1-b^2,\qquad
 r=\frac{\sigma^2}{2b^2},\qquad
 a^2=\frac{8}{3\delta}\log\frac8\delta,\qquad h\ge4 .
$$
$a,\sigma$ 均取正根。于是 $a>6$，$\delta a^2>9$，$\sigma^2 a^2>16$，$\delta\le r\le7/18$。写 $G(t)=2\bar\Phi(t)$，$R(t)=2\phi(t)/G(t)$。用 [313](../313-318/313-signed-score.md) 的 $L,C_t,F_t,D_t$，具体为
$$
 L(u)=\begin{cases}\Phi(u)&u\le0,\\1/2+\phi(0)u&u>0,\end{cases}\qquad
 C_t(x)=\frac{L((bx-t)/\sigma)+L((-bx-t)/\sigma)}{G(t)} .
$$
用 $\Phi$ 代替 $L$ 给出 $F_t$，$X$ 为标准正态，$D_t=\mathbb E C_t(X)-1\ge0$。在 $t\ge a$ 取
$$
 f_t=(\sigma t)^{-3} e^{-rt^2},\quad
 e_t=0.04 f_t,\quad
 l_t=\frac{h-1}{h-1-0.5 f_t},\quad
 U_t(x)=1+l_t(C_t(x)-1-D_t),\quad
 d_t=\frac{e^{-rt^2}}{\sigma t^2}.
$$
则 $\mathbb E U_t(X)=1$。写 $k_t=-\dot l_t/l_t$，点表示对 $t$ 求导。以下三条界将代替 313 式 (1)。
$$
 0\le D_t\le0.40 f_t,\qquad
 1\le l_t\le1.01,\qquad
 0\le-\dot D_t+k_t(1+D_t)\le d_t .\tag{1}
$$

为核对参数，令 $v=(t+\sigma y)/b$。从 313 的积分式
$$
 D_t=\int_0^\infty(\phi(0)-\phi(y))G(v)/G(t)\,dy
$$
出发，用 $G(v)/G(t)\le e^{-rt^2-\sigma ty/b^2}$ 及
$0\le R(v)/b-R(t)\le 2rt+\sigma y/b^2+1/t$。把 $\phi(0)-\phi(y)$ 换成上界 $\phi(0)y^2/2$ 后积分，得到
$$
 D_t\le \phi(0)b^6 f_t,\qquad
 -\dot D_t\le\phi(0)b^6 f_t(2rt+4/t).
$$
由 $f_t<0.01$ 可知 $D_t<0.004$，且
$$
 \frac{-\dot D_t}{d_t}\le0.4\left(b^4+\frac{4b^6}{\sigma^2 t^2}\right)\le0.5,\qquad
 \frac{k_t(1+D_t)}{d_t}\le
 \frac{0.5(1.004)}{2.99}\left(\frac{16}{9}+\frac3{16}\right)<0.34 .
$$
这给出 (1)，也给出 $k_t<R(t)$，因 $d_t\le1/(4t)$。对任意概率平均 $\mathcal A$，由定义
$$
 \mathcal A C_t\ge h-e_t
 \quad\Longrightarrow\quad
 \mathcal A U_t\ge h+l_t(0.5 f_t-D_t-e_t)\ge h+e_t .
 \tag{2}
$$
全域还有 $U_t\ge-l_t(D_t+0.5 f_t/(h-1))$，右端随 $t\to\infty$ 趋零。

## 2　从 $(2b-1)t$ 到 $t$ 的尾积分

令 $x=(2b-1)t$，$y=bt$，故 $1\le x<y<t$。记
$$
 H_t(z)=l_t^{-1}\mathbb E[\dot U_t(X)\mathbf1_{\{|X|\ge z\}}],\qquad
 H_t^0(z)=\mathbb E[\dot F_t(X)\mathbf1_{\{|X|\ge z\}}].
$$
[313 式 (3)、(4)](../313-318/313-signed-score.md) 的证明只用中心区间 $C_t=F_t$、均值和 (1)。因此在 $0\le z\le t$ 有 $H_t(z)\ge H_t^0(z)-d_t$，且 $H_t^0(z)\ge0$。

若 $x\le z\le t$，下界可加强为
$$
 H_t^0(z)\ge P_t:=\frac{0.14}{\sigma}\exp\left(-\frac{\delta^2t^2}{2\sigma^2}\right). \tag{3}
$$
具体地，313 第 2 节取 $v=t+u/t$，对密度 $2e^{-2u}$ 用 Jensen 不等式，保留当前的 $b,\sigma$，所得下界为
$$
 \frac{b\phi(0)}{2\sigma}(1-e^{-2btx/\sigma^2})
 \exp\left\{-\frac{(bt-x)^2}{2\sigma^2}
 +1-\frac12\left(\frac{1-bx/t}{\sigma^2}+\frac1{t^2}\right)
 -\frac1{4\sigma^2 t^2}\right\}.
$$
这里 $bt-x=\delta t$，$(1-bx/t)/\sigma^2=(3-2\delta)/(2-\delta)\le3/2$。其余指数项合计为正，前因子至少 $0.14/\sigma$。又有
$$
 r-\frac{\delta^2}{2\sigma^2}
 =\frac{(3-2\delta)\delta}{2(1-\delta)^2(2-\delta)}
 \ge\frac34\delta .
$$
于是
$$
 0.40\delta\frac{P_t}{d_t}
 \ge0.056\,\delta t^2 e^{3\delta t^2/4}
 \ge0.056\cdot9\cdot64/\delta^2>32/\delta^2 .\tag{4}
$$
特别地 $H_t(t)>0$。用 313 第 3 节的导数符号论证，$H_t(z)\ge0$ 对所有 $z>t$ 成立。该论证对 $0<b<1$ 只需 $k_t<R(t)$。同节的未修正积分比较也适用，因 $\dot D_t\le0$。

## 3　带有两项指示的下界

设 $q$ 为偶函数，值在 $[0,1]$，在正半轴不减，$1-q$ 对数凹且 $\mathbb E q(X)\le0.26$。记 $A=5/\delta^2$。则
$$
 \boxed{\quad
 \mathbb E[\dot U_t(X)q(X)]
 \ge d_t\left[A\mathbf1_{\{q(t)\ge0.47\}}-
 (A+1.01)\mathbf1_{\{q(bt)>0.80\}}\right].\quad} \tag{5}
$$

用 [314 第 1、2 节](../313-318/314-log-slices.md) 的 Stieltjes 积分，包括对不连续端点的处理。无论 $q(y)$ 多大，总有下界 $-1.01d_t$。当 $q(y)\le0.80$ 时，314 式 (3) 的增量系数至少为
$$
 \frac{0.2^{x/y}-0.2}{0.8}
 \ge\frac{\log 5}{4}(1-x/y)\ge0.40\delta .
$$
因此由 (3)、(4)，积分至少为
$$
 l_t(0.40\delta P_t-d_t)(q(t)-q(0))\ge0 .
$$
若又有 $q(t)\ge0.47$，则 $q(0)\le0.26$，而 $(32/\delta^2-1)\cdot0.21>5/\delta^2$。得 (5)。这里允许 $A$ 随 $\delta$ 变大，用来补偿 [320](320-close-times.md) 中两个门槛之间的间距缩小。
