# 863　最大质量门槛的矩与尾部权重

2026-12-15。解析证明草稿，待独立复核。用 [862](862-tilted-threshold.md) 的独立正态、$U,W,\Delta,V,a,p,\delta$。另置
$$
 T=\max_i t_i,\qquad B=\max(p,T),\qquad
 L=\frac{\delta}{512\epsilon^2},\qquad \epsilon>0 .
$$
空表时 $T=0$。证明
$$
 \boxed{\quad
 \mathbb E[\Delta W^3 e^{L V^2}]
 \le 2^{31}\delta^{-18}a B^3 .
 \quad} \tag{1}
$$
即使 $W$ 有很小概率远远大于 $p$，仍保留 $B$ 的三次方和 $a$ 的一次方。

## 1　独立均匀 p 值的矩递推

令 $M_l(b)=\mathbb E Q_b^l$，$M_0=1$。这里未作平移。由 862 第 2 节的入选等价式，先把 $Q_b$ 写成 $b$ 加上每个入选质量，乘 $Q_b^{l-1}$ 后取期望，有
$$
 M_l(b)=b M_{l-1}(b)+\sum_i t_i M_l^{-i}(b+t_i),\qquad l\ge1. \tag{2}
$$
最后的 $l$ 次幂来自入选概率 $Q_{b+t_i}^{-i}$。展开 (2) 的第二项直至没有标号，得到
$$
 M_l(b)=\sum_{\rm paths}
 \left(\prod_{j=1}^s t_{i_j}\right)
 (b+P_s) M_{l-1}^{-i_1,\ldots,-i_s}(b+P_s),
$$
路径与 $P_s$ 的意义同 862，仍含空路径。故在 $b+\gamma<1$ 内为多项式，可对 $b$ 求导。即使删除部分标号，同时增加偏移，$\delta$ 仍可用原下界。

令 $C_l=\prod_{j=1}^l (j+1)!$，$e_l=l(l+3)/2$。归纳得到
$$
 M_l(b)\le C_l\delta^{-e_l}(b+T)^l,\qquad
 0\le M_l'(b)\le C_l\delta^{-e_l}(b+T)^{l-1}\quad(l\ge1).
$$
事实上每个长为 $s$ 的路径都有 $b+P_s+T\le(s+1)(b+T)$。归纳时，未求导部分在路径质量与常系数外至多需 $(s+1)^l$，求导部分至多需 $2(s+1)^{l-1}$，因为可求导前面的线性因子或后面的矩。$l=1$ 时 $M_0'=0$。对每个长度，路径质量和至多 $\gamma^s$，并且
$$
 \sum_{s\ge0}(s+1)^l\gamma^s
 \le l!\sum_{s\ge0}\binom{s+l}{l}\gamma^s
 \le l!\delta^{-l-1}.
$$
因 $2l!\le(l+1)!$，即得归纳步。

取 $l=7$，用 $C_7<2^{53}$，$e_7=35$，则
$$
 \mathbb E[\Delta W^6]
 \le M_7(p)-M_7(p-a)\le 2^{60}a\delta^{-35}B^6. \tag{3}
$$
第一步因 $W^7-U^7\ge(W-U)W^6$。

## 2　合并指数矩

取独立标准正态 $N$，用 862 式 (1) 于 $\lambda=2\sqrt L\,N$，非负积分可交换，
$$
 \mathbb E[\Delta e^{2L V^2}]
 \le(a/\delta)\mathbb E e^{80 N^2/512}\le 2a/\delta .
$$
与 (3) 对测度 $\Delta\,d\Pr$ 使用 Cauchy–Schwarz 得到 (1)。
