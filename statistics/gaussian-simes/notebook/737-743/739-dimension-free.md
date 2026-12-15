# 739　与独立组比较的误差只用一个成对平均量

2026-12-15。解析证明草稿待独立复核。采用 [621](../615-629/621-bridge-compactness.md) 的闭单位球测度 $\mu$，从中独立抽 $X,Y$。定义
$$
 r=|\langle X,Y\rangle|,\qquad e=\mathbb E[r^2\sqrt{1-r^2}]=2V(\mu),
 \qquad f(e)=e^{1/4}(1+\log(1/e))^{5/4},\quad f(0)=0 .
$$
这里 $e$ 是成对平均量。记 $Q_\mu(A,c)=\Psi(A,c;\nu_\mu)$。常数与高斯维数、支撑点数及最小权重均无关。

## 1　两个结论

对 $A,c>0$，用 [738](738-close-data.md) 的 $H=A+c,\ K=K(A,c),\ D_H=400(1+H)^2$，有绝对常数 $C$ 使
$$
 \boxed{\qquad |Q_\mu(A,c)-1|\le C A K D_H f(e).\qquad} \tag{1}
$$
另对任意正的 $M$，存在 $C_M$，使
$$
 \boxed{\quad 0<A\le M,\quad 0\le c<\infty
 \quad\Longrightarrow\quad
 (1-Q_\mu(A,c))_+\le C_M A\, f(e)^{1/4}.\quad} \tag{2}
$$
第二个界允许 $c=0$ 和任意大的 $c$，只控制可能违反猜想的一侧。$e=0$ 时两式由 [622 式 (3)](../615-629/622-critical-minimum.md) 成立。

## 2　有限表与独立组的耦合

先用单位直线的有限表 $x_i,w_i$。依 [735 第 2、3 节](../726-736/735-orthogonal-groups.md) 分组，记组重 $b_g$，代表 $y_g$，使用该篇的 $I,E$，$I+E\le16e$。若空间维数小于组数，先等距嵌入更高维空间，原表分布保持不变。对全部组同时做该篇的正交化，得到正交单位向量 $u_g$，并且
$$
 \sum_g b_g^2\|y_g-u_g\|^2\le E .
$$
这是逐列不等式平方后求和，未使用维数因子。令 $g(i)$ 为第 $i$ 项的组，$s_i=\sqrt{1-\langle x_i,u_{g(i)}\rangle^2}$。用直线距离的三角不等式得
$$
 \sum_i b_{g(i)} w_i s_i^2\le2(I+E)\le32e . \tag{3}
$$
在同一个标准高斯向量上，原表用 $x_i$，目标表用 $u_{g(i)}$。目标表各组为独立均匀 p 值，同组完全相同，比值恰为 1。

选 $0<\lambda<1$，令 $S=\{i:s_i>\lambda\}$，并记 $m_g=\sum_{i\in S,\ g(i)=g}w_i$。目标表在 $S$ 上的 [737](737-cdf-variance.md) 成对平方和为
$$
 \sum_g m_g^2\le\sum_g b_gm_g\le32e/\lambda^2 .
$$
原表在 $S$ 上同组项的平方和也至多为此值，另有不同组项至多 $16e$，由 [735 式 (2)](../726-736/735-orthogonal-groups.md)。故两者都至多为 $v_0=\min(1,48e/\lambda^2)$。此处不能直接用 (3) 断言 $S$ 的总权重很小。

先只把 $S$ 上的方向换到目标表的位置。用 [737 第 3 节](737-cdf-variance.md)，其代价至多
$$
 C A K\sqrt{v_0}(1+\log(1/v_0))^2.
$$
接下来把其余方向换到目标位置。中间表仍为联合标准高斯，且此步逐项的夹角正弦至多为 $\lambda$。由 [738 式 (2)](738-close-data.md)，这一步代价至多
$$
 C A K D_H\,\lambda\sqrt{1+\log(1/\lambda)} .
$$
当 $e$ 充分小时取 $\lambda=e^{1/4}(1+\log(1/e))^{3/4}$，两式相加得到 (1)。若 $e$ 有绝对正下界，直接用 [630 式 (3)](../630-635/630-bridge-stability.md)，取累计差的期望上界 $2u$ 即可。

对一般 $\mu$，用 [621 第 3 节](../615-629/621-bridge-compactness.md) 的确定表列逼近，成对平均量和经验分布的分布同时收敛。由 [622 第 1 节](../615-629/622-critical-minimum.md) 的连续性得到 (1)。不需要在无限维空间直接选取一套分组。

## 3　同时控制全部空余参数

记 $b=f(e)>0$。先考虑 $0\le c\le1$，取 $s=\min(1,b^{1/4})$。由 [617 式 (3)](../615-629/617-bridge-maximum.md) 的非负积分，
$$
 Q_\mu(A,c)\ge\exp(-As)Q_\mu(A,c+s).
$$
在新参数处 $K\le C_M s^{-3}$ 且 $D_H\le C_M$。用 (1) 得
$$
 (1-Q_\mu(A,c))_+\le A s+C_M A s^{-3}b
 \le C'_M A b^{1/4} .
$$
最后一步也用了 $f$ 在 $[0,1]$ 有界。

对 $c\ge1$，此时 $K\le C_M,\ D_H\le C_M c^2$。合用 (1) 和 [622 式 (6)](../615-629/622-critical-minimum.md)，得
$$
 (1-Q_\mu(A,c))_+\le C_M A\min\{c^2 b,c^{-2}(1+\log c)^2\}.
$$
若 $b\ge1$ 用第二项即可。若 $b<1$，对 $1\le c\le b^{-3/8}$ 用第一项，得 $b^{1/4}$。其余情形用第二项，因第二项自 1 起不增，其值至多为 $b^{3/4}(1+\tfrac38\log(1/b))^2\le C b^{1/4}$。这证明 (2)。

## 4　可以排除什么

令 $0<A\le M$。若 $Q_\mu(A,c)\le1-\Delta$ 且 $\Delta>0$，则 (2) 推出
$$
 e(1+\log(1/e))^5\ge c_M(\Delta/A)^{16}.
$$
所以固定幅度的超额要求绝对相关既非过小又非过分接近 1 的方向对有一定质量。与 [631](../630-635/631-correlation-gap.md) 的显式抽样论证相比，这里由分组与正交化直接得到一个幂次界，未算出实用的常数。

在 [618](../615-629/618-growing-core.md) 的临界有限分块序列上，若 $k/\sqrt m\to A>0$，$(1-\alpha_m)\sqrt m\to c>0$，$2V_k\to e$，则
$$
 \limsup_{m\to\infty}\left|\frac{1-F_m}{1-\alpha_m}-1\right|
 \le C A K(A,c)D_{A+c}f(e).
$$
取达到上极限的子列，再由 [621](../615-629/621-bridge-compactness.md) 抽取经验分布极限，应用 (1) 即得。$c=0$ 时 [618](../615-629/618-growing-core.md) 只保证下极限方向，仍可用 (2) 控制拒绝率超额的正部。所有这些界都允许趋于零的正超额，尚缺精确符号。
