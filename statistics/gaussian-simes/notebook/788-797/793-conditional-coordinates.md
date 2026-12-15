# 793　相关坐标在最大集分组内的凸函数界

2026-12-15。解析证明草稿，待独立复核。[790 第 3 节](790-weighted-boundary.md) 用了旧坐标独立。本篇允许旧坐标相关。

## 1　变换后的概率

给定正定相关矩阵 $B$，$X\sim N(0,B)$。固定指标集 $S$ 和 $z\ge0$。对原概率乘上
$$
 \mathbf1_{\{|X_i|\ge z,\ i\in S\}}\ W(|X|),
$$
然后归一化。假设权重非负有界且积分为正。要求在上述截断区域内，$W$ 对 $S$ 中每个绝对值坐标不增，在某个 $j\notin S$ 满足 $|X_j|>z$ 时为零。记新期望为 $\mathbb E_* $。若 $S$ 外还有其他向下封闭的限制，也可并入 $W$。以下若 $S$ 为空，截断指示为 1。

设原高斯分布中第 $i$ 项对其余变量的回归系数向量为 $\beta_i$。若
$$
 \max_i\sum_{j\ne i}|\beta_{ij}|\le\lambda<1,
$$
则对每个非负不减凸函数 $f$（至多二次增长），
$$
 \boxed{\quad \max_i\mathbb E_* f((1-\lambda)|X_i|)
                   \le\mathbb E f(X_z) .\quad} \tag{1}
$$
这里 $X_z$ 和 [792](792-kernel-signs.md) 相同。若每行非对角相关绝对值和至多 $d<1/2$，可以取 $\lambda=d/(1-d)$。事实上各主子矩阵与单位阵的差的最大绝对行和至多 $d$，逆矩阵由 Neumann 级数有最大绝对行和至多 $1/(1-d)$。乘以被删去的行中其余元素即得回归向量的绝对值和界。

## 2　给定其余坐标

对 $i\in S$，原条件分布是均值 $m=\beta_i X_{-i}$，标准差 $0<\sigma\le1$ 的正态。先以 $|X_i|\ge z$ 截断，再按不增函数加权，后一步不会增加任何上尾概率。截断后的绝对值满足
$$
 |X_i|\ \preceq\ |m|+X_z . \tag{2}
$$
为证 (2)，取 $m\ge0$，反号对称可处理另一情形。在正、负两支上，超过 $m+x$（$x\ge z$）的条件概率分别为
$$
 \frac{\bar\Phi(x/\sigma)}{\bar\Phi((z-m)/\sigma)},\qquad
 \frac{\bar\Phi((x+2m)/\sigma)}{\bar\Phi((z+m)/\sigma)} .
$$
前者不超过 $\bar\Phi(x/\sigma)/\bar\Phi(z/\sigma)$。后者的尾比区间起点更大、长度更长，故也不超过这个比值。这个比值又至多为 $\bar\Phi(x)/\bar\Phi(z)$。比较用到正态风险率递增，由导数 $\lambda_0'(t)=\lambda_0(t)(\lambda_0(t)-t)>0$ 可见，其中 $\lambda_0(t)=\phi(t)/\bar\Phi(t)>t$ 是截断均值。两支混合得到 (2)，比 $m+z$ 更小的阈值直接成立。

对 $i\notin S$，新概率下 $|X_i|\le z$，同样可用 (2) 的上界。式 (2) 是在给定其余坐标后的单坐标比较，右端的 $X_z$ 可取独立副本。

## 3　用凸性解出统一界

令 $H=\max_i\mathbb E_* f((1-\lambda)|X_i|)$，有限性由有界加权保证。由 (2) 和 $|m|\le\sum_{j\ne i}|\beta_{ij}|\,|X_j|$，对 $f$ 用凸性，权重分别是 $1-\lambda$、各 $|\beta_{ij}|$ 和补到 1 的剩余量，最后一项对应零。对其他坐标取期望，得
$$
 \mathbb E_* f((1-\lambda)|X_i|)
 \le(1-\lambda)\mathbb E f(X_z)+\lambda H .
$$
这里用了 $f(0)\le H$。取最大并移项，得到 (1)。

因此对任意向量 $b$ 和 $\tau>0$，设
$$
 a=\frac{\|b\|_1}{(1-\lambda)\tau}.
$$
由三角不等式和权重 $|b_j|/\|b\|_1$ 的 Jensen 不等式，有
$$
 \mathbb E_* f(|b^\top X|/\tau)\le\mathbb E f(a X_z). \tag{3}
$$
当 $b=0$ 直接成立。若另有固定的外部数据，只要给定它以后原内部分布和权重仍满足上述条件，整个证明逐个外部取值适用。
