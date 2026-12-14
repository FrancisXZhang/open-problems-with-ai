# 616　检出严格反例所需的临界参数

2026-12-14。解析证明草稿，待独立复核。本篇先对任意边际均匀的 p 值给出估计，再回到高斯模型。沿用 [615](615-critical-density.md) 的密度 $K_{a,c}$ 和 $\mathcal B(a,c)$，$A=\sum a_i$，$H=A+c$，$\mathcal S$ 是开单纯形。下标 0 表示余量，$a_0=c$。

## 1　两种密度

若 $c>0$，置
$$
 P_{a,c}(v)=\frac{c}{H v_0}K_{a,c}(v)
            =\frac{\prod_{i=0}^d f_{a_i}(v_i)}{f_H(1)}.
$$
由 [615 式 (3)](615-critical-density.md)，它的积分为 1。于是
$$
 \mathcal B(a,c)=\frac Hc\,\mathbb E_P[1-F(v)]. \tag{1}
$$
$K$ 对应未条件化的映射，$P$ 对应给定无环。后者的公式也可由 [604 式 (1)](../603-606/604-rooted-forest.md) 得到。$c=0$ 时始终可用 $K$，不能在 (1) 中直接除以零。

任意非空原项集 $S$ 在两种密度下的总质量 $u=v(S)$ 均可将参数合并成 $p=a(S)$ 和 $q=H-p$。对 $P$ 要求 $q>0$，$K$ 允许 $q=0$。在 $0<u<1$ 设
$$
 z=\frac{H u-p}{\sqrt{u(1-u)}},\qquad
 \frac{dz}{du}=\frac{p(1-u)+qu}{2[u(1-u)]^{3/2}} .
$$
由卷积公式，两种质量密度与 $\phi(z)dz$ 的比分别为
$$
 K:\ \frac{2p(1-u)}{p(1-u)+qu},\qquad
 P:\ \frac{2pq}{H[p(1-u)+qu]} .
$$
两者均不超过 2。因此任意 $0<y<p/H$ 有
$$
 \Pr\{v(S)\le y\}\le
 2\Phi\left(-\frac{p-Hy}{\sqrt{y(1-y)}}\right)
 \le \exp\left(-\frac{(p-Hy)^2}{2y(1-y)}\right). \tag{2}
$$
对 $y>p/H$ 的上尾同理。当 $q=0$ 时 $z$ 的值域只到 0，不影响下尾界。

## 2　只需在原样本上选一个成功集

给定 $d$ 个等权原项，在水平 $\beta$ 的拒绝概率为 $F_0$。假设 $F_0=\beta+\Delta$，$\Delta>0$。取
$$
 \theta=\beta+\Delta/3,\qquad
 a_i=H\theta/d,\qquad c=H(1-\theta),\qquad
 H\ge\frac{3\sqrt{2\beta d\log(3/\Delta)}}{\Delta}.
$$
按密度 $P$ 独立抽取随机质量。原表一旦成功，按事先约定的次序取一个成功集 $S$，记 $s=|S|$。这个选择不使用随机质量。在给定原始数据后，令 $y=s\beta/d$，则 $p-Hy=H s\Delta/(3d)$。式 (2) 给出
$$
 \Pr_P\{v(S)<s\beta/d\}\le
 \exp(-H^2\Delta^2s/(18\beta d))\le \Delta/3 .
$$
只要该集合的随机质量不小于原门槛，它就仍会成功。无需对全部子集作并集界。由 (1)，
$$
 \boxed{\quad\mathcal B(a,c)\le
 1-\frac{\Delta}{3(1-\theta)}<1 .\quad} \tag{3}
$$
因此只需 $\sqrt d$ 量级的 $H$ 乘上由 $\beta,\Delta$ 决定的因子。没有给出与未知反例大小和超额均无关的统一上界。

## 3　最坏比值

对每个原高斯表用下标 $R$ 标识其函数。记
$$
 b_*=\inf_{d,R,0<\beta<1}\frac{1-F_{d,R}(\beta)}{1-\beta}.
$$
由 [615 式 (4)](615-critical-density.md)，每个 $\mathcal B_R(a,c)$ 都至少为 $b_*$。反过来，对给定原表令 $a_i=H\beta/d,\ c=H(1-\beta)$ 再令 $H\to\infty$。由 (2) 每个随机质量趋于 $\beta/d$，对固定 $d$ 联合依概率收敛，故 $K$ 下有界连续的 $B(v)$ 期望趋于原比值。于是
$$
 \boxed{\quad b_*=\inf_{d,R,H>0,\,0<\theta<1}
 \mathcal B_R((H\theta/d)_{i=1}^d,H(1-\theta)).\quad} \tag{4}
$$
甚至可限制 $H$ 为正整数、$\theta$ 为有理数。理由是 $H$ 可以沿正整数趋于无穷，且任一固定有限表在水平上连续。如果已有一个严格反例，也可先将 $\beta$ 改为附近的有理数，再在上面的成功集比较中把 $\Delta/3$ 换为足够小的有理增量。

在固定 $a$ 时另有
$$
 K_{a,c}(v)=K_{a,0}(v)\exp\left(Ac-\frac{c^2(1-v_0)}{2v_0}\right). \tag{5}
$$
因 $B(v)\le d$，在 $c\downarrow0$ 时 $\mathcal B(a,c)\to\mathcal B(a,0)$。以下 [617](617-bridge-maximum.md) 将 (5) 解释成路径上的一次换密度。
