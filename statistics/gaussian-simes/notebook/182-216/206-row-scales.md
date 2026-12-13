# 206　逐行选取截断点，保留弱相关对带来的余量

2026-12-13。证明草稿，未独立复核。结合 [205](205-common-end.md) 和 [202](202-moving-tilt.md) 的平移方法。允许任意项数、正权重与秩。下述正误差仍依赖一部分行的相关分布。这一篇不用 193 至 201 的整套一致上界。

## 1　结论

令 $a=G^{-1}(\alpha)$，$B=1/\alpha$，$P=1+\log B$，$r_{ij}=|\rho_{ij}|$，$\Psi_a(r)=\sqrt{1-r^2}\exp(-a^2(1-r)/(2(1+r)))$，$w_i>0$ 且 $\sum_i w_i=1$。定义
$$
\beta_i(d)=\sum_{j:r_{ij}\ge d}w_j,\qquad
L_i=\min_{0<d\le1}\frac{P+\log(1/\beta_i(d))}{d^2},
\qquad I=\{i:\beta_i(a^{-2})\ge\alpha\}.
$$
因计入了下标 $i$ 自身，$\beta_i(d)\ge w_i$，取最小值时只需检查有限个正的相关绝对值。试证存在绝对常数 $K,k>0$ 使对充分小的 $\alpha$，
$$
\boxed{\quad
F/\alpha\le 1+
K\alpha\left[a^{14}+P\sum_{i\notin I} w_i L_i\right]
-k a^{-75}\sum_{i,j}w_i w_j\Psi_a(r_{ij}).
\quad} \tag{1}
$$
后面的幂次只为保证推导简单。与 [204](204-pair-bound.md) 不同，这里正误差中含有 $L_i$。当该量可控时，式 (1) 能够处理远小于 $1/2$ 的正相关绝对值。

## 2　任意行都可使用的截断点

对给定 $i$ 和 $0<d\le1$，令 $\beta=\beta_i(d)$，取
$$
U=8\sqrt{P+\log(1/\beta)}/d,\qquad c=U^{-2}.
$$
有 $U\ge a,\ c\le d$。在 [176](../142-181/176-band.md) 的局部规则中，所有 $r_{ij}\ge d$ 的项都保留。对 $x\ge U$，它们各自在参考投影为 $x$ 时，达不到 $dx/2$ 的概率至多为 $\exp(-d^2x^2/8)$，又 $G(dx/2)\le e^{-d^2x^2/8}\le \alpha\beta/2$。因此只要其中过半质量达到 $dx/2$，该部分连同参考项就能成功。按未达标质量的期望用 Markov 不等式得
$$
P(X>x)\le 2 e^{-d^2 x^2/8}.
$$
此处和下文 $X$ 为局部规则下首次成功的位置。代入 [205 式 (1)](205-common-end.md)，尾积分至多 $16d^{-2} e^{-d^2 U^2/8}$。故对使 $L_i$ 最小的 $d$ 有
$$
H_i=\frac1\alpha\mathbb E\frac{\mathbf1_{\{i\in S\}}}{w(S)}
\le1-D_i+\mathbb E C_i\le1+K\alpha P L_i. \tag{2}
$$
只在 $i\notin I$ 时使用这个估计。$S$ 为空时分式取零。

## 3　有一定伙伴质量的行

对 $i\in I$，另选尺度 $A=a^3$、截断点 $U=A^2$，令 $c=A^{-4}$。对于 $x\ge8A$，$G(x/(2a^2))\le G(4a)\le\alpha^2/2$。同上节用 $d=a^{-2}$ 得
$$
P(X>x)\le2 e^{-x^2/(8a^4)},\qquad a\le b\le 8A
$$
其中 $b$ 为中位数。由 205 式 (1) 与尾积分，
$$
\mathbb E C_i\le K\alpha P A^4+16a^4 e^{-A^4/(8a^4)}
\le K'\alpha a^{14}. \tag{3}
$$

下一步证明
$$
D_i\ge k A^{-25}\sum_{j:r_{ij}\ge a^{-2}} w_j\Psi_a(r_{ij}). \tag{4}
$$
这需要把 203 的中位数上限从 $8a$ 提到 $8A$，且允许伙伴斜率小至 $a^{-2}$。下面逐步核对。

## 4　调整平移网格和带宽

在 [202](202-moving-tilt.md) 中保留 $q(x)=G(x)/G(a)$、$S_0=\sum_j w_j e^{-\lambda_j a^2/2}$ 和起点 $a$，取 $a\le b\le8A$。该处求和只用第 5 节选定的伙伴，$S_0$ 对应该篇的 $S$。网格间距改为至多 $1/A$，用至多 $9A^2$ 个点。带宽 $h=A^{-3}$。相同推导给出以下二者至少其一。
$$
\begin{aligned}
&\exists x\in[a,b]:\quad P(A_x\ge2q(x))\ge k A^{-19}S_0,\qquad\text{或}\\
&\mathbb E\min(1,A_b/q(b))\ge k A^{-11} S_0.
\end{aligned} \tag{5}
$$
确实，202 中后验概率下限改成 $A^{-6}$，并集损失至多 $9A^{-4}$，小于所选方向留在带内的概率的一半。202 式 (3) 使用 $x^2-a^2\ge0$，与网格密度无关，给出 $A_x/q(x)\ge A^{-6} S_0 L_x$ 和起点 $L_a\le A^6/S_0$。相邻点仍有 $(x-y)(x+y)\le16$。首次达到 $A^8/S_0$ 时密度至多 $e^{16}A^{14}/S_0$。若至少一半保留路径越线，按首点分组有确定位置的概率至少 $k A^{-5}$。否则在末点用倒密度下界 $S_0/A^8$ 乘路径概率 $k A^{-3}$。这给出了 (5)。特别要注意 $S_0$ 指数中始终使用 $a$。

## 5　由两种情形得到 (4)

只看 $r_j=r_{ij}\ge a^{-2}$，写 $\sigma_j=\sqrt{1-r_j^2},\ \lambda_j=(1-r_j)/(1+r_j)$。对 $\lambda_j<A^{-2}$，由 176 式 (3) 可直接得到这些项的下界 $k A^{-14}\sum w_j\sigma_j e^{-\lambda_j a^2/2}$，因为 $b^2\le64A^2$。

对其他伙伴用 (5)，其中 $V_j=\sigma_j U_j$，$\sqrt{\lambda_j}\ge1/A$，$\sigma_j\ge1/A$。若第一种情形成立，取 $x'=x-4A^{-2}$。每个带内伙伴均有 $U_j\ge \sqrt{\lambda_j}x'$，所以 $Y_j(x')\ge x'$。由 $R(8A)\le8A+1/(8A)$ 有 $G(x')\le2G(x)$，故 $X\le b-4A^{-2}$ 的概率至少为 $k A^{-19}S_0$。结合 176 式 (2) 得 $D_i\ge k' A^{-25}S_0$。

若是第二种情形，先去掉 $|X-b|>A^{-4}$ 的事件，其概率至多 $K A^8 D_i$。其余情形与 [203 第 4 节](203-pair-margin.md) 一样有
$$
X-5A^{-3}\le Y_j(X)\le X-2A^{-4},\qquad G(X)/\alpha\le2q(b).
$$
若带内有伙伴已入选，则 $\Delta_i\ge 1-G(X)/G(X-2A^{-4})\ge k A^{-4}$，这里仅用 $X\ge a\ge2$。若均未入选，将位置提高到 $y=X+5A^{-2}$。因 $r_j\ge a^{-2}\ge A^{-1}$，全部带内伙伴达到 $X$。又 $G(y)\ge G(X)/2$，故 176 式 (1) 给出 $\Delta_i\ge\frac16\min(1,A_b/q(b))$。两种情况相加，得 $\mathbb E\min(1,A_b/q(b))\le K A^8 D_i$。由 (5) 得 $D_i\ge k A^{-19}S_0$。合并以上估计即得 (4)。

## 6　求和时补回遗漏的项

对 $i\in I$ 用 176 式 (1) 及本篇式 (3)、(4)。对剩余行用 (2)。因 $F/\alpha=\sum_i w_i H_i$，只需检查 (1) 减项中没有被 (4) 计入的有序对。

- 当 $i\notin I$ 时，具有 $r_{ij}\ge a^{-2}$ 的伙伴质量低于 $\alpha$。这些有序对的加权和至多 $\alpha$。
- 对 $r_{ij}<a^{-2}$，有 $\Psi_a(r_{ij})\le e\,e^{-a^2/2}\le K a\alpha$，由 $(1-r)/(1+r)\ge 1-2r$。

因此补回造成的误差由 $K\alpha a^{14}$ 吸收，得 (1)。相关为 0 的项也在最终和式内，对此类项本身没有证明正余量。
