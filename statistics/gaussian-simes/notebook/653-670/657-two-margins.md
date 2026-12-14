# 657　两处最小余量的联合估计

2026-12-14。解析证明草稿，待独立复核。为同时增加两个或多个实际检验，先研究 [653](653-weighted-time.md) 中同一条路径上两处最小余量。给定 $0<p\le q\le1$ 和确定的 $\nu$，在 $D$ 上记 $a=m(p)$、$b=m(q)$。令
$$
 U(a,b)=\frac{\sqrt{b-a}}{b\sqrt a}\qquad(0<a\le b).
$$
于是 $U(a,a)=0$。沿用 [654](654-conditional-boundary.md) 的 $B,I_p,d$，有绝对常数 $C$ 使
$$
 \boxed{\quad
 \mathbb E[\mathbf1_D U(m(p),m(q))]
 \le \frac{C e^{-B^2/4}}{\sqrt{pq}} .
 \quad} \tag{1}
$$
这里不需要 $q-p$ 有正下界。

## 1　为何需要这个组合

记 $\lambda(s)=1/(\sqrt{2\pi}\,s^{3/2})$，$s>0$。直接积分可得
$$
 \int_a^b\lambda(s)\int_{b-s}^\infty\lambda(v)\,dv\,ds
 =\frac2\pi U(a,b). \tag{2}
$$
当 $a=b$ 时左边按零解释。这类积分出现于前一项的新增质量尚未达到后一处门槛、两项合计却达到该门槛的情形。只用 $U(a,b)\le1/\sqrt{ab}$ 会丢失 $a=b$ 处的抵消，甚至可能产生不可积上界。

## 2　证明 (1)

当 $B=\infty$ 时 $d=0$，以下设 $B<\infty$。由 [654 第 1 节](654-conditional-boundary.md) 的负矩估计，结合 $d\le e^{-B^2/2}$，
$$
 \mathbb E[\mathbf1_D m(q)^{-1/2}]
 \le C e^{-3B^2/8}/\sqrt q .
$$
在 $a\ge p/2$ 的部分用 $U(a,b)\le\sqrt{2/p}\,b^{-1/2}$ 即可。余下只计 $a<p/2$、$a<b$。此时 $\tau(p)<q$，且 $V(\tau(p))=\tau(p)-a\ge p/2$。

和 [653 第 2 节](653-weighted-time.md) 一样，乘以 $\int_{(0,\tau(p)]}dV(r)/V(\tau(p))$，应用该篇式 (1)。右侧为在原通过路径上加一个跳跃 $v$ 于 $r$。只有 $r<q$ 才可能计入。给定 $r$ 写 $z=m(p\vee r)$、$t=\tau(p\vee r)$，皆在加跳以前计算。凡计入者，加跳后的两个最小值变为
$$
 z-v,\qquad m(q)-v=z-v+\Delta,\qquad \Delta=m(q)-z>0 .
$$
这里加跳后第一个最小值的最后实现点至少为 $r$，所以它必为 $t$。两最小值之差 $\Delta$ 不随 $v$ 改变。分母变为 $t-(z-v)\ge(p\vee r)/2$，因为只计 $z-v<p/2$。

除分母使用此下界外，将 $v$ 的范围放大到 $(0,z)$。对 $\Delta>0$，
$$
 \int_0^z\frac{U(z-v,z-v+\Delta)}{\sqrt v}\,dv
 =\int_0^z\frac{\sqrt\Delta\,dv}{(z-v+\Delta)\sqrt{(z-v)v}}
 =\frac{\pi}{\sqrt{z+\Delta}} .
$$
最后一步用 $z-v=z\sin^2\theta$ 再令 $u=\tan\theta$。$\Delta=0$ 时原贡献为零。因此余下部分至多为
$$
 C I_p\,\mathbb E[\mathbf1_D m(q)^{-1/2}]
 \le C'\frac{B e^{-3B^2/8}}{\sqrt{pq}} .
$$
因 $B e^{-B^2/8}$ 有界即得 (1)。

## 3　对联合高斯试探项取平均

设试探项 $P_1,P_2$ 是边际标准联合高斯的双侧 p 值，可与公共正态及原表相关，但与辅助运动独立。若两正态的绝对相关为 1，则 $P_1=P_2$，(2) 逐路径为零。否则记绝对相关为 $\rho<1$，则
$$
 \mathbb E(P_1P_2)^{-1/2}<\infty .
$$
事实上 $G(|z|)\ge 2\phi(|z|+1)\ge c_\epsilon e^{-(1+\epsilon)z^2/2}$。协方差矩阵的最大特征值为 $1+\rho$，选 $(1+\epsilon)(1+\rho)<2$，对两独立正态坐标直接积分即可。于是 (1) 足以控制 (2) 的期望。

若各试探项和原方向之间分别都满足 [655 第 1 节](655-gaussian-boundary.md) 的同一组正参数 $\theta,\gamma$，可用更强的统一界
$$
 \mathbb E\frac{e^{-B^2/4}}{\sqrt{P_1P_2}}
 \le \prod_{i=1,2}\left(\mathbb E\frac{e^{-B^2/4}}{P_i}\right)^{1/2}
 \le C_{A,\theta,\gamma}.
$$
此时 (2) 的期望上界甚至不依赖两试探项之间的相关。由 [641 式 (1)](../636-649/641-explicit-score.md) 及 [650 式 (4)](../650-652/650-one-point-increment.md)，在全局斜率最小元的支撑上确实有这样的共同参数。
