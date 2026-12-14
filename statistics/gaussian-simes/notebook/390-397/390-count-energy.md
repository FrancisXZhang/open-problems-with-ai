# 390　所有门槛上的高斯梯度积分

2026-12-14。解析推导，待独立复核。这里允许任意相关矩阵和正权重。后面用此估计控制平滑误差，最终的 Simes 上界仍有条件。

## 1　不含维数的估计

令 $Y$ 为有限维标准高斯，$Z_i=\langle a_i,Y\rangle$，$\|a_i\|=1$，$w_i>0$，$\sum_i w_i=\omega\le1$。令
$$
 G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad R(x)=T'(x),\quad
 z(t)=T^{-1}(t),\quad A(t)=R(z(t))^2 \qquad(x,t\ge0).
$$
记 $W_i=T(|Z_i|)$，梯度对 $Y$ 取。定义计数和另一个连续函数
$$
 H_t=e^t\sum_iw_i\mathbf1_{\{W_i\ge t\}},\qquad
 Q_t=e^t\int_t^\infty e^{-s}H_s\,\frac{ds}{A(s)}
 =e^t\sum_i w_i\int_{z(t)}^{|Z_i|\vee z(t)}\frac{dv}{R(v)} .
$$
对每个 $h>0$，有
$$
 \boxed{\quad
 \int_0^\infty A(t)\,\mathbb E\left[
 \frac{\|\nabla Q_t\|^2}{h(1+H_t/h)^{3/2}}\right]dt\le 10\omega .
 \quad}\tag{1}
$$
这是一条对整个半轴的界。单独用下文 (2) 的梯度上界再积分，得不到它。

## 2　高斯分部积分

由 $R'=R(R-x)$，有 $A'=2R'(z)$。正态变量给定大于 $x$ 时的均值为 $R(x)$，方差为 $1+xR(x)-R(x)^2$，所以 $0\le A'\le2$，$A(0)=2/\pi$。特别地 $A(t)\le2(1+t)$。从上面的积分直接得，几乎处处
$$
 \sqrt{A(t)}\,\|\nabla Q_t\|\le H_t,\qquad
 \partial_t Q_t=Q_t-H_t/A(t).\tag{2}
$$
对任意光滑有界、导数有界的 $f$，在 $t>0$ 有
$$
 \partial_t\mathbb E[f H_t]=\mathbb E\langle\nabla f,\nabla Q_t\rangle .\tag{3}
$$
只需检查一个单位投影，先积掉正交补，余下的函数写作 $u(x)$。右侧的正半轴部分除以 $e^t$ 为
$$
 \int_{z(t)}^\infty u'(x)\,\frac{\phi(x)}{R(x)}\,dx
 =-u(z(t))\bar\Phi(z(t))+\int_{z(t)}^\infty u(x)\phi(x)\,dx.
$$
这正是左侧的正半轴部分除以 $e^t$，因为 $\phi(z)z'(t)=\bar\Phi(z)$。负半轴将 $u(x)$ 换成 $u(-x)$。特别要保留积分下端的负号。

## 3　先平滑再对时间求导

用独立标准高斯 $Y'$ 定义
$$
 P_b f(y)=\mathbb E f(by+\sqrt{1-b^2}Y'),\qquad 0<b<1 .
$$
本节 $b$ 固定，写 $U=P_bH_t,\ V=P_bQ_t,\ L=\|\nabla V\|^2$。由两份标准高斯的交换性和 $\nabla P_b f=bP_b\nabla f$，(3) 给出
$$
 \mathbb E[f\partial_t U]=\mathbb E\langle\nabla f,\nabla V\rangle .
$$
确实将 $P_b f$ 代入 (3) 再交换积分即可。还得到
$$
 \partial_t U\le U,\qquad A L\le U^2,\qquad
 \nabla U=A(\nabla V-\partial_t\nabla V).\tag{4}
$$
第一条由 $e^{-t}U$ 不增，后两条由 (2)。固定 $b$ 和正的有限闭时间区间，$U$ 是正态尾函数的有限和，其时间导数和空间一阶导数有界。$Q_t$ 至多线性增长，(2) 可先在时间上积分再卷积，得到对 $V$ 的逐点时间导数，继而取空间梯度。因此以下等式可在这样的区间内使用。

取
$$
 \Psi(x)=2x-4h(\sqrt{1+x/h}-1),\qquad
 w(x)=\Psi''(x)=h^{-1}(1+x/h)^{-3/2},\qquad x\ge0 .
$$
有 $0\le\Psi(x)\le2x,\ x^2 w(x)\le x$。在每个时刻固定测试函数 $f=\Psi'(U)$，由 (4)
$$
 \frac{d}{dt}\mathbb E\Psi(U)
 = A\mathbb E\big[w(U)(L-\tfrac12\partial_t L)\big].
$$
将右侧的时间导数移到左侧，得
$$
 \frac{d}{dt}\mathbb E\left[\Psi(U)+\tfrac12 A w(U)L\right]
 =\mathbb E\left[\left(Aw(U)+\tfrac12\partial_t(Aw(U))\right)L\right]
 \ \ge\ \tfrac14 A\mathbb E[w(U)L] .\tag{5}
$$
不等式用 $A'\ge0$ 和 $\partial_t w(U)=-3w(U)\partial_t U/(2(h+U))\ge-3w(U)/2$。左侧被求导的期望位于 $[0,5\omega/2]$，因为 $AL\le U^2$ 且 $\mathbb E U=\omega$。在任意正的有限闭区间积分，共同上界即 $10\omega$。

对每个固定 $t>0$，除有限多个零概率超平面以外，$H_t$ 和 $\nabla Q_t$ 连续且有界。让 $b\uparrow1$，$U\to H_t$ 且 $\nabla V\to\nabla Q_t$ 几乎处处。Fatou 引理和区间扩大给出 (1)。这里没有对原始跳跃计数直接用链式法则。
