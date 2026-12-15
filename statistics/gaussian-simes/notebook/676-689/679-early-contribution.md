# 679　线性噪声扰动的积分必须有固定比例来自早段

2026-12-15。条件定理，解析证明草稿待独立复核。在 [676](676-linear-noise.md) 的最小元中，假设内部范数支撑点 $x$ 沿一列按范数趋于单位向量 $u$。记
$$
 \tau=\sqrt{1-\|x\|^2},\quad l=\log(1/\tau),\quad
 d=-\log I_1(x),\quad I(E)=\int_E\frac{F(t_s)^2}{t_s}\,d\Pi .
$$
存在固定常数 $C_*,\eta>0$，使沿此列最终有
$$
 \boxed{\qquad a=C_*\tau\sqrt l,\qquad
 I(\{t_s<a\})\ge\eta I_1(x),\qquad
 d/l\longrightarrow\infty,\quad d\le C_0/\tau .\qquad} \tag{1}
$$

## 1　使用平方差积分

由 [677 式 (2)](677-offset-interval.md)，$I_1(x)\ge e^{-C_0/\tau}$。取 $L=H+1/c$，选 $0<\epsilon<1/4$ 使 $L-c/\epsilon\le-1$，固定 $K$ 使 $K^2>C_0+1$。先要求 $C_*\ge1$，最后放大。记 $t=t_s,\ z=y-s,\ b=|X|$。考虑
$$
 E=\{z>\epsilon,\ t\ge a,\ |z_t-b|\le K\sqrt\tau\} .
$$
由 $z\le1-t$ 有 $t\le1-\epsilon$，此时 $b>0$。在 [667 式 (2)](../653-670/667-square-difference.md) 的内积分把较大余量写成 $s+v$。取
$$
 h=B_0\tau t\sqrt l,\qquad h\le v\le 2h ,
$$
其中 $B_0$ 至少为 [678 式 (1)](678-narrow-levels.md) 中常数的两倍。对充分小的 $\tau$，有 $2h<\epsilon/2$，所以 $s+v<y$ 且 $k_c(z-v)\ge c_1 k_c(z)$。

由 $m$ 的 Lipschitz 常数为 1 及 $m(t_{s+v})=s+v$，映射 $v\mapsto r=t_{s+v}$ 满足 [678 第 3 节](678-narrow-levels.md) 的条件。因 $F/T$ 整体相差一个符号即为该篇的 $h_b$，上述长度 $h$ 的区间内，至少有 $h/2$ 的长度满足
$$
 \left|F(t)/t-F(r)/r\right|\ge |F(t)|/(2t) .
$$
在这些点上 $tr\ge t^2$ 且 $\lambda(v)\ge c_2 h^{-3/2}$。只保留这部分，在 [676 式 (1)](676-linear-noise.md) 的非负侧得到
$$
 \mathbb E\mathcal E_\nu(F/T)
 \ge c_3\int_E \frac{F(t)^2}{t}\sqrt{\frac{t}{\tau\sqrt l}}\,d\Pi
 \ge c_3\sqrt{C_*}\, I(E).
$$
$c_3$ 不依赖 $C_*$，故可固定 $C_*$ 使 $c_3\sqrt{C_*}\ge L+1$。

## 2　远离中心的时间和终点

将 $\{z\le\epsilon\}$ 记为 $E_-$，其余未计部分记为 $E_0$。由 [676 式 (1)](676-linear-noise.md)，
$$
 I(E)+I(E_-)\le L I(E_0),\qquad I_1(x)\le (1+L)I(E_0).
$$
$E_0$ 中 $t\ge a$ 的部分有 $F(t)^2\le (2\pi)^{-1}e^{-K^2/\tau}$，由 [671 式 (2)](../671-675/671-near-unit-tail.md) 其积分至多 $C a^{-3/2}e^{-K^2/\tau}=o(I_1(x))$。于是可取 $\eta=1/(2(1+L))$。

又 $u$ 是范数支撑点，因而是弱支撑点。由 $F^2\le R_x$ 和 [671 式 (3)](../671-675/671-near-unit-tail.md)，早段的积分沿该列对每个固定 $N>0$ 最终至多为 $C_N a^N$。因 $\log(1/a)/l\to1$，得到 $d/l\to\infty$。这里没有让 $N$ 依赖于 $\tau$。
