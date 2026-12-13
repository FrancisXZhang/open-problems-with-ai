# 374　平均相关平方降到检验数的负幂

2026-12-13。局部证明草稿，待独立复核。主线为 [370](370-continuous-prefix.md) 至 [373](373-survival-slices.md)。用到的实质性外部结果包括 372 中引用的高斯相关不等式。一般问题仍未解决。

## 1　结论

设 $Z\sim N_m(0,R)$，$F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)$，$p_i=2\bar\Phi(|Z_i|)$。取 [370 第 1 节](370-continuous-prefix.md) 的分解 $R=Q+B$ 和残差上界 $W\le m^{-\gamma}$，$b,\gamma$ 固定。写
$$
 T=\log m,\qquad v=m^{-2}\sum_{i\ne j}R_{ij}^2,\qquad D_R=\|R\|_{\rm op}/m .
$$
取以下任一组，此处 $a$ 是正态门槛，$\alpha_*$ 是预先固定的水平上限。

* 甲组取 $b^2=0.60,\ \alpha_*=0.05$。
* 乙组固定 $3/4\le b<1,\ \kappa=1/4$，按 370 乙组计算 $a$，令 $\alpha_*=G(a)/2$。
* 丙组固定 $3/4\le b<1,\ 0<\alpha_*<1$，并要求 $D_R\le d_{b,\alpha_*}$，其中 $d_{b,\alpha_*}>0$ 为足够小的常数。

存在只依赖固定参数的 $c,C>0$，对所有充分大的 $m$ 及 $m^{-1}\le\alpha\le\alpha_*$ 一致有
$$
 \boxed{\quad F_R(\alpha)/\alpha
 \le 1-c\,\alpha v/T^5+C m^{-\gamma/40}.\quad}\tag{1}
$$
这在 $v$ 极小时仍有正误差。一个不含未知常数的充分条件是
$$
 v\ge m^{-\gamma/300},\qquad m^{-\gamma/100}\le\alpha\le\alpha_* .
 \tag{2}
$$
在 (2) 下对充分大的 $m$，
$$
 \alpha-F_R(\alpha)\ge c'\alpha^2 v/T^5>0 .\tag{3}
$$
因为 $1/300+1/100<1/40$。也可直接用 $\alpha v\ge m^{-\beta}$，其中 $0<\beta<\gamma/40$ 为固定常数。

**例子。** $R\succeq0.40 I$ 时取 $B=0.40 I,\ Q=R-B,\gamma=1/4$，则 $v\ge m^{-1/1200}$ 已能处理 $m^{-1/400}\le\alpha\le0.05$，允许任意相关符号和完全独立的行。此处的 $m$ 起点没有给出。与 [368](../362-369/368-pair-fraction.md) 相比，这个例子不要求指出有多少对达到某个相关强度，但只靠 (2) 不能涵盖任意小的正水平。[375](375-fixed-radius.md) 将在另一组条件下补齐这两段。

## 2　先合并两部分余量

甲、乙直接使用 370 同名组。丙取该篇乙组，$\kappa=(1-\alpha_*)/4$，取 $d_{b,\alpha_*}\le\kappa^2G(a)^2/a^4$。这样 370 的条件均已满足。由 [371 式 (4)](371-poisson-survival.md) 及 [373 式 (1)](373-survival-slices.md)，
$$
 hF_R(\alpha)\le1-c_1T^{-5}\mathbb E[(1-A_2)\psi_2]+E_{\rm start}+O(\epsilon) .
$$
其中 $h=1/\alpha,\epsilon=m^{-\gamma/40}$。再由 [372 式 (1)](372-first-bin.md) 和 370 式 (2) 的
$g\ge (v+1/m)/2-(1/m+W)$，得
$$
 hF_R(\alpha)\le1-c_2 v/(hT^5)+E_{\rm start}+O(\epsilon).\tag{4}
$$
在甲乙以及丙的 $hG(a)\ge1$ 部分，$E_{\rm start}=0$。这里的余量使用连续门槛的积分 $P_i$ 及泊松计数的积分 $D_i$ 各一次。

## 3　处理丙组较早的门槛

剩下 $hG(a)<1$，故 $h$ 有固定上界。由 [365 式 (4)](../362-369/365-average-squares.md) 的早期估计，
$$
 E_{\rm start}\le C_3\exp(-c_3/D_R).
$$
此处只用 $h,\kappa,a,D_R$ 及早期网格，不使用 365 的平均平方条件。把 $d_{b,\alpha_*}$ 缩小以保证首段指数至少为 1。

当 $v\le 10^5\log T/T$，由 $D_R^2\le v+1/m$ 得
$$
 E_{\rm start}\le C_4(v+1/m)^8
 \le C_5(v^8+m^{-8})=o(v/T^5)+O(m^{-8}) .
$$
最后一步用 $v^7T^5\le(10^5\log T)^7/T^2\to0$，$v=0$ 时第一项取零。代入 (4) 得 (1)。

当 $v>10^5\log T/T$，由 370 式 (2) 有 $g\ge v/2$，且 $a^2+\log(128h/(\kappa g))\le2\log T$ 最终成立。所以 $128(a^2+\log(128h/(\kappa g)))/g\le512T/10^5<x_J^2$，370 式 (6) 适用。这一段回到 371 式 (4)，仅用 $D_i\ge0$ 及 370 式 (6)，得到
$$
 hF_R(\alpha)\le1-c_6\frac{v}{1+\log(h/v)}+E_{\rm start}+O(\epsilon).
$$
由 $v\ge D_R^2/2$ 和 $h$ 有固定上界，减项绝对值至少为 $c_7 D_R^2/(1+\log(1/D_R))$。因此取一个更小的固定 $d_{b,\alpha_*}$ 就能使 $E_{\rm start}$ 至多为减项绝对值的一半。最后 $1+\log(h/v)\le C\log T$，故这也推出 (1)。这里用同一项 $P_i$ 的另一种下界，两个下界没有相加。
