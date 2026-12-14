# 439　由相关邻域决定每项的检查时间

2026-12-14。局部解析证明草稿，待独立复核。目标是允许一个检验同时与很多不同的检验高度相关，且各个邻域可以重叠。这里仍然限制了中间大小的相关系数。

## 1　结论

取有限维标准高斯 $Y$，单位实向量 $a_i$，$Z_i=\langle a_i,Y\rangle$，$r_{ij}=|\langle a_i,a_j\rangle|$。允许相同向量、负相关和奇异相关阵。有限个正权重 $w_i$ 合计 1。写
$$
 G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad z=T^{-1},\quad
 W_i=T(|Z_i|),\quad H_I(t)=e^t\sum_{i\in I}w_i\mathbf1_{\{W_i\ge t\}} .
$$
$T$ 只用于非负实数。省掉下标表示全体。置 $\mathcal M=\sup_{t\ge0}H(t)$，$F(\alpha)=\Pr(\mathcal M\ge1/\alpha)$。等权时即双侧高斯 Simes 的误报率。固定
$$
 0<\gamma\le1/6,\qquad \lambda=1/2+\gamma,\qquad
 P\ \text{充分大},\qquad A=P^{100/\gamma}.
$$
记
$$
 \begin{aligned}
 v&=\sum_{i,j}w_iw_j r_{ij}^2,\qquad
 b_i=\sum_{j:r_{ij}\ge1/P} w_j,\\
 U_i&=\min\left\{2+\log(P/w_i),\ 100P^2\log(4P/b_i)\right\},
 \qquad U_{ij}=\min(U_i,U_j).
 \end{aligned}
$$
求和含对角。假设
$$
 \boxed{\quad v\le e^{-10A},\qquad
 \sum_{\substack{i,j:\ U_{ij}^{-\lambda}<r_{ij}<1/P}}
 w_iw_j e^{3 U_{ij}r_{ij}}\le e^P .\quad}\tag{1}
$$
则存在只依赖 $\gamma$ 的常数 $C_\gamma$，使
$$
 \boxed{\qquad
 \sup_{0<\alpha<1}F(\alpha)/\alpha\le1+C_\gamma P^{-1/8} .
 \qquad}\tag{2}
$$
若 $K$ 是底层高斯空间内任意中心对称开凸集，$1+10P^{-1/8}\le h\le P$，同一证明给出
$$
 h\Pr(Y\in K,\ \mathcal M\ge h)\le\Pr(K)+C_\gamma P^{-1/8} .\tag{3}
$$
(2) 仍有正误差。[第 446 篇](446-neighbour-gap.md) 给出固定水平区间上的严格余量判据。若另有极小 p 值的概率上界，还可以缩短每项所需的检查时间，见该篇第 4 节。

## 2　一种便于使用的情形

若 $v\to0$，有固定 $c>0$，每一对或有 $r_{ij}\ge c$，或有
$$
 r_{ij}\le C(1+\log(1/\max(b_i',b_j')))^{-1/2-\xi},
 \qquad b_i'=\sum_{j:r_{ij}\ge c}w_j ,
$$
其中 $C,\xi>0$ 固定，则 (2) 的相对误差趋零。事实上由
$\|\sum_j w_j a_j a_j^\top\|_{\rm F}=\sqrt v$ 有 $b_i'\le c^{-2}\sqrt v$。取 $0<\gamma<\xi$ 且 $\gamma\le1/6$，先固定足够大的 $P\ge1/c$，则 $b_i\ge b_i'$，每个小相关最终都不超过 $U_{ij}^{-\lambda}$，(1) 第二个和为空。先让系统沿序列趋于极限，再让 $P$ 趋于无穷。

例如，若所有绝对相关系数都取自同一有限集合，且随机按权重独立抽取两项时相关系数非零的概率趋零，就有上述结论。只须用最小非零绝对相关作 $c$。等权时可有 $o(m^2)$ 个非零有序对，包含对角也无妨。

这允许每一项有任意多个与它强相关的邻项，即使邻项本身互不相似。所需的对数可以只涉及邻域的总权重。一个例子见 [447](447-edge-model.md)。

## 3　证明安排

* [440](440-median-time.md) 在给定一个投影后，只观察与它同向的强相关邻项。利用条件概率达到一半的时间，分别控制提前集中的概率和较晚首次过线的概率。
* [441](441-future-matrix.md) 将这些概率界转成一个随输入变化的矩阵范数界。
* [442](442-moving-width.md) 调节平滑时的噪声大小，在较长的时间区间内保持条件高斯的中心固定。
* [443](443-long-block.md) 对所有后续下标同时比较真实计数和每段起点的凸函数。
* [444](444-block-transfer.md) 控制当前这批下标引起的变化。
* [445](445-neighbour-bound.md) 衔接各段并证明 (2)、(3)。

主要区别见 [428](../428-438/428-weight-clocks.md) 与 [437](../428-438/437-cluster-times.md) 的时间选择。这里每个删除时间由条件概率确定，允许强邻项的绝对相关始终远离 1。下文 $C,c$ 为可逐行改变的正常数，允许依赖于固定的 $\gamma$。未给出实用的起始规模。
