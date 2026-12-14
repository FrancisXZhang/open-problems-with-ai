# 634　若有严格反例，可选出每一行都有共同成分的最小元

2026-12-14。条件定理，解析证明草稿，待独立复核。用 [633](633-bridge-variation.md) 的一阶公式。相比 [631](631-correlation-gap.md) 对所有方向对的平均下界，这里允许重新选择最小元，结论施加在它支撑中的**每个方向**上。仍未排除这样的最小元。

## 1　结论

假设一般双侧高斯 Simes 不等式有某个有限严格反例。则存在 $A>0$、$c>0$、[621](../615-629/621-bridge-compactness.md) 的测度 $\mu$ 和 $\kappa>0$，使
$$
 \Psi(A,c;\nu_\mu)=b(A)<1,\qquad
 b(A-s)\ge b(A)+\kappa s\quad (0\le s\le A),\qquad b(0)=1 .
$$
在 $\ell^2$ 单位球的弱拓扑支撑 $S=\operatorname{supp}\mu$ 上，有某个 $\lambda>0$ 使
$$
 \boxed{\quad
 \inf_{x\in S}\int|\langle x,y\rangle|^2\,d\mu(y)\ge\lambda,\qquad
 \inf_{x\in S}\sum_{j=1}^r x_j^2\ge\lambda/2
 \quad\text{对某个有限 }r .
 \quad} \tag{1}
$$
坐标系可预先固定。这里不要求方向落在有限维空间，也不声称原来的有限反例本身满足某个事先指定的 $\lambda$。

事实上由 [622](../615-629/622-critical-minimum.md)，存在 $A_0>0$ 有 $b(A_0)<1$。可取 $\kappa=(1-b(A_0))/(2A_0)$，在 $[0,A_0]$ 上最小化 $b(A)+\kappa A$。该最小值存在。因为 $b(A)$ 在零点连续，在正点下半连续，后者由 [622 式 (6)](../615-629/622-critical-minimum.md) 一致排除趋向无穷的空余参数后用紧性得到。若所考察的下极限为 1，下半连续性直接成立。取到的 $A$ 必为正且 $b(A)<1$，并有上述单侧斜率不等式。由 [625](../615-629/625-endpoint-exclusion.md)，取到该值的 $c$ 为正。

## 2　在单位球上逐点比较

给定这样的 $(A,c,\mu)$，以后固定生成 $\nu=\nu_\mu$ 的公共标准正态序列 $Y$。对单位球中任意 $x$ 令
$$
 P_x=2\bar\Phi\left(\left|\langle x,Y\rangle+
                 \sqrt{1-\|x\|^2}\,N\right|\right),
 \qquad R_x(t)=\Pr(P_x\le t\mid Y),
$$
其中 $N$ 为额外的独立标准正态。$P_x$ 的边际均匀，$R_0(t)=t$，并且 $\int R_x(t)\,d\mu(x)=\nu([0,t])$。右侧等式可以先在所有有理时刻以及 1 成立，再用右连续性同时成立。

取 [633](633-bridge-variation.md) 的 $w_h,t_h$，构造
$$
 J_h(x)=\mathbb E\left[w_h\big(\mathbf1_{\{P_x\le t_h\}}-t_h\big)\right],
 \qquad J(x)=\lim_{h\downarrow0}J_h(x) .
$$
权重和时刻不用额外的 $N$。极限沿二进 $h$，且对 $x$ 一致。确实，先将 [633 式 (1)](633-bridge-variation.md) 的新障碍取为 $A R_x$，再取为 $A t$，把两个结果相减后除以 $A$。各自的误差一致为 $O_{A,c}(h^{1/4})$。所以 $J$ 有界，$J(0)=0$。

$J$ 在弱拓扑下上半连续。在 $\|x\|<1$ 处甚至连续。先固定 $h$。若 $x_m$ 弱收敛到 $x$，则与任意有限个 $Y_j$ 一起考虑时，生成 $P_{x_m}$ 的正态投影联合收敛到生成 $P_x$ 的正态投影，直接看协方差即可。更具体地，给定有限个 $Y_j$ 后，其条件正态的均值和方差逐点收敛。因此对任意有界连续函数 $f$，
$$
 \mathbb E[Z f(P_{x_m})]\to\mathbb E[Z f(P_x)]
$$
对每个可积且只用 $Y$ 和辅助桥随机性的 $Z$ 都成立。先取只依赖有限坐标和辅助随机性的 $Z$，再作 $L^1$ 逼近。由连续函数的一致逼近，亦可将 $f(P_{x_m})$ 换成有界连续的 $f(P_{x_m},t_h)$。取 $Z=w_h$，用从上方逼近闭集 $\{p\le t\}$ 的连续函数得到上半连续性。若 $\|x\|<1$，给定公共变量后 $P_x$ 有连续分布，没有等号原子，得到连续性。对 $h$ 的一致收敛将结论传给 $J$。

## 3　最小性强制的等式

写 $\overline J=\int J(x)\,d\mu(x)$。对任意确定的单位球概率测度 $\zeta$，按同一 $Y$ 耦合原测度和新测度，用 [633 式 (1)](633-bridge-variation.md) 及上面的一致收敛得
$$
 \lim_{\theta\downarrow0}
 \frac{\Psi(A,c;\nu_\mu)-\Psi(A,c;\nu_{(1-\theta)\mu+\theta\zeta})}{\theta}
 = A\left(\int J(x)\,d\zeta(x)-\overline J\right). \tag{2}
$$
由于起点是最小元，取 $\zeta=\delta_x$ 得 $J(x)\le\overline J$ 对所有 $x$ 成立。积分之后只能 $\mu$ 几乎处处相等。由上半连续性，闭集 $\{J\ge\overline J\}$ 包含整个弱支撑 $S$。

再令 $\zeta=\delta_0$。由 [622 第 5 节](../615-629/622-critical-minimum.md) 的独立项重新分组等式，混合后的值等于
$\Psi(A(1-\theta),c;\nu_\mu)$。它至少为 $b(A)+\kappa A\theta$。代入 (2) 即得
$$
 \boxed{\quad J(x)=\overline J\ge\kappa>0\quad(x\in S),\qquad
        J(x)\le\overline J\quad(\|x\|\le1).\quad} \tag{3}
$$
特别地 $0\notin S$。这里正斜率来自选择带线性代价的最小元。对某个任意指定的规模，未证明都能去掉支撑中的零向量。

## 4　由支撑得到逐行下界

定义 $e_\mu(x)=\int|\langle x,y\rangle|^2\,d\mu(y)$。它在弱单位球上连续，因对每个固定 $y$ 有点态收敛且可用常数 1 支配。若 $x\in S$，则 $x\ne0$。包含 $x$ 的弱开集 $\{y:|\langle x,y\rangle|>\|x\|^2/2\}$ 具有正 $\mu$ 质量，故 $e_\mu(x)>0$。由支撑紧性得统一的 $\lambda>0$。又 $e_\mu(x)\le\|x\|^2$，递增的开集 $\{\sum_{j\le r}x_j^2>\lambda/2\}$ 覆盖紧支撑，某个有限 $r$ 即可覆盖，得 (1)。

例如对任一支撑方向 $x$，至少 $\lambda/2$ 的其余参数质量满足 $|\langle x,y\rangle|\ge\sqrt{\lambda/2}$。在 [621 第 3 节](../615-629/621-bridge-compactness.md) 的独立方向抽样中，给定第 $i$ 项参数后，其余 $n-1$ 项独立，满足该条件的个数以概率至少 $1-\exp(-(n-1)\lambda/16)$ 不小于 $(n-1)\lambda/4$，由二项下尾界。对各行求和，故存在确定的有限表序列实现同一极限且最终每一行都满足这个比例条件。

还可以去掉对具体极小元的依赖。[下一篇](635-uniform-active.md)研究当 $\mu$ 也随表变化时的统一性。
