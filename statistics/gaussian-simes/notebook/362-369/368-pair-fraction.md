# 368　足够多的相关对给出严格不等式

2026-12-13。局部证明草稿，待独立复核。与 [365](365-average-squares.md) 相比，此处对可分离的残差要求更强，所需的相关对比例可以更低。一般问题仍未解决。

## 1　两个直接推论

设 $Z\sim N_m(0,R)$，$p_i=2\bar\Phi(|Z_i|)$，$F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)$。令
$$
 T=\log m,\qquad v=\frac1{m^2}\sum_{i\ne j} R_{ij}^2,\qquad
 \pi(r)=\frac1{m^2}\#\{(i,j):i\ne j,\ |R_{ij}|\ge r\}.
$$
按有序对计，分母始终是 $m^2$。下列结论均对充分大的 $m$ 成立，起点未知。

**有独立噪声的系统。** 假设 $R\succeq0.40I$。对所有 $0<\alpha\le0.05$ 一致有
$$
 \boxed{\qquad F_R(\alpha)\le\alpha(1+O(m^{-1/160})).\qquad}\tag{1}
$$
这是允许正误差的上界。以下任一条件足以得到严格的 $F_R(\alpha)<\alpha$，仍覆盖全部 $0<\alpha\le0.05$。
$$
 \text{存在 }0<r\le1:\quad r^3T\ge10^6\log T,\qquad
 \pi(r)\ge m^{-r^3/40000}.\tag{2}
$$
$$
 v\ge\big(4\cdot10^7\log T/T\big)^{2/3}.\tag{3}
$$
例如对固定 $r=1/2$，(2) 最终只要求至少 $m^{2-1/320000}$ 个有序对。这个幂次离 2 非常近，所需的检验对数目仍很大。但允许贡献所有这些对的检验只占趋于零的比例，其他检验可以完全没有相关伙伴。

**固定水平。** 在相同的谱下界下，若只要求任意固定的 $0<\alpha\le0.05$，则 $v\ge10^5\log T/T$ 已足以保证严格不等式。这里及 (3) 都不要求指出是哪几行贡献了主要的平均平方。

## 2　带相关残差的陈述

使用 [367 式 (1)](367-residual-comparison.md) 的分解 $R=Q+B$、固定 $b,\gamma$ 及加权和 $W\le m^{-\gamma}$。先取以下任一组固定参数。

* 甲组 $b^2=0.60,\ \alpha_{\max}=0.05$。
* 乙组 $3/4\le b<1$，以 $\delta=1-b,\ \kappa=1/4$ 及 [364](364-factor-gain.md) 乙组的 $a$ 取 $\alpha_{\max}=G(a)/2$。

在 $0<\alpha\le\alpha_{\max}$ 上，一致有
$$
 F_R(\alpha)/\alpha\le 1+O_{b,\gamma}(m^{-\gamma/40}).\tag{4}
$$
如果存在可随 $m$ 变化的 $0<r\le1$ 使
$$
 r^3T\ge10^6\log T,\qquad \pi=\pi(r)\ge m^{-\gamma r^3/10000},\tag{5}
$$
则整个区间有严格不等式。进一步当 $\log(1/\alpha)\le r^2 T/1000$ 时，
$$
 F_R(\alpha)/\alpha\le 1-c_b\pi/T,\qquad c_b>0 .\tag{6}
$$
若只追求严格性，可用 $v\ge((10^7/\gamma)\log T/T)^{2/3}$ 保证 (5)。此时取 $r=\sqrt v/2$，有 $\pi\ge3v/4$，且 $r^3 T\ge(10^7/(8\gamma))\log T$，所以 $m^{-\gamma r^3/10000}\le T^{-125}$。这证明选择可行。第 1 节用 $B=0.40I,\gamma=1/4$。

## 3　接回共同因素

写 $h=1/\alpha$。先考虑 $h\le m$。用 367 的 $J,t_J,\epsilon$，在 364 中把 $\varepsilon$ 换为 $\epsilon$，终点改为 $S_*=z(t_J)$，并以 $\mathbb E[\mathbf1_K A(t_J)]$ 为 $j(K)$。364 第 2、4 节只要求 $S_*\ge\max(10,2a)$、$h'=(1-4\epsilon)h$ 满足相应范围，且每项 $I_i$ 的比较和 $j(K)$ 用同一终点。这里 $T/2\le S_*^2\le4T$，因为 $T/2\le t_J\le2T$ 且 $z(t)^2\ge t$ 对充分大的 $t$ 成立。甲组有 $h'\ge19.9$，乙组有 $h'\ge1/G(a)$。两组 $z(t)<a$ 时均不可能过线。

记 $J_i^*=\int_a^{S_*}I_i(s)\,ds$。由 364 第 4 节及 367 式 (2) 取 $u_0=-\log G(a)$，
$$
 hF_R(\alpha)\le1-\frac1m\sum_i J_i^*+O_{b,\gamma}(\epsilon),
 \qquad J_i^*\ge0 .\tag{7}
$$
事实上，从 $h'$ 换回 $h$ 只耗费 $O(\epsilon)$，因为 $h'\Pr(K^c)\le1+n_{S_*}$。甲组 $n_{S_*}\le e^{-T/6}$，乙组 $n_{S_*}=O_b(\exp(-T(1-b^2)/(4b^2)))=O_b(m^{-\gamma/4})$，均可吸收。这些界未使用 $v$ 的下界。

对 $h>m$，直接用 [206 式 (1)](../182-216/206-row-scales.md) 丢弃减项，得
$$
 hF_R(\alpha)\le1+O\big(h^{-1}(1+T+\log h)^7\big)
 \le1+O(m^{-1}(1+T)^7).
$$
这证明 (4)。此后只需处理严格性。

## 4　有足够多的相关对时

假设 (5)。从 $|R_{ij}|\ge r$ 的非对角有序对中删去 $|B_{ij}|>\min(r/2,(1-b^2)/2)$ 的项。因 $m^{-2}\sum_{i\ne j}|B_{ij}|\le W$，所删比例至多 $O_b(m^{-\gamma}/r)=o(\pi)$。保留比例至少 $\pi/2$，且
$$
 |Q_{ij}|\ge r/2,\qquad
 r\le |R_{ij}|\le1-(1-b^2)/2 .\tag{8}
$$
因此至少 $\pi/4$ 的行各有至少 $\pi/4$ 比例的伙伴满足 (8)。否则即使其他行的伙伴比例上界按 $\pi/4$ 算，平均仍低于 $\pi/2$。

先取 $\log h\le r^2 T/1000$。对这些行直接使用 364 式 (4)，取 $s_i^*=S_*$。在 $X_i=bS_*-\sigma$ 的条件下，伙伴 $\mu_j$ 的均值绝对值至少为
$$
 r S_*/4\ge r\sqrt T/(4\sqrt2)>0.15r\sqrt T .
$$
取 $y^2=a^2+2\log(64h/\pi)$。由 $\gamma\le1/4$ 及 (5)，
$$
 y^2\le a^2+2\log64+2r^2T(1/1000+1/40000)
 \le (0.05r\sqrt T)^2
$$
对充分大的 $m$ 一致成立。因而 $a\le y\le S_*$。伙伴未达到 $|\mu_j|\ge y$ 的条件概率至多 $\tfrac12\exp(-0.005r^2T)$。至少一半伙伴达标时，$M_y\ge\pi/(16G(y))\ge4h$。如 364 第 3 节，条件过线概率至少为 $1-\exp(-0.005r^2T)>p_1$。由该篇式 (4)，
$$
 \frac1m\sum_i J_i^*\ge c'_b\frac{\pi}{S_*^2}\ge c''_b\pi/T .
$$
这超过 (7) 的误差任意固定倍数，因为 $\pi\ge m^{-\gamma/10000}$。于是有 (6)。

## 5　很小的水平

剩下 $\log h>r^2 T/1000$。用 (8) 中的原矩阵相关对，照 [365 第 5 节](365-average-squares.md) 代入 206 式 (1)。写 $y=\log h$，正误差与减项之比至多
$$
 C_b\pi^{-1}(1+T+y)^{45}e^{-ry}.
$$
其对数导数至多 $45/(1+T)-r<0$。在 $y=r^2 T/1000$ 处，此比值至多
$$
 C'_b T^{45}\exp\big(-(1/1000-1/40000)r^3T\big)=o(1).
$$
这一步用 (5) 最重要的是 $r^3T$ 的下界。故严格不等式成立。该段依赖 206 的小水平估计，固定 $\alpha$ 时可以省略。

## 6　固定水平下的平方平均

取 $v\ge10^5\log T/T$。由 367 式 (1)，分解的残差满足
$\operatorname{tr}(B^2)/m^2\le1/m+W$，得 $g=\operatorname{tr}(Q^2)/m^2\ge v/2$。固定 $\alpha$ 时，$a^2+\log(128h/(\kappa g))\le 2\log T$ 最终成立，故
$$
 \frac{128}{g}\{a^2+\log(128h/(\kappa g))\}
 \le512T/10^5 < S_*^2 .
$$
可直接使用 364 式 (3) 中的减项，得
$$
 hF_R(\alpha)\le1-\frac{c_b v}{1+\log(h/v)}+O_{b,\gamma}(m^{-\gamma/40})<1.
$$
相同推导对任意固定下限 $0<\alpha_0\le\alpha\le\alpha_{\max}$ 一致。若 $h$ 继续增长，须重新验证该篇式 (2)，或使用第 4、5 节。
