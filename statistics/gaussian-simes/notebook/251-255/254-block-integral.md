# 254　从一个中心推广到一批主项

2026-12-13。局部证明草稿，待独立复核。主项权重可以不同。给定一个参考项的残差后，绝对投影超过它的主项集合只会逐个缩小。因此一行至多出现主项数那么多种前缀质量。这个事实允许把 [252](252-anchor-integral.md) 的积分方法用于多个主项。[255](255-block-transfer.md) 将主项换成任意多条接近的方向。

## 1　范围

令 $G=2\bar\Phi,\ p_i=G(|Z_i|),\ z_t=G^{-1}(t)$，高斯向量中心化，各边际方差为 1，允许任意半正定相关阵。记 $F(\xi)$ 为某非空集的全部 p 值不超过 $\xi$ 乘其总权重的概率。正权重合计 1。把所有坐标分为 $M$ 个主项 $i\in B$ 和 $N$ 个外围项 $j\in T$，各自主项权重为 $W_i$，外围项权重为 $w_j$，记
$$
 V=\sum_{j\in T} w_j,\qquad v_j=w_j/V,\qquad
 r_{ij}=|\rho_{ij}|,\qquad r_j=\max_{i\in B}r_{ij}.
$$
固定 $0<h<0.42,\ \nu>h,\ 0<\kappa\le r_*<1,\ \tau\ge0$。设
$$
 \min_{i\in B} W_i\ge\alpha^h,\qquad
 0<V\le\alpha^\nu,\qquad
 \max_{j\in T}r_j\le r_*,\qquad
 \sum_{j:\ r_j\ge\kappa}v_j\ge\alpha^\tau . \tag{1}
$$
主项内部与外围内部的相关性均无附加假设。这两个集合都非空。设
$$
 \lambda(r)=\frac{1-r}{1+r},\qquad
 e_h(r)=\frac{(\sqrt{1+h}-r\sqrt{1+\nu})_+^2}{1-r^2}.
$$
要求
$$
 \min_{\kappa\le r\le r_*}(\lambda(r)-e_h(r)-2h)>0,\qquad
 e_h(\kappa)+\tau<p<\lambda(\kappa)-2h. \tag{2}
$$
若 $\log N\le\alpha^{-\nu/2}$，无须再加条件。若允许任意有限 $N$，另要求 $p<(1+\nu)/3$。则对充分小的 $\alpha$ 和全部 $\alpha\le\xi\le2\alpha$ 有
$$
 \boxed{\qquad F(\xi)\le\xi-2\alpha V\alpha^p .\qquad} \tag{3}
$$
常数 2 可以换成任意固定正常数，只需相应缩小起点。这里把条件都用 $\alpha$ 表示，在一个小区间内同时处理 $\xi$，以便下一篇稍微提高水平。

下面两组参数均允许任意有限 $N$。

| $h$ | $\nu$ | $\kappa$ | $r_*$ | $\tau$ | $p$ |
|---|---|---|---|---|---|
| $1/100$ | $1$ | $1/4$ | $9/10$ | $1/10$ | $57/100$ |
| $1/10$ | $2$ | $1/3$ | $3/5$ | $1/25$ | $59/200$ |

[有理数程序](../checks/audit_anchor_gap.py)在各自的 512 个闭区间上检查 (2)，最小差都超过 $3/100$，见[记录](../results/anchor-gap-checks.txt)。这是第一个差的下界，第二个严格区间另行检查。$\lambda$ 与 $e_h$ 都不增，后者用正部内除以 $\sqrt{1-r^2}$ 后求导，导数为 $(r\sqrt{1+h}-\sqrt{1+\nu})/(1-r^2)^{3/2}<0$。因此在每段上用 $\lambda$ 的右端和 $e_h$ 的左端即可。

## 2　主项和新增成功

记 $P$ 为只用主项即可成功的事件，$H$ 为存在含主项的成功集，$R$ 为只用外围项即可成功的事件。各自保持原权重和水平 $\xi$。则
$$
 F(\xi)\le \Pr(P)+\Pr(H\setminus P)+\Pr(R\setminus P).
$$
用 [217 第 1 节](../217-standalone.md) 对主项归一化，水平为 $\xi(1-V)$，最小归一化权重至少 $\alpha^h\ge(\xi(1-V))^{0.42}$，最终有
$$
 \Pr(P)\le\xi(1-V). \tag{4}
$$
以下只需要 (4)。若已知主项系统的控制，例如主项相互独立，则本篇不必调用 217。

在 $H\setminus P$ 上选择一个成功集，取其中 p 值最大的**主项** $i$，有并列时任取。令 $x=|Z_i|$，并把其他投影调号写为 $|r_{ik}x+U_k|$，残差向量独立于 $x$。定义
$$
 q_i(x)=\sum_{k\in B}W_k\mathbf1_{\{|r_{ik}x+U_k|\ge x\}} .
$$
这里 $r_{ii}=1,\ U_i=0$。由选法，所选集的主项质量至多为 $q_i(x)$。由于主项单独不成功，必有 $G(x)>\xi q_i(x)$。故
$$
 0<G(x)/\xi-q_i(x)\le V .
$$
并且所选集的每个外围项都满足
$$
 |r_{ij}x+U_j|\ge z_{\xi(q_i(x)+V)}\ge x-d,\qquad
 d=\frac{V}{\alpha^h z_\xi}=o(1/z_\xi). \tag{5}
$$
确实，$x\ge z_\xi$，$x<z_{\xi q_i(x)}$，相邻两个分位数的差至多 $\log(1+V/q_i(x))/z_\xi$，这里用 $q_i(x)\ge W_i\ge\alpha^h$ 及风险率下界。由 (5)，这些外围项都在纯残差事件
$$
 D_{ij}=\{U_j\ge(1-r_{ij})z_\xi-d\}
 \ \cup\ \{U_j\le-(1+r_{ij})z_\xi+d\}
$$
上。令 $T_i=\sum_{j\in T}w_j\mathbf1_{D_{ij}}$。回到所选集的总权重，得到
$$
 0<G(x)-\xi q_i(x)\le\xi T_i . \tag{6}
$$

固定残差。对每个其他主项，$|r_{ik}x+U_k|\ge x$ 等价于 $U_k\ge(1-r_{ik})x$ 或 $U_k\le-(1+r_{ik})x$。对 $x\ge0$，这两个条件都只能由真变假，也包括 $r_{ik}=1$。因此 $q_i(x)$ 至多取 $M$ 个不同值。对于每个值，(6) 将均匀变量 $G(x)$ 限制在长度 $\xi T_i$ 的区间。对残差积分后再对 $i$ 求和，有
$$
 \Pr(H\setminus P)\le M\xi\sum_{i\in B}\sum_{j\in T} w_j\Pr(D_{ij})
 \le \xi V\sum_{j\in T}v_j\alpha^{\lambda(r_j)-2h-o(1)}. \tag{7}
$$
最后一步用了 $M\le\alpha^{-h}$、$r_{ij}\le r_j\le r_*$ 及 $U_j$ 的方差 $1-r_{ij}^2$。正向尾的标准化门槛为 $z_\xi\sqrt{\lambda(r_{ij})}-o(1/z_\xi)$，负向门槛更高。因 $r_*<1$，所有误差一致。区间的端点可以依赖残差，不要求各个区间互不相交。

## 3　外围单独成功的代价

令 $\beta=\xi V,\ A=z_\beta,\ y=A-1/A$。对每个 $j$ 固定一个达到 $r_j$ 的主项 $i(j)$，定义
$$
 C_j=\bar\Phi\!\left(\frac{z_{\xi W_{i(j)}}-r_jy}{\sqrt{1-r_j^2}}\right).
$$
在 $P^c$ 上全部主项均未单独成功。以 $j$ 为参考，若 $|Z_j|\ge y$，则 $i(j)$ 的调号后残差小于 $z_{\xi W_{i(j)}}-r_j y$。这是一个概率为 $1-C_j$ 的残差事件。每一行可以选不同的 $i(j)$。

在 $\log N\le\alpha^{-\nu/2}$ 时，用 [252 第 2 节](252-anchor-integral.md) 的逐行积分并按 [253 第 3 节](253-anchor-range.md) 对权重求和。因 $\beta\le2\alpha^{1+\nu}$，有
$$
 \Pr(R\setminus P)\le \xi V\left[1-\sum_j v_j C_j+O(\alpha)\right]. \tag{8}
$$
任意有限 $N$ 时，用 253 第 4 节的带事件得分证明，(8) 的 $O(\alpha)$ 换为 $O(\{\beta(1+\log(1/\beta))^2\}^{1/3})$。使用 [197](../182-216/197-uniform-small.md) 时只对外围系统归一化，每个 $j$ 可使用其自己的正交残差事件。两种误差均为 $o(\alpha^p)$。

由 $z_{\xi W_{i(j)}}\le z_{\alpha^{1+h}}$ 和 $A\ge z_{2\alpha^{1+\nu}}$，在 $r_j\in[\kappa,r_*]$ 上一致有
$$
 C_j\ge\alpha^{e_h(r_j)+o(1)} .
$$
据 (2)，(7) 中相应单项的幂次高出一个固定正数，所以这些项与 (8) 的减项相加至多为 $-\xi V\alpha^{e_h(\kappa)+\tau+o(1)}$，这里用了 (1)。在 $r_j<\kappa$ 时直接丢弃 (8) 的减项，(7) 剩余至多 $\xi V\alpha^{\lambda(\kappa)-2h-o(1)}=o(\xi V\alpha^p)$。加上 (4)，由幂次严格性得到 (3)。

主项间、外围项间均未假设正定性或符号一致性。条件限制的是外围总权重、主项最小权重以及跨两部分的最大绝对相关。
