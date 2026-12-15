# 781　单组余量怎样控制不同类型的边

2026-12-15。解析证明草稿，待独立复核。证明 [780](780-star-groups.md) 的 (3)、(4)。固定组 $G$，记 $S=s_G$，故 $s\le S\le Ls$。把其他组保持在基准分布并合并相同 p 值。所得独立项和本组所有旧项的质量至多 $2Ls$。

## 1　没有强边的组

[772](../770-777/772-star-largest-mass.md) 取 $\kappa=1-r_*$，其最大质量条件对充分小的 $s$ 自动满足，故 $D_G\ge\tfrac12\sum_i d_i$。对任意非强边，[771 式 (4)](../770-777/771-exceptional-tables.md) 给出 780 式 (3) 的第二个界。若有强边 $j$，在关掉它的模型上同样有
$$
 \alpha-F_{\rm off}\ge\tfrac12\sum_{i\ne j}d_i .
$$

## 2　有强边时其余边的总量

写 $\sigma=\sqrt{1-r_j^2}<\sigma_0$。当 $i\ne j$，$r_i\le\sigma_0$，有
$$
 d_i\le C r_i^2 s^{7/4},\qquad
 \sum_{i\ne j}d_i\le C\sigma^2 s^{7/4}. \tag{1}
$$
事实上，对 $0\le r\le1/10$，[778 式 (3)](778-pair-variation.md) 取方形 $[0,b]^2$，给出
$$
 \int_{[0,b]^2}|f_r-1|\le C r^2\ell(b)^2 C_r(b,b)\le C r^2 b^{7/4}. \tag{2}
$$
最后用两个带符号坐标的和，$C_r(b,b)\le4\exp(-z_b^2/(1+r))$，且 $2/(1+r)\ge20/11>7/4$。二元余量写成与独立分布之差，只需这个方形，因对每个坐标作差后支撑于其中。消去其他独立项再用 [779 式 (1)](779-growing-moments.md) 的 $7/4$ 阶矩（取 $k=2$）即得 (1)。

## 3　接近复制的两项

取 $t=t_j,\ w=t+S,\ d=\sigma z_w,\ q_0=\min(t,S)/w$。对于合并基准，[753](../744-761/753-nearly-duplicate.md) 给 $D_G\ge c w d$。因 $w\ge s,\ z_w\ge1$，这同时控制 (1)。

以下 $d\ge c_0q_0$。记 $P=C_{r_j}(\min(t,S),w)$，$a=1/64$。由 [754 式 (2)](../744-761/754-star-range.md)，
$$
 P\ \ge\ \tfrac12 D_{r_j}(t,S)
 \ \ge\ c\min(t,S)e^{-2d^2}\ \ge\ c' t s^{1/16}. \tag{3}
$$
第一步其实可去掉 $1/2$，因为在二元公式中另一项至多为 $C_{r_j}(w,w)$。最后用 $d^2\le2\sigma^2\log(1/w)$，且 $t\le LS$。若 $d\le2$，同一估计在消去独立项后、两项质量分别位于原值的 1 到 2 倍时给 $d_j\ge c\min(t,S)\ge c P$。细节是这部分的概率至少 $1-O(\alpha)$，新的 $d$ 至少是旧值的一半，$\min(t',S',w'd')$ 至少为原 $\min(t,S)$ 的固定正倍数。若 $d\ge2$，直接用 778 第 4 节得 $d_j\ge c P$。

若 $t\ge S^{1+a}$，则 [774 式 (1)](../770-777/774-star-pair-coupling.md) 给
$$
 |D_G-d_j|\le C w S^{1/8}=o(P).
$$
因为 $P\ge c t s^{1/16}$，$w\le(L+1)S$ 且 $a+1/16<1/8$。同样由 (1) 得 $\sum_{i\ne j}d_i=o(P)$。故两种下界都成立。

若 $t<S^{1+a}$，则 $\sigma z_S\ge d\ge (c_0/2)t/S$。应用 [775](../770-777/775-star-thin-band.md)，得到 $D_G\ge\alpha-F_{\rm off}+c't$，且 $P\le t$。结合第 1 节即得所需结论。这里各外部质量至多 $2Ls$，对充分小的水平满足 774 和 775 的旧质量限制。
