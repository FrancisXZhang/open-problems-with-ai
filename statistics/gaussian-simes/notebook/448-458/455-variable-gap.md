# 455　不同截止时间下的严格余量

2026-12-14。局部解析证明草稿，待独立复核。设 [448 式 (1)](448-variable-neighbours.md) 在固定 $\theta,\gamma$ 下成立，$P\to\infty$。允许用 [449 第 4 节](449-median-schedule.md) 的 $V_i,K_0$。规定 $h=1/\alpha$ 在 $(1,\infty)$ 的固定闭区间 $[h_-,h_+]$ 内。

## 1　结论

若 $h F(1/h)\to1$，任取 $s\to\infty$ 及固定 $B\ge1$，令
$$
 f_i=f_i(Z_i)\ge0,\quad \mathbb E f_i\le1,\quad
 f_i=0\ \text{在 }W_i<s\text{ 上},\qquad
 0\le d_i(Y)\le f_i,\quad \sum_i w_i d_i\le B,\qquad
 \lambda_i=w_i\mathbb E d_i .
$$
则
$$
 s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2\longrightarrow0 .\tag{1}
$$
特别地，若能选取 $n\to\infty$ 及确定性子集 $I$，使
$$
 \boxed{\qquad
 \sum_{i,j\in I} w_iw_j e^{n r_{ij}}\le C_0,\qquad
 n^2\sum_{i,j\in I}w_iw_j r_{ij}^2\ge c_0>0 ,
 \qquad}\tag{2}
$$
那么存在 $c>0$，使充分靠后的系统在所给水平区间满足 $F(\alpha)\le(1-c)\alpha$。这是 [436 第 1 节](../428-438/436-many-scales.md) 对 (1) 的推论，取 $s=n/8$。若无固定余量，由 448 式 (2) 可选取相对误报率趋于 1 的子列，产生矛盾。这里无需预先要求 $n/8$ 小于所有的 $V_i$。

## 2　提前结束项的处理

若 $s=O(A)$，则 $s^2v\to0$。只须沿子列证明 $s/A\to\infty$ 的情形。先证明 $\sum_{T_i<7s/8}\lambda_i=o(1)$。

对 $V_i<7s/8$ 的项，先限制在 $K_0$。由中心对称凸集的截面单调性，给定 $Z_i=x$ 且 $|x|\ge z(s)$ 时，
$$
 \Pr(K_0\mid Z_i=x)\le\Pr(K_0\mid W_i\ge V_i-1).
$$
因为 $f_i$ 只依赖 $Z_i$，由 449 式 (3)，
$$
 \sum_{V_i<7s/8}\lambda_i
 \le B\Pr(K_0^c)+\sum_{V_i<7s/8}
 w_i\mathbb E f_i\,\Pr(K_0\mid W_i\ge V_i-1)\le(B+1)P^{-3}.
$$

对 $T_i^0<7s/8$ 的项，仿照 [446 第 2 节](../439-447/446-neighbour-gap.md)。给定 $|Z_i|\ge z(s)$ 的任意位置，沿 $a_i$ 的投影比中位点时高出至少 $c_1\sqrt s$。入选邻项的投影增量至少 $c_1 s^{1/2-\theta}$。若正交残差距 $E_i(T_i^0,\cdot)$ 小于这个量的一半，沿用原见证 $u$，即使把门槛时间改到 $u+\log s$，该批邻项仍全数通过。这里 $z'$ 有界，且 $s^{1/2-\theta}\gg\log s$。由 440 式 (2) 和 306 式 (4)，
$$
 \sum_{T_i^0<7s/8}\lambda_i
 \le B\Pr(\mathcal M\ge s h)+2e^{-c_2s^{1-2\theta}}
 \le e B/(s h)+2e^{-c_2s^{1-2\theta}} .
$$
两式合并即得所需结论。另因 $0\le\lambda_i\le w_i$，删去分点附近项的 $\lambda$ 总质量也趋零。

## 3　应用此前的积分损失论证

[435 式 (2)](../428-438/435-weight-necessity.md) 对任意半正定 $D$ 满足 $\operatorname{tr}(D^2)=1$，给出 $u_i=s a_i^\top D a_i$ 的尾界 $\sum_{u_i>M}\lambda_i u_i\le C(B+1)/M$，$M\ge4$。因此上节删除不会影响 $\sum_i\lambda_i u_i$ 的极限。对剩余项的任意子集，检查 446 第 3 节的三个条件。

1. 在 $[s/3,2s/3]$ 里的完整段总长至少 $s/3-o(s)$，每段所选下标都属于 $R_j$。因为分点最大间距为 $O(s^{1/2+\theta+\gamma/2})=o(s)$，第一个不小于 $s/3$ 的分点 $a_*$ 满足 $a_*\sim s/3$。若没有留下任何项则无需论证。
2. [454 第 4 节](454-transfer-bound.md) 替换后，以全空间为初始区域，拒绝概率乘 $k$ 趋于 1。因此按段在继续区域更新得分的非负积分损失之和趋零。每段继续区域的高斯概率对辅助数取平均至少为 $1-1/h_--o(1)$。更新损失逐项非负，所以也控制所选 $\lambda$ 部分。
3. 在分点处 $b(a)$ 不减并趋于 1，延长误差期望由 442 式 (1) 趋零。继续区域在 $a_*$ 之后仍然包含于 $\{C_{a_*}^\lambda<h_+\}$。各段在替换前用了何种记录不影响这条包含关系，因为每次都保留了 $C_{I_j,a_j}\ge k$ 的预先检查。

因此 446 第 3 节的积分损失证明适用，得到 $\mathbb E|B_{a_*}^\lambda-\sum_i\lambda_i|\to0$。再按 435 第 5 节在 $u_i\le M$ 上计算二次型条件矩，并令 $M\to\infty$，得到 $\sum_i\lambda_i u_i\to0$。取 $D$ 与原始的 $\sum_i\lambda_i a_i a_i^\top$ 成正比即得 (1)，零矩阵时直接成立。

## 4　如何同时给很多项指定不同截止时间

可以预先取一族有限个半正定矩阵 $D_l$，$\operatorname{tr}(D_l^2)=1$，再给它们正数 $\pi_l$，$\sum_l\pi_l\le1$。记 $u_l=2048\log(P/\pi_l)$。对每个选用额外截止时间的下标 $i$，只须有某个 $l$ 使
$$
 V_i\ge5A,\qquad V_i\,a_i^\top D_l a_i\ge u_l .
$$
$V_i$ 取整数。未选的可以保留 $V_i=\infty$。取 $K_0$ 为所有 $\{Y^\top D_l Y-\operatorname{tr}D_l<u_l/4\}$ 的交。由 [380 第 2 节](../377-382/380-quadratic-tail.md) 的二次型上尾界，每个补集概率至多 $e^{-u_l/128}$，相加至多 $P^{-16}$。同一节对给定投影的计算在 $|Z_i|\ge z(V_i-1)$ 时，给出进入相应下水平集的条件概率至多 $2e^{-u_l/128}$，因为 $Z_i^2 a_i^\top D_l a_i\ge u_l$ 且 $\|D_l\|_{\rm op}\le1$。对下标按原权重求和即得 449 式 (3)。矩阵个数、方向和所覆盖的下标集均可随系统变化。
