# 1063　按门槛首次出现的位置，控制反向过线产生的全部额外份额

2026-12-15。解析证明草稿，待独立复核。本篇不限制项数、秩或最小权重。它把 [176](../142-181/176-band.md) 第 4 节按带估计的误差改写为一个只有单个积分的上界。

## 1　条件份额

取任意有限个联合标准高斯边际 $Z_j$ 和正权重 $w_j$，$\sum w_j=1$。设 $G=2\bar\Phi,\ g=2\phi,\ \lambda=g/G$，$a=G^{-1}(\alpha)>0$，$0<\alpha<1$。非空集合成功指 $G(|Z_j|)\le\alpha w(S)$ 对每个成员成立。令 $S$ 为全部成功集合的并，无成功集时为空，$q=w(S)$。拒绝概率为
$$
 F=\alpha\sum_i w_i H_i,\qquad
 H_i=\frac1\alpha\mathbb E\frac{\mathbf1_{\{i\in S\}}}{q}.
$$
零分母的项按零计。等权时这正是通常的双侧高斯 Simes 检验。

固定 $i$，要求 $r_j=|\rho_{ij}|\ge c>0$ 对每个 $j$ 成立，取 $r_i=1$。逐项翻号使与 $i$ 的相关非负，再按 $Z_i$ 的符号同时翻号。给定 $x=|Z_i|$，可写
$$
 Y_j(x)=r_j x+V_j,\qquad
 V_j=\langle h_j,W\rangle,\quad
 \|h_j\|=\sigma_j=\sqrt{1-r_j^2},
$$
其中 $W$ 为独立于 $x$ 的标准高斯向量，$Y_i(x)=x$。无需残差相互独立，允许 $h_j=0$。各种翻号只用于这一行。

固定 $W$。另行要求集合中全部 $Y_j(x)$ 正向达到门槛 $z(w(S))=G^{-1}(\alpha w(S))$。令 $Q(x)$ 为含 $i$ 的此类成功集合的最大权重，不存在时取零。集合一旦成功就保持成功，$Q$ 不减。记 $X$ 为其首次非零点，$p=G(X)/\alpha$，则 $a\le X\le z(w_i),\ Q(X)\ge p$。定义
$$
 \Delta=1-\int_X^\infty \frac{g(x)}{\alpha Q(x)}\,dx,\qquad
 D=\mathbb E\Delta,\qquad
 C=\int_{\{x<X,\ i\in S(x)\}}\frac{g(x)}{\alpha q(x)}\,dx .
$$
因为将 $Q(x)$ 换成 $p$ 后积分恰为 1，且 $q(x)\ge Q(x)$，有
$$
                   0\le\Delta\le1,\qquad H_i\le 1-D+\mathbb E C. \tag{1}
$$

## 2　固定残差下的估计

写 $d_j=-V_j/(1+r_j)$。本篇的关键是
$$
       \boxed{\quad C\le\frac{\alpha}{c}
              \sum_j w_j\frac{\mathbf1_{\{d_j\ge a\}}}{G(d_j)} .\quad} \tag{2}
$$
只在指示函数为一时取倒数。

记 $B=\{x<X:i\in S(x)\}$。对任意 $x\in B$，设 $z=z(q(x))$，则 $a\le z\le x<X$。把 $S(x)$ 中正向达标者的权重记作 $q_+$，其余为 $q_-$。正向部分含 $i$。当 $x$ 上升到 $X$，这些成员的投影至少达到 $z+c(X-x)$。所以
$$
             \alpha q_+\le G(z+c(X-x)).
$$
若严格反向，则正向子集在略低于 $X$ 的位置就已成功，矛盾。每个反向成员满足 $-V_j\ge z+r_j x\ge(1+r_j)z$。因此
$$
 \alpha \sum_{j:d_j\ge z} w_j
 \ \ge\ \alpha q_-\ \ge\ G(z)-G(z+c(X-x))
 \ \ge\ c\,[G(x)-G(X)]. \tag{3}
$$
最后一步把差值写成 $g$ 的积分，用 $z+cu\le x+u$ 和 $g$ 在非负半轴上不增。

固定任意 $s\ge a$，以 $B_s=\{x\in B:z(q(x))\ge s\}$ 记门槛至少为 $s$ 的位置。若非空，把 (3) 用在一列趋于 $\inf B_s$ 的位置上，左侧再放宽到 $d_j\ge s$。可得
$$
      \int_{B_s} g(x)\,dx
      \le G(\inf B_s)-G(X)
      \le\frac{\alpha}{c}\sum_{j:d_j\ge s}w_j . \tag{4}
$$
空集时两端不等式直接成立，略去中间项。这里无需 $B_s$ 是区间，也不要求实际双侧最大集随 $x$ 单调。

取 $[a,\infty)$ 上的正测度 $\nu$，其在 $a$ 的原子为 $1/G(a)$，其余密度为 $g(s)/G(s)^2$。于是 $\nu([a,z])=1/G(z)$。将 (4) 对 $\nu$ 积分，用非负积分交换。左边正是 $C$，右边为 (2)。这一步把门槛变化带来的所有片段合在一起。

## 3　取期望

对 $c\le r<1$，写 $\eta=\sqrt{(1-r)/(1+r)}$。相应 $d_j$ 的分布是 $N(0,\eta^2)$。所以
$$
 \mathbb E C\le\sum_j w_j\,B_c(r_j,a),\qquad
 B_c(r,a)=\frac{\alpha}{2c\eta}\int_a^\infty
                   \lambda(y)e^{-r y^2/(1-r)}\,dy . \tag{5}
$$
在 $r=1$ 时取零。由 $y/\lambda(y)$ 递增（见 [962](../961-967/962-paired-density.md) 第 1 节），有
$$
 \boxed{\quad B_c(r,a)\le
      \frac{g(a)}{4ca}\,\frac{\sqrt{1-r^2}}{r}
       \exp\!\left(-\frac{r a^2}{1-r}\right).\quad} \tag{6}
$$
这里用到了 $\alpha\lambda(a)=g(a)$。式 (2)、(5)、(6) 对任意 $a>0$ 成立。它们仍需与同一行正向规则中的 $D$ 作比较才能得出 $H_i\le1$，而 $D$ 可以随该行趋于完全相关而消失。
