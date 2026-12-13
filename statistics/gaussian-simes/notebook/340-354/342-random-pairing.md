# 342　随机配对同时控制两个平均

2026-12-13。解析草稿，待独立复核。下文 $t,L,X_{ij},M_I,b$ 如 [341](341-support-variation.md)。记
$$
 v=m^{-2}\sum_{i,j}X_{ij}^2,\qquad
 Q(u)=m^{-2}\sum_{i,j} e^{u X_{ij}} .
$$
对角均按 $X_{ii}=0$ 处理。取整数 $2\le K\le C_0 L$。以下设 $b\le1/(32 C_0)$。$X$ 单独出现时表示两次独立均匀抽取下标得到的 $X_{ij}$。

## 1　确定下标后，随机选择不相交的下标对

在 $k$ 个位置上均匀打乱顺序，相邻两个位置配成一对，若为奇数个则剩下最后一个。给各位置指定下标 $i_1,\ldots,i_k$，允许重复。令 $M=\sum_{a<b}X_{i_a i_b}$，记被选中各对的数值之和为 $Y$。每对被选概率在偶数时为 $1/(k-1)$、奇数时为 $1/k$，故
$$
 M/k\le \mathbb E_{\rm pairing}Y .
$$
对任意非负不减凸函数 $\psi$，先用 Jensen，再对各位置的下标独立均匀抽取。配对确定后各对值相互独立，故
$$
 \frac{k!}{m^k}\sum_{|I|=k}\psi(M_I/k)
 \le \mathbb E\,\psi(X_1+\cdots+X_{\lfloor k/2\rfloor}) ,\tag{1}
$$
右侧各 $X_j$ 独立同分布于 $X$。左侧只用了互异抽法，故不需要估计抽到重复下标的概率。

## 2　指定各项同时过线

对 $t\le p\le1$，$k\le K$，有
$$
 \frac{k!}{m^k}\sum_{|I|=k}\Pr\{p_i\le p,\ i\in I\}
 \le p^k Q(6k)^{k/2} .\tag{2}
$$
$k=1$ 时直接成立。对固定 $I$，写其相关子阵为 $I_k+E$，令 $d_i$ 为 $E$ 第 $i$ 行绝对值之和。于是 $d_i\le1/32$ 且 $\sum_i d_i=2M_I/L$。用 $(I_k+E)^{-1}\succeq I_k-E$，正态密度比在 $y$ 处至多为
$$
 \exp\left(\sum_i d_i+\tfrac12\sum_i d_i y_i^2\right).
$$
这里 $-\tfrac12\log\det(I_k+E)\le\sum_i d_i$，因为 $|\log(1+\lambda)|\le2|\lambda|$ 对这些特征值成立，且 $E$ 的核范数至多为全体矩阵元的绝对值之和。独立均匀测度在 $[0,p]^k$ 上归一化时，各 $y_i^2\le2(L+u_i)$，$u_i$ 为独立单位指数变量。由 $-\log(1-d_i)\le2d_i$，对充分大 $L$，同时过线概率至多
$$
 p^k\exp((L+3)\sum_i d_i)\le p^k e^{6M_I}.
$$
在 (1) 取 $\psi(y)=e^{6ky}$ 即得 (2)。该证明仅对至多 $K$ 项的子阵使用密度。

## 3　带支撑大小次幂的平均

对 $2\le k\le K$、$D>0$，有
$$
 \frac{k!}{m^k}\sum_{|I|=k}(M_I/k)^k e^{4M_I}
 \le D^{-(k-2)} k^2 v\,e^{(D+4)kb} Q((D+4)k)^{k/2} .\tag{3}
$$
在 (1) 中取 $\psi(y)=y^k e^{4ky}$。用 $y^{k-2}\le D^{-(k-2)}e^{Dky}$，$Y^2\le k\sum X_j^2$，取任一被平方的变量，用
$\mathbb E X^2 e^{(D+4)kX}\le v e^{(D+4)kb}$，余下的因子独立。这一估计保留 $v$，可用于非常接近独立的矩阵。对任意固定 $k\ge3$，另有上界
$$
 (k b)^{k-2} e^{4 k^2 b}\,k^2 v ,\tag{4}
$$
直接用 $Y\le kb$ 和 $\mathbb EY^2\le k^2v$ 即可。

## 4　由此得到的总余项

令 $0<\zeta\le1$。给定 $a,C_0$，可以取 $D\ge2$ 充分大，再取 $b_0>0$ 充分小，使在
$$
 b\le b_0,\qquad Q((D+6)K)\le2 \tag{5}
$$
时成立
$$
 \sum_{k=3}^K\sum_{|I|=k}|D_I(f)|\le
 \zeta\,\alpha^2 v/L,\qquad
 \sum_{k=2}^K\sum_{|I|=k}|D_I(f-f_J)|
 \le C' e^{-cJ}\alpha^2 v .\tag{6}
$$
这里的 $D,b_0$ 可依赖 $\zeta$。实际上，对第一式用 341 式 (1)、本篇 (3)、$k^k/k!\le e^k$。除以 $\alpha^2 v/L$（$v=0$ 时直接成立），第 $k$ 阶至多
$$
 k^2(eC)^k \alpha^{k-2} D^{-(k-2)} e^{(D+4)kb}2^{k/2}.
$$
取 $b_0\le\min(1/(32C_0),1/(D+4))$，再按 $e^{(D+4)b}\le e$ 的上界预先选 $D$，即可让从 $k=3$ 起的整个级数任意小。第二式相同，只多计 $k=2$，并以 $e^{-cJ}$ 替代 $1/L$。

若在同样条件下 $b\to0$，则第一式中的 $\zeta$ 可换成 $o(1)$，无需再改变 $D$。因为对每个固定 $k$ 可用 (4)，而整个级数有上述可求和上界。
