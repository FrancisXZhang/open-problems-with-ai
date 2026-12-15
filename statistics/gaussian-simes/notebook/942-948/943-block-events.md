# 943　一个混合差分只在每一组都能入选时出现

2026-12-15。解析证明草稿，待独立复核。本篇独立于前面三元组内的相关范围。它为有组间相关时的展开控制拒绝事件一侧的系数。

## 1　参考模型和系数

共 $m$ 个检验，分成若干组，每组至多三项。取 $m$ 维独立标准正态向量 $Y$，矩阵 $P$ 按这些组块对角，每行欧氏范数为 1，可奇异。令 $Z=PY$，故参考模型的各组独立，内部结构任意。

设 $0<\alpha\le1/20$，$t_i=\alpha w_i>0$，$\sum_i w_i=1$，$L=m\max_i w_i$。记 $I(Y)$ 为存在非空子集 $A$ 使其中所有 $G(|Z_i|)$ 都不超过 $t(A)$ 的指示量。用 [103](../101-141/103-symmetric-hermite.md) 的归一化概率型 Hermite 多项式 $h_j$。给定多指标 $d$，写
$$
 h_d(Y)=\prod_i h_{d_i}(Y_i),\qquad
 a_d=\mathbb E_I[I(Y)h_d(Y)],\quad
 \mathcal S(d)=\{B:\ \sum_{i\in B} d_i>0\},\quad k=|\mathcal S(d)|.
$$
$\mathbb E_I$ 指 $Y$ 的协方差为单位阵。若有一个组的次数和为奇数，则 $a_d=0$，因为把这一组的 $Y$ 整体翻号保持事件不变。若 $\sum_i d_i=2n$ 且各组次数和均为偶数，则 $k\le n$。当 $2\le k\le n$ 时将证
$$
       \boxed{\quad |a_d|\le (2^{13}L)^n
                              (k\alpha/m)^{15k/16}.\quad} \tag{1}
$$

## 2　剩余系统的随机门槛

写 $\mathcal S=\mathcal S(d)$，$J$ 为这些组中全部检验的集合，$s=t(J)$，$M=3L\alpha/m$。每组的质量至多 $M$，所以 $s\le kM$。设 $D=Q_{J^c}(s)$ 为 [924](../924-929/924-forced-increments.md) 的强制质量。我们需要的是
$$
                         \mathbb E_I D^k\le (8kM)^k . \tag{2}
$$
给定 $t\ge 2kM$，若 $t\le D\le2t$，则 $J^c$ 中 p 值不超过 $2t$ 的所有检验的总质量至少为 $D-s\ge t/2$。记每个外部组对此总质量的贡献除以 $M$ 后为 $V_B$。这些变量独立，落在 $[0,1]$ 内，且由边际均匀性 $\sum_B\mathbb E_I V_B\le 2t\alpha/M$，即使 $2t>1$ 也成立。用 $e^v\le1+(e-1)v$，
$$
            \Pr(t\le D\le 2t)\le
     \exp\big[-(1/2-2\alpha(e-1))t/M\big]\le e^{-t/(4M)} .
$$
依次取 $t,2t,4t,\ldots$，用 $t/(4M)\ge k/2\ge1$ 及 $2^j\ge j+1$，得到 $\Pr(D\ge t)\le2e^{-t/(4M)}$。因此
$$
  \mathbb E_I D^k\le(2kM)^k+2(4M)^kk!\le(8kM)^k
$$
对 $k\ge2$ 成立。

## 3　按整个组作差分

对每个 $A\subseteq\mathcal S$，令 $I_A$ 为保留组外数据及 $A$ 中各组、把 $\mathcal S\setminus A$ 中的 p 值全部改为 1 后的拒绝指示。置
$$
             \Delta I=\sum_{A\subseteq\mathcal S}(-1)^{k-|A|}I_A .
$$
凡是删掉一个有正次数的组，独立性和该组的 Hermite 乘积均值为零给出 $\mathbb E_I[I_A h_d]=0$。故 $a_d=\mathbb E_I[\Delta I\,h_d]$。

若某一组 $B\in\mathcal S$ 的所有 p 值均大于 $D$，它无法出现在任一 $I_A$ 的成功集中，因为即使强制整个 $J$ 成功也只能达到 $D$。此时配对含有和不含 $B$ 的项，得到 $\Delta I=0$。故给定 $J^c$，$\Delta I\ne0$ 的概率至多 $(3D)^k$，由组内并集界及组间独立得到。

## 4　高斯矩

对独立标准正态 $N$，利用 16 个形式变量的 Hermite 生成函数，
$$
             \mathbb E h_j(N)^{16}\le(16j)^{8j}/(j!)^8\qquad(j\ge1).
$$
事实上生成函数相乘后取均值得 $\exp(\sum_{a<b}x_a x_b)$，取每个次数为 $j$ 的系数并恢复阶乘，得到把 16 组、每组 $j$ 个有标号位置跨组两两配对的数目，再除以 $(j!)^8$。全部配对数至多 $(16j)^{8j}$。所以 $\|h_j\|_{16}\le(16e)^{j/2}$，零次时也成立。独立相乘给出 $\|h_d\|_{16}\le(16e)^n$。

由 Hölder 不等式、$|\Delta I|\le2^k$ 和 (2)，
$$
   |a_d|\le 2^k(16e)^n(3^k\mathbb E_I D^k)^{15/16}
                  \le 2^k(16e)^n(72L k\alpha/m)^{15k/16}.
$$
由 $k\le n,\ L\ge1,\ 2\cdot16 e\cdot72<2^{13}$，即得 (1)。
