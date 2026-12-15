# 854　随机选取子阵并对 Hermite 系数作平方求和

2026-12-15。解析证明草稿，待独立复核。本篇矩阵可以保留正负号。对实对称零对角矩阵 $M$，若 $\|M\|_{\rm op}\le1/4$，对非负整数多指标 $d$ 定义
$$
 c_d(M)=\mathbb E_{I+M}\prod_i h_{d_i}(Z_i).
$$
右侧按中心高斯分布取期望。$h_0=1$，其他 $h_l$ 是 [103](../101-141/103-symmetric-hermite.md) 的归一化多项式。令 $S(d)=\{i:d_i>0\}$，本篇允许奇数次数。

## 1　一个平方和

任意 $0\le p_i\le1$，有
$$
 \boxed{\quad \sum_d |c_d(M)|^2\prod_{i\in S(d)}p_i
       \le\exp\left(\sum_i p_i^2\right).\quad} \tag{1}
$$
本篇的 $p_i$ 是抽取指标的概率。各指标独立，以这些概率组成随机子集 $T$。左侧就是支撑包含于 $T$ 的全部系数平方和的期望。条件于 $T$，由 Parseval，该和等于子阵 $I+M_{TT}$ 对独立高斯的密度比的平方积分。将子阵对角化并作一维高斯积分，得到
$$
 \det(I-M_{TT}^2)^{-1/2}
 \le \exp(\operatorname{tr}(M_{TT}^2)).
$$
因为子阵特征值的绝对值至多 $1/4$，对其平方 $x$ 有 $-\log(1-x)/2\le x$。空阵取值 1。

写 $\xi_i=\mathbf1_{i\in T}$、$a_{ij}=M_{ij}^2$。每行与每列的 $a$ 之和至多为 $1/16$。另独立地把每个标号等概率分到 $U$ 或 $V$。给定 $\xi$，
$$
 \sum_{i,j}a_{ij}\xi_i\xi_j
 =4\mathbb E_{U,V}\sum_{i\in U,j\in V}a_{ij}\xi_i\xi_j ,
$$
这里用到对角为零。由 Jensen，只需控制固定分组时右边随机和乘 4 的指数矩。先固定 $U$ 内的抽取，对 $V$ 内求期望。每个 $\xi_j$ 的系数在 $[0,1/4]$ 内，故由 $1+y\le e^y$ 与 $e^x-1\le2x$ 对 $0\le x\le1/2$ 成立，
$$
 \mathbb E_V\exp\left(4\sum_{i\in U,j\in V}a_{ij}\xi_i\xi_j\right)
 \le\exp\left(8\sum_{i\in U,j\in V}a_{ij}\xi_i p_j\right).
$$
此时 $\xi_i$ 的系数至多为 $1/2$。同样处理 $U$，结果至多为 $\exp(16\sum_{i\in U,j\in V}a_{ij}p_i p_j)$。由 $2p_i p_j\le p_i^2+p_j^2$ 和行列和界即得 (1)。

## 2　固定两个位置，允许降低四次次数

固定 $3\le k\le n$，$w_i>0$ 且和为 1。定义
$$
 x_i=\min(1,k w_i).
$$
给定无序指标对 $e$。遍历满足 $|S(d)|=k$、$S(d)\supset e$、$\sum_i d_i=2n$ 的全偶非负整数多指标 $d$，再遍历 $S(d)$ 内任一无序对 $f$，允许 $f=e$。记
$$
 d'=d-\mathbf1_e-\mathbf1_f ,
$$
其中一条边的两个端点各减 1。则
$$
 \boxed{\quad\sum_{d,f}|c_{d'}(M)|
        \prod_{i\in S(d)\setminus e} x_i^{3/4}
 \le 2^{6n} .\quad} \tag{2}
$$

因为原正次数至少为 2，只有 $e$ 内的顶点可能从支撑消失。故 $S(d)=S(d')\cup e$，给定 $d'$ 后至多有 $k^2$ 种 $f$，各自唯一恢复 $d$。在 (1) 中对 $i\in e$ 取 $p_i=1$，其余取 $p_i=\sqrt{x_i}$，得
$$
 \sum_{d,f}|c_{d'}(M)|^2\prod_{i\in S(d)\setminus e} x_i^{1/2}
 \le k^2 e^{k+2} .
$$
另一方面，给定支撑后正偶次数的分配数至多 $2^n$，因为除以 2 后是 $n$ 的有序拆分。于是
$$
 \sum_{d,f}\prod_{i\in S(d)\setminus e} x_i
 \le k^2 2^n \prod_{i\notin e}(1+x_i)
 \le k^2 2^n e^k .
$$
两个平方根相乘即由 Cauchy–Schwarz 得到 (2)，用 $k^2 2^{n/2} e^{k+1}\le 2^{6n}$。指数 $3/4$ 正好来自两部分的 $1/2$ 和 1 取平均。
