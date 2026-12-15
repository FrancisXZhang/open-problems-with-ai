# 1078　固定外部数据时，正向余量与单个反向成员的代价

2026-12-15。解析证明草稿，待独立复核。沿用 [1074](1074-ray-entry.md) 的固定外部数据、正向规则和实际双侧规则。当前组记作 $D_0$，避免与下面的常数 $B$ 重名。固定 $i\in D_0$，只要求组内 $r_j=|\rho_{ij}|\ge c$，其中 $0<c<1$。组内秩任意。记
$$
 \begin{gathered}
 V=V_{D_0},\quad q_*=\alpha V,\quad a=G^{-1}(q_*),\qquad
 \sigma_j=\sqrt{1-r_j^2},\quad \sigma=\sqrt{1-c^2},\\
 \eta=(1-c)/\sigma,\quad l_j=\sigma_j/\sigma,\quad
 Y_j(x)=r_jx+W_j,\qquad W_j\sim N(0,\sigma_j^2).
 \end{gathered}
$$
$W_j$ 为 1074 的残差投影，可相关或退化。以下用 $\mathbb E_0$ 表示只对组内取期望，令 $D=\mathbb E_0\Delta$ 和 $C_0=\mathbb E_0 C$。按 1074 式 (1)，本项的条件期望份额除以 $\alpha w_i$ 后至多为 $1-D+C_0$。

## 1　反向项

有
$$
 \boxed{\quad C_0\le E(a)\sum_{j\in D_0}l_j,\qquad
 E(a)=\frac{\lambda(a)\sigma}{c}\frac{\phi(a/\eta)}{(a/\eta)^2}
                \left(1+\frac{1-c}{ca^2}\right).\quad} \tag{1}
$$
若在 $x<X$ 选入 $i$，则 $x\ge a$ 且某个组内成员反向越过 $-a$。按这些成员用并集界，利用入选点上 $g(x)/q(x)\le\lambda(x)$。若 $\sigma_j=0$ 则不会反向。否则该成员贡献至多为
$$
       \int_a^\infty \lambda(x)\bar\Phi((a+r_jx)/\sigma_j)\,dx .
$$
写 $A_j=(1+r_j)a/\sigma_j\ge a/\eta$，$y=x-a$。由 $\lambda(a+y)\le\lambda(a)(1+y/a)$ 和
$\bar\Phi(A_j+t)\le\phi(A_j)e^{-A_jt}/A_j$，积分至多为
$$
        \frac{\lambda(a)\sigma_j}{r_j}\frac{\phi(A_j)}{A_j^2}
              \left(1+\frac{1-r_j}{r_ja^2}\right)\le l_j E(a).
$$
这一步没有按成员质量加权。下一节保留正向项中每个成员的相对质量，以便最后逐项比较。

## 2　正向余量

任取
$$
 0<a_0\le a,\quad B\ge a_0,\quad S\ge1,\quad
 \mu>0,\quad 0<L\le\lambda(a_0).
$$
定义
$$
 \begin{aligned}
 k_0&=\sigma\lambda(a_0),\quad
 K=2\phi(0)\frac c\sigma\frac{k_0}{\lambda(k_0)},\qquad
 \kappa=(\eta B)^2/2,\\
 y(u,q)&=\frac{u+(1-c)q}{c},\\
 T(u)&=\min\bigg\{\mu,\frac{\mu u}{1-c},
          1-e^{-\lambda(a_0)u+u^2/2},\\
 &\hspace{27mm}\inf_{0\le q\le1}
       \left[\mu q+\exp(-(\lambda(B)+q)y(u,q)-y(u,q)^2/2)\right]\bigg\},\\
 J&=\frac{1}{1+\mu/K}
       \int_0^L T(u)\phi(\max\{u/\sigma,\eta B-u/\sigma\})\,\frac{du}{\sigma}>0 .
 \end{aligned}
$$
只要正向首次入选位置 $X$ 有一个中位数 $b\le SB$，就有
$$
 \boxed{\quad D\ge J S^{-2}e^{-\kappa(S^2-1)}
                      \sum_{j\in D_0}\frac{w_j}{V}l_j .\quad} \tag{2}
$$
特别地，确定界 $G^{-1}(\alpha w_i)\le SB$ 足够。这一估计允许 $S$ 由权重决定。下面逐一说明从 [1064](../1063-1073/1064-entry-spread.md) 和 [1065](../1063-1073/1065-entry-prices.md) 转用公式时需检查的地方。

### 2.1　外部条件固定时的中位数界

把所有质量除以 $q_*$，正向最大质量 $Q(x)/q_*$ 至多为 1，正向首次非零处至少为 $G(X)/q_*$。因此 1064 式 (1) 的推导可直接使用 $q_*$ 代替该篇的 $\alpha$。具体地，令 $P(t)=\Pr_0(X\le t)$，有
$$
 D=\int_a^\infty\lambda(t)
       \int_t^\infty\frac{g(x)}{G(t)}
          [\Pr_0(Q(x)\ge G(t))-P(t)]\,dx\,dt .
$$
$Q$ 在此仍是未除以 $q_*$ 的质量。对 $x\ge t$，事件 $Q(x)\ge G(t)$ 是残差空间中的有限个闭多面体的并。只需对每个候选集检查一次组外数据，因为其门槛由集合本身确定。留下的集合仅对内部成员施加半空间条件。因此当 $x$ 增加 $u>0$ 时，该事件包含原集合的半径 $cu/\sigma$ 的开邻域。1064 第 2 至 3 节的高斯测度扩张和积分完全适用，给出
$$
                      D\ge K\mathbb E_0|X-b| .
$$
这里使用了 $a\ge a_0$，没有使用 1064 第 4 节的组内质量下界。

### 2.2　入选成员的质量

令 $A$ 为在 $X$ 处达到 $Q(X)$ 的集合，$p=G(X)$。对 $x\ge X$，所有满足 $Y_j(x)\ge X$ 的组内成员都能一同加入 $A$，包括原有外部成员在内的各项仍然达标。因此
$$
 1-\frac{p}{Q(x)}\ge\frac{Q(x)-p}{q_*}
 \ge \sum_{j\in A\cap D_0}\frac{w_j}{V}
                       \left(1-\frac{p}{Q(X)}\right)
    +\sum_{j\in D_0\setminus A}\frac{w_j}{V}\mathbf1_{\{Y_j(x)\ge X\}} .
$$
此处组内归一化质量之和为 $w(D_0)/V\le1$。用 $g(x)/G(X)$ 在 $[X,\infty)$ 积分，得 1065 式 (1) 的逐项界，权重改为 $w_j/V$。若 $j\in A$ 且 $Y_j(X)<X$，则 $Q(X)\ge G(Y_j(X))$。若它不在 $A$ 且低于 $X$，则当 $x=X+(X-Y_j(X))/r_j$ 时就能加入。这说明两项取小的推导仍成立。

### 2.3　可独立选择的尺度

1065 第 2 至 3 节中的尺度可取任意 $S\ge1$，只需 $X\ge a_0,\ b\le SB$。逐项检查如下。在 $W_j=(1-r_j)b-l_j u/S$ 上，令 $q=S|X-b|$。当 $q\le1$ 时
$$
 \frac{l_j}{S}(u-(1-c)q)\le X-Y_j(X)\le
 \frac{l_j}{S}(u+(1-c)q),\qquad
 \lambda(a_0)\le\lambda(X)\le S(\lambda(B)+q).
$$
若 $q\ge1$，只用 $\mu|X-b|$ 即可。于是按 1065 式 (3)，逐项函数加 $\mu|X-b|$ 至少为 $l_jT(u)/S$。对 $l_j>0$，该 $u$ 的密度为
$$
 \frac1{\sigma S}\phi\left(
          \sqrt{\frac{1-r_j}{1+r_j}}\,b-\frac{u}{\sigma S}\right).
$$
由于第一项在 $[0,\eta BS]$，1065 第 3 节的密度下界给出因子 $e^{-\kappa(S^2-1)}/(\sigma S)$ 及 $J$ 中的正态密度。对 $l_j=0$ 取零。按 $w_j/V$ 加总，全部偏差项至多为 $\mu D/K$。移项即得 (2)。
