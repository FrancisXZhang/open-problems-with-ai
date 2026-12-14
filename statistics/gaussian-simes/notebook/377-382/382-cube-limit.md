# 382　许多检验共用少数变量时的精确极限

2026-12-13。解析证明草稿，待独立复核。以下是固定水平下的极限公式。它不依赖第 361 篇、第 379 篇的严格余量论证，也没有给出收敛所需的具体维数。

## 1　结论与例子

对每个 $d$，令 $Y\sim N_d(0,I)$，取任意有限多个单位向量 $a_i\in\mathbb R^d$ 和正权重 $w_i$，总权重为 1。用 [377](377-free-horizon.md) 的 $H(t)$ 和拒绝概率 $F_d(\alpha)$。独立地按权重抽两个下标 $I,J$，允许抽中同一个下标。令
$$
 S_d=\sqrt d\,|\langle a_I,a_J\rangle| .
$$
若 $d\to\infty$ 时
$$
 S_d\ \Rightarrow\ |N(0,1)|,\qquad
 \sup_d\mathbb E e^{bS_d}<\infty\quad\text{对每个固定 }b>0 ,\tag{1}
$$
则对每个固定 $0<\alpha<1$，
$$
 \boxed{\qquad
 \lim_{d\to\infty}F_d(\alpha)
 =\bar\Phi\!\left(\sqrt{2\log(1/\alpha)}\right)<\alpha/2 .
 \qquad}\tag{2}
$$
严格不等式由 $G(x)<e^{-x^2/2}$ 对 $x>0$ 成立而得，因风险率严格大于 $x$。收敛在 $(0,1)$ 内的每个紧区间上一致，由分布函数单调性和极限连续性，在固定有限细网格上夹逼即可。

**立方体的例子。** 取 $m=2^{d-1}$ 个等权检验，
$$
 Z_s=\frac{Y_1+\sum_{j=2}^d s_jY_j}{\sqrt d},
 \qquad s\in\{-1,1\}^{d-1}.
$$
第一位固定为正，去掉了双侧检验中的整体反号重复。相关阵秩为 $d$，因为各方向外积的平均为 $I_d/d$。最大非对角绝对相关为 $1-2/d$（$d\ge2$），允许接近 1。两下标独立抽取时，$S_d$ 的分布是 $|1+\sum_{j=2}^d\varepsilon_j|/\sqrt d$，其中 $\varepsilon_j$ 独立等概率取 $\pm1$。对第一项也随机取符号不改变绝对值的分布。中心极限定理和 $\cosh u\le e^{u^2/2}$ 给 (1)，具体地 $\mathbb E e^{b S_d}\le2e^{b^2/2}$。故 (2) 适用。这个例子也满足 [381 第 2 节](381-rank-range.md)，取 $n=\sqrt d,\ D=I_d/\sqrt d,\ C=2$。

在名义水平 5% 下，(2) 的右侧等于 $\operatorname{erfc}(\sqrt{\log20})/2$，约为 $0.00718763121232$，即约 $0.718763\%$。这只描述 $d$ 趋于无穷时的概率。

## 2　固定时刻的二阶矩

定义
$$
 X_d=\frac{\|Y\|^2-d}{\sqrt{2d}},\qquad
 W_d(u)=\exp(\sqrt2 u X_d-u^2),\qquad H_d(u)=H(u\sqrt d).
$$
先证明每个固定 $u\ge0$ 都有
$$
 \|H_d(u)-W_d(u)\|_2\to0 .\tag{3}
$$
$u=0$ 时两者都为 1。以下取 $u>0,\ t=u\sqrt d,\ x=z(t)$，由 Mills 界有 $x^2=2t+O(\log t)$。

首先 $\mathbb EH_d(u)^2=\mathbb E K_t(S_d/\sqrt d)$，其中
$$
 K_t(r)=e^{2t}\Pr(|A|\ge x,|B|\ge x)
$$
是两个标准高斯变量在绝对相关 $r$ 下的联合尾比。对任何固定 $B_0>0$，有
$$
 \sup_{0\le s\le B_0}|K_t(s/\sqrt d)-\cosh(2us)|\to0 .\tag{4}
$$
用 [378 第 1 节](378-block-increments.md) 的密度比 $D$，这次直接取 $q=s/\sqrt d$，不用额外平滑。给定两个独立单位指数变量 $v,w$，在 $x_1=z(t+v),x_2=z(t+w)$ 处，$x_j^2/\sqrt d\to2u$，故 $D(x_1,x_2)\to\cosh(2us)$，对上述 $s$ 一致。由 $D\le C e^{q(x_1^2+x_2^2)}\le C_{u,B_0}e^{(v+w)/4}$ 对充分大的 $d$ 成立，取期望得到 (4)。

对 $s/\sqrt d\le1/8$ 用同一包络积分，$K_t(s/\sqrt d)\le C e^{4us}$。在更大相关处直接用 $K_t\le e^t\le e^{8us}$。由 (1) 取更大的固定指数可使 $S_d>B_0$ 上的积分一致趋小。因此
$$
 \mathbb E H_d(u)^2\longrightarrow
 \mathbb E\cosh(2u N)=e^{2u^2},\qquad N\sim N(0,1).
$$

## 3　与半径的混合矩

对固定实数 $v$，当 $d$ 足够大，
$$
 \mathbb E W_d(v)=
 e^{-v\sqrt d-v^2}(1-2v/\sqrt d)^{-d/2}\to1.
$$
因此 $\mathbb E W_d(u)^2=e^{2u^2}\mathbb E W_d(2u)\to e^{2u^2}$。用 $W_d(u)/\mathbb E W_d(u)$ 加权后，$Y$ 的每个独立分量的方差变成 $(1-2u/\sqrt d)^{-1}$。所以
$$
 \mathbb E[H_d(u)W_d(u)]
 =\mathbb E W_d(u)\frac{G(x\sqrt{1-2u/\sqrt d})}{G(x)}
 \longrightarrow e^{2u^2}.
$$
尾比取对数，用 $y\le2\phi(y)/G(y)\le y+1/y$ 在两个门槛之间积分，得 $ux^2/\sqrt d+O(d^{-1/2})$。三个二阶矩极限相同，故有 (3)。

## 4　把固定时刻换成整个区间

固定任意 $A>0$。我们证明
$$
 \sup_{0\le u\le A}|H_d(u)-W_d(u)|\ \longrightarrow\ 0
 \quad\text{依概率}.\tag{5}
$$
取 $T=A\sqrt d$，由 (1)，$M_T$ 一致有界。在 377 的网格取 $L=T$。其第 3 节的近似估计只用 $M_T$，在该节近似误差的估计中取 $h=2$ 即得，以趋于 1 的概率，前段网格 $|H-1|\le2\epsilon$，后段网格 $|H-B|\le2\epsilon$。在 $[0,U]$ 内用相邻网格点两侧夹逼，
$$
 e^{-\epsilon}H(t_{\rm right})\le H(t)\le e^{\epsilon}H(t_{\rm left}).
$$
这是因为 $e^{-t}H(t)$ 不增。故前段一致接近 1。同时 $U/\sqrt d\to0$，而 $\mathbb E X_d^2=1$，因此 $W_d$ 在前段也一致依概率趋向 1。

在 $[U/\sqrt d,A]$ 上令 $B_d(u)=B(u\sqrt d)$。由 378 式 (1) 取全体下标，
$$
 \mathbb E\int_{U/\sqrt d}^A |B_d'(u)|^2\,du\le C_A ,
$$
常数可依赖 (1) 的上界。对任意两点，$B_d$ 之差至多为间距的平方根乘上述积分的平方根。又 $B_d(U/\sqrt d)$ 依概率趋于 1。因此该段上确界依概率有界，且有一致的概率连续模。用上面同一夹逼式，把网格点的 $|H-B|$ 估计扩展到整段，即得 $\sup|H_d-B_d|\to0$ 依概率。$W_d$ 在 $|X_d|\le M$ 上有只依赖 $A,M$ 的 Lipschitz 常数。先取 $M$ 及积分的上界充分大，再对 $[0,A]$ 取固定足够细的网格，使用 (3) 和前后两段连续模，跨越分界点时分别夹逼至分界点，即得 (5)。

## 5　尾部、最大值与拒绝概率

对固定 $h>1$ 用 [380 式 (2)](380-quadratic-tail.md) 取 $D=I_d/\sqrt d,\ V=A\sqrt d$。当 $d\ge A^2$ 且 $V$ 足够大时，
$$
 h\Pr(\exists u\ge A:H_d(u)\ge h)\le8h e^{-A^2/256}.
$$
由中心极限定理 $X_d\Rightarrow N(0,1)$。在每个固定的 $[0,A]$ 上，(5) 给出上确界依分布趋向 $\sup_{0\le u\le A}\exp(\sqrt2uN-u^2)$，它在 $h>1$ 处没有原子，因为在 $N>0$ 时随 $N$ 严格增加。令 $A\to\infty$，用尾界和
$$
 \sup_{u\ge0}(\sqrt2uN-u^2)=(N_+)^2/2
$$
就得到 (2)。此处排除了 $h=1$，因为极限上确界在 1 有原子。推导没有将每个固定时刻的收敛直接当成无穷区间上确界的收敛。

## 6　有限复算能核对哪些步骤

[区间算术程序](../checks/check_quadratic_tail.py)和[输出](../results/quadratic-tail-checks.txt)枚举 $2\le d\le16$ 的相对符号，核对内积分布及二、四阶矩。对更大的五个 $d$，利用独立符号个数的二项分布直接加总 $K_t(r)$，无需存储 $2^{d-1}$ 个检验。取 $u=1,\ t=\sqrt d$，用 [332 式 (4) 前的导数公式](../331-339/332-smoothed-count.md)，
$$
 K_t(0)=1,\qquad
 K_t'(r)=\frac{e^{2t-x^2/(1+r)}-e^{2t-x^2/(1-r)}}{\pi\sqrt{1-r^2}}\quad(0<r<1).
$$
程序用复球区间积分计算相邻可能相关值之间的增量。平方根检查解析性，避开 $\pm1$。在 $r=1$ 直接用 $K_t(1)=e^t$。若提前结束，未加项上界为剩余概率乘 $e^t$。混合矩和半径矩用第 3 节的有限等式。

| $d$ | $\mathbb E H_d(1)^2$ | $\mathbb E(H_d(1)-W_d(1))^2$ |
| --- | --- | --- |
| 64 | 3.070433 | 54.582831 |
| 256 | 3.995852 | 7.273917 |
| 1,024 | 4.990794 | 1.858449 |
| 4,096 | 5.848386 | 0.528906 |
| 16,384 | 6.468385 | 0.151004 |

表中按六位小数取近似值。有限检查只计算一个时刻的矩，没有计算各维数的整组误报率。程序另给 (2) 右侧四个水平的区间。[实代数文件](../quadratic-tail.smt2)与[输出](../results/quadratic-tail-algebra.txt)核对本组 24 个局部标量蕴含。以上检查不认证极限论证或一般猜想。

[另一路浮点复算](../checks/check_cube_direct.py)直接给定第一个投影，按 $y=x+v/x$ 在正半轴积分，
$$
 K_t(r)=2e^{2t}\int_x^\infty \phi(y)
 \left[\bar\Phi\left(\frac{x-ry}{\sqrt{1-r^2}}\right)
       +\bar\Phi\left(\frac{x+ry}{\sqrt{1-r^2}}\right)\right]dy
 \quad(0\le r<1).
$$
这条计算不对相关系数求导。它在 $v=150$ 截止，在双精度下与上述五组区间中点的绝对差均小于 $10^{-8}$。该比较没有严格估计截断及舍入误差，只作交叉检查。
