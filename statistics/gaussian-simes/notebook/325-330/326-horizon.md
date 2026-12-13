# 326　任意有限共同因素下的有限门槛余量

2026-12-13。局部解析草稿，待独立复核。这里对 [316](../313-318/316-shift-maximal.md)、[323](../319-324/323-convex-mixing.md) 的有限时间事件给出新的上界，下一篇将其转回实际的检验人数。

## 1　陈述

令 $Y$ 为有限维标准高斯，$\|v_i\|\le b$，用 $u_i=v_i/b$ 及正权重 $w_i$ 构造 [325](325-terminal-slices.md) 的 $M_t,E_t,K_t$，其中 $\sum_iw_i=1$，$\sigma^2=1-b^2$。取下列任一组参数。

**甲组。** $b^2=0.60$，$a=1.95$，$h\ge19.9$，$S\ge10$，$e_t=0.02t^{-3}e^{-t^2/3}$。取 $c=10^{-8}$。

**乙组。** $b=1-\delta$，$0<\delta\le1/4$，$0<\kappa\le1/2$，$h\ge1/(1-\kappa)$，且
$$
 a^2=\frac8{3\delta}\log\frac8{\delta\kappa^2},\quad S\ge2a,\quad
 D=\left\|\sum_i w_i v_i v_i^\top\right\|_{\rm op}
 \le\kappa^2G(a)^2/a^4 .
$$
用 $r=\sigma^2/(2b^2)$，$e_t=0.04(\sigma t)^{-3}e^{-rt^2}$，取 $c=10^{-5}\kappa^2\sigma$。

两组均有
$$
 \boxed{\quad h\Pr\{\exists t\in[a,S]:M_t\ge h-e_t\}\le1-c/S^2 .\quad}\tag{1}
$$
$M_t$ 可以替换成 [320](../319-324/320-close-times.md) 中的条件过线比例 $B_t\le M_t$。注意 $S$ 必须有限。

用各组原来的 $U_t$ 和 [325 第 4 节](325-terminal-slices.md) 的 $I_i$。逐路径积分至首次过线或 $S$，过线时的修正得分至少为 $h$，如 [316 第 3 节](../313-318/316-shift-maximal.md)，可得
$$
 h\Pr(E_S)\le 1-\sum_i w_i\left(
 \int_a^S I_i(t)\,dt+\mathbb E[\mathbf1_{K_S} U_S(X_i)]\right). \tag{2}
$$
下文证明每个括号都至少为 $c/S^2$。所有 $q_t,f,B$ 都是固定第 $i$ 项后 325 中的函数。

## 2　甲组

先核对 $19.9\le h<20$。在 [313](../313-318/313-signed-score.md) 中，$h-1-0.40t^{-3}e^{-t^2/3}>18$ 仍成立，$l_t<1.01$ 不变。该篇第 4 节仅为 $h=20$ 的例子，无需使用。在 [315](../313-318/315-shift-transfer.md) 中，
$$
 1.014/19.89<0.051,\qquad
 1.014^{3/8}(2\cdot19.9)^{5/8}/19.89<0.51 .
$$
因此可沿用 [314](../313-318/314-log-slices.md) 的截面下界及 315 的平移蕴含。记
$$
 J(t)=\mathbf1_{\{t\ge5.04,\ q_t(t)\ge0.14\}},\qquad
 L_*(t)=\mathbf1_{\{t\ge5.6,\ q_t(0.34t)>0.80\}} .
$$
沿用 313 的 $d_t=d(t)$。取 325 的 $T=5.6,\lambda=1,p_0=0.20,p_1=0.80$。对 $Y_0$ 用 315 式 (2)，因 $2(1.014)/19.9<0.20$，325 式 (3) 成立。$t\ge T$ 时 $\sigma t\ge3.5$，$x_t\ge0.34t$ 且 $y_t\le t$。

在 $[a,S]$ 上，令 $B(t)$ 在 $t<T$ 时为零。我们有
$$
 I_i(t)\ge d_t(0.18J(t)-1.20L_*(t))+0.004 B(t) .\tag{3}
$$
若 $B(t)=0$，用 314 式 (1)。否则 $t\ge T$，$q_t(x_t)<0.80$，$q_t(y_t)>0.20$，故 $J=1,L_*=0$。由 314 式 (4) 及该篇第 3 节第三行，$I_i(t)\ge2.40(0.20-0.051)d_t$。取这一界的 $90\%$ 加上 325 式 (6) 的 $10\%$，即得 (3)。

按 316 第 2 节变换 $v=0.9t$，积分得
$$
 \int_a^S I_i(t)\,dt\ge
 0.024\int_a^S d_tJ(t)\,dt+0.004\int_T^S B(t)\,dt . \tag{4}
$$
由 313，终点的负下界绝对值 $n_S\le S^{-3}e^{-S^2/3}\le10^{-12}/S^2$。若 $q_S(x_S)\le0.80$，用 325 式 (7) 即得所需结果。否则 $f(S)=0.60$。令 $\ell=\sigma/(8S^2)$。

* 若 $f(T+\ell)=0$，则 (4) 第二项至少为 $0.004\cdot0.60\ell$。
* 若 $f(T+\ell)>0$，由单调性及 $T+\ell<5.7$，在 $[5.7,6]$ 上 $J=1$。所以 (4) 第一项至少为 $0.024\cdot0.30\,d(6)>3\cdot10^{-10}$。

两种情况扣除 $n_S$ 后均超过 $10^{-8}/S^2$。

## 3　乙组

现在使用 323 的 $d_t,A,p$，即
$$
 d_t=2e^{-rt^2}/(\kappa\sigma t^2),\qquad
 A=5/(\kappa\delta^2),\qquad p=1-\kappa/4 .
$$
令 $J(t)=\mathbf1_{\{q_t(t)\ge p\}}$，$L_*(t)=\mathbf1_{\{q_t(bt)>p\}}$。取 325 的 $T=a,\lambda=\kappa,p_0=1-\kappa/3,p_1=p$。因为
$$
 \frac{1+0.004\kappa}{(1-\kappa/2)h}\le1-\kappa/3 ,
$$
325 式 (3) 成立。又 $\sigma t>4$，$\delta t>\sigma$，故 $y_t\le t$。

本组相应的界为
$$
 I_i(t)\ge d_t(AJ(t)-(A+1.01)L_*(t))+0.004B(t) .\tag{5}
$$
若 $B(t)=0$，这就是 323 式 (3)。若 $L_*=1$，则 $J=1$，直接用 325 式 (6)。余下情况 $B(t)>0,L_*=0$。此时 $q_t(bt)\le p$，且
$q_t(t)-q_t(0)\ge1-\kappa/3-(1-0.9\kappa)>0.56\kappa$。因而 323 第 2 节的证明给出
$$
 I_i(t)\ge(20/(\kappa^2\delta^2)-1)\cdot0.56\kappa\,d_t\ge2A d_t .
$$
仍取此界的 $90\%$ 和 325 式 (6) 的 $10\%$，得到 (5)。

按 323 第 5 节的变量代换，(5) 第一项的积分非负。取 $\ell=\kappa\sigma/(8S^2)$。有
$$
 (a+\ell)^2-a^2\le3a\ell\le3\kappa\sigma/(32a)<\kappa\delta/4,
$$
因为 $\sigma^2\le2\delta$ 且 $\delta a^2>9$。由 323 第 3 节的起始估计，
$$
 q_{a+\ell}(x_{a+\ell})\le
 \frac{1+0.12\kappa}{(1-0.13\kappa\delta)(h-0.01\kappa)}\le1-\kappa/3 .
$$
故 $f(a+\ell)=0$。若 $q_S(x_S)>p$，由 325 式 (5)，
$$
 \int_a^S I_i(t)\,dt\ge0.004\ell\kappa/12
 >4\cdot10^{-5}\kappa^2\sigma/S^2 .
$$
否则用 325 式 (7) 的正项 $0.02\kappa/4$。

最后，323 中 $l_S-1=0.5 l_S(\sigma S)^{-3}e^{-rS^2}/(h-1)$，故 $n_S\le(\sigma S)^{-3}e^{-rS^2}/\kappa$。由 $S\ge2a$ 有
$$
 e^{-rS^2}\le(\delta\kappa^2/8)^{32/3}
 \le(\delta\kappa^2/8)^6\le10^{-5}\kappa^3\sigma^4 .
$$
其中使用 $\sigma^2\ge\delta$。所以 $n_S\le10^{-5}\kappa^2\sigma/S^2$。两种情况下均得到 (2) 所需的下界。
