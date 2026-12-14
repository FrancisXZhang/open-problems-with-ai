# 523　只需比较两张表刚出现分歧的一段半径

2026-12-14。局部证明草稿，待独立复核。沿用 [521](521-unrestricted-comparison.md)、[522](522-marginal-scale.md) 的记号。令 $N=n!$，$c_*=1/(2N)$。

## 1　选取一个排列

给定 $Y$，令 $f_2=\Pr_B(\psi_B<-2kR\mid Y)$。在 $M$ 上，用 [514](../512-520/514-radial-gaps.md) 式 (4) 配对 $-2kR\le\psi_B<0$ 和 $\psi_T\ge bR$，可得
$$
 \mathbb E[\mathbf1_M(f-f_2)]\le C_b kD/\beta .
$$
故在 $M\cap\{f_2<f/2\}$ 上，$f$ 的积分至多为右端的两倍。以下在 $M\cap\{f_2\ge f/2\}$ 上工作。固定次序，选第一个满足
$$
 Q^\sigma(Y,2kR)\ge c_* f
$$
的排列。它存在，因为这些排列的事件覆盖 $\psi_B<-2kR$。写
$$
 a_j=a_j^\sigma(Y,0),\qquad a_j^+=a_j^\sigma(Y,2kR),\qquad m=\min_j a_j.
$$
于是 $0<c_* a_j\le a_j^+\le a_j$，因为 $\prod a_j\le f$ 而 $\prod a_j^+\ge c_* f$。又有
$$
 c_* m\le\min_j a_j^+\le R . \tag{1}
$$
若最小值大于 $R$，可取 $R<x<\min(2R,\min_j a_j^+)$，与 $R$ 的定义矛盾。

对每个排列 $\sigma$，记 $E_\sigma$ 为下列联合事件。

1. $M$ 成立，$f_2\ge f/2$，选中的是 $\sigma$。
2. $\psi_T\ge bR$。
3. 对所有 $j$，$p_{B_j}>p^\sigma_j+2kR$。

条件于 $Y$，后两条的概率至少为 $\beta c_* f$，因两表独立抽取。每个 $E_\sigma$ 都蕴含 $\psi_T\ge0>\psi_B$。用 522 式 (1) 得
$$
 L\le o(D)+C_b' kD/\beta+(\beta c_*)^{-1}\sum_\sigma\Pr(E_\sigma). \tag{2}
$$

## 2　限制半径和回退时间

设 $H_T$ 为 $T$ 的各方向张成空间，$H_{TB}$ 为两表方向的联合张成空间。记 $P_H$ 为正交投影。令
$$
 r=\|P_{H_{TB}}Y\|,\qquad
 t=\log(\|P_{H_T}Y\|/R_T(\theta)),\qquad
 \theta=P_{H_T}Y/\|P_{H_T}Y\| .
$$
$R_T(\theta)$ 是沿该方向表 $T$ 的首次拒绝半径，区别于 522 的组内比例 $R(Y)$。在 $E_\sigma$ 上，由 514 式 (1) 有
$$
 t\ge\psi_T\ge bR\ge b c_*m>0 . \tag{3}
$$
给定 $A\ge1$ 和 $0<\gamma\le1/2$，可以只保留
$$
 0<t\le\gamma,\qquad tr^2\le A . \tag{4}
$$
去掉 $t>\gamma$ 的损失对固定 $\gamma$ 为 $o(D)$，见 514 式 (5)。去掉 $0<t\le\gamma$ 且 $tr^2>A$ 的损失至多为 $e^{n-A/4}D$。为证明后者，固定 $T,B$，在 $H_{TB}$ 内沿射线作代换
$$
 r'=r\exp\{-A/(2r^2)\}.
$$
$t$ 减少 $A/(2r^2)<t/2$，两表仍有原来的分歧。对数半径上的导数为 $1+A/r^2\ge1$。维数至多 $2n$，$A/r^2<\gamma$，且 $r^2-r'^2\ge A/2$。原对数半径密度与新密度之比至多 $e^{n-A/4}$。积分后对两表平均即得。这里 $A$ 会先取大，再固定充分小的 $\gamma$。

## 3　后文的回退

对 $0\le v\le t$，定义
$$
 Y_v=Y-(1-e^{v-t})P_{H_{TB}}Y .
$$
表 $T$ 的对数半径参数变为 $v$，所以 $0\le\psi_T(Y_v)\le v$。表 $B$ 已选出的成员投影同时缩小，但其他候选成员可能有增有减。[524](524-forward-count.md) 将证明，除可控制的少量损失外，整个 $[0,t]$ 上都有 $R(Y_v)\ge c m$。之后还需处理同一 $Y_v$ 对应多种原始选择的问题，见 [525](525-inverse-count.md)。
