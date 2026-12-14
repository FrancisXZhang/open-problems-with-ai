# 437　一个结束时间可供整组不同的检验使用

2026-12-14。局部解析证明草稿，待独立复核。这里保留 [428](428-weight-clocks.md) 中的全部真实检验，无须组内完全相同。下标的结束时间改用所属组的总重确定。组的数目、每组的项数以及组内单项的最小权重均不另作限制。

## 1　条件

给定确定分组 $g$，记 $b_g=\sum_{i\in g}w_i,\ T_g=\log(1/b_g),\ T_i=T_{g(i)}$。每组取一个单位向量 $v_g$，允许在扩大的底层高斯空间选取。对 $P$ 充分大，假设
$$
 \begin{aligned}
 &\min_g T_g\ge 2P^8,\qquad
 (1-|\langle a_i,v_{g(i)}\rangle|)T_i\le P\quad\text{对所有 }i,\\
 &D_*=\sum_{r_{ij}>P^{-16}}w_iw_j e^{\min(T_i,T_j)}\le e^{P/2}.
 \end{aligned}\tag{1}
$$
则 428 式 (2)、(3) 均成立。在 $P\to\infty$ 时，[435](435-weight-necessity.md) 的必要条件和 [436 第 1 节](436-many-scales.md) 的严格余量判据也成立。这里检验、相关矩阵以及可保留权重都用全部原下标。

$D_*$ 的同组项合计至多 $\sum_g b_g=1$，与每组有多少项无关。如果所有跨组绝对相关趋零，$\max_g b_g\to0$，并且组内第一行的乘积有固定上界，可让 $P$ 充分缓慢趋于无穷。若每组只有一项，则 $D_*=D$，且可取 $v_g=a_i$。

## 2　很晚的点不再有显著总贡献

置 $\Delta=P^{3/2}$，$X_g=\langle v_g,Y\rangle$，
$$
 K_*=\bigcap_g\{|X_g|< z(T_g+\Delta/2)\}.
$$
并集界给 $\Pr(K_*^c)\le\sum_g b_g e^{-\Delta/2}=e^{-\Delta/2}$。写 $W_i=-\log p_i$，则
$$
 \boxed{\qquad
 \mathbb E\!\left[\mathbf1_{K_*}\sum_i
 w_i e^{W_i}\mathbf1_{\{W_i\ge T_i+\Delta\}}\right]\le C\sqrt P e^{-cP}.
 \qquad}\tag{2}
$$
固定 $i$，写 $T=T_i$，$r=|\langle a_i,v_{g(i)}\rangle|$。给定 $W_i=u\ge T+\Delta$，所属组 $|X_g|$ 的分布为 $|r z(u)+\sqrt{1-r^2}N|$。由 $z'(u)\ge1/\sqrt{2(1+u)}$ 与 $z(u)\le\sqrt{2u}$，
$$
 r z(u)-z(T+\Delta/2)
 \ge\frac{u-T}{2\sqrt{2(1+u)}}-\frac{P\sqrt{2u}}{T}
 \ge c_1\frac{u-T}{\sqrt u} .
$$
最后一步因 $Pu/[T(u-T)]\le P/T+P/\Delta\to0$。若 $r=1$ 则条件下 $K_*$ 不可能发生。否则 $1-r^2\le2P/T$，故
$$
 \Pr(K_*\mid W_i=u)
 \le\exp\left(-c_2\frac{T(u-T)^2}{P u}\right)
 \le\exp(-c_3(u-T)/\sqrt P).
$$
用 $T(u-T)/u\ge\Delta/2$。$W_i$ 的密度 $e^{-u}$ 正好抵消 (2) 中的 $e^u$，将尾界从 $T+\Delta$ 积到无穷再按权重相加即得 (2)。该论证无须任何组内或组间独立性。

## 3　修改上界证明

在 [433](433-weight-bound.md) 的分段中把分点两边的删除宽度由 $P$ 增为 $\Delta$。同组的下标一起保留或删除，删去质量至多 $2\Delta/W=2P^{-1/2}$，对应的概率乘 $h$ 至多 $O(P^{-1/2}/\epsilon)=o(\epsilon)$。时段宽度仍为 $W=P^2$。对于任一时刻，已经经过所在段右端点的所有下标，其得分总和都至多为 (2) 中的随机和（不含指示），因为活跃时 $t\le W_i$。除去 $K_*^c$ 和 (2) 中随机和超过 $\epsilon h/4$ 的样本，这些得分同时至多 $\epsilon h/4$。例外概率乘 $h$ 为 $o(\epsilon)$，使用 $h\le P$。

早段方差估计中的 $w_*D$ 改为 $e^{-\min T_g}D_*$。[429](429-moving-set.md) 的高次矩积分中，活跃下标仍满足 $t\le T_i-P$，强相关项之和至多 $2e^{-P}D_*$。在 433 第 3 节最后一次求和时，$i$ 在本段、$s$ 在以后各段就有 $a_j\le\min(T_i,T_s)-P$，故 $\sum_j L_{J_j}\le e^{-P}D_*$。其余各步只用 430 的冻结估计和 431、432 的局部比较，不使用 $T_i=\log(1/w_i)$。在 433 第 2 节若原系统过线，未结束部分至少为 $(1-5\epsilon/4)h$，扣除 $O(hP^{-1/2})$ 和网格误差后仍至少为 $(1-2\epsilon)h$。于是上界成立。

## 4　修改必要条件

在 435 第 2 节，若 $s=O(P^8)$，仍用 $s^2(\rho^2+e^{-\min_g T_g}D_*)\to0$。当 $s/P^8\to\infty$，删去的边界下标质量为 $o(1)$。对于 $T_i<7s/8$ 的下标，支撑 $W_i\ge s$ 保证 $W_i\ge T_i+\Delta$。在 $K_*$ 上用第 2 节的条件概率界，因 $f_i$ 可以只依赖有符号的 $Z_i$，这里分别给定正负号，所得界相同。于是在 435 的记号中
$$
 \sum_{T_i<7s/8}\lambda_i
 \le K_0\Pr(K_*^c)+\sum_{T_i<7s/8} w_i\mathbb E[f_i\mathbf1_{K_*}]
 \le K_0 e^{-\Delta/2}+e^{-c_3 P}=o(1).
$$
剩余论证用 435 式 (2) 去掉这部分，再按第 3 至 5 节保留更新损失，得到相同的平方和必要条件。436 第 1 节只使用该必要条件及相对上界，故也适用。
