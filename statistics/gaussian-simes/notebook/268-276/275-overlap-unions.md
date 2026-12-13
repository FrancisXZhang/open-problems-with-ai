# 275　不等权重下允许部分强相关，并保留重复过线的修正

2026-12-13。解析证明草稿，待独立复核。前四篇 [268](268-light-mass.md) 至 [271](271-weak-expansion.md) 先处理所有非对角相关都很小的分支。[272](272-sparse-windows.md) 至 [274](274-hub-correction.md) 放宽相关条件。本篇汇总并给出两个例子。没有得到显式的水平起点，未核定优先权，一般双侧高斯 Simes 猜想仍未解决。

## 1　陈述

固定实数 $L\ge1,\ 0\le\gamma<2,\ H_0\ge1,\ 0<\kappa\le1/2$。设 $Z\sim N_m(0,R)$，$R$ 半正定、对角为 1，$p_i=2\Phi(-|Z_i|)$，$w_i>0$ 合计为 1。记
$$
 \begin{aligned}
 a&=\Phi^{-1}(1-\alpha/2),\qquad r_{ij}=|\rho_{ij}|,\qquad
 t_i=\alpha w_i,\quad I_i=\{p_i\le t_i\},\\
 F&=\Pr\{\exists C\ne\varnothing:\ \max_{i\in C}p_i\le\textstyle\sum_{i\in C}t_i\},\\
 P_{ij}&=t_i+t_j-F_{ij},\qquad D_2=\sum_{i<j}P_{ij}.
 \end{aligned}
$$
$F_{ij}$ 只允许在 $i,j$ 中选取非空子集，保留原质量。主张存在仅依赖固定参数的整数 $k_0$ 和正数 $\delta,\alpha_0,c_0$，使得在
$$
 \begin{gathered}
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma},\\
 \sum_{j\ne i:\ r_{ij}\ge\delta}r_{ij}^2\le H_0\quad(\forall i),
 \qquad \lambda_{\min}(R_S)\ge\kappa\quad(1\le|S|\le k_0)
 \end{gathered} \tag{1}
$$
下，对 $0<\alpha\le\alpha_0$ 有
$$
 \boxed{\quad F\le\alpha-c_0 a^2\alpha^2\sum_{i<j}w_iw_j\rho_{ij}^2.\quad} \tag{2}
$$
等号 $F=\alpha$ 当且仅当 $R=I$。这里可先合并完全重复或反号的方向，检验条件和等号条件均施加在合并后的系统。两项相关允许正负，整体矩阵可以奇异。若只假设每行全部非对角相关平方和至多 $H_0$，即自动满足 (1) 中的行条件。若整阵最小特征值至少为 $\kappa$，也自动满足最后一个条件。

**等权推论。** 对任意固定 $1\le\gamma<2$，令 $L=\gamma$。原检验数 $n\le\alpha^{-\gamma}$ 时，合并重复项，每个组的权重等于组内检验数除以 $n$，于是两个权重条件都满足。故若合并后的相关矩阵满足 (1) 下行，则
$$
 \Pr\{\exists k\le n:\ p_{(k)}\le k\alpha/n\}\le\alpha .
$$
合并不改变是否拒绝，因为可补入同组的其他成员。允许组人数相差很大。这里接近 2 的指数依赖于相关结构条件。[267](../262-267/267-two-pass.md) 的 $19/20$ 适用于任意相关矩阵，两者适用范围不同。本篇没有把任意相关下的指数提高到 2。

## 2　两项余量如何修正

置 $U=1+L,\ \lambda_*=\kappa/(2-\kappa),\ x_i=\log(t_i)/\log(\alpha)$。用 [274 式 (1)](274-hub-correction.md) 的
$$
 \begin{aligned}
 J_{ij}&=x_i+\frac{(\sqrt{x_j}-r_{ij}\sqrt{x_i})_+^2}{1-r_{ij}^2}
 \quad(x_i\ge x_j),\\
 A_i&=\{j:\ x_j<x_i,\ r_{ij}\ge1/(2\sqrt U),\
                    J_{ij}-x_i\le\lambda_*/2\}.
 \end{aligned}
$$
令 $\mathcal A$ 为这些有向边对应的无序对集合。更精确的结论是沿 (1) 下的 $\alpha\downarrow0$ 一致有
$$
 \boxed{\quad\alpha-F=
 \sum_{\{i,j\}\notin\mathcal A,\ i<j}P_{ij}
 +\sum_i\Pr\left(I_i\cap\bigcup_{j\in A_i}I_j\right)
 +o(D_2).\quad} \tag{3}
$$
当 $D_2=0$ 时按精确等号理解。若每个 $A_i$ 至多有一项，则由 274 式 (3) 可简化为 $\alpha-F=D_2+o(D_2)$。同一个轻项有多个较重伙伴时，使用并事件可以避免重复计算。第 4 节给出不能总是简化的例子。

## 3　推导

取 $M=8L+10$，按 272 式 (1) 选取 $K,D,J,k_0$。取 $\delta$ 同时满足 272 第 1 节、273 第 3 节和 270 第 1 节的限制。所有强边均指 $r_{ij}\ge\delta$。用 [268](268-light-mass.md) 的 $B_T$，逐样本写为
$$
 I_{[m]}=\sum_{|T|<K} B_T+H_K .
$$

1. [272](272-sparse-windows.md) 给出 $|\mathbb E P(Z)H_K|\le C\alpha^M$，允许任意至多四次的单项式。其推导在近门槛位置的回归中使用了小子阵的谱下界。由 273 式 (4)，$D_2\ge c_L a^2\alpha^2\sum_{i<j}w_iw_jr_{ij}^2$。若 $\mu=\max_{i\ne j}r_{ij}\ge\alpha^{L+1}$，即得 $\mathbb E H_K=o(D_2)$。若 $0<\mu<\alpha^{L+1}$，在独立阵到实际矩阵间按 271 第 3 节插值，(1) 一路成立。故余项同样为 $o(D_2)$。若 $\mu=0$ 或 $m=1$，独立等号直接成立。
2. 一项给 $\alpha$，两项给 $-D_2$。在 $3\le |T|<K$ 中，图不连通的期望绝对值之和为 $o(D_2)$，由 [273](273-chain-exponents.md) 的链求导和固定强边估计得到。
3. 图连通的部分由 [274 第 4 节](274-hub-correction.md) 与属于 $\mathcal A$ 的两项放在一起。极限中若多条强边有同一最优倾斜，其非零系数只能落在共同端点。条件于该端点单独成功，叶子项的容斥给出并事件，得 (3)。

最后 $|A_i|\le 4UH_0$，所以每个并事件的概率至少为各相交概率之和除以 $4UH_0$。再用 274 式 (3) 的单边比较与每项 $P_{ij}\ge0$，
$$
 \alpha-F\ge\frac{D_2}{4UH_0}-o(D_2).
$$
这与 273 式 (4) 合起来得到 (2)。

## 4　逐对求和会差一倍的例子

取三个独立标准正态 $X,Y,E$，令
$$
 Z_1=X,\qquad Z_2=Y,\qquad Z_3=(2X+2Y+E)/3,
 \qquad w_3=\alpha^{3/2},\quad w_1=w_2=(1-w_3)/2 .
$$
相关矩阵最小特征值 $1-2\sqrt2/3>1/20$，非对角行能量不超过 $8/9$。$L=\gamma=3/2,\ \kappa=1/20,\ H_0=1$ 时，(1) 最终成立。因 $x_1,x_2\to1,\ x_3=5/2$，且 $(2/3)\sqrt{5/2}>1$，有 $A_3=\{1,2\}$，其余为空。给定 $|Z_3|\ge z_{t_3}$，两个伙伴各自单独成功的条件概率趋于 1，因为调号后条件均值至少为 $2z_{t_3}/3$，比各自门槛多出趋于无穷的量，条件方差固定。故
$$
 \Pr(I_3\cap I_1)\sim\Pr(I_3\cap I_2)\sim
 \Pr(I_3\cap(I_1\cup I_2))\sim\alpha^{5/2}.
$$
由 (3) 及 274 式 (3)，
$$
 D_2\sim 2\alpha^{5/2},\qquad \alpha-F\sim\alpha^{5/2}.
$$
还可直接复核第二式。只用前两项时拒绝概率为 $\alpha-t_3$，因为它们独立。新增拒绝在 $I_3$ 上的概率至多 $\Pr(I_3\setminus I_1)=o(t_3)$。在 $I_3^c$ 上，新增拒绝要求某个原有成员的 p 值落在长 $t_3$ 的上移区间，且第 3 项也达到共同门槛，故 274 式 (2) 的区间证明给 $o(t_3)$。因此即使没有任何渐近矩阵奇异性，也会发生一倍的重复。取 $\alpha=(1/n)^{2/3}$，$n$ 为奇数，可用两个各复制 $(n-1)/2$ 次的检验和一个单项得到完全相同的等权例子。

## 5　含固定强相关且整阵奇异的增长例子

令 $S_N$ 的对角为 1，非对角均为 $-1/(N-1)$，并取
$$
 R=S_N\otimes
 \begin{pmatrix}1&9/10\\9/10&1\end{pmatrix}.
$$
秩为 $2(N-1)$。每行非对角平方和为 $0.81+1.81/(N-1)$。任取至多 $k_0$ 项，补齐所触及的二项组。补齐后的子阵最小特征值至少为 $(1-(k_0-1)/(N-1))/10$，因而原子阵也有此下界。取 $H_0=1,\ \kappa=1/20$，对充分大的 $N$ 满足 (1) 的相关条件。

例如取 $N=\lfloor\alpha^{-3/2}/4\rfloor$，一项复制 $2N$ 次，其余 $2N-1$ 项各保留一次。原检验数为 $4N-1$，合并后的最大权重趋于 $1/2$，最小权重为 $1/(4N-1)$。可用 $L=\gamma=3/2$。这里既有固定的 $0.9$ 相关，又有跨组的负相关，还存在严格线性约束。例子只说明假设相容，不给出实际可用的起始 $N$。

## 6　独立核查的入口

* [268](268-light-mass.md)、[269](269-window-integral.md) 用分类和光滑换元处理许多轻项。检查见 [271 第 5 节](271-weak-expansion.md)。
* [272](272-sparse-windows.md) 的相关图求和及 [274](274-hub-correction.md) 的连通集合合并，见[枚举](../checks/audit_window_graphs.py)与[输出](../results/window-graphs-checks.txt)。
* [273](273-chain-exponents.md) 的链求导与 274 的三个位置倾斜比较还需解析复核。选定标量和矩阵代数见[查询](../overlap-lemmas.smt2)与[输出](../results/overlap-lemmas-checks.txt)。

五项程序没有形式化概率论部分。尤其需要核查在分类系数随样本移动时的换元、连通集合各自的小量在全体上的一致性，以及不能给整阵加正定假设的步骤。
