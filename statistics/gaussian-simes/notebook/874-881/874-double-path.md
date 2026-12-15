# 874　无平移时的双路径等式和两个尾部界

2026-12-15。解析证明草稿，待独立复核。使用 [869](../869-873/869-distinct-paths.md) 的全表质量 $t_i=\alpha w_i$、$\delta=1-\alpha$、$d^2=\delta^2+\sum_i t_i^2$。全表选两项，合计质量 $p$。其余表 $J$ 为独立标准正态 $X_i$。令 $0<a\le p$，
$$
 W=Q_p^J,\quad \Delta=Q_p^J-Q_{p-a}^J,\qquad
 V=\sum_{i\in J}c_i X_i,\quad \ell=\log(e/d),\quad\sum c_i^2\le\epsilon^2,\quad \epsilon=2^{-48}/\ell.
$$
记 $B=\max(p,\max_{i\in J}t_i)$，若 $J$ 为空则 $B=p$。本篇的有限测度为 $d\mu=\Delta(1-W)\,d\Pr$。核心改动是用它的实际质量来给正部下界。

## 1　两条路径

无平移时，869 第 2 节中 $F_i(x)=x$，故互补递推是等式。内层由 [862](../862-868/862-tilted-threshold.md) 的删除递推也是等式，每一步都是期望增量等于 $a$ 加上各单项质量乘以删除模型增量。先展开外层，再展开内层，得到
$$
 \boxed{\quad
 \mu(\Omega)=a\delta\sum_{\pi}(|\pi|+1)\prod_{i\in\pi}t_i .
 \quad} \tag{1}
$$
这里 $\pi$ 是 $J$ 上的有序无重复路径，包括空路径。外层的删除与内层的删除不交，顺次拼接后，长度为 $l$ 的路径可以在 $l+1$ 处切开。外层删除时 $p$ 不变，内层删除时两个偏移同步增加，差始终为 $a$。

有
$$
 2^{-10}a\delta d^{-2}\le\mu(\Omega)\le 2^8 a\delta d^{-2}. \tag{2}
$$
上界由两次 869 式 (1)。为得下界，从全表标号及质量为 $\delta$ 的空标号中有放回独立抽 $l$ 次。全部抽到 $J$ 中不同标号的概率等于该长度的路径质量和。由并集界，它至少为
$$
 1-l(p+\delta)-\binom l2\sum_{i\in J}t_i^2.
$$
因 $p+\delta\le3d$，对 $0\le l\le\lfloor1/(16d)\rfloor$，此下界至少为 $1/2$。对 $l+1$ 求和即得 (2)。

## 2　只给小于 $d$ 的前缀作标记

我们证明
$$
 \boxed{\quad
 \int e^{L V^2}\,d\mu\le 2^{10}a\delta d^{-2},
 \qquad L=2^{72}\ell .
 \quad} \tag{3}
$$
按 862 第 2 节给独立正态作指数平移，取任意实 $\lambda$。在路径第 $j$ 步，令 $P_j$ 为前缀质量，$i=i_j$，$v=|\lambda c_i|$。对于 $u\ge P_j$，令 $z_u=G^{-1}(u)$。有
$$
 F_i'(u)\le
 e^{2v^2\ell}
 \left(1+32v^2 e^{8v^2}\sqrt{d/P_j}\,
                       \mathbf1_{\{P_j<d\}}\right).
$$
确实，$z_u^2\le2\log(1/P_j)$，故 $z_u$ 至多为 $x=\sqrt{2\log(1/d)}$ 与 $y=\sqrt{2\log^+(d/P_j)}$ 之和。用
$$
 F_i'(u)\le\cosh(vz_u)\le\sqrt{\cosh(2vx)\cosh(2vy)}.
$$
第一项开平方后至多为 $e^{v^2 x^2}$。若 $y=0$ 则第二项等于 1。否则用 $\sqrt{\cosh(2vy)}\le 1+4v^2 y^2 e^{2vy}$，以及 $2vy\le8v^2+y^2/8$、$y^2\le8 e^{y^2/8}$ 得到所需界。

标记每个用了括号内第二项的步。普通路径段的质量和各至多 $16/d$。有 $q$ 个标记时，由前缀单调性，
$$
 \sum_{j\ {\rm marked}} t_{i_j}\sqrt{d/P_j}
 \le\int_0^d\sqrt{d/x}\,dx=2d .
$$
因此标记处这些因子的积至多 $(2d)^q/q!$，足以抵消多出的 $q$ 段路径各自的 $1/d$。各步指数之积至多 $e^{10\lambda^2\epsilon^2\ell}$，因为标号不重复。再将标记位置的系数平方之积对有序标号求和，至多为 $\epsilon^{2q}$。按 [869 第 2 节](../869-873/869-distinct-paths.md)，对任一子表 $K\subseteq J$，内层增量的平移期望满足
$$
 \mathbb E_\lambda\Delta_K\le
 \frac{16a}d e^{10\lambda^2\epsilon^2\ell}
 \sum_{q\ge0}\frac{(1024\lambda^2\epsilon^2)^q}{q!}.
$$
外层互补递推给出 $16\delta/d$，还原平移再乘 $e^{\lambda^2\sum_i c_i^2/2}$，故
$$
 \int e^{\lambda V}\,d\mu
 \le 2^8 a\delta d^{-2}\exp(2^{11}\lambda^2\epsilon^2\ell).
$$
取 $\lambda=\sqrt{2L}N$ 对独立标准正态 $N$ 平均。因为 $2^{12}L\epsilon^2\ell=2^{-12}$，得到 (3)。

## 3　很小的外部质量

还需
$$
 \int W^6\,d\mu\le2^{96}a\delta d^{-36} B^6 . \tag{4}
$$
若 $\delta\ge d/2$，去掉 $1-W$ 后由 [863 式 (3)](../862-868/863-threshold-moments.md) 及 $\delta^{-35}\le2^{36}\delta d^{-36}$ 即得。否则 $B\ge\sum_i t_i^2\ge3d^2/4$，直接用 (2)。

取 $\tau\ge1/2$。由 (3)、(4) 和 Cauchy–Schwarz，
$$
 \boxed{\quad
 \int W^3e^{16 V^2}\mathbf1_{\{|V|>\tau\}}\,d\mu
 \le 2^{-90}a\delta B^3 .
 \quad} \tag{5}
$$
确实，左侧至多为 $2^{53}a\delta B^3 d^{-19}e^{-L/16}$，因为 $16 V^2\le (L/2)V^2-L/16$ 当 $|V|>1/2$。由 $\ell=1+\log(1/d)$，系数满足所需界。同理直接用 (2)、(3)，
$$
 \mu\{|V|\le1/4\}\ge 2^{-11}a\delta d^{-2}. \tag{6}
$$
这里仅需 $2^{10}e^{-L/16}\le2^{-11}$。
