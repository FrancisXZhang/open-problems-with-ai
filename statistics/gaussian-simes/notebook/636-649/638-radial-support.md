# 638　最小元沿每条射线的支撑点数

2026-12-14。解析证明草稿，待独立复核。假设 [634 式 (3)](../630-635/634-active-directions.md) 的最小元条件成立。即 $J(x)\le M$ 在整个单位球上成立，且在 $\mu$ 的弱支撑 $S$ 上 $J=M\ge\kappa>0$。令 $K$ 为 [636](636-contact-time.md) 的常数。

## 1　有显式上界的射线交点数

给定单位向量 $u$ 和 $0<r<R<1$，令 $N_u(r)$ 为满足 $0<s\le r,\ su\in S$ 的不同长度数。则
$$
 \boxed{\quad
 N_u(r)\le
 \frac{\log\big(1+16K/(\kappa(1-R)^2)\big)}
      {4\log(R/r)} .
 \quad} \tag{1}
$$
因此在开单位球内，方向与长度不能同时沿一条径向线段连续填充。某条射线上若有无穷多个支撑点，只能向单位长度聚集。

证明。由 [637](637-score-series.md)，复变函数
$$
 f(z)= M-\sum_{k\ge2,\ k\ {\rm even}} z^k\langle T_k,u^{\otimes k}\rangle
$$
在单位圆盘内解析，$f(0)=M$，在 $|z|\le R$ 上绝对值至多 $M+16K/(1-R)^2$。在实区间 $(-1,1)$ 上非负，所以每个实零点至少为二重。它又是偶函数，故每个所计长度贡献至少四个重数。

为直接给出零点计数，取任意有限批这些零点，带重数记为 $z_i$。将 $f$ 除以对应因子的积，每个因子为
$$
 B_i(z)=\frac{R(z-z_i)}{R^2-\overline{z_i}z}.
$$
商在闭半径 $R$ 圆盘附近解析，边界模与 $|f|$ 相同。由最大模原理在 0 处的值至多为上述上界，即
$M\prod_i(R/|z_i|)\le M+16K/(1-R)^2$。每个零点有 $|z_i|\le r$，代入即得 (1)。

## 2　内部方向的一阶、二阶条件

若 $x\in S$ 且 $\|x\|<1$，则对任意实向量 $v\in\ell^2$，
$$
 \sum_k k\langle T_k,v\otimes x^{\otimes(k-1)}\rangle=0,\qquad
 \sum_k k(k-1)\langle T_k,v^{\otimes2}\otimes x^{\otimes(k-2)}\rangle\le0 .
$$
这是 [637 式 (2)](637-score-series.md) 的极大点条件。特别地令 $b_k=\langle T_k,x^{\otimes k}\rangle$，则 $\sum b_k=M$、$\sum k b_k=0$，故必须同时有正项和负项。若 $\|x\|\le r<1$，选偶整数 $m$ 使
$$
 16K\sum_{k>m}k(k+1)r^k<\kappa/2 .
$$
那么前 $m$ 阶中必有负项。否则前 $m$ 阶的和至少为 $M-\kappa/4$，其加权和至少为 $2(M-\kappa/4)$，尾部不能抵消。只核对不加权系数的总和不足以排除内部支撑点。

## 3　有限维的两个推论

对任意固定的非零有限维线性子空间，$S$ 与这个子空间的交在子空间的 Lebesgue 测度下为零。由 (1) 每条射线至多有可数个点，球面也零测，极坐标积分即可。因而在给定 $\mu$ 的方向直线后，其长度的条件分布几乎处处是离散的。这里允许不同射线上的长度不同，也允许球面上存在非原子测度。

还可由系数算出一组不依赖具体支撑方向的有限维坐标。按 [636 式 (3)](636-contact-time.md) 选 $0<r<1$ 使所有 $x$ 都有 $|J(x)-J(rx)|\le\kappa/2$。把 $T_k$ 看成从第一个指标到其余指标的算子 $L_k$，即 $L_k x$ 是与 $x$ 在一项上收缩的张量。定义
$$
 B=\sum_k r^k L_k^* L_k,\quad
 B_0=(16K)^2\sum_k r^k(k+1)^2,\qquad
 D=\sum_k r^k .
$$
由 [637 式 (1)](637-score-series.md) 的张量界，$B$ 是正算子，迹至多 $B_0$。$x\in S$ 时
$$
 \kappa/2\le J(rx)\le\sum_k r^k\|L_kx\|
 \le\sqrt{D\langle x,Bx\rangle}.
$$
令 $P$ 为 $B$ 对应特征值至少 $\kappa^2/(8D)$ 的谱投影。于是
$$
 \operatorname{rank}P\le8DB_0/\kappa^2,\qquad
 \|Px\|^2\ge\kappa^2/(8DB_0)\quad(x\in S).
$$
该投影依赖分数张量，未必与 [635](../630-635/635-uniform-active.md) 的二阶矩特征空间相同。两个结论都只控制保留的部分，不能将正交余项直接删去。
