# 230　任意项数、相关受限时可直接核对的常数

2026-12-13。解析草稿，未独立复核。本篇只为 [229](229-growing-order.md) 的等权结果定常数。没有给 [228](228-four-fifths.md) 的任意相关结论提供显式水平起点。

## 1　结论及成对余量

用 229 的 $A=\log(1/\alpha),\ L=\log(m/\alpha),\ t=\alpha/m,\ \mu=\max_{i\ne j}|\rho_{ij}|,\ \eta=m^{-2}\sum_{i\ne j}\rho_{ij}^2$。若
$$
 A\ge1000,\qquad
 \mu L\le\frac{A^2}{1000(A+\log L)},
$$
则 229 的推导给出
$$
 F\le\alpha-\frac1{400}\alpha^2 L\eta.
$$
例如 $m\le\alpha^{-2}$ 时 $L\le3A$ 且 $\log L\le A$，故最大绝对相关至多 $1/6000$ 已经足够。这里的水平极小，仅为明确各步常数而设。

设 $l\ge1000$，由 Mills 比下界
$$
 G(\sqrt l)\ge \sqrt{2/\pi}\ e^{-l/2}/(\sqrt l+1/\sqrt l)>2e^{-l}.
$$
最后一步用 $e^{l/2}\ge l^2/8$。另外 $G(2\sqrt l)\le e^{-2l}$。于是 229 第 1 节的 $b=z_{2t}$ 及相关分位数满足 $\sqrt L\le b\le x\le2\sqrt L$。风险率至多 $3\sqrt L$，积分区间长度至少 $(\log 2)/(3\sqrt L)\ge 1/(5\sqrt L)$。$e^{y/2}(1-e^{-2y})\ge y/4$，可在 $0\le y\le1$ 用凹性，在 $y\ge1$ 用 $e^{y/2}\ge y/2$。故 [225 第 1 节](225-triangle-cost.md) 的条件导数至少为 $r^2L^{3/2}t/4$。乘区间长度、$\ell$ 的范围 $1/4$ 及 $t$，有
$$
 P_{ij}\ge t^2 L r_{ij}^2/80,\qquad
 D\ge \alpha^2 L\eta/160.
$$

## 2　整数阶 $k$ 增长时的密度常数

[229](229-growing-order.md) 式 (2) 可取 $C=4$。行列式因子至多 $2^k$，另有 $\mathbb E e^{U/10}=(10/9)^k$。对式 (3)，用原文 $P=C_b^{-1}$ 的算子范数上界 2、$N=k+\|z\|^2$。两次对数密度导数的绝对值至多 $3\omega N,10\omega^2 N$，两项空间梯度范数至多 $4\omega\sqrt N,16\omega^2\sqrt N$。由乘积法则，
$$
 \|\nabla\partial_b^2 f_b(z)\|
 \le 100 f_b(z)\omega^2 N^{3/2}(1+k\mu N).
$$
这里 $2\cdot3\cdot4+16=40$，且 $2(10+9)=38$，分别控制求导落在括号和密度上的系数。

用 $N\le3l(k+U)$，线段长至多 $U/\sqrt l$，且 $1+k\mu N\le 4(1+\beta)(k+U)^2$。角点差上界为
$$
 3000\cdot 2^k e^{2LM_T+U/10}\omega^2 l(1+\beta)(1+k+U)^5.
$$
对 $z\ge0$ 有 $z^5\le20^5e^{z/4}$。用 $\mathbb E e^{0.35U}=(20/13)^k$ 和 $|B_T|\le2^k$，余下常数因子至多
$$
 3000\cdot4^k\cdot20^5 e^{(k+1)/4}(20/13)^k\le 10^{20k}.
$$
所以 229 式 (3) 可用 $C=10^{20}$。这里已对各符号取均值，未另乘符号数。

## 3　平均、尾项与相对误差

229 式 (4) 两式均可取 $C=100$。当 $H\le A+8\log L$，只多出 $k(k-1)\le4^k$。当 $A+8\log L<H\le10L$，几何比小于 $e^{-H/5}<1/2$，剩余因子不超过 $2e^k4^k$。当 $H>10L$，$\mu\le e^{-4L}$ 保证 $m\mu L\le1$，余下因子不超过 $e^k4^k$。

由于 $10^{24}\le e^{0.06A}$，由 (3)、(4) 和 $k^k/k!\le e^k$，带符号误差总和至多
$$
 L(1+\beta)\eta\sum_{k\ge3}\alpha^{0.90k}
 \le 2L(1+A/1000)\eta\,\alpha^{2.7}
 \le \alpha^2 L\eta/1000 .
$$
这里 $10^{20}\cdot100\cdot e<10^{24}$，最后一步只需 $e^{0.7A}\ge2000(1+A/1000)$，可用指数级数的二次项。

若 $K\le m$，按 229 式 (5)，每个二进制段的上界是 $(4\cdot100\cdot 2e)^K\alpha^{0.96K}$，截断点的另一项至多为 $(4\cdot100\cdot 4e)^K\alpha^{0.96K}$，这里 $1+3^K\le4^K$。各项都小于 $\alpha^{0.90K}$，项数至多 $3L$。因 $0.90KA\ge7.2A+1.8H$，合计小于 $\alpha^2 L\eta/1000$。若 $K>m$ 则没有尾项。最后 $1/160-2/1000>1/400$，即得结论。

[有限枚举](checks/audit_growing_order.py) 对维数 2 至 9 的排序格子作 505,526 次截断比较，并按排列重数核对独立时每阶角点常数的积分消去。另对六个标号顶点上的全部 32,768 张图核验极大匹配的端点覆盖。见[输出](results/growing-order-checks.txt)。这些整数格子的检验未覆盖连续高斯密度的求导及其解析上界。
