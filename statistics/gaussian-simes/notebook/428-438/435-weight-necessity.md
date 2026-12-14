# 435　任意权重尺度上逼近等号的必要条件

2026-12-14。解析推导，待独立复核。本篇将 [401](../398-405/401-retained-squares.md) 的平方和限制转到 [428](428-weight-clocks.md) 的权重条件。可以有许多批检验在所研究的时间尺度之前就已经结束。

## 1　结论

取 428 式 (1) 成立且 $P\to\infty$ 的系统序列，取 $1<h_-\le h=1/\alpha\le h_+<\infty$。对任意 $s\to\infty$ 和固定 $K_0\ge1$，设
$$
 f_i=f_i(Z_i)\ge0,\quad \mathbb E f_i\le1,\quad
 f_i=0\ \text{在 } |Z_i|<z(s)\text{ 上},\qquad
 0\le d_i(Y)\le f_i,\quad \sum_i w_i d_i\le K_0 ,
 \quad \lambda_i=w_i\mathbb E d_i .
$$
这是 [398](../398-405/398-retained-labels.md) 的可保留权重定义，$w_i$ 改成原有的任意权重。若 $hF(1/h)\to1$，则
$$
 \boxed{\quad s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2\to0 .\quad}\tag{1}
$$
没有规定 $s$ 的上限。反过来若能选取这些数据，使该平方和乘 $s^2$ 的下极限为正，则有 $c>0$，使充分靠后的系统在所给水平区间满足 $F(\alpha)\le(1-c)\alpha$。否则由 428 式 (2) 可抽出相对误报率趋于 1 的子列。

## 2　删除极少权重的影响

由 $d_i\le K_0/w_i$ 和支撑条件，$\lambda_i\le K_0 e^{-s}$。当 $s=O(P^8)$ 时，(1) 立刻来自 $s^2(\rho^2+w_*D)\to0$。余下沿子列取 $s/P^8\to\infty$。去掉 [433 第 1 节](433-weight-bound.md) 中的边界下标，再去掉所有 $T_i<7s/8$ 的下标。后一类数目至多 $e^{7s/8}$。共去掉的 $\lambda$ 总重至多 $2/P+K_0 e^{-s/8}=o(1)$。

为说明乘 $s^2$ 后仍可忽略这部分，令 $D'$ 是任意半正定矩阵且 $\operatorname{tr}((D')^2)=1$，写
$$
 X=Y^\top D'Y-\operatorname{tr}D',\qquad u_i=s\,a_i^\top D'a_i .
$$
401 式 (2) 的条件四阶矩证明逐字适用于任意 $w_i$，因为只用 $\sum w_i\le1,\ \sum w_i d_i\le K_0$。故
$$
 \sum_{u_i>A}\lambda_i u_i\le C(K_0+1)/A\qquad(A\ge4).\tag{2}
$$
先固定 $A$ 再令 $A\to\infty$，删去部分对 $\sum_i\lambda_i u_i$ 的贡献趋零。下文对余下的权重及任意进一步删项证明 $\sum_i\lambda_i u_i\to0$。最终取 $D'$ 与原来的 $\sum_i\lambda_i a_i a_i^\top$ 成正比，即给出 (1)，零矩阵时直接成立。

## 3　在继续区域必须保留所有积分

使用 433 的替换检验，$K$ 为全空间。取 $a_*$ 为第一个不小于 $s/3$ 的分点，考察从这里到 $2s/3$ 的所有完整段。若余下权重全为零，后面无需论证。否则因这些项的 $T_i\ge7s/8$，每一个都在上述全部段中保留。用 $B_a^\lambda,C_a^\lambda$ 记 430 第 1 节对所选权重的得分，记 $\beta=\sum_i\lambda_i$。

固定以前的辅助均匀数，记第 $j$ 段后继续的中心对称开凸集为 $D_j$，$p_j=\Pr_Y(D_j)$。从 $a_j$ 到 $a_{j+1}$ 的更新损失为
$$
 J_j=\mathbb E_Y[\mathbf1_{D_j}
 (B_{R_j,a_j}-B_{R_j,a_{j+1}})]\ge0 .
$$
在 433 第 4 节保留这些非负项，结合该篇第 2、3 节和 $hF\to1$，有
$$
 \sum_j\mathbb E_v J_j=o(1),\qquad
 \mathbb E_v p_j\ge 1-1/h_- -o(1).
$$
第二式用替换后全部拒绝的概率上界 $(1+O(\epsilon))/k$，其中 $k=(1-5\epsilon)h$。因此对每个 $j$，有至少固定正比例的辅助数取值满足 $p_j\ge p_0$，其中 $p_0>0$ 固定。不同 $j$ 可以使用不同的辅助数集合。对所考察的段，还有 $J_j\ge J_j^\lambda\ge0$，其中 $J_j^\lambda$ 仅保留所选权重。此处用 393 式 (2) 逐项比较。

## 4　所选得分不可能有固定正部余量

若沿子列 $\mathbb E(C_{a_*}^\lambda-h_+)_+\ge\xi>0$，则对上述每一段，$D_j\subseteq\{C_{a_*}^\lambda<h_+\}$，由 433 式 (1) 的检查得到。按 [Royen 的高斯相关不等式，Latała 与 Matlak 定理 1](https://arxiv.org/pdf/1512.08776#page=1)，对 $D_j$ 与 $C_{a_*}^\lambda$ 的下水平集使用交概率下界，再对补集作层集积分，如 [399 第 3 节](../398-405/399-subset-gain.md)，得到
$$
 \mathbb E_Y[\mathbf1_{D_j}B_{a_j}^\lambda]
 \le \mathbb E_Y[\mathbf1_{D_j}\min(C_{a_*}^\lambda,h_+)]
 \le p_j(\beta-\xi+o(1)).
$$
因此 $p_j\ge p_0$ 时，$\beta p_j-\mathbb E_Y[\mathbf1_{D_j}B_{a_j}^\lambda]\ge c_1>0$。

给定这样的 $D_j$，固定 $b=b(a_j)$，令 $X_i=bZ_i+\sqrt{1-b^2}N_i$，$N_i$ 为额外独立标准正态。写
$$
 q_i(x)=\Pr(D_j\mid X_i=x),\qquad
 f_i^*(t)=\Pr(D_j\mid |X_i|\ge z(t)).
$$
在 $a_j\le t\le a_{j+1}$ 中，$-({f_i^*})'(t)=q_i(z(t))-f_i^*(t)$。由 398 式 (2)，对每个 $t$，除去 $\lambda$ 总重小于 $c_1/2$ 的项外，都有 $q_i(z(t))\ge\eta_0>0$。该式取 $\theta=3/4$，其证明用任意 $w_i$ 仍成立，因对例外集的加权和只用了 $K_0$、支撑及期望。按 [395 第 5 节](../390-397/395-strict-ratio.md) 的截面外推，有
$$
 -({f_i^*})'(t)\ge c_2\eta_0(p_j-f_i^*(t))/s .
$$
具体地，由 $q_i$ 偶且对数凹及 $q_i(0)\ge p_j$，将 $0,z(t)$ 的值外推至 $z(t+1)\ge(1+c_3/s)z(t)$，再用尾条件概率中至少 $e^{-1}$ 的质量在该点以外，即得这一估计。例外项仍有非负下降量。将其余项相加，利用 $\sum_i\lambda_i(p_j-f_i^*(t))\ge c_1$，得到每段 $J_j^\lambda\ge c_4 W/s$，最后增加 $b$ 时积分也不增。全部完整段的总长至少 $s/3-2W$。对辅助数平均后与第 3 节矛盾。

故 $\mathbb E(C_{a_*}^\lambda-h_+)_+\to0$。[400 第 2 节](../398-405/400-early-counts.md) 的凸函数集中引理和 430 式 (1) 给出 $\mathbb E|B_{a_*}^\lambda-\beta|\to0$。

## 5　直接用平滑得分检测二次型

再删去 $u_i>A$ 的项，$A$ 固定，仍记留下的权重为 $\lambda$。以上结论对这次选择仍成立。给定 $X_i$ 后取 $X$ 的条件期望，在双侧尾上积分得
$$
 \mathbb E[B_{a_*}^\lambda X]
 = b(a_*)^2 z(a_*) R(z(a_*))\sum_i\lambda_i\,u_i/s
 \ge c_5\sum_i\lambda_i u_i .
$$
又 $\mathbb E[B_{a_*}^\lambda X^2]\le C(1+A)^2$。可在增加独立噪声后的底层空间沿 $X_i$ 的单位方向使用 401 第 3 节的条件二阶矩证明，把 $D'$ 在新坐标上补零。该方向的二次型值为 $b(a_*)^2 u_i/s\le A/s$，且 $a_*\sim s/3$。用 $\mathbb E X=0$ 和 Cauchy 不等式，
$$
 |\mathbb E[B_{a_*}^\lambda X]|^2
 \le\mathbb E|B_{a_*}^\lambda-\beta|\,
     \mathbb E[(B_{a_*}^\lambda+\beta)X^2]\to0 .
$$
由 (2) 去掉 $A$ 的限制，完成第 2 节所需论证。
