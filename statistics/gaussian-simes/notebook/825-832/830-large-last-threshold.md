# 830　最后一道门槛趋于无穷，比较同时达标的指数

2026-12-15。解析证明草稿，待独立复核。沿用 [825](825-count-thresholds.md)。设 $n=d+1$ 固定，沿序列有
$$
 M>0,\quad M\to0,\quad z=q_d\to\infty,\quad
 L=(1+z)/M,\qquad q_k=o(L) .
$$
对固定 $\delta>0$，取
$$
 J=\min_{k\le r\le d} r q_r^2,\qquad
 \epsilon=\min(\delta,1/2),\qquad
 B=\exp(-J/2+\epsilon z^2/4).
$$
此处 $J$ 是确定量，$z^2\le J\le d z^2$。本篇证明
$$
 \boxed{\qquad
 \inf_{x\ge\delta L} F_k(x)\ge B,\qquad
 \langle F_k\rangle_{q_k}=o(B),\qquad
 \langle P_j\rangle_{q_j}=o(B)\quad(j<k,\ q_j\ge\delta L).
 \qquad} \tag{1}
$$
第一式指序列最终成立。

## 1　通常平移下的上界

同 [829](829-small-last-threshold.md)，对各起点的条件协方差可以取统一上下界 $(1\pm C_n M)I$。当 $0\le x\le q_k+2nz$，有 $Mx=o(z)$，因为 $q_k=o(L)$。若 $r$ 个绝对值同时达到 $q_r$，则在某个 $r$ 元子集及符号选择下，有符号的和至少为 $r q_r$，条件均值至多 $r Mx$，方差至多 $r(1+C_n M)$。对每个选择，其概率至多
$$
 \exp\left[-\frac{r(q_r-Mx)^2}{2(1+C_n M)}\right]
 \le e^{-J/2+o(z^2)} .
$$
这里先用 $Mx/q_r\le Mx/z=o(1)$ 把指数中的正代价下界为 $(1-o(1))J/2$，再用 $J=O_n(z^2)$。选择数有固定上界。又 $\Pr(X_{q_k}>q_k+2nz)\le e^{-2n^2z^2}$。因此 $\langle F_k\rangle_{q_k}=o(B)$。

若 $j<k$ 且 $q_j\ge\delta L$，则 $J_i=j$ 要求至少一个绝对值达到 $q_j$。对 $x\le2q_j$ 用条件均值绝对值至多 $2M q_j$ 和方差至多 1，得到 $P_j(x)\le 2nd\, e^{-(1-2M)^2q_j^2/2}$。再计入 $X_{q_j}>2q_j$ 的概率至多为 $e^{-3q_j^2/2}$，由 $q_j/z\to\infty$ 得最后一式。

## 2　大平移下的下界

选 $l\ge k$ 使 $l q_l^2=J$，从而 $z\le q_l\le\sqrt d\, z$。取一条绝对相关为 $M$ 的边的一个端点为起点。选取组内另外 $l$ 项，必须包括这条边的另一端，其余任选。条件于起点值 $x\ge\delta L$，各项按均值符号定向，使得均值均非负。第一项取为上述另一端，其均值至少为 $\epsilon z$。

在这 $l$ 项的去均值坐标中取矩形，第一项的区间为
$[q_l-\epsilon z,q_l-\epsilon z+1/z]$，其他各项的区间为 $[q_l,q_l+1/z]$。在其中所有 $l$ 项均达到门槛。矩形内向量的欧氏长度平方至多
$$
 (q_l-\epsilon z+1/z)^2+(l-1)(q_l+1/z)^2
 \le J-(2\epsilon-\epsilon^2)z^2+O_n(1).
$$
该条件协方差的主子阵仍有相同特征值界，矩形体积为 $z^{-l}$。由正态密度下界，
$$
 F_k(x)\ \ge\
 \exp\left[-J/2+(\epsilon-\epsilon^2/2)z^2-o(z^2)\right]\ \ge B .
$$
所用误差可统一上界为 $O_n(M z^2+\log z+1)$，与 $x$ 无关。这证明 (1)。此处只需要一个起点与一个选中子集贡献概率。
