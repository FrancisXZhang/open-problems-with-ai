# 302　先控制每个邻域实际过线的质量，再控制全部入选质量

2026-12-13。证明草稿。假设 [301](301-subset-energy.md) 式 (1)、(2)。允许其中的合并、取子系统和缩小绝对相关。下面的 $a_{ij}$ 指当前绝对相关，$M$ 仍用原来的上界。

## 1　局部过线

令 $\lambda=Kt$。取 $\lambda\le x\le\alpha,\ k=x/t,\ x\le v\le\min(2x,1)$，写
$$
 N_i=\{i\}\cup\{j\ne i:a_{ij}>2\mu\},\qquad
 A_i=\sum_{j\in N_i}w_j\mathbf1_{\{p_j\le v\}},\qquad
 \theta=\delta^2/(10^4T).
$$
邻域本身可能很大。我们将证明对固定的 $i$ 和上述门槛，
$$
 \Pr(A_i\ge\theta k)\le 4t^{26}. \tag{1}
$$
设 $S_i=\sum_{j\in N_i} w_j$。由 $w_j\le D,\ M\le t^{-1+\beta},\ \mu^{-1}\le100K$，
$$
 S_i\le D(1+M/(2\mu))\le C K^2 t^{-1+\beta}.
$$

在 $A_i\ge\theta k$ 时，$J=\{j\in N_i:p_j\le v\}$ 的权重至少为 $\theta K\ge10DT$。由 301 式 (6)，在这些位置上能找到权重乘积之和至少为 $(\theta k)^\ell/4$ 的好列。这里好列的定义只用固定协方差，即 $\|\Gamma_I-I_\ell\|_F\le1.2\ell\gamma^2$，$\ell=\lceil50/\beta\rceil$。

对任一固定好列，其协方差特征值在 $[1-u,1+u]$ 内，$u=17\beta/40$。相对独立标准正态的密度比至多
$$
 (1-u)^{-\ell/2}\exp\!\left(\frac{u}{2(1+u)}\sum_h y_h^2\right).
$$
用 $y_h^2\le2\log(1/p_{i_h})$，对独立的均匀 p 值积分。全列过线概率至多
$$
 \left[(1-u)^{-1/2}(1+u)v^{1/(1+u)}\right]^\ell
 \le\left[v\exp(0.43\beta T)\right]^\ell .
$$
因为 $\log(1+u)-\tfrac12\log(1-u)\le2u$，$v\ge t$，且 $u(T+2)\le0.43\beta T$ 对 $T\ge 200$ 成立。把 $N_i$ 内所有固定好列的权重乘积乘以全列过线指示后求和，其期望至多 $[S_i v\exp(0.43\beta T)]^\ell$。因此
$$
 \Pr(A_i\ge\theta k)
 \le4\left[\frac{S_i v}{\theta k}\exp(0.43\beta T)\right]^\ell
 \le4\left[C K^3 t^{0.57\beta}\right]^\ell
 \le4 t^{0.52\beta\ell}\le4t^{26}.
$$
这里用 $v\le2kt,\ 1/\theta\le K$，以及 $K^3\le t^{-\beta/24}$。有 $0.57-1/24>0.52$ 且 $\beta T\ge72\log K\to\infty$，常数可统一吸收。整个论证未对给定随机过线集合后的投影分布作独立性假设。

## 2　全局过线

用 [297](../297-300/297-compatible-tuples.md) 的 $Q_h(c)$ 记号。强制质量 $0\le h\le4Dt$，$h+\sum_j t_j\le\alpha$，$1\le c\le1+\delta/4$。证明
$$
 \Pr\{Q_h(c)>\lambda\}\le t^{20}. \tag{2}
$$
若 $\lambda>\alpha$，事件为空。否则取 $x=\lambda(1+\delta/8)^j\le\alpha$，$j$ 为非负整数，令 $v=c(1+\delta/8)x$。若 $Q_h(c)\in[x,x(1+\delta/8)]$，则
$$
 A=\sum_i w_i\mathbf1_{\{p_i\le v\}}\ge k-4D,\qquad
 v\sum_i w_i\le(1-\delta/2)k,\qquad v\le\min(2x,1).
$$
对每个网格点，先把某个 $A_i\ge\theta k$ 的样本单独计入，概率至多 $4mt^{26}$。在其余样本上，从过线项中逐个选取位置，每选一个就禁止再选其 $N_i$ 内的项。每一步少掉的**过线权重**至多为 $\theta k$。取 $n=\lceil200T/\delta\rceil$，则 $4D/k+n\theta\le\delta/20$。所以若同时 $A\ge k-4D$，有
$$
 U=\sum_{I}\prod_{i\in I} w_i\mathbf1_{\{p_i\le v\}}
 \ \ge\prod_{j=0}^{n-1}(k-4D-j\theta k)
 \ \ge [(1-\delta/20)k]^n,
$$
其中求和遍及互异、任意两个绝对相关至多 $2\mu$ 的有序 $n$ 元组。

对所有样本无条件取期望，复用 297 第 2 节的单列密度界，因 $2n\mu\le1/4$ 且 $14n\mu T\le\delta/100$，得 $\mathbb E U\le[e^{\delta/100}(1-\delta/2)k]^n$。故上述同时事件概率至多
$$
 \left[e^{\delta/100}\frac{1-\delta/2}{1-\delta/20}\right]^n
 \le e^{-0.4 n\delta}\le t^{80}.
$$
对 $O(T/\delta)=O(K)$ 个网格点求和，$m\le1/t,\ K\le t^{-1/200}$，得到 (2)。

## 3　沿一个投影移动

由 [297 第 3 节](../297-300/297-compatible-tuples.md)，其余投影在同一残差上随一个标准正态投影 $y$ 作仿射变化时，
$$
 \Pr_V\{\exists y\in[z_\lambda,b+1/b]:Q_h^y>\lambda\}\le t^{16},
 \quad b=G^{-1}(t),\quad z_\lambda=G^{-1}(\lambda).
$$
那里只用 (2) 对 $c=1+\delta/4$ 的估计和 $(1+b)t^2=o(\delta)$。原系统、合并后的系统及插值所用的子系统都已在 301 第 2、3 节核对。门槛截断到 $\lambda$ 后，任一取值在 $[0,1]$ 的最大成功集函数的期望误差至多为 $t^{20}$，由 (2) 的零偏移情形即可。
