# 446　邻域重叠时逼近等号的限制

2026-12-14。局部解析证明草稿，待独立复核。取满足 [439 式 (1)](439-neighbour-times.md) 的序列，$\gamma$ 固定，$P\to\infty$，$h=1/\alpha$ 在 $(1,\infty)$ 的固定闭区间 $[h_-,h_+]$ 内。

## 1　结论

设 $h F(1/h)\to1$。对任意 $s\to\infty$ 及固定 $K_0\ge1$，设
$$
 f_i=f_i(Z_i)\ge0,\quad \mathbb E f_i\le1,\quad
 f_i=0\ \text{在}\ |Z_i|<z(s)\ \text{上},\qquad
 0\le d_i(Y)\le f_i,\quad \sum_i w_i d_i\le K_0,\qquad
 \lambda_i=w_i\mathbb E d_i .
$$
则
$$
 s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2\longrightarrow0 .\tag{1}
$$
据此可直接使用 [436 第 1 节](../428-438/436-many-scales.md) 的矩阵判据。特别是，如果有 $n\to\infty$ 和确定性子集 $I$ 满足
$$
 \boxed{\quad
 \sum_{i,j\in I}w_iw_j e^{n r_{ij}}\le C_0,\qquad
 n^2\sum_{i,j\in I}w_iw_j r_{ij}^2\ge c_0>0 ,
 \quad}\tag{2}
$$
则存在 $c>0$，在上述水平区间且序列充分靠后时有 $F(\alpha)\le(1-c)\alpha$。事实上否则由 439 式 (2) 可选取相对误报率趋于 1 的子列。436 的推导只用 (1) 及高斯平移矩，故 (2) 排除了这条子列。

## 2　很早就结束的下标

当 $s=O(A)$，(1) 左侧至多 $s^2 v=o(1)$。其余只需沿子列处理 $s/A\to\infty$。在 [445](445-neighbour-bound.md) 中删除的下标总 $\lambda_i$ 质量为 $o(1)$。现在证明
$$
 \sum_{T_i<7s/8}\lambda_i=o(1) .\tag{3}
$$
这里无法用已结束的下标个数直接证明 (3)。

若 $T_i<7s/8$ 且固定 $|Z_i|=x\ge z(s)$，则 $x-z(T_i)\ge c_1\sqrt s$。按 [440](440-median-time.md) 翻正，若残差 $V$ 到 $E_i(T_i,\cdot)$ 的距离小于 $c_1\sqrt s/(2P)$，沿用该事件的某个见证 $u$，其中每个入选投影在实际样本上都至少为 $z(u)+c_1\sqrt s/(2P)$。因 $z'$ 有界且 $\sqrt s/P\gg\log s$，这些项在 $u+\log s$ 处仍然通过，故 $\mathcal M\ge s h$。由 440 式 (2)，给定该单项投影，$\mathcal M<s h$ 的概率至多 $2 e^{-c_2s/P^2}$，对两种符号均成立。于是
$$
 \sum_{T_i<7s/8}\lambda_i
 \le K_0\Pr(\mathcal M\ge s h)
     +2e^{-c_2s/P^2}\sum_iw_i\mathbb E f_i
 \le eK_0/(s h)+2e^{-c_2s/P^2} .
$$
最后用 306 式 (4)，证得 (3)。

## 3　变长区间上的积分损失

以下明确列出将 [435 第 2 至 5 节](../428-438/435-weight-necessity.md) 用于本篇所需的修改。取任意半正定 $D$ 满足 $\operatorname{tr}(D^2)=1$，置 $u_i=s a_i^\top D a_i$。435 式 (2) 与结束时间无关，故 $\sum_{u_i>B}\lambda_i u_i\le C(K_0+1)/B$，$B\ge4$。因此总 $\lambda$ 质量 $o(1)$ 的删除对 $\sum_i\lambda_i u_i$ 贡献 $o(1)$。删去第 2 节所列两部分，允许再取任意子集。

取 $a_*$ 为 445 中首个不小于 $s/3$ 的分点，考虑 $[s/3,2s/3]$ 内所有完整段。最大段长 $O(s^{1/2+\gamma/2})=o(s)$，总段长至少 $s/3-o(s)$，每一段的 $R_j$ 都包含全部留下的下标。由 445 第 2 至 4 节，以全空间作 $K$，替换后的拒绝概率乘 $k$ 趋于 1。故在每次更换凸函数之前的更新中，非负损失的期望总和为 $o(1)$。具体地，令 $D_j$ 为本段结束后的继续区域，$p_j=\Pr_Y(D_j)$，则
$$
 \sum_j\mathbb E_v\mathbb E_Y\left[\mathbf1_{D_j}
 \big(B_{R_j,a_j}-B_{R_j,a_{j+1}}\big)\right]=o(1),
 \qquad \mathbb E_v p_j\ge 1-1/h_--o(1).
$$
只在完整段求和，$v$ 下标指辅助均匀数。积分损失逐项非负，亦可在下界中只保留所选 $\lambda_i$。

若沿子列 $\mathbb E(C_{a_*}^\lambda-h_+)_+$ 有固定正下界，则 $D_j\subseteq\{C_{a_*}^\lambda<h_+\}$。按 435 第 4 节的高斯相关不等式及 [398 式 (2)](../398-405/398-retained-labels.md) 的条件截面下界，对 $p_j\ge p_0=(1-1/h_-)/2$ 的辅助数，在 $[a_j,a_{j+1}]$ 固定平滑系数 $b(a_j)$ 后，所选部分的积分下降速率至少为 $c_3/s$。该论证只要求 $t\le3s/4$、$a_*\sim s/3$、起点延长误差期望趋零和各段起点 $b$ 不减。这里延长误差由 442 式 (1) 保证。更新到 $b(a_{j+1})$ 时积分也不增加。由于每一段满足 $p_j\ge p_0$ 的辅助数概率均有固定正下界，将 $c_3(a_{j+1}-a_j)/s$ 求和并平均得到矛盾。

故该正部期望趋零。由 [400 第 2 节](../398-405/400-early-counts.md) 与 442 式 (1)，$\mathbb E|B_{a_*}^\lambda-\sum_i\lambda_i|\to0$。截去 $u_i>B$ 后，435 第 5 节对 $Y^\top D Y-\operatorname{tr}D$ 的条件二阶矩证明适用，因为 $b(a_*)\to1$ 且 $a_*\sim s/3$。得 $\sum_i\lambda_i u_i\to0$，先固定 $B$ 再令其趋于无穷。最后取 $D$ 与原始 $\sum_i\lambda_i a_i a_i^\top$ 成正比，零矩阵时直接成立，得到 (1)。

## 4　若能够另外控制最小的 p 值

有时可以远早于 $\log(1/w_i)$ 结束全部检查。取整数 $V\ge 5A$ 并要求
$$
 \sup_{1+10P^{-1/8}\le h\le P}
 h\Pr(\exists t\ge V:H(t)\ge h)\le P^{-1/8} .\tag{4}
$$
将 439 式 (1) 的 $U_i$ 换成 $\widetilde U_i=\min(U_i,V)$，$U_{ij}$ 也相应替换，保留 $v$ 的条件。则 439 式 (2)、(3) 仍成立。本篇式 (1) 对所有 $s\le V$ 仍成立，故式 (2) 只要 $n/8\le V$ 也仍然给出严格余量。

为验证这项推广，先按 440 第 1 节取原始 $T_i$，再用 $\widetilde T_i=\min(T_i,V)$ 作分段。逐一检查使用结束时间的地方。

* 仍有 $4A\le\widetilde T_i\le\widetilde U_i$。440 式 (3) 所要求的提前区间只会缩短，因为 $t-\Delta(t)$ 在 $t\ge4A$ 递增。441 式 (2) 只使用替换后的指数和及 $\widetilde U_i\ge a$。442 至 444 的比较不变。
* 在 445 第 2 节，先用 (4) 去掉 $\tau\ge V$。若 $\tau<V$ 且有已结束的下标，则该项 $\widetilde T_i+\Delta(\widetilde T_i)\le \tau<V$，必有 $\widetilde T_i=T_i$，故 440 式 (4) 仍适用。即使最后一个时间段的右端点超过 $V$，该段中只检查未来下标的估计也成立，因为该段没有未来下标。合并其余误差即得结论。
* 逼近等号时 (4) 只增加 $o(1)$ 误差。对 $s\le V$，$\widetilde T_i<7s/8$ 蕴含 $\widetilde T_i=T_i$，故本篇第 2 节的证明保持有效。第 3 节仍能在 $[s/3,2s/3]$ 中选完整段。最后 [436 第 1 节](../428-438/436-many-scales.md) 的矩阵判据只需 $s=n/8$。

例如有半正定矩阵 $D$，$\operatorname{tr}(D^2)=1$，且 $a_i^\top D a_i\ge\kappa>0$ 对每项成立，则由 [380 式 (2)](../377-382/380-quadratic-tail.md) 可取充分大的整数 $V\ge5A$，只要 $\kappa V\ge1024\log P$。此时 $\|D\|_{\rm op}\le1$，(4) 左边至多 $8P e^{-\kappa V/256}\le P^{-1/8}$。这里的条件只控制 $V$ 之后的概率，较早部分仍须满足修改后的 439 式 (1)。
