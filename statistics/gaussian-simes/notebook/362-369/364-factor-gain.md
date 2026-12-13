# 364　每一行可在不同的门槛获得余量

2026-12-13。局部证明草稿，待独立复核。采用 [362](362-residual-count.md) 的模型与记号。只分析共同因素 $Y$。本篇保留 [363](363-residual-window.md) 所需要的全部 $j(K)$，因此不能直接把 [326 式 (1)](../325-330/326-horizon.md) 的余量再用一次。

## 1　共同因素及参数

令 $h\ge1,\ \varepsilon=T^{-0.16},\ h'=(1-4\varepsilon)h,\ S_*=z(U)$。本篇 $S_*$ 是正态门槛，区别于 362 的残差矩阵 $S$。用 326 的以下两套选择，比较门槛一律取 $h'$。

* 甲组取 $b^2=0.60,\ a=1.95,\ h'\ge19.9$。为统一后文记号，这组记 $\kappa=1/4$。
* 乙组取 $b=1-\delta,\ 0<\delta\le1/4,\ 0<\kappa\le1/4,\ h'\ge1/(1-\kappa)$，
$$
 a^2=\frac8{3\delta}\log\frac8{\delta\kappa^2},\qquad
 D=\|Q\|_{\mathrm{op}}/m\le\kappa^2G(a)^2/a^4 .\tag{1}
$$
若 $h'\ge1/G(a)$，可去掉 (1) 中的 $D$ 条件，见第 2 节。

要求 $S_*\ge\max(10,2a)$。用 [325 第 1 节](../325-330/325-terminal-slices.md) 的 $u_i=v_i/b$、
$X_i=\langle u_i,Y\rangle+\sqrt{1-\|u_i\|^2}N'$、$M_s,E_s,K_s$，各权重 $1/m$，边界为 $h'-e_s$。因此
$$
 K=K_{S_*},\qquad
 A(t)\le M_{z(t)}<(1-4\varepsilon)h\quad\text{在 }K\text{ 中，若 }a\le z(t)\le S_* .
$$
因为额外两份正态噪声合并后的方差为 $b^2(1-\|u_i\|^2)+\sigma^2=s_i^2$。记
$$
 g_i=m^{-1}\sum_j Q_{ij}^2,\qquad g=m^{-1}\sum_i g_i=\operatorname{tr}(Q^2)/m^2 .
$$
存在绝对常数 $c>0$。若 $g>0$ 且
$$
 S_*^2\ge\frac{128}{g}\left(a^2+\log\frac{128h}{\kappa g}\right), \tag{2}
$$
则
$$
 \boxed{\quad
 h'\Pr(K^c)+j(K)\le
 1+n_{S_*}-\frac{c\kappa^2\sigma g}{a^2+\log(128h/(\kappa g))}.
 \quad}\tag{3}
$$
去掉 (2) 或允许 $g=0$ 时，仍有删去最后减项的界。$n_{S_*}$ 是 326 中修正得分的负下界绝对值。甲组至多 $S_*^{-3}e^{-S_*^2/3}$，乙组至多 $(\sigma S_*)^{-3}e^{-\sigma^2 S_*^2/(2b^2)}/\kappa$。

## 2　较早取得的截面增量可以保留

记 $q_{i,s}(x)=\Pr(E_s\mid X_i=x)$，用 325 的逐点版本，$x_s=bs-\sigma$。沿用 326 式 (2) 的 $I_i(s)$，置 $J_i^*=\int_a^{S_*} I_i(s)\,ds$。首先 $J_i^*\ge0$。还可对每个 $i$ 另选任意 $s_i^*\in[\max(10,2a),S_*]$。若
$$
 q_{i,s_i^*}(x_{s_i^*})>p_1,\qquad
 p_1=\begin{cases}0.80&\text{甲组},\\1-\kappa/4&\text{乙组},\end{cases}
$$
则有
$$
 J_i^*\ge 10^{-8}\kappa^2\sigma/(s_i^*)^2 .\tag{4}
$$

为说明这一步，取 325 第 3 节的步长 $\ell=\lambda\sigma/(8(s_i^*)^2)$，甲组 $\lambda=1$，乙组 $\lambda=\kappa$。只在该节的起点至 $s_i^*$ 使用其增量 $B(t)$，其他位置将 $B(t)$ 设为零。在这个较短区间内，326 式 (3) 或 (5) 的逐点证明不变。区间以后直接用这两式中不带 $B(t)$ 的下界。两式中指示函数的积分比较仍在整个 $[a,S_*]$ 上进行，因为它们不依赖步长。

* 甲组由 326 式 (4) 仍保留 $0.024\int_a^{S_*}d_tJ(t)\,dt$ 以及 $0.004\int_{5.6}^{s_i^*}B(t)\,dt$。按该篇第 2 节末两种情形，后一项至少为 $0.004\cdot0.60\ell$，或前一项超过 $3\cdot10^{-10}$。两者都足以给出 (4)。
* 乙组由 326 第 3 节，指示项合计非负，且 $f(a+\ell)=0$。所以 $0.004\int_a^{s_i^*}B(t)\,dt\ge0.004\ell\kappa/12$，也给出 (4)。

若在乙组用 $h'\ge1/G(a)$ 代替 (1) 的谱限制，仅须重证 [323 第 3 节](../319-324/323-convex-mixing.md) 的初始截面界与上面的 $f(a+\ell)=0$。当 $a\le s,\ s^2\le a^2+\kappa\delta/4$ 时，由 [315 式 (2)](../313-318/315-shift-transfer.md) 的未修正比较和 $q_{i,s}$ 随 $|x|$ 不减，
$$
 q_{i,s}(bs)\le\Pr(E_s)/G(bs)
 \le 1.02 G(a)/G(bs)\le1.02 e^{-15/2}<1-\kappa/3 .
$$
用了 $a^2-b^2s^2\ge\sigma^2a^2-b^2\kappa\delta/4>15$ 和正态风险率下界。$s=a+\ell$ 也满足此条件，见 326 第 3 节。这正是 [320 第 3 节](../319-324/320-close-times.md) 的小水平处理。其余截面论证不使用 $D$。不选较早门槛、全程令 $B(t)=0$ 即给出每一行的非负性。

## 3　由行平方平均选择门槛

若 $g>0$，只对 $g_i\ge g/2$ 的行取
$$
 L_i=a^2+\log\frac{64h}{\kappa g_i},\qquad
 (s_i^*)^2=64L_i/g_i,\quad r_i=\sqrt{g_i/2},\quad
 y_i=\sqrt{a^2+2\log(32h/g_i)} .
$$
因为 $0<g_i\le1$ 及 (2)，$\max(10,2a)\le s_i^*\le S_*$，$a\le y_i\le\sqrt{2L_i}\le s_i^*$。满足 $|Q_{ij}|\ge r_i$ 的伙伴至少占 $g_i/2$，否则平均平方小于 $g_i$。

在 $X_i=x_{s_i^*}$ 的条件分布下，$\mu_j$ 为正态，均值是 $Q_{ij}x_{s_i^*}/b$，方差至多 1。这些伙伴的均值绝对值至少为
$$
 r_i s_i^*/2=\sqrt{8L_i}\ge y_i+\sqrt{2L_i}.
$$
于是每个伙伴未达到 $|\mu_j|\ge y_i$ 的条件概率至多 $e^{-L_i}/2$，退化分布亦然。按未达到的伙伴数取期望，至少半数伙伴达标的条件概率至少为 $1-e^{-L_i}$。若达标比例按总数计至少 $g_i/4$，由延长函数的凸性和 Jensen 不等式，
$$
 M_{y_i}\ge g_i/(8G(y_i))\ge4h .
$$
故 $q_{i,s_i^*}(x_{s_i^*})\ge1-e^{-L_i}>p_1$。这里的伙伴来自 $Q$，用的是给定辅助投影 $X_i$ 的分布，未把它与给定原变量 $Z_i$ 的分布混用。

对这些行应用 (4)。它们的 $g_i$ 之和除以 $m$ 至少为 $g/2$，且 $L_i\le a^2+\log(128h/(\kappa g))$。其他行用 $J_i^*\ge0$。于是全部 $J_i^*$ 的平均至少等于 (3) 的减项，可取 $c=10^{-8}/128$。

## 4　保留终点积分

按 326 式 (2)，
$$
 h'\Pr(K^c)+m^{-1}\sum_i\mathbb E[\mathbf1_K U_{S_*}(X_i)]
 \le 1-m^{-1}\sum_i J_i^* .
$$
修正得分 $U_s=l_s C_s-n_s$，且 $l_s\ge1,\ C_s\ge F_s$，这里 $F_s$ 是未延长的条件高斯尾比。给定 $Y$ 后，各 $F_{S_*}(X_i)$ 的条件期望再平均正好是 $A(U)$。所以第二项至少为 $j(K)-n_{S_*}$。这便得到 (3)。减项只使用已积分的截面增量，$j(K)$ 仍可完整地用于后段。
