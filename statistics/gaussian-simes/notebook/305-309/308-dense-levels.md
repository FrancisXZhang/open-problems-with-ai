# 308　用两段门槛保留严格余量

2026-12-13。解析证明草稿，接 [305](305-tangent.md)、[306](306-smoothed-maximal.md) 和 [307](307-factor-cut.md)。本篇不依赖早期的小水平余量估计。

## 1　命题

取 305 中任一组参数 $a,h_0,b$，并要求 $G(a)\ge1/h_0$。固定 $0<c<1,\ H\ge h_0$，$H$ 有限。用 307 的行质量 $\xi_c$ 和有序对质量 $\zeta_b$。则存在只依赖上述固定参数的 $\eta_*,\Delta>0$，使得
$$
 \xi_c\le\eta_*,\quad\zeta_b\le\eta_*,\quad h_0\le h\le H
 \quad\Longrightarrow\quad
 \Pr\{\exists s\ge0:\ N_s\ge hG(s)\}\le 1/h-\Delta .\tag{1}
$$
左侧在权重相等、$h=1/\alpha$ 时就是通常的双侧高斯 Simes 拒绝概率。具体参数可用 $h_0=4,\ a=1,\ b^2=1/2$，因为
$$
 1-G(1)\le 2\phi_0(1-1/6+1/40)<3/4
$$
由 $e^{-x}\le1-x+x^2/2$ 积分得到。一般地，固定 $h_0>1$ 后可取 $a=G^{-1}(1/h_0)>0$，并按 305 的第二组条件选 $b$。

## 2　选择两次尾界的精度

记左侧概率为 $Q$。由 $N_s\le1$，若出现过线必有 $s\ge a$。由 307 式 (2)，先选有限 $U\ge a$ 使
$$
 \Pr\{\exists s\ge U:\ N_s\ge h_0G(s)\}\le 1/(4H)
$$
对充分小的 $\xi_c$ 成立。具体是把 (2) 的两项各限于 $1/(8H)$。记
$$
 e=e_U=\epsilon G(U/\sigma)/(2G(U)),\qquad
 \theta=e/(32H^2).
$$
这里的 $e$ 是 306 中的早期余量，$0<e<1$。再选有限 $S>U$，使 $s\ge S$ 的对应概率至多 $\theta$，若有必要进一步缩小 $\xi_c$ 的允许上限。

两次选择的次序很重要。第一段只需保证若 $Q$ 接近 $1/h$，就有一定比例的过线发生在 $U$ 之前。仅在固定 $U$ 和 $e$ 后才需要控制远处过线到比 $e$ 小的精度。这里没有要求尾概率比 $G(S/\sigma)/G(S)$ 衰减更快。

## 3　有限网格和停止比较

在 $[a,S]$ 取有限递增网格，包含 $a,U,S$，相邻网格点满足
$$
 G(s_{j+1})/G(s_j)\ge1-e_S/(4H).
$$
用 307 式 (3) 在这些网格点上取精度 $\delta=e_S G(S)/4$，容许概率 $\theta$。取 $\zeta_b$ 小到足以适用该式。于是除去概率小于 $\theta$ 的事件后，若某个 $s\in[a,S]$ 过线，取不超过 $s$ 的最大网格点 $s_j$，由 $N_{s_j}\ge N_s$ 得
$$
 B_{s_j}\ge h\frac{G(s)}{G(s_j)}-\frac{\delta}{G(s_j)}
 \ge h-e_S/2\ge h-e_{s_j}.
$$
若 $s\le U$，见证网格点也不超过 $U$。按 306 式 (3) 记两个网格事件为 $E,E_U$，于是
$$
 Q\le\Pr(E)+2\theta,\qquad
 Q\le\Pr(E_U)+1/(4H)+\theta,\qquad
 h\Pr(E)+e\Pr(E_U)\le1 .
$$
若 $Q\ge1/(2H)$，第二式给出 $\Pr(E_U)\ge1/(8H)$。再由另两式，
$$
 Q\le\frac1h-\frac{e}{8Hh}+2\theta
 \le\frac1h-\frac{e}{16H^2}.
$$
若 $Q<1/(2H)$，同一最终上界直接成立。取 $\Delta=e/(16H^2)$，$\eta_*$ 取两次尾界与网格逼近所需的三个上限之最小值，即得 (1)。$\Delta$ 适用于整个固定区间，不主张能在 $H\to\infty$ 时保持正下界。
