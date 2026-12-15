# 894　使带符号余项使用同一个权重尺度

2026-12-15。解析证明草稿，待独立复核。令 $\beta=1/32$。用 [893](893-cycle-scale.md) 的全表 $y_i,l_i$，令 $A=R-I$，$\epsilon=\|A\|_{\rm op}$。定义
$$
 C_{\{i,j\}}=|A_{ij}|\sqrt{y_i y_j}(l_i l_j)^{\beta/2},\qquad
 Q=2\sum_{i<j} C_{\{i,j\}}^2 .
$$
本篇证明，使用 [858](../853-861/858-star-reduction.md) 按权重从大到小排序的星形模型时，
$$
 \boxed{\quad
 2^{140}\epsilon\le1/2\quad\Longrightarrow\quad
 \left|\alpha-F-\sum_h(\alpha-F_h)\right|
 \le 2^{421}\delta\,\epsilon Q .
 \quad} \tag{1}
$$
与 [887 式 (1)](../882-888/887-uniform-error.md) 的区别是 $Q$ 现在与 893 式 (5) 的权重一致。

## 1　一种截断后的加权平方和

固定 $n\ge3$，沿用 [886](../882-888/886-averaged-projection.md) 的 $x_{ij},u_i=x_{i0},b_i$，其中 $j\ge0$ 是尺度编号，$x_{ij}\le\min(1,4n 2^j y_i,2^j u_i)$。令
$$
 h_i=\min(1,n l_i),\quad B_i=u_i h_i^\beta .
$$
则 $h_i\ge u_i/4$。任取 $0\le\gamma\le10/32$，有
$$
 \sum_i x_{ij}^2 h_i^{-\gamma}\le
                 2^8 n\,2^{j(1+\gamma)} . \tag{2}
$$
对 $h_i\ge 2^{-j}$，由 [878 式 (3)](../874-881/878-disjoint-moments.md) 的平方和界，这部分合计至多 $4 n\,2^{j(1+\gamma)}$。对其他位置，按
$$
 2^{-j-v-1}\le h_i<2^{-j-v},\qquad v=0,1,\ldots
$$
分段。每段有 $l_i<2^{-j-v}/n$，故由 [893 式 (1)](893-cycle-scale.md)，该段合计至多
$$
 (4n2^j)^2 \frac{2^{-j-v}}n\,2^{(j+v+1)\gamma}
 \le32 n\,2^{j(1+\gamma)} 2^{-v(1-\gamma)} .
$$
几何求和得到 (2)。

## 2　端点权重

对 $p=6,12$ 取 $c=p-2$。由 $x_{ij}\le2^j u_i$，用 (2) 取 $\gamma=c\beta$，得
$$
 \sum_i x_{ij}^p B_i^{-c}
 \le 2^8 n\,2^{j(1+c(1+\beta))}.
$$
在带权 $p$ 范数下用三角不等式。因 $31/32-(1+c(1+\beta))/p\ge1/64$，如 886 第 2 节，
$$
 \left(\sum_i b_i^p/B_i^{p-2}\right)^{1/p}\le2^{11}n^{1/p}.
$$
令
$$
 A_i^*=b_i/B_i,\qquad
 W_i=2^{-36} b_i (A_i^*)^2,\quad
 v_i=2^{-36} b_i (A_i^*)^2/\sqrt{B_i}.
$$
于是 $\sum W_i^2,\sum v_i^4\le12n$。又 $b_i\le2^7 u_i^{15/16}$、$B_i\ge4^{-\beta}u_i^{1+\beta}$，所以 $0<W_i\le v_i\le1$。确实
$$
 v_i\le2^{-15}4^{5\beta/2}u_i^{45/16-5(1+\beta)/2}\le1.
$$
$A_i^*\ge1$ 且对 $t_i$ 不增，因为 $b_i/u_i$ 对 $t_i$ 不增且 $h_i$ 不减。

固定支撑 $J$，$k=|J|\le n$，取 $h=\max J$，以及 $J$ 中两条边 $e,f$，其中 $h\notin e$。对每个出现两次的端点 $i$，$b_i=B_i A_i^*$，其 $A_i^*$ 可用 $A_h^*$ 作上界。最多两个这样的端点，且 $h$ 不是其中之一。故按 886 第 3 节，非端点和单次端点处先将 $b_i$ 放大为 $b_i (A_i^*)^2$，以吸收至多两个多出的因子。每次端点出现取出 $\sqrt{B_i}$，用 $B_i\le4n^{1+\beta} y_i l_i^\beta$，四次共损失至多 $16n^{2+2\beta}\le(4n)^3$。由 [883](../882-888/883-signed-marks.md) 的端点记号，
$$
 |A_e A_f|\prod_{i\in J}b_i\le
 2^{36k}(4n)^3 C_e C_f
 \prod_{i\in U_{ef}} v_i\prod_{i\in J\setminus D_{ef}} W_i .
$$

## 3　求和

若 $\epsilon=0$ 则独立。否则对全偶多指标使用 [884 式 (3)](../882-888/884-log-spectrum.md) 的带符号生成函数二阶导数，乘 [886 式 (1)](../882-888/886-averaged-projection.md) 后用上式。此时 [883 式 (1)](../882-888/883-signed-marks.md) 的三个重合情形均满足要求。固定 $n$ 的合计仍至多
$$
 \delta\,2^{50n}2^n(4\epsilon)^{n-2}
       2^{36n}(4n)^3 2^{44n}Q
 \le\delta\,2^{140n}\epsilon^{n-2}Q .
$$
同 887 第 1 节从 $n=3$ 起求和即得 (1)。
