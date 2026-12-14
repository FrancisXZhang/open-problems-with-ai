# 503　多组检验在高水平下的中央区间

2026-12-14。解析证明草稿，待独立复核。使用 [500](500-cluster-question.md) 和 [501](501-majority.md) 的符号，改造 [174](../142-181/174-core.md) 的一组区间构造。固定 $n,\lambda$，设不同组间的绝对相关至多 $\rho_0<1$。允许奇异，组内直径 $\Delta\to0$，$\alpha\uparrow1$，$a=z_\alpha\downarrow0$。在 501 中固定 $\alpha_*=1/2$。

## 1　每组选取一个实际代表

按组内的 $\pi_i$ 计质量，$s_{ik}=s(u_i,u_k)$。在每组取
$$
 \begin{aligned}
 B_j&=\min\{b\ge0:\ \exists i\in C_j,\ \pi\{k:s_{ik}\le b\}\ge1-b\},\\
 r_j&=\min\{r\ge0:\ \exists i\in C_j,\ \pi\{k:s_{ik}\le r\}\ge0.85\}.
 \end{aligned}
$$
后式取到最小值的一个成员作为 $h_j$，平局按固定顺序。令 $B=\max B_j$，$r=\max r_j$。有 $r_j\le B_j\le\Delta$。实现两个最小值的球相交，所以从 $h_j$ 计距离 $s_i$ 时，至少 $1-B_j$ 的组内质量有 $s_i\le 3B_j$，全组有 $s_i\le\Delta$。从而
$$
 \sum_{i\in C_j}\pi_i s_i\le4 B_j,\qquad
 \sum_{i\in C_j}\pi_i s_i^2\le 9B_j^2+B_j\Delta^2=o(B_j).
 \tag{1}
$$
当 $B_j>0$ 时有 $\pi\{i:s_i>B_j/2\}>B_j/2$。若 $r_j>0$，组中每个成员在 $r_j/2$ 以外的质量都大于 $0.15$。约定 $B_j=0$ 时该组与自身代表重合。

**目标。** 对 $\Delta$ 和 $a$ 都充分小，在任意这样的系统中有
$$
 \boxed{\quad F_h(\alpha)-F(\alpha)
 \ge c\left(aB+\min(a,r)\right),\qquad c>0 .\quad} \tag{2}
$$
常数与起点只依赖 $n,\lambda,\rho_0$。以下可设 $B>0$。分三步证明。先在本篇和 [504](504-strip-transfer.md) 保留代表系统的全部接受概率，误差为 $o(aB+\min(a,r))$。接着在 [505](505-spread-bonus.md) 或 [506](506-moving-bonus.md) 补上严格增量。只需沿任意序列抽子列证明正下极限，否则可选比值趋零或更小的失败序列。

## 2　中央区间的选择

在第 $j$ 组写 $Y=xh_j+V$，$x=X_j$。对固定 $V$ 令
$$
 z_i'=-\langle v_i,V\rangle/c_i,\qquad Z_i=c_i(x-z_i'),
 \qquad R_j=\sum_{i\in C_j}\pi_i(z_i')^2 .
$$
由 (1)，$\mathbb E R_j=o(B_j)$。去掉 $R_j>(\tau/100)^2$，在其余情况称本组的 $i$ 合格，若
$$
 |z_i'|\le20\sqrt{R_j},\qquad
 \pi\{k:|z_k'-z_i'|<l\}\ge 4l/\lambda\quad(0<l\le\tau). \tag{3}
$$
合格质量至少 $0.98$。第一条丢失至多 $1/400$。对满足第一条却违反第二条的每个中心取一个失败的开区间，按半径不增顺序选取，略过已覆盖的中心。所选开区间的重叠次数至多 2，因为含同一点且中心在同一侧的两个，先选者必覆盖后选者的中心。它们在 $[-20\sqrt{R_j}-\tau,20\sqrt{R_j}+\tau]$ 内，半径和至多为该区间长度。故第二条丢失至多 $8(20\sqrt{R_j}+\tau)/\lambda<0.01$。条件可用有理 $l$ 从下逼近检查。

任何合格者给出 $|x-z_i'|<a$ 的区间，其上**原系统**在 $a\le t\le a+\tau$ 都不成功。对 $t=a$ 至少缺少该项本身。对 $t=a+l$，式 (3) 中邻项的绝对投影均小于 $a+l$，缺失权重乘 $\alpha$ 后至少 $2l>\alpha-G(a+l)$。这与其他各组的取值无关。

## 3　控制平移的大小

选择绝对值最小的合格中心，记作 $d_j(V)$，平局按固定次序。若 $R_j$ 过大，定义 $d_j=0$ 但不使用此区间。记 $I_j=\{i\in C_j:s_i\le r_j\}$。合格者与 $I_j$ 的交至少有 $0.83$ 质量，故
$$
 |d_j(V)|\le \tau/5,\qquad
 |d_j(V)|\le H_j(Y):=4\sum_{i\in I_j}\pi_i|\langle v_i,Y\rangle|,\qquad
 \mathbb E H_j\le4r_j . \tag{4}
$$
第一项用 (3)，第二项用 $c_i>1/2$。$H_j$ 与 $x$ 无关，对全空间的 Lipschitz 常数至多 $4r_j$。按 501 式 (1)，固定至多两个有界正交坐标时，整个有界部分上的上确界对其余坐标取期望仍为 $O(r_j)$。
