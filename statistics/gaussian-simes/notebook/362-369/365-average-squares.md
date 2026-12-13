# 365　一个平均平方条件，允许某些行完全独立

2026-12-13。局部解析证明草稿，待独立复核。下述区间允许显著性水平任意接近零，最小维数没有数值化。一般双侧高斯 Simes 猜想仍未解决。

## 1　直接用原矩阵表述的特例

设 $Z\sim N_m(0,R)$，其中 $R$ 为半正定相关阵，$p_i=2\bar\Phi(|Z_i|)$，记
$$
 F_R(\alpha)=\Pr\{\exists k:\ p_{(k)}\le k\alpha/m\},\quad
 T=\log m,\quad v=m^{-2}\sum_{i\ne j} R_{ij}^2,\quad D_R=\|R\|_{\rm op}/m .
$$
对所有充分大的 $m$，有
$$
 \boxed{\quad R\succeq0.40I,\qquad v\ge T^{-1/10}
 \quad\Longrightarrow\quad F_R(\alpha)<\alpha\quad(0<\alpha\le0.05).\quad} \tag{1}
$$
在 $\exp(-T^{0.055})\le\alpha\le0.05$ 上，有绝对常数 $c>0$ 使
$$
 \frac{F_R(\alpha)}{\alpha}\le 1-\frac{c\,v}{1+\log(1/(\alpha v))}. \tag{2}
$$
条件 $R\succeq0.40I$ 等价于可以写成 $Z=Y+\sqrt{0.40}\,E$，其中 $Y$ 为中心高斯向量，$E\sim N_m(0,I)$ 与 $Y$ 独立。这一条件强于仅要求非对角相关绝对值至多 $0.60$。第 2 节还允许奇异阵。

固定任意 $0<\xi<1$，把 $0.40$ 换成 $\xi$，则 (1)、(2) 对某个只依赖 $\xi$ 的正水平上限仍成立。如果另有 $D_R\le d_{\xi,\alpha_*}$，其中 $d_{\xi,\alpha_*}>0$ 足够小，则可取任意预先固定的上限 $0<\alpha_*<1$。这两种情形中 $c$ 可依赖固定参数。

## 2　容许相关残差的版本

采用 [362](362-residual-count.md) 的分解 $R=Q+B$，包括该篇的例外对条件 (1)，$C$ 任意固定。始终要求 $v\ge T^{-1/10}$。以下情形对充分大的 $m$ 各有 $F_R(\alpha)<\alpha$，区间内同时成立。

| 参数 | 水平范围 |
| --- | --- |
| 甲　$b^2=0.60$ | $0<\alpha\le0.05$ |
| 乙　固定 $3/4\le b<1$，在 [364](364-factor-gain.md) 乙组取 $\kappa=1/4$ 计算 $a$ | $0<\alpha\le G(a)/2$ |
| 丙　固定 $3/4\le b<1,\ 0<\alpha_*<1$，$D_R\le d_{b,\alpha_*}$ 充分小 | $0<\alpha\le\alpha_*$ |
| 丁　$\ell=\log T,\ b=1-1/\sqrt\ell$，固定 $s>0,\ D_R\le T^{-s}$ | $0<\alpha\le1-2/\ell$ |

前面三行在 $\alpha\ge\exp(-T^{0.055})$ 时有 (2)，常数只需依赖各自固定的比较参数。丁行可同时允许共同因素方差逼近 1 及水平上限逼近 1。由于 $v\le D_R$，丁行有实际内容时须 $s\le1/10$。

第 1 节取 $B=0.40 I$ 或 $B=\xi I$。后一种可取 $b=\max(3/4,\sqrt{1-\xi})$。这两种情况下都没有例外对。

## 3　原矩阵和共同因素的比较

用 $g=\operatorname{tr}(Q^2)/m^2$。由 362 的例外对条件，例外对比例至多 $T^{-6}$，其余非对角项有 $|B_{ij}|\le C/T$。故
$$
 \operatorname{tr}(B^2)/m^2\le 1/m+C^2/T^2+T^{-6}.
$$
Frobenius 范数三角不等式与 $v\ge T^{-1/10}$ 给出
$$
 \sqrt g=\sqrt{v+1/m}+O_C(T^{-1}),\quad
 v/2\le g\le2v,\quad D=\|Q\|_{\rm op}/m\le D_R,\quad D_R^2\le v+1/m .\tag{3}
$$
这些估计对充分大 $m$ 一致成立。

## 4　从中间水平到上限

先取 $h=1/\alpha\le\exp(T^{0.055})$。令 $\varepsilon=T^{-0.16},\ h'=(1-4\varepsilon)h$，用 364 的两组参数。

* 甲用 364 甲组，最终 $h'\ge19.9$。乙用该篇乙组，最终 $h'\ge1/G(a)$。这两种情形都有 $hG(a)>1$，故 $z(t)<a$ 时 $H(t)\le e^t<h$。
* 丙取 $\kappa=(1-\alpha_*)/4$。丁取 $\kappa=1/\ell$。两种情况下 $\alpha\le1-2\kappa$，$4\varepsilon\le\kappa$，故 $h'\ge1/(1-\kappa)$。丙把 $d_{b,\alpha_*}$ 取到不超过 $\kappa^2G(a)^2/a^4$。丁有 $a^2=O(\sqrt\ell\log\ell)=o(\ell)$，故 $\kappa^2G(a)^2/a^4=T^{-o(1)}$，也满足 364 式 (1)。丁组 $\sigma^{-2}=O(\sqrt\ell)$，满足 362 的假设。

因为 $S_*^2=z(U)^2\ge U=T^{0.165}$，而
$$
 \frac{128}{g}\{a^2+\log(128h/(\kappa g))\}=O(T^{0.155}),
$$
364 式 (2) 一致成立。$n_{S_*}$ 小于每个固定的 $T$ 的负幂。记该篇式 (3) 的减项为
$$
 \Gamma=\frac{c_0\kappa^2\sigma g}{a^2+\log(128h/(\kappa g))},\qquad c_0=10^{-8}/128 .
$$
则 $\Gamma\ge T^{-0.155-o(1)}$，所以 $\varepsilon=o(\Gamma)$。在甲乙丙三行，另有 $\Gamma\ge c_1 v/(1+\log(h/v))$。

令 $K$ 为 364 的凸集。按 [363 式 (1)](363-residual-window.md) 及起点前移结论，取 $u_0=-\log G(a)$，有
$$
 h\Pr(K,\exists t\ge u_0:H(t)\ge h)\le j(K)+O(\varepsilon).
$$
在 $K^c$ 上，364 式 (3) 先给 $h\Pr(K^c)=O(1)$，进而
$$
 h\Pr(K^c)+j(K)\le1-\Gamma+O(\varepsilon).
$$
因此只须控制 $t<u_0$。由于实际 $H$ 过线恰与某个排名过线等价，这便覆盖所有排名，包括并列的 p 值。

丙、丁若 $hG(a)\le1$，按 [327 第 5 节](../325-330/327-raw-spectrum.md) 对原矩阵的指数矩估计，早期概率乘以 $h$ 至多为
$$
 \frac{2h}{\kappa}\exp\left(-\frac{\kappa^2 hG(a)}{2D_R}\right) .\tag{4}
$$
这里要求指数的绝对值至少 1，丁最终满足，丙可再减小 $d_{b,\alpha_*}$。具体地，从计数比例 $hG(a)$ 起按公比 $1+\kappa$ 分段，条件 $\alpha(1+\kappa)\le1-\kappa$ 给每段指数下界。首段后每段至少乘 $1+\kappa$，几何求和给 (4)。丁中 $h\le1/G(a)=T^{o(1)}$，故 (4) 比 $\Gamma$ 小任意固定幂次。丙中 $h$ 有固定上界，由 (3)，
$$
 \Gamma\ge c_2\, D_R^2/(1+\log(1/D_R)).
$$
因 $e^{-c_3/D_R}=o(D_R^2/(1+\log(1/D_R)))$，可选一个固定的 $d_{b,\alpha_*}>0$ 使 (4) 至多为 $\Gamma/4$。这说明即使 $D_R$ 保持在某个小正常数处也可吸收早期误差。若 $hG(a)>1$，这段为空。

合并可得 $hF_R(\alpha)\le1-\Gamma/2$。第 1 节及表中的中间水平结论随之成立。这里 $m$ 起点涉及很小的常数和很接近的指数，没有给出实用的样本量建议。

## 5　所有更小的正水平

这一段另用 [206 式 (1)](../182-216/206-row-scales.md)。实际上只需原矩阵有足够多介于两个门槛之间的相关对。设
$$
 h>\exp(T^{0.055}),\qquad x=G^{-1}(1/h),\qquad r=\tfrac12 T^{-0.05}.
$$
有 $x^2\sim2\log h$。由 $v\ge T^{-1/10}$，删去 $|R_{ij}|<r$ 的项，损失的平方平均至多 $r^2$。再删例外对，损失至多 $T^{-6}$。余下非对角对的比例至少为 $T^{-1/10}/2$，且
$$
 r\le|R_{ij}|\le b^2+C/T\le1-\sigma^2/2.
$$
因此对这些项 $\sqrt{1-R_{ij}^2}\ge\sigma/\sqrt2$。206 中每个 $L_i\le1+\log h+T$，因为至少有自身的质量 $1/m$。故有绝对常数 $C_4,c_4>0$ 满足
$$
 hF_R(\alpha)\le1+
 C_4 h^{-1}(1+T+\log h)^7
 -c_4 T^{-1/10}\sigma x^{-75}
 \exp\left(-\frac{1-r}{1+r}\frac{x^2}2\right).
$$
用 $x^2\le2\log h$，正误差与减项的比值至多
$$
 C_5 T^{1/10}\sigma^{-1}(1+T+\log h)^{45}\exp(-r\log h) .
$$
写 $y=\log h$，其对数导数 $45/(1+T+y)-r$ 最终为负。在 $y=T^{0.055}$ 处，$ry=T^{0.005}/2$，足以压过全部对数项。因此该比值一致趋零。这段给出严格性，未对它声称 (2) 的余量。

## 6　没有平方平均下界时

在甲、乙两行的分解条件下，即使去掉 $v\ge T^{-1/10}$，仍有
$$
 F_R(\alpha)\le\alpha\big(1+O(T^{-0.16})\big)
$$
覆盖该行的全部水平。事实上第 4 节使用 364 式 (3) 删去减项的版本，无须 (3) 中的 $g$ 下界。第 5 节直接丢弃 206 的减项。这个带正误差的界不能证明显著性水平控制。
