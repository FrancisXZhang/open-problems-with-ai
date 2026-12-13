# 45　相关绝对值与 1 保持固定距离时，任意权重的小水平比较

2026-12-13。证明草稿，尚未独立复核。以下与 [46](46-promotion.md)、[47](47-overlap.md) 连读。只依赖此前的 [35](35-weighted-weak.md) 和正态尾初等估计，允许协方差奇异。目标是把 42 在小水平的弱相关假设放宽。

## 1　陈述和分类

**命题。** 固定 $n$ 和 $0<\kappa<1$，存在 $\alpha_0(n,\kappa)>0$，使得任意 $n$ 个联合中心高斯变量 $Z_i$，方差为 1，各 $|\rho_{ij}|\le1-\kappa$（$i\ne j$），以及任意正质量 $t_i$ 满足 $\sum t_i=\alpha\le\alpha_0$，都有
$$
F=P(\exists S\ne\varnothing:\max_{i\in S}p_i\le t(S))\le\alpha,\qquad
p_i=G(|Z_i|),\quad G=2\bar\Phi,\quad t(S)=\sum_{i\in S} t_i .
$$
有非零相关时严格。先合并完全相同的 p 值，可允许每个方向任意复制。没有给出可用的 $\alpha_0$，也未覆盖不同方向任意接近重合的情况。

反设有 $\alpha\to0$，非独立且 $F\ge\alpha$ 的序列。按 $b_i=z_{t_i}=G^{-1}(t_i)$ 非降序排列。写 $r_{ij}=|\rho_{ij}|$，取子列使所有相关、分位数比及 $r_{ij}b_j/b_i$（$i<j$）有扩展实极限。称 $i<j$ 为强对，若最后一个量极限严格为正，包括无穷。其余称弱对。若无强对，35 已得矛盾。

写 $I_i=\{p_i\le t_i\}$，$J_{ij}=P(I_i I_j)$，此处事件并列书写表示取交。定义
$$
K_{ij}^2=b_j^2+\frac{(b_i-r_{ij}b_j)_+^2}{1-r_{ij}^2},\qquad
K=\min_{i<j,\ \text{强对}} K_{ij},\qquad
f(r)=\frac{1-r}{1+r}.
$$
$K_{ij}$ 是两个带相容符号的投影同时达到 $b_i,b_j$ 所需的最小高斯向量长度。先满足第二条，再用其正交残差满足第一条即可。因 $b_j\ge b_i$，第二条取等达到最小值。异号不会减小所需长度。特别地
$$
J_{ij}\ge t_j\,\bar\Phi\!\left((b_i-r_{ij} b_j)/\sqrt{1-r_{ij}^2}\right),\qquad
K_{ij}^2\le b_j^2+f(r_{ij}) b_i^2\le b_j^2+b_i^2. \tag{1}
$$
第一式直接条件于 $|Z_j|\ge b_j$ 并只取同向尾部。

再取子列使 $\lambda_i=\lim b_i/K$ 存在。称绝对值为 $O(e^{-(1+c)K^2/2})$ 的量为可略误差，记 $\mathcal E$，$c>0$ 可逐处缩小，沿子列固定。此记号在 45 至 47 中通用。有限多个这样的量之和仍可略。取到 $K$ 的强对，其 $J_{ij}\ge e^{-K^2/2-o(K^2)}$，应用 (1) 和正态尾下界即可。

分成三组
$$
H=\{i:\lambda_i\le1/\sqrt2\},\qquad
B=\{j:1/\sqrt2<\lambda_j\le1\},\qquad
L=\{j:\lambda_j>1\}.
$$
删除 $L$ 只引入可略误差，因为逐项删除的概率变化至多为 $C_n t_j$，见 42 第 2 节。$H$ 内部全为弱对。否则由 (1) 只能两端 $\lambda_i=\lambda_j=1/\sqrt2$，但此时强对要求 $r_{ij}$ 有正极限，使上界严格小于 $K^2$。故 $B$ 非空。设 $V=t(B)$。则 $V^2 e^{o(K^2)}=\mathcal E$，且若 $H$ 非空，$V/\min_{h\in H}t_h$ 按 $K^2$ 指数趋零。此分组不要求 $K$ 与 $z_\alpha$ 同量级。

## 2　分解拒绝概率

用 $R_X$ 表示只用下标集 $X$、原质量的拒绝事件，$F_X=P(R_X)$，空集事件恒假。对 $j\in B$ 写
$$
C_j=\{i\in H:(i,j)\text{ 强}\},\quad W_j=H\setminus C_j,\qquad
L_j=\max_{i\in C_j\ \cup\ \{l\in B:\ l<j,\ \lambda_l<\lambda_j,\ (l,j)\text{ 强}\}}J_{ij}
$$
（空时取零）。这里同时计入 $B$ 内分位数极限比例不同的强对。另设
$$
N_j=\{i\in B:i<j,\ \lambda_i=\lambda_j,\ (i,j)\text{ 强},\ K_{ij}/K\to1\},\quad
Q_j=\sum_{i\in N_j}J_{ij}.
$$
所有强对的 $K_{ij}/K$ 经取子列有极限。$U_{<j}$ 是所有 $i\in B,i<j$ 的 $I_i$ 的并。定义
$$
G_{ij}=P(t_i<p_i\le t_i+t_j,\quad t_j<p_j\le t_i+t_j).
$$

先用 [46](46-promotion.md) 定义的 $A_j(H)$ 计入含有 $H$ 项的新成功集。第 46 篇将证明
$$
P(R_H^c,\ \exists\text{成功集与 }H\text{ 相交})\le
\sum_{j\in B}t_j A_j(H)+\mathcal E . \tag{2}
$$
这里及下文只用 $H\cup B$。其余拒绝可用 $P(R_B R_H^c)$ 作上界。后者先计 $B$ 内首次出现单项成功的概率，再计没有单项成功的情形。由 [47](47-overlap.md) 将得
$$
P(R_B,\ \forall i\in B:\ I_i^c)\le\sum_{j\in B}\sum_{i\in N_j}G_{ij}+\mathcal E . \tag{3}
$$
因而
$$
F\le F_H+\sum_{j\in B}
\left[t_j+t_j A_j(H)-P(I_j(R_H\cup U_{<j}))
   +\sum_{i\in N_j}G_{ij}\right]+\mathcal E . \tag{4}
$$

### 各个概率项的上界与下界

第 46 篇还给出
$$
t_j A_j(H)\le t_j A_j(W_j)+o(1)L_j . \tag{5}
$$
对任意 $X\subseteq H$，令
$$
D_X=\sum_{\{i,l\}\subseteq X} P_{il},\qquad
P_{il}=t_i+t_l-F_{\{i,l\}} .
$$
将这个定义也用于 $X=W_j\cup\{j\}$。二元亏量 $P_{il}\ge0$，见 35 第 2 节。注意 $D_X$ 是二元亏量之和。由 35，有 $F_H\le t(H)-D_H/2$。第 46 篇将证明在 $W_j$ 内
$$
t_j A_j(W_j)-P(I_j R_{W_j})\le
 o(1)D_H-\tfrac12\sum_{i\in W_j}P_{ij}+\mathcal E . \tag{6}
$$
不能把分位数比值受控的比较直接用于涉及 $C_j$ 的系统。

第 47 篇还将证明，存在常数 $c_1>0$，使
$$
P(I_j(R_H\cup U_{<j}))-P(I_j R_{W_j})-\sum_{i\in N_j}G_{ij}
\ge c_1(L_j+Q_j) . \tag{7}
$$
此式扣除已计入 (6) 的弱对部分。所有空集均按零处理。

## 3　结论

将 (5) 至 (7) 代回 (4)，因 $n$ 固定，得到
$$
F\le\alpha-\tfrac14 D_H
-\tfrac{c_1}{2}\sum_{j\in B}(L_j+Q_j)+\mathcal E .
\tag{8}
$$
这样任一达到 $K$ 的强对都已计入 $L_j$ 或 $Q_j$。其联合概率严格大于任一可略误差的绝对值，(8) 与 $F\ge\alpha$ 矛盾。

第 2 节各估计的证明及其假设属于本证明的一部分，需要和 46、47 一起检查。
