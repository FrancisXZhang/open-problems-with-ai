# 344　弱相关的双对数条件与二阶首项

2026-12-13。局部解析草稿，待独立复核。允许奇异和任意正负相关。与 [339](../331-339/339-two-averages.md) 不同，本篇不要求平均相关平方有正下界。一般猜想仍未解决。

## 1　结论

取 $Z\sim N_m(0,R)$，$p_i=2\bar\Phi(|Z_i|)$，记 $F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)$。设
$$
 T=\log m,\qquad t=\alpha/m,\quad L=\log(1/t),\quad
 S_2=\sum_{i<j}\rho_{ij}^2,\qquad r=\max_{i\ne j}|\rho_{ij}| .
$$
固定任意 $0<a<1$。存在仅依赖 $a$ 的正常数 $c_a,d_a$，使对充分大的 $m$，
$$
 \boxed{\quad r\le\frac{c_a}{\log m\,\log\log m}
 \quad\Longrightarrow\quad
 \alpha-F_R(\alpha)\ge d_a t^2 L S_2\qquad(0<\alpha\le a).\quad} \tag{1}
$$
除独立外均为严格不等式，维数起点及 $c_a,d_a$ 未数值化。与 [139 式 (2)](../101-141/139-weak-pair-expansion.md) 相比，最大相关的充分条件从常数除以 $T^2$ 提高到常数除以 $T\log T$。

另有较一般的充分条件。对角项在下式中按零相关计，写 $r_{ij}=|\rho_{ij}|$ 当 $i\ne j$，$r_{ii}=0$。存在仅依赖 $a$ 的 $b_a,\eta_a,D_a>0$，使
$$
 Tr\le b_a,\qquad
 \frac1{m^2}\sum_{i,j}\exp\{D_a(\log T)T r_{ij}\}\le1+\eta_a \tag{2}
$$
也能推出 (1) 右侧的结论。条件 (2) 容许少数位置的相关达到常数除以 $T$。取 $D_a c_a\le\log(1+\eta_a)$ 即知 (1) 的上界充分。

若 $m^{-10}\le\alpha\le a$ 且满足 (2)，同时 $Tr\to0,\ S_2>0$，则还有
$$
 \alpha-F_R(\alpha)=(4B(\alpha)+o(1))\,t^2 L S_2 ,\tag{3}
$$
其中 $B$ 是 139 式 (4) 的连续正函数。在 (1) 的相关上界下 $Tr\to0$ 自动满足。

## 2　独立点附近的二阶系数

用 [341](341-support-variation.md) 的接受指示 $f$。对 $I=\{i,j\}$，$D_I(f)$ 等于只让这一对相关带来的接受增量。记其关于 $\rho_{ij}$ 的二次项系数为 $b_m(\alpha)$。由 [139 第 2 节](../101-141/139-weak-pair-expansion.md)，
$$
 \frac{b_m(\alpha)}{t^2 L}=4B(\alpha)+o(1),\qquad
 \inf_{[0,a]}B>0 .\tag{4}
$$
这一步只在独立模型中评价系数，不使用该篇的 $rL^2\to0$ 条件。特别地，对充分大 $m$ 可固定 $d>0$ 使 $b_m(\alpha)\ge 4d\,t^2L$。

若 $0<S_2<t^8$，直接按 139 第 3 节在整阵沿 $I+z(R-I)$ 展开，得 $\alpha-F_R=b_m(\alpha) S_2+O(S_2^{3/2})$。余项除以 $t^2 L S_2$ 后为 $O(t^2/L)$。若 $S_2=0$，独立等式成立。

## 3　统一选择常数

先令 $m^{-10}\le\alpha\le a,\ S_2\ge t^8$，则 $T\le L\le11T$。用 [342](342-random-pairing.md) 的 $X_{ij}=Lr_{ij},\ b=Lr,\ v=2L^2 S_2/m^2,\ Q(u)$，因此 $v\ge e^{-10L}$。取 [343](343-average-cutoff.md) 的 $\eta,C_H,C_J,C_K,C_0$，它们仅依赖 $a$。在 342 第 4 节中用 $\zeta=\min(1,d/2)$，得到 $D,b_0$。将 $b_0$ 再缩小，使得 341 中 $k=2$ 的四次以上余项求和至多
$$
 C_a t^2 L^3\sum_{i<j}\rho_{ij}^4
 \le C_a b^2 t^2 L S_2\le d\,t^2 L S_2\qquad (b\le b_0). \tag{5}
$$
指数 $e^{4M_I}$ 在单对上有固定上界，故常数可在最后一次缩小前选定。

现在选 (2) 的常数，目标是
$$
 b\le b_0,\qquad Q((D+6)K)\le e^\eta .\tag{6}
$$
取 $\eta_a=e^\eta-1$，$11 b_a\le\min(b_0,1/2)$，于是 $0<v\le b^2\le1/4$。因为 $K=\lceil C_K\log(L/v)\rceil$，有
$$
 (D+6)K\le A(\log T+\log(1/v))
$$
其中 $A$ 只依赖已固定的常数。由 Cauchy，
$$
 Q((D+6)K)^2
 \le Q(2A\log T)\, Q(2A\log(1/v)).
$$
第一项用 $D_a=22A$ 和 (2) 得至多 $e^\eta$。第二项写 $u=2A\log(1/v)$。由 $e^{uX}-1\le uXe^{ub}$ 及 $\mathbb EX\le\sqrt v$ 得
$$
 Q(u)\le1+2A\log(1/v)\,v^{1/2-2A b}.
$$
将 $b_a$ 缩小到 $22A b_a\le1/4$。因 $v\le(11 b_a)^2$ 且 $v^{1/4}\log(1/v)\to0$，再缩小 $b_a$ 可使第二项也至多 $e^\eta$。得到 (6)，其中各常数的选择没有依赖 $m$ 或未知的 $S_2$。

## 4　合并全部支撑大小

由 (6)，343 式 (2) 给出截断展开，误差为 $o(\alpha^2 v/L)$。用 342 式 (6) 的第二条将 $f_J$ 换回 $f$，损失至多 $C_a e^{-cJ}\alpha^2 v=o(\alpha^2 v/L)$。再用该式第一条抑制三项及以上支撑。由于 $\alpha^2 v/L=2t^2 L S_2$，这些高阶支撑的总绝对值至多 $d\,t^2 L S_2$。结合 (4)、(5) 有
$$
 \alpha-F_R(\alpha)\ge (4d-d-d-o(1))t^2 L S_2\ge d\,t^2 L S_2 .
$$
若 $Tr\to0$，则 $b\to0$，(5) 和 342 第 4 节末尾将两处 $d$ 误差都换成 $o(1)$，即得 (3)。

## 5　非常小的水平与例子

若 $0<\alpha<m^{-10}$，置 $H=\log(1/\alpha)>10T$，则 $L\le1.1H$。对充分大 $m$，(2) 给出 $r\le1/6000$，又 $H\ge1000$。故 $r L\le H^2/(1000(H+\log L))$，用 [230](../230-growing-constants.md) 第 1 节的结论即有 $\alpha-F_R\ge t^2 L S_2/200$。取 $d_a=\min(d,1/200)$ 即可。本段使用早期小水平估计。固定显著性水平下的结论只用前四节。

举例取 $m$ 为 6 的倍数，借用 [335 第 1 节](../331-339/335-critical-scale.md) 的三方向 Gram 矩阵 $D'$ 和两个正单纯形块的直和 $S$，令
$$
 R=uD'+(1-u)S,\qquad u=\frac1{T(\log T)^2}.
$$
相关阵有两个独立的零方向，三方向之间的相关符号乘积为负。因 $r\le u+1/(m/2-1)$，(1) 最终成立。非对角相关在同一方向内是 $(1+o(1))u$，在不同方向间是 $-(1/2+o(1))u$，故 $S_2\sim m^2 u^2/4$。对固定 $\alpha\in(0,1)$ 由 (3) 得
$$
 \alpha-F_R(\alpha)\sim
 \frac{\alpha^2 B(\alpha)}{\log m\,(\log\log m)^4}.
$$
这一例子的 $r T^2\to\infty$，且 $T^2 m^{-2}\sum_{i,j}\rho_{ij}^2\sim1/(2(\log T)^4)$，分别超出 139 的最大相关条件和 339 的平均相关平方下界。
