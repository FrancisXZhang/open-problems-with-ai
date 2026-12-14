# 610　任意相关的部分只有少数项时，超额至多为三次量乘对数因子

2026-12-14。解析证明草稿，待独立复核。仍为等权双侧高斯 Simes 检验。只须有 $m-k$ 项相互独立且独立于余下的 $k$ 项。也就是说，允许重排后 $R=R_k\oplus I_{m-k}$，$R_k$ 是任意半正定相关阵，含奇异及任意正负相关。允许把一些独立项放入前 $k$ 项。

## 1　定理

令 $t=\alpha/m$，$\tau=k^2t$，$\ell=1+\log(1/\tau)$。对 $0<\tau\le1$，有绝对常数 $C$ 使
$$
 \boxed{\quad
 \frac{F_{m,R}(\alpha)-\alpha}{1-\alpha}\le C\tau^{3/2}\ell^4.
 \quad} \tag{1}
$$
因此 $k=o(\sqrt m)$ 时，正超额除以 $1-\alpha$ 后为 $o(\alpha k^2/m)$，对 $0<\alpha<1$ 一致。这个量可以仍为正。[611](611-sparse-gain.md) 将给出可保证其严格为负的条件。

事实上有更强的期望界。取 [609](609-basin-sizes.md) 的未条件化随机映射。给定各原项随机质量 $tN_i$，用 $B$ 表示这 $k$ 项按随机质量计算的接受概率除以 $1-\sum tN_i$。则
$$
 \mathbb E(1-B)_+\le C\tau^{3/2}\ell^4. \tag{2}
$$
由 [603 式 (2)](../603-606/603-random-mapping.md)，(1) 的左侧等于 $\mathbb E(1-B)$。$k\le2$ 时直接由 [607](607-two-retained.md) 成立。以下设 $k\ge3$。

## 2　按大小排列质量

按质量降序排列，记 $v_j$ 为第 $j$ 大，$T=\sum_j v_j$。令
$$
 W_b=\sum_{j=b}^k v_j(1+\log j)^2\quad (b=1,2,3).
$$
则 [607](607-two-retained.md)、[608](608-secondary-mass.md) 中的量满足
$$
 T\le W_1,\qquad H_3\le W_3,\qquad
 H_2\le C\ell^2(\tau+W_2).
$$
第三式中对 $v_j\ge\tau/j^2$ 直接放大对数。对 $v_j<\tau/j^2$，函数 $x(1+\log(1/x))^2$ 在 $0<x\le1/4$ 上递增，故总贡献至多 $C\tau\ell^2\sum_{j\ge2}j^{-2}(1+\log j)^2$。由 [608 式 (3)](608-secondary-mass.md)，
$$
 (1-B)_+\le C\ell\sqrt{W_1(\tau+W_2)W_3}. \tag{3}
$$

在 [609 式 (3)](609-basin-sizes.md) 的耦合中，用 $U_{(1)}\le\cdots\le U_{(k)}$ 表示独立均匀变量的顺序统计量。有
$$
 v_j\le a_j=\min(1,C_1^2 t/U_{(j)}^2),\qquad
 W_b\le C(a_b+Y),\quad
 Y=\sum_{j=7}^k(1+\log j)^2 a_j .
$$
这里前六项只用单调性。若 $k\le6$，$Y=0$。

## 3　控制第七项以后的总量

记 $\mathcal U$ 为给定前三个顺序统计量的信息。余下 $k-3$ 个值按条件分布是 $[U_{(3)},1]$ 上独立均匀取样的升序排列。这可由联合密度在有序单纯形上为常数直接看出。于是若 $j\ge7$，$U_{(j)}$ 随机大于等于 $n=k-3$ 个独立标准均匀变量的第 $h=j-3$ 小值 $V_{(h)}$。对 $h\ge4$，积分其密度得
$$
 \mathbb E V_{(h)}^{-3}
 =\frac{n(n-1)(n-2)}{(h-1)(h-2)(h-3)}
 \le C(k/j)^3 .
$$
因此条件 $L^{3/2}$ 范数满足
$$
 \|Y\|_{3/2\mid\mathcal U}\le C t k^2
  \sum_{j\ge7}(1+\log j)^2 j^{-2}\le C\tau .
$$
在 (3) 中对三个平方根用条件 Hölder 不等式，三个指数均为 3，得到
$$
 \mathbb E[(1-B)_+\mid\mathcal U]
 \le C\ell\prod_{b=1}^3\sqrt{a_b+\tau}. \tag{4}
$$

## 4　前三个指标必须不同

设
$$
 h(u)=\mathbf1_{\{ku\le1\}}\min(\tau^{-1/2},1/(ku)).
$$
有 $\sqrt{a_b+\tau}\le C\sqrt\tau(1+h(U_{(b)}))$，并且
$$
 k\mathbb E h(U_i)=\int_0^1\min(\tau^{-1/2},1/x)\,dx
 =1+\tfrac12\log(1/\tau).
$$
对 (4) 中三个括号展开。每个 $d$ 次乘积对应 $d$ 个**不同**的原始均匀变量，故逐样本至多为全部 $d$ 元下标集的相应乘积之和。后者期望为 $\binom{k}{d}(\mathbb E h(U_i))^d\le C\ell^d$。这里无需假设顺序统计量独立。求和即得 (2)。

## 5　与一般猜想的关系

如果存在一列上述分块表使 $F-\alpha\ge\gamma(1-\alpha)$，其中 $\gamma>0$ 固定，则 $\alpha k^2/m$ 必须有只依赖 $\gamma$ 的正下界。[606 第 4 节](../603-606/606-sparse-diagonal.md) 则说明，若有任意有限严格反例，改变水平、表和项数后可在 $k=O(\sqrt m)$ 上维持固定比例的严格超额。因此对这种保持超额比例的归约，$\sqrt m$ 是可能相关的标签数的临界量级。这里并未证明这个量级上确有反例，也未声称任意稀疏矩阵均为这样的分块表。
