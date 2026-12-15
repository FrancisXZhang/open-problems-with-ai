# 1018　最佳系数的候选式，最多只需一维最小化

2026-12-15。解析证明草稿，待独立复核。采用 [1016](1016-marked-exterior.md) 与 [1017](1017-mass-comparison.md) 的记号。$K_\lambda$ 表示单位质量的外部。这里先证明单积分的极小化，应用于高斯检验还需 [1019](1019-exterior-coupling.md) 和 [1020](1020-sharp-degree.md)。

## 1　两项质量比至多为 2 时

若 $1/2\le i/j\le 2$，则对每个 $z>0$ 有
$$
                           \int_0^z L(y)\,dy>0. \tag{1}
$$
事实上 $L$ 是下式与交换 $i,j$ 后的式子之和，
$$
   e^{-iy}\big[(2+iy)m(jy)-1-e^{-jy}\big]
     \ge e^{-iy}k(jy),\qquad
   k(x)=2m(x)-\tfrac12-\tfrac32 e^{-x}.
$$
$2x k(x)=4-x-(4+3x)e^{-x}$，导数为 $-1+(1+3x)e^{-x}$，从零先正后负，恰有一次正负转换。因此 $k$ 在正轴上也先正后负且只变号一次。由 $m(x)=\int_0^1 e^{-sx}ds$，
$$
       \int_0^\infty e^{-x/2} k(x)\,dx=2\log 3-2>0 .
$$
所以每个正上限下的截断积分也为正。对其再乘任意非负不增权函数积分，结果非负，这是对原函数作分部积分的直接结论。取权 $e^{-(i/j-1/2)x}$ 并令 $x=jy$，有限截断时终点权严格为正。另一方向同理，得 (1)。

对 $\nu$ 支持于 $[u,C]$，$u>0$，记 $\nu_u=(\lambda/u)\delta_u$。由 [1017 式 (1)、(2)](1017-mass-comparison.md)，$f_H-f_{H_u}$ 非负不增，$T_H-T_{H_u}$ 非负，且 $B>0$。把 (1) 用于前一差的积分，得到
$$
                 K_\nu(i,j)\ge K_{\nu_u}(i,j)
                        \quad(1/2\le i/j\le2). \tag{2}
$$
还有缩放公式 $K_\lambda(s i,s j)=K_{\nu_{1/s}}(i,j)$，在 [1016 式 (4)](1016-marked-exterior.md) 中换元 $y=x/s$ 即得。因而在此比例范围内，$K_\lambda(s i,s j)$ 随正数 $s$ 单调不增。

## 2　最大度给出的约束

固定最大度 $d\ge1$ 和权重比上限 $M\ge1$。假定两个单元总共最多有 $d+1$ 个标签，每个标签的质量倍数在 $[1,M]$。记单元质量倍数为 $i,j$。外部代表的质量倍数在 $[1,M(d+1)]$，$\int v\,d\nu=\lambda$。

令 $h=\lfloor(d+1)/2\rfloor,\ q=Mh$。定义紧集与系数
$$
 \mathcal J_{d,M}=
 \begin{cases}
   \{q\}, & d+1=2h,\\
   \{q\}\ \cup\ [\max(q,h+1),\,M(h+1)], & d+1=2h+1,
 \end{cases}
 \qquad
 \boxed{\quad \kappa_{d,M}(\lambda)=\min_{x\in\mathcal J_{d,M}}K_\lambda(q,x).\quad} \tag{3}
$$
则
$$
                    K_\nu(i,j)\ge \kappa_{d,M}(\lambda) . \tag{4}
$$
证明如下。先交换两单元使 $i\le j$，写 $S=i+j$。

* 若 $S\le 2q$，在固定总量下先平衡到 $(S/2,S/2)$，由 [1017 第 1 节](1017-mass-comparison.md) 不会增大系数。再用 (2) 取单位外部，最后沿等比例放大至 $(q,q)$，均不会增大系数。此情形已包括所有奇数 $d$。
* 若 $S>2q$，必有 $d+1=2h+1$ 且用满 $2h+1$ 个标签。较大者 $j>q$ 至少含 $h+1$ 个标签，故 $j\ge h+1$，$i\le q$。若 $j/i\ge(h+1)/h$，同一总量下先把比例降到 $(h+1)/h\le2$，再取单位外部，按比例放大到 $(q,M(h+1))$。因为 $S\le M(2h+1)$，这一步确为放大或不动。
* 余下情形 $1\le j/i<(h+1)/h$，直接取单位外部，按比例放大到 $(q,qj/i)$。其中 $qj/i\ge j\ge h+1$，且 $q\le qj/i\le M(h+1)$。仍得到 (4)。

这个比较没有对比例大于 2 的两项直接应用 (2)。所有比较中间值只用于估计积分，无需逐步对应实际标签分配。最终候选都可以实现。$q$ 取 $h$ 个质量倍数均为 $M$ 的标签，区间中的 $x$ 取 $h+1$ 个质量倍数均为 $x/(h+1)$ 的标签。

## 3　端点与等权情形

式 (3) 对 $\lambda\in[0,b]$ 连续，因为最小化在固定紧集上进行且被积表达式连续，见 [1016 第 3 节](1016-marked-exterior.md)。由 [1017 式 (4)](1017-mass-comparison.md)，
$$
 \kappa_{d,M}(0)=4\log2,\qquad
 \kappa_{d,M}(\lambda)>\frac{4\log2}{1-\lambda}\quad(0<\lambda<1).
$$
等权 $M=1$ 时，奇数 $d$ 只需 $K_\lambda(h,h)$，偶数 $d$ 取 $K_\lambda(h,h)$ 与 $K_\lambda(h,h+1)$ 中较小者。

固定 $\lambda<1,M$，让 $d\to\infty$，有 $\kappa_{d,M}(\lambda)\to4\log2/(1-\lambda)$。确实，上界为 $K_\lambda(q,q)=K_{\nu_{1/q}}(1,1)$。此时 $H_{1/q}\to cy$，且 $0\le H_{1/q}-cy\le\lambda y^2/(2q)$，故 [1016 式 (4)](1016-marked-exterior.md) 在零点附近仍有一致界，极限为 $K_{\rm lin}(1,1)$。这是先固定度数求渐近系数、再让度数增长的结论，未提供对增长度数一致的维数起点。
