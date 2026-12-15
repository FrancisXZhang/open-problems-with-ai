# 1032　行上限随维数增长时的最佳渐近余量

2026-12-15。解析证明草稿，待独立复核。用 [1031](1031-growing-margin.md) 得到等权问题的两个推论。一般双侧高斯 Simes 猜想仍未解决。

## 1　行上限趋于无穷，水平可在固定上限以下任意变化

令 $p\ge0$ 固定，记
$$
 \mathcal C_m(p,H)=
   \left\{ R:\ \max_i\sum_{j\ne i}|\rho_{ij}|^p\le H \right\}.
$$
只取半正定相关阵。$p=0$ 约定把 $|\rho_{ij}|^0$ 解释为 $\mathbf1_{\{\rho_{ij}\ne0\}}$，此时限制最大度。设 $H_m\to\infty$，且
$$
 \limsup_{m\to\infty}\frac{\log H_m}{\log m}
      <\min\left(\frac1{200},\frac{1}{60\max(1,p)+1}\right). \tag{1}
$$
固定 $b<1$，$b>0$。用 [1031](1031-growing-margin.md) 中的 $F,V,t=\alpha/m,\ z_x=\Phi^{-1}(1-x/2)$。则
$$
 \boxed{\quad
   \sup_{0<\alpha\le b}
    \left|\inf_{\substack{R\in\mathcal C_m(p,H_m)\\V>0}}
          \frac{(1-\alpha)(\alpha-F)}{t^2 z_{H_m t}^2 V}
             -4\log2\right|\longrightarrow0 .
       \quad} \tag{2}
$$
$H_m t<1$ 对充分大 $m$ 成立。例如，对最大度或逐行平方和上限 $H_m=m^\theta$，其中 $0<\theta<1/200$，在**固定** $0<\alpha<1$ 下，
$$
          \lim_{m\to\infty}\inf_{R\in\mathcal C_m(p,H_m),\,V>0}
           \frac{\alpha-F}{t^2 z_t^2 V}=
                        (1-\theta)\frac{4\log2}{1-\alpha}
                   \qquad (p=0\ \text{或}\ 2). \tag{3}
$$
这用 $z_{H_m t}^2/z_t^2\to1-\theta$。对 $H_m=\log m$ 等趋于无穷的次幂以下增长，若 $\log H_m=o(\log m)$，则同一比值趋于 1。固定行上限时由 [1020](../1016-1022/1020-sharp-degree.md)、[1026](../1023-1028/1026-sharp-rows.md) 给出的最佳系数通常更大。

## 2　下界

取 $P=\max(1,p)$，在 [1031 式 (1)](1031-growing-margin.md) 设 $D=1+H_m\mu^{-p}$。则每行大于 $\mu$ 的相关绝对值至多 $D$ 个，$K\le C H_m T^{2p+1}$，$T=\log(1/t)$。由 (1) 可取 $\theta$ 严格小于两上界且 $H_m\le m^\theta\le t^{-\theta}$ 最终成立。于是 $K\le t^{-1/200}$。由逐行 Hölder 不等式（$p\le1$ 时直接用绝对值不超过相应幂次），
$$
     tM\le t\,m^{1-1/P} H_m^{1/P}\le t^{(1-\theta)/P},
     \qquad (1-\theta)/P>60\theta .
$$
故 $tM K^{60}\to0$。$K/H_m$ 在 1 与 $C T^{2p+1}$ 之间，$\log(1/(H_m t))\ge(1-\theta)T$，由正态尾分位数渐近式
$$
                       z_{Kt}^2/z_{H_m t}^2\to1 .
$$
所有估计对 $0<\alpha\le b$ 一致。1031 式 (2) 给出所需下界。

## 3　两个增长的副本组

取 $h=\lfloor H_m/2\rfloor$，选两个标准正态变量，各取 $h$ 个副本，两个代表之间相关为 $r=t^3$。其余 $m-2h$ 项相互独立且独立于两组。原相关图最大度为 $2h-1\le H_m$，故对所有 $p\ge0$ 都满足约束。$V=h^2r^2\sqrt{1-r^2}$。写 $a_h=z_{ht}$，则 $a_h^2/z_{H_m t}^2\to1$。下面证明此构造达到 (2) 的极限。

任取水平序列，取子列使 $\alpha\to\lambda\in[0,b]$。合并副本，只留下一个相关对。在其余 $n=m-2h$ 个质量为 $t$ 的独立项中计算强制门槛
$$
               U=Q(ht)/t,\qquad W=Q(2ht)/t .
$$
对 $x=1,2$ 均有
$$
              \frac{Q(xht)}{ht}\ \xrightarrow{\ \Pr\ }\ \frac{x}{1-\lambda},
              \qquad \sup_m\mathbb E(W/h)^2<\infty . \tag{4}
$$
证明。二阶矩来自 [997 式 (1)](../996-1003/997-graph-moments.md) 取独立单项及强制倍数 $2h$。由 [863 第 1 节](../862-868/863-threshold-moments.md) 的有序路径展开，令 $\beta=nt$，有
$$
             \mathbb E\frac{Q(xht)}{ht}\le
               \sum_{k\ge0}\beta^k(x+k/h)
              =\frac x{1-\beta}+\frac{\beta}{h(1-\beta)^2}
                \longrightarrow\frac x{1-\lambda}.
$$
下侧，若 $x<y<x/(1-\lambda)$，则不超过 $yht$ 的单项个数除以 $h$ 依概率趋于 $y\lambda>y-x$，因为该二项计数均值为 $y\beta h$，方差至多为均值。只要计数至少为 $(y-x)h$，把这些项全部加入就有可行总质量至少为 $yht$。$\lambda=0$ 时用确定下界 $x$。所以相对于 $x/(1-\lambda)$ 的负部趋零且有界，结合均值上界可知正部期望也趋零，即得 (4)。

## 4　匹配系数

由 [1007 式 (2)](../1007-1009/1007-symmetric-deletion.md) 和 [1008 式 (2)](../1007-1009/1008-all-deletions.md)，写 $\mu_0(s)=2z_s\phi(z_s)/s$，有
$$
 \begin{aligned}
 \alpha-F&= r^2 C_m+O(r^4),\\
 \frac{C_m}{h^2 t^2 a_h^2}
     &=\mathbb E\left[\frac Wh
       \frac{\mu_0(tW)}{a_h^2}
            \big[\mu_0(tU)-\mu_0(tW)\big]\right] .
 \end{aligned}
$$
由 (4)，$W/h\to 2/(1-\lambda)$，$W/U\to2$，均依概率。因 $ht\to0$，由 [1010 第 1 节](../1010-1015/1010-deletion-limit.md) 的正态尾计算，$\mu_0(tW)/a_h^2\to1$，方括号趋于 $2\log2$。又 $\mu_0(tW)\le\mu_0(th)=O(a_h^2)$，方括号至多 $2\log(W/h)$。由 (4) 的二阶矩，期望趋于 $4\log2/(1-\lambda)$。余项除以 $r^2 h^2t^2 a_h^2$ 趋于零，得到沿此子列的上界。任意水平序列均可如此提取子列，故结论对整个指定区间一致。

## 5　另一个推论，允许水平接近 1

固定 $H_0\ge1,\ c_0>0,\ \theta,\xi\ge0$，$\theta+6\xi<1/200$。若逐行非对角平方和至多 $H_0m^\theta$，且 $\delta=1-\alpha\ge c_0 m^{-\xi}$，则一致有
$$
 \boxed{\qquad
        \alpha-F\ \ge\ \big[4\log2\,(1-\theta-6\xi)-o(1)\big]
                      \frac{t^2 z_t^2}{1-\alpha} V .
 \qquad} \tag{5}
$$
确实，[300 第 2 节](../297-300/300-row-tradeoff.md) 取 $D=10^{14}H_0m^\theta T^4\delta^{-4}$，得 1031 的条件及 $K\le C m^{\theta+6\xi}T^5$，故 $z_{Kt}^2/z_t^2\ge 1-\theta-6\xi-o(1)$。代入 1031 即得。$\xi>0$ 时未证明 (5) 的系数最优。这里给出定量余量，定性结论与允许的增长范围已在 300 中出现。
