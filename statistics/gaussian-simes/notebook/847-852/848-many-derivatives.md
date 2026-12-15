# 848　同时保留任意多个权重的 Hermite 投影界

2026-12-15。解析证明草稿，待独立复核。沿用 [843](../837-846/843-three-derivatives.md) 的记号。全表 $t_i=\alpha w_i$，$L_i=\log(e/w_i)$，$0<\alpha\le1/100$，$w_i>0$ 且和为 1。将 $k$ 个指标记为 $J$，$d_i$ 为相应的正偶数，$\sum_{i\in J}d_i=2n$。记
$$
 P_J=\mathbb E_I\left[I_t\prod_{i\in J}h_{d_i}(X_i)\right],
$$
其中 $X$ 为独立标准正态，$I_t$ 是拒绝指示。

## 1　指定 $r$ 个位置

令 $A\subseteq J$，$r=|A|\ge1$。可任选一个 $h\in A$ 作为例外位置，也可以没有。以下写 $D=\{h\}$ 或 $D=\varnothing$，$A_0=A\setminus D$。则
$$
 \boxed{\quad
 |P_J|\le 2^{20n} r^r\,\alpha^{3r/4}
       \prod_{i\in A_0} w_i L_i^{d_i/2+1}
       \prod_{i\in D} w_i^{3/4}.
 \quad} \tag{1}
$$
$J$ 以外可以有任意多项。特别地，$r^r$ 只比 $r!$ 大至多指数因子，这一点在按连通分量求和时有用。

## 2　只在支撑上求导

暂时只检验 $J$，以 $s$ 表示其质量，$s_i>0$，$|s|\le\alpha$。令 $\Psi(s)$ 表示拒绝指示对 $\prod_{i\in J} h_{d_i}(z_{p_i})\,dp_i$ 的积分。各因子积分为零，所以 $\Psi$ 等于接受指示的积分取负。使用 [847](847-sorted-simplex.md) 的单位立方体参数化，对每个排列积分，质量与 $d_i$ 始终跟随原标号。置
$$
 \theta_i=\begin{cases}
 1/(4L_i)&i\in A_0,\\
 1/4&\text{其他}.
 \end{cases}
$$
在每个固定的正质量向量处，积分与有限次求导可以交换。的确，对闭立方体上各点，原 $p_j$ 至少为 $\min s_i>0$。可先用同一足够小的复邻域，在有限多个排列的紧集上用 847 的解析界。以下局部半径仅用于估计导数。

在实积分点，给每个 $i\in A$ 取唯一的二进制区间
$$
 b_i<p_i\le2b_i,\qquad b_i=2^{-l_i},\quad l_i\ge1 .
$$
令 $\delta_i=b_i/(64r)$，其余为零。对积分中的函数连同 Jacobian 用多元 Cauchy 公式，每个 $i\in A$ 恰求导一次。由 847 式 (2)、(4)，所得绝对值至多为
$$
 (64r)^r\prod_{i\in A} b_i^{-1}
 \cdot 4^k 2^{2n}
 \left(\prod_{i\in J}\theta_i^{-d_i/2}(p_i^*)^{-\theta_i}\right)
 J(s^*,b^*;u).
$$
这里末尾的 $J(s^*,b^*;u)$ 表示 847 的 Jacobian，$s^*=s+\delta$，$b^*=1+2\sum_i\delta_i$。用到 $p_i^*\le2p_i$。求导针对原来的整个被积函数，不对区间的指示或端点求导。

## 3　用互不相交的积分域求和

固定按原标号指定的区间向量 $(b_i)_{i\in A}$。此时各排列的 $s^*,b^*$ 是同一组质量与同一上端点，只是排序不同。对每个排列令变量从 $u$ 换为 $p^*$，各自的像落在不同的严格排序域内。故把所有排列相加后，积分至多需要一个长方体，
$$
 b_i<p_i^*\le4 b_i\quad(i\in A),\qquad
 0<p_i^*<2\quad(i\notin A).
$$
积分 $\prod_{i\in J}(p_i^*)^{-\theta_i}$ 至多得到 $4^k\prod_{i\in A} b_i^{1-\theta_i}$。各 $b_i$ 的可能值满足 $2b_i\ge s_i$，故
$$
 \sum_{b_i:\,2b_i\ge s_i} b_i^{-\theta_i}
 \le \frac{(2/s_i)^{\theta_i}}{1-2^{-\theta_i}}
 \le \frac4{\theta_i}s_i^{-\theta_i}.
$$
末步可用 $(1-e^{-x})^{-1}\le 1+1/x$。结合 $\prod_{i\in J}\theta_i^{-d_i/2}=4^n\prod_{i\in A_0}L_i^{d_i/2}$，$r\le k\le n$，得到
$$
 \left|\left(\prod_{i\in A}\partial_{s_i}\right)\Psi(s)\right|
 \le 2^{18n} r^r\prod_{i\in A_0}L_i^{d_i/2+1}
                         \prod_{i\in A}s_i^{-\theta_i}. \tag{2}
$$
左边指对同一个函数作混合偏导。常数可按 $16^k 2^{2n}4^n 64^r16^r\le2^{18n}$ 核对。

## 4　积分回原质量

在任一 $s_i=0$ 的面上，$\Psi$ 为零。零质量位置不改变其余位置能否成功，该位置的积分为零。连续性由有限多个门槛及支配收敛得到。固定未选质量，对 (2) 在所选位置积分至 [842](../837-846/842-weighted-pair.md) 的随机质量 $T$，下端由正数趋零。得到
$$
 |\Psi(T)|\le 2^{19n} r^r\prod_{i\in A_0} L_i^{d_i/2+1}
                          \prod_{i\in A} T_i^{1-\theta_i}.
$$
对 $i\in A_0$，$T_i\ge\alpha w_i$ 给出 $T_i^{-\theta_i}\le e^{1/4}\alpha^{-1/4}$。由 842 式 (2) 和 Hölder，
$$
 \mathbb E\left[\prod_{i\in A_0}T_i\prod_{i\in D}T_i^{3/4}\right]
 \le (1-\alpha)^{-r}\prod_{i\in A_0}t_i\prod_{i\in D} t_i^{3/4}.
$$
若 $D=\{h\}$，使用含 $h$ 的全乘积的 $3/4$ 次方和不含 $h$ 的乘积的 $1/4$ 次方。最后由 842 式 (1) 的有符号形式，$|P_J|\le\mathbb E|\Psi(T)|$，且 $e^{1/4}/(1-\alpha)<2$，故得 (1)。
