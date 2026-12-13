# 236　共同伙伴之间的弱边数与奇次张量

2026-12-13。局部引理草稿，作为 238 的补充。无需假定 Simes 猜想。未独立复核。这里给出的取等构造只针对配对计数。

## 1　问题

[233 式 (2)](233-triple-tilts.md) 限制了某个固定方向的伙伴数。[234](234-many-neighbors.md) 中同一外部坐标的多个伙伴还要彼此弱相关。本篇使用这一附加条件。

设 $\alpha\downarrow0$，取一族单位向量和权重指数 $x_i\in[1,2]$，只假设
$$
 \sum_{i<j:\ |\rho_{ij}|\ge\delta}\alpha^{J(x_i,x_j,|\rho_{ij}|)-2}\le\alpha^{-o(1)},\qquad
 \rho_{ij}=\langle u_i,u_j\rangle . \tag{1}
$$
这里 $\delta>0$ 固定，$J$ 如 [232](232-two-threshold-count.md)。若需要，可对绝对相关 1 取极限值。固定单位向量 $e$，允许它本身是另一个坐标。伙伴都调号为 $\langle u_i,e\rangle\ge0$。

取两类伙伴 $\mathcal A,\mathcal B$，可以重合。在每类 $C$ 中，权重指数为 $x_C+o(1)$，对 $e$ 的投影至少为 $r_C$，其中参数固定，满足
$$
 7/4\le x_C\le2,\qquad \sqrt\delta<r_C\le1/5.
$$
置 $n_C=x_C/(1+r_C^2)-1$。由 [231 第 2 节](231-outsider-degree.md) 的平均内积论证，每类数目至多为 $\alpha^{-n_C-o(1)}$。该论证只需投影下界和 $r_C^2>\delta$。给定 $0\le b<r_\mathcal A r_\mathcal B$，记 $q=r_\mathcal A r_\mathcal B-b>0$。令 $N_b$ 为 $\mathcal A\times\mathcal B$ 中 $|\rho_{ij}|\le b$ 的有序对数。则
$$
 \boxed{\ N_b\le\alpha^{-n_\mathcal A-n_\mathcal B+3q-o(1)}.\ } \tag{2}
$$
特别地，取 $b=\delta$ 就能用于互为弱边的位置。若两类相同，参数为 $x,r$，则有更强的
$$
 \boxed{\ N_b\le\alpha^{\,2-2x/(1+2r^2-b)-o(1)}.\ } \tag{3}
$$
(3) 的指数在只用 (1) 时可达到。本文只对固定的参数作陈述，若要在随 $\alpha$ 变化的所有格上使用，需控制 $q\downarrow0$ 和 $r_C^2\downarrow\delta$，或把靠近这些端点的格退回原始计数。

## 2　奇次矩控制负内积

取 $v_i=u_i-\langle u_i,e\rangle e,\ g_{ij}=\langle v_i,v_j\rangle$。任何要计数的对都满足 $g_{ij}\le-q$。任意正奇数 $k$ 有
$$
 \sum_{i,j\in C}g_{ij}^k=\Big\|\sum_{i\in C}v_i^{\otimes k}\Big\|^2\ge0 .
$$
所以负项绝对值之和不超过正项之和。令 $P_C(k)=\sum_{i,j\in C:\ g_{ij}>0} g_{ij}^k$，含对角项。因 $|g_{ij}|\le1$，
$$
 \sum_{i,j\in C}|g_{ij}|^{k+1}\le2P_C(k).
$$
对两类的 $k+1$ 次张量和用柯西不等式，所有交叉项非负，得
$$
 N_b q^{k+1}\le 2\sqrt{P_\mathcal A(k)P_\mathcal B(k)} . \tag{4}
$$
同类时可直接用 $N_b q^k\le P_C(k)$。这一段在任意有限维、任意样本数量下精确成立。

## 3　正项由配对指数限制

记 $A=\log(1/\alpha)$，取固定的 $\tau>0$，令 $k$ 为不小于 $\tau A$ 的最小正奇数，故 $0\le k-\tau A<2$。本节在一类中省略下标，置 $a=1+r^2$。若 $i\ne j$ 且 $g_{ij}=t>0$，则调号后的 $\rho_{ij}\ge r^2+t>\delta$，$t\le1-r^2$。因此 $J_{ij}\le 2x/(a+t)+o(1)$，这里可用 $J\le E$ 取一致上界。

对 $0<d\le q$，取 $\tau=2xd/(a+d)^2$。函数
$$
 \frac{2x}{a+t}-2+\tau\log(t/q)
$$
在 $0<t\le1-r^2$ 上于 $d$ 达到最大。因为其导数乘 $t$ 是 $\tau-2xt/(a+t)^2$，而 $t/(a+t)^2$ 在 $0<t<a$ 上严格递增。将每个正的非对角项 $(t/q)^k$ 除以 $\alpha^{J_{ij}-2}$，指数取上界，再乘回并用 (1)。取整至奇数最多多出常数因子 $q^{-2}$，不依赖 $t$。对角项直接用 $g_{ii}\le1$ 和伙伴数上界。合并得
$$
 \frac{P_C(k)}{q^k}\le
 \exp\!\left[A\left(
 \max\left\{n_C+\tau\log(1/q),\frac{2x}{a+d}-2+\tau\log(d/q)\right\}+o(1)
 \right)\right]. \tag{5}
$$
推导没有将对角项放入 (1)。

对 (2) 取两类共同的 $\tau=3q$。因 $q\le1/25$ 且 $2x/(a+q)^2\ge(7/2)/(1.08)^2>3$，每一类都存在自己的 $0<d\le q$。第二项比 $2n_C$ 至少小
$$
 \frac{2xd}{a(a+d)}\ge \frac{2xd}{(a+d)^2}=\tau .
$$
对 (3) 直接取 $d=q$，第二项恰好为 $2x/(a+q)-2$。

两者的对角项均足够小。事实上 $\tau\le 2xq$，且
$$
 n_C>2xq(1+\log(1/q)).
$$
因为 $q(1+\log(1/q))$ 递增，$\log25<13/4$（可用 $e^{13/4}$ 的前十一项正幂级数），而 $x/1.04-1>2x(1+13/4)/25$。因此第一项小于 $2n_C-2xq$，这也小于 $2x/(a+q)-2$。代入 (4) 或同类的奇次矩界，便得 (2)、(3)。

## 4　同类指数的取等例

取互相正交的单位向量 $e,f$ 及 $2m$ 条新正交轴 $h_{s,i}$，$s=\pm1,\ 1\le i\le m$。令 $q=r^2-b$，
$$
 u_{s,i}=r e+s\sqrt q f+\sqrt{1-r^2-q}\ h_{s,i},\qquad
 m=\lfloor\alpha^{-(x/(1+r^2+q)-1)}\rfloor .
$$
同号不同项的内积为 $r^2+q$，异号为 $b$。给所有伙伴同一指数 $x$。同号对在 (1) 中总贡献有界，异号对的贡献更小。可把 $e$ 本身也作为一个指数为 $x$ 的坐标，因为
$$
 2x/(1+r)-2>x/(1+r^2+q)-1 .
$$
所有这些坐标的权重 $\alpha^{x-1}$ 合计趋零，可再取一条正交方向补足权重 1。异号有序对数 $2m^2$ 恰好达到 (3) 的指数。若要求严格小于 $\delta$，可先取任意 $b<\delta$ 再令 $b$ 逼近 $\delta$。

例如 $x=1.9,\ r=0.14,\ b=0$，原来的逐项计数指数为 $2x/(1+r^2)-2$，联合计数为 $2x/(1+2r^2)-2$。减少的量在 $\log(1/\alpha)$ 尺度上严格为正。这个例子没有说明原高斯系统接近等号，更没有违反 Simes 不等式。

[辅助代数](tensor-pair.smt2) 和 [输出](results/tensor-pair-checks.txt) 检查五个标量条件。张量恒等式和概率指数求和没有形式化。
