# 1049　用每个入选标签的高斯边界测度控制共同入选

2026-12-15。解析证明草稿，待独立复核。本篇的边界公式适用于任意有限项数 $m\ge2$、等权、任意 $0<\alpha<1$。先假设相关阵正定。记 $G=2\bar\Phi,\ g=2\phi,\ t=\alpha/m,\ l_k=G^{-1}(kt)$。采用 [1046](1046-four-boundary.md) 的最大成功集份额 $S_i$ 和 $A_k(x)=\min(1,G(x)/(kt))$，下标范围改为 $1,\ldots,m$。目标是给 $D_i=1-\mathbb E S_i/t$ 找下界，有 $\alpha-F=t\sum_iD_i$。

## 1　高斯空间中的集合

固定 $i$，逐项调号使 $r_j=R_{ij}\ge0$。写 $\sigma_j=\sqrt{1-r_j^2},\ v_j=r_j/\sigma_j$。给定 $Z_i=x\ge0$，其余各项表示为
$$
       Y_j=r_j x+\sigma_j \langle u_j,N\rangle ,
$$
$N$ 是 $m-1$ 维标准高斯，$u_j$ 是单位向量，正定性保证这些向量线性无关。将 $i$ 强制入选。记 $E_j(x)$ 为此时 $j$ 入选且 $Y_j>0$ 的事件，视为 $N$ 空间的集合。忽略无关紧要的界面，它是有限个多面体的并。它满足
$$
       \{Y_j\ge l_2\}\subseteq E_j(x)\subseteq\{Y_j\ge l_m\}.
$$
第一个包含关系来自只取 $i,j$，第二个来自全局门槛。记 $\mathcal P$ 为高斯周长，即在边界的各个面上用标准高斯密度对面积积分，内部面不计。则
$$
 \mathcal P(E_j(x))\ \ge\
 H_j(x):=\min\left\{\phi\left(\frac{l_2-r_jx}{\sigma_j}\right),
                    \phi\left(\frac{l_m-r_jx}{\sigma_j}\right)\right\}. \tag{1}
$$
这是因为质量为 $q$ 的集合的高斯周长至少为 $I(q)=\phi(\Phi^{-1}(q))$，且 $I$ 凹。两个半空间给出 $q$ 的上下界。下面给出所需周长不等式的证明。

## 2　有限个多面体的高斯周长

令 $\gamma$ 为标准高斯概率测度，$P_s f(y)=\mathbb E f(e^{-s}y+\sqrt{1-e^{-2s}}\,N)$。取 $f=\mathbf1_E$，$E$ 为上一节的集合。以下先对 $f_\epsilon=\epsilon+(1-2\epsilon)f$ 论证，$0<\epsilon<1/2$。写 $u=P_s f_\epsilon$，$s>0$。

对任意 $0\le h\le1$ 和单位向量 $v$，$\mathbb E[h(N)\langle v,N\rangle]$ 不超过 $I(\mathbb E h)$。事实上取使上尾概率等于 $\mathbb E h$ 的半空间指示函数，二者之差乘 $\langle v,N\rangle$ 减去门槛，逐点比较即可。对正态平移密度求导得
$$
    |\nabla u|\le\frac{e^{-s}}{\sqrt{1-e^{-2s}}}I(u).
$$
另外，移位求导也可在 $E$ 的各面上作通量积分。取绝对值后，每个面上为 $e^{-s}(1-2\epsilon)$ 乘均值 $e^{-s}y$、协方差 $(1-e^{-2s})I_{\rm mat}$ 的高斯密度。对 $y$ 按 $\gamma$ 积分便还原标准高斯密度。故
$$
     \int|\nabla u|\,d\gamma\le e^{-s}\mathcal P(E).
$$
可先在有界多面体上用散度定理，再截断无界面，边远处的高斯积分趋零。

由核公式直接求导，$\partial_s u=\Delta u-y\cdot\nabla u$。由于 $I''(q)=-1/I(q)$，高斯分部积分给出
$$
 \frac{d}{ds}\int I(u)\,d\gamma
      =\int\frac{|\nabla u|^2}{I(u)}\,d\gamma
      \le\frac{e^{-2s}}{\sqrt{1-e^{-2s}}}\mathcal P(E).
$$
在 $s>0$ 的紧区间上，$u$ 的空间导数有界，$u$ 远离 0、1，因而上述微分积分合法。右端系数从零到无穷的积分等于 1。两端分别由有界收敛得到 $\int I(f_\epsilon)\,d\gamma$ 和 $I(\int f_\epsilon\,d\gamma)$，前者只需在非边界点取极限。再令 $\epsilon\downarrow0$，得到 $I(\gamma(E))\le\mathcal P(E)$。只改变界面的取舍不影响所用体积和面面积。

## 3　一个面上可以有几项入选

在固定 $x$ 的残差空间中考察沿 $Y_j=\pm l_k$ 的有效切换面。其余标签先按 [1046 第 1 节](1046-four-boundary.md) 算出 $U,W$。有效要求 $W=k$，穿过此面使 $|Y_j|$ 增大时，总入选数从 $U$ 增至 $k$。原来的最大集一定保留，因为它没有使用 $j$。新集恰好多了 $k-U$ 项，包括 $j$。其余项的正负号局部不变，除去低维交界。因此这一面至多出现在 $k-U$ 个 $E_\ell(x)$ 的边界上，且当 $Y_j=-l_k$ 时至多出现在 $k-U-1$ 个。负面上 $j$ 自己初次入选时为负。每个 $E_\ell$ 的面都来自这种有效切换，原因是入选要求绝对值至少 $l_m>0$，零平面本身不会使入选的正负号发生变化。

记
$$
  J(x)=\min_{2\le k\le m}(A_{k-1}(x)-A_k(x)).
$$
给 $E_\ell$ 的每单位周长分配 $cJ(x)$，其中 $0\le c\le\min_{j\ne i}v_j$。按 [79 式 (1)](../051-100/79-boundary-shares.md)，$D_i$ 中每个有效面贡献其高斯面面积乘
$$
          \pm v_j(A_U(x)-A_k(x))
$$
再对 $x\ge0$ 积分。系数中的 $1/\sigma_j$ 来自沿单位法向量换元，完整超平面的高斯面积为 $\phi((l_k\mp r_j x)/\sigma_j)$。在正面上，$A_U-A_k\ge(k-U)J$，足够支付全部分配。在负面上另扣本来就有的负项和分配额，使用 $U\ge1$，把面积放宽到整个超平面。用 (1) 得
$$
 \boxed{\begin{aligned}
 D_i\ge\sum_{j\ne i}\int_0^\infty\bigg[
    c J(x)H_j(x)-
    \sum_{k=2}^m \phi\left(\frac{l_k+r_jx}{\sigma_j}\right)
    \Big(v_j(A_1(x)-A_k(x))+c(k-2)J(x)\Big)
                           \bigg]\,dx .
 \end{aligned}} \tag{2}
$$
各面均为有限多个格子的边界，面积和积分非负部分可分别计算。$J$ 与各差在无穷处都受 $G(x)/t$ 控制，故可积。该下界只用第 $i$ 行的相关绝对值，不要求其余方向之间的符号一致。当本行有零相关时 (2) 的 $c$ 只能取零。混合强弱相关还需要其他估计。
