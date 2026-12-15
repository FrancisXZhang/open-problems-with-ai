# 1088　两个组之间允许非零相关，先建立同号规则的逐项余量

2026-12-15。解析证明草稿，待独立复核。本组工作由 1088 至 1092 组成，目标是在 [1087](../1082-1087/1087-reference-guide.md) 的分组模型中去掉组间严格独立这一条件。这里处理两组，允许组内外任意秩和任意有限项数。组间相关仍有明确的上限。

## 1　设定与结论

取任意有限个联合高斯变量，边际为标准正态。各检验的权重 $w_i>0$ 合计 1，分为两个组，每组总权重 $g_D=w(D)$ 至少为 $1/3$。记 $c=0.98,\ \sigma=\sqrt{1-c^2}$。要求每个组内相关绝对值至少为 $c$。定义
$$
 l_{ij}=\sqrt{1-\rho_{ij}^2}/\sigma\quad(i,j\text{ 同组}),\qquad
 W=\sum_D\frac1{g_D}\sum_{i,j\in D} w_iw_jl_{ij},\qquad
 \delta=\max_{i,j\text{ 不同组}}|\rho_{ij}|.
$$
$0\le W\le1$。以下将证，在 $0<\alpha\le0.05$ 时
$$
       \boxed{\qquad
         \delta\le 5\cdot10^{-7} W
            \quad\Longrightarrow\quad F\le\alpha ,
                  \qquad} \tag{1}
$$
其中 $F$ 是存在非空集合 $S$ 使每个成员的双侧 p 值都不超过 $\alpha w(S)$ 的概率。等权时为通常的 Simes 检验。等号恰在 $W=0$ 时取得。相关矩阵可奇异，跨组相关符号无需一致。条件只限制单个相关系数，不要求低维因子分解、逆矩阵存在或两组之间的最大典型相关小于 1。

下面取 $G=2\bar\Phi,\ g=2\phi,\ \lambda=g/G,\ a=G^{-1}(\alpha),\ s=a/1.95\ge1,\ t=s^2-1$。按 [1082](../1082-1087/1082-reference-shift.md) 在组内调号，令同组各对相关均至少为 $c$。同号成功要求同一个组中的入选成员使用相同的符号，不同组可分别取符号。记同号拒绝概率为 $F_0$。

## 2　固定一行，放宽组外约束

固定 $i$，本组为 $D$，另一组为 $D'$。令 $x=|Z_i|$，将全部变量同时乘以 $Z_i$ 的符号。由高斯投影，调号后的变量可以写成
$$
     Y_j=r_j x+V_j,\quad r_j=\rho_{ij},\quad
     V_j=\langle v_j,U\rangle,\quad\|v_j\|=\sqrt{1-r_j^2}.
$$
$U$ 为独立于 $x$ 的标准高斯向量，$Y_i=x$，本组 $r_j\ge c$，组外 $|r_j|\le\delta$。以下质量表示权重乘 $\alpha$。含 $i$ 的候选集若质量为 $q$，记门槛为 $z=G^{-1}(q)$，本组成员应有 $Y_j\ge z$。对每个 $\epsilon\in\{-1,1\}$，用下列三种规则取含 $i$ 的成功集合的最大质量，无成功时记零。

- $Q_0(x)$ 只允许本组成员。
- $Q_\epsilon(x)$ 允许组外成员，要求 $\epsilon Y_j\ge z$。
- $Q_\epsilon^+(x)$ 同样允许组外成员，放宽为 $\epsilon V_j+\delta x\ge z$。

令 $Q=\max_\epsilon Q_\epsilon$，$Q^+=\max_\epsilon Q_\epsilon^+$。有 $Q_0\le Q\le Q^+$。在固定 $U$ 后，$Q_0$ 和 $Q^+$ 随 $x$ 不减，$Q$ 未作单调假设。以 $X$ 表示 $Q^+$ 的首次非零点，有 $Q^+(X)\ge G(X)$，且 $a\le X\le G^{-1}(\alpha w_i)$。

写 $f(q)=1/q$ 对 $q>0$，$f(0)=0$。按 1083 的最大集合比较，
$$
  F_0\le\alpha\sum_i w_i \mathbb E f(Q),\qquad
  D_i=1-\mathbb E f(Q^+)\ge0 .
$$
右端各 $Q$ 按相应行定义。$D_i$ 非负是因为 $x\ge X$ 后用 $G(X)$ 代替分母，积分为 1。以下两篇分别控制 $\mathbb E[f(Q)-f(Q^+)]$ 的积分范围及其大小。本篇先证
$$
      \boxed{\quad D_i\ge 0.0126\,s^{-1}e^{-0.26t}
                     \sum_{j\in D}w_jl_{ij} .\quad} \tag{2}
$$

## 3　用本组成员给出确定的入选控制

令 $z_0=G^{-1}(\alpha g_D/2)$。有 $z_0\le2.7s$，因 $G(2.7)/G(1.95)<1/6$ 且 $G(2.7s)/G(1.95s)$ 随 $s$ 不增。对于 $x\ge3.3s$，若本组至少一半权重的投影达到 $z_0$，则这部分含 $i$ 且单独成功。否则未达标的组内权重超过 $g_D/2$。对后者应用 Markov 不等式，得到
$$
     \Pr_U(Q_0(x)<\alpha g_D/2)\le
       2\bar\Phi((cx-2.7s)/\sigma).
                \tag{3}
$$
所以 $\Pr_U(X>3.3s)\le 2\bar\Phi(2.67s)<0.009/s$。这里 $\sigma<0.20$，尾部可用 $\bar\Phi(y)<\phi(y)/y$。

固定 $U$，记
$$
       \Delta=1-\int_X^\infty g(x)/Q^+(x)\,dx,\qquad p=G(X).
$$
在 $X$ 处取一个达到 $Q^+(X)$ 的集合 $A$。当 $x\ge X$ 时，满足 $Y_j(x)\ge X$ 的本组成员都能同时加入 $A$，其组外符号不变。因为 $Q^+(x)\le\alpha$，
$$
  1-\frac{p}{Q^+(x)}
   \ge \frac{Q^+(x)-p}{\alpha}
   \ge\sum_{j\in A\cap D}w_j(1-p/Q^+(X))
     +\sum_{j\in D\setminus A}w_j\mathbf1_{\{Y_j(x)\ge X\}} .
$$
以 $g(x)/G(X)$ 积分，左边为 $\Delta$。若 $d=X-Y_j(X)>0$，则该成员在右边的贡献至少为
$$
      w_j\min\left(1-\frac{G(X)}{G(X-d)},
                       \frac{G(X+d/r_j)}{G(X)}\right).
                    \tag{4}
$$
若 $X-d\le0$ 第一项取 1。事实是已入选时门槛至多为 $X-d$，尚未入选时在 $X+d/r_j$ 就能加入。无需对各个成员另设互斥事件。

## 4　直接对残差边际积分

对每个 $l=l_{ij}>0$ 的成员，仅保留
$$
          -0.8\sigma l/s\le V_j\le -0.25\sigma l/s,\qquad X\le3.3s .
$$
由上一节，联合概率至少为 $(0.55\phi(0.8)-0.009)/s>0.14/s$。未用 $V_j$ 与 $X$ 独立。在此事件上
$$
    d\ge0.25\sigma l/s,\qquad
    d/r_j\le (0.066s+0.16/s)l/c\le0.068s+0.164/s .
$$
这里 $(1-r_j)/l\le 1-c$。对 (4) 第一项，只对末尾长 $0.25\sigma l/s$ 的区间积分 $\lambda(y)\ge y$，用 $\sigma>0.198$ 和 $1-e^{-l b}\ge l(1-e^{-b})$，得到至少 $0.09l$。第二项写 $u=d/r_j$，由 $\lambda(y)\le y+1/y$ 和 $X+1/X\le3.61s$，得到
$$
   G(X+u)/G(X)\ge e^{-3.61su-u^2/2}
                     \ge e^{-0.9-0.26t}\ge0.09l e^{-0.26t}.
$$
乘以概率下界并按权重相加，$\mathbb E_U\Delta=D_i$ 即得 (2)。因此
$$
               \sum_i w_iD_i\ge0.0042\,W s^{-1}e^{-0.26t}. \tag{5}
$$
只用了每组总权重至少为 $1/3$。
