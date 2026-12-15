# 1077　强制一个组入选后，总入选权重的矩

2026-12-15。解析证明草稿，待独立复核。本篇只需独立分组与每个 p 值的均匀边际。目标是允许组数增长，还要控制每组的条件门槛。

权重 $w_i>0$ 的和为 1，$0<\alpha<1$。组的集合记为 $\mathcal B$，各组权重 $g_D=w(D)$，记 $h=\max_D g_D$。给定一部分组 $\mathcal A\subseteq\mathcal B$，把它们全部强制入选，相当于把这些组内的 p 值改成零。记强制的总权重为 $b=\sum_{D\in\mathcal A}g_D$，最大成功集的总权重为 $V_{\mathcal A}$。成功集规则如 [1074](1074-ray-entry.md)，故 $b\le V_{\mathcal A}\le1$。强制单组 $B$ 时简记为 $V_B$，对应 1074 的 $q_*=\alpha V_B$。$V_B$ 只依赖组外数据。

## 1　一阶矩

有
$$
 \boxed{\quad
     \mathbb E V_{\mathcal A}\le
       \frac b{1-\alpha}+
       \frac{\alpha}{(1-\alpha)^2}\sum_{D\notin\mathcal A}g_D^2 .
     \quad} \tag{1}
$$
事实上，若 $i\in D\notin\mathcal A$ 被选中，则 $p_i\le\alpha V_{\mathcal A\cup\{D\}}$。右边与整组 $D$ 独立，故这一项的入选概率至多为 $\alpha\mathbb E V_{\mathcal A\cup\{D\}}$。于是
$$
 \mathbb E V_{\mathcal A}\le b+
     \alpha\sum_{D\notin\mathcal A} g_D \mathbb E V_{\mathcal A\cup\{D\}} .
$$
对未强制的组数归纳。没有余组时结论成立。设 $S=\sum_{D\notin\mathcal A}g_D^2$，代入归纳界，用 $\sum_{D\notin\mathcal A}g_D\le1$，所得上界至多为
$$
 b+\frac{\alpha(b+S)}{1-\alpha}+
        \frac{\alpha^2 S}{(1-\alpha)^2}
      =\frac{b}{1-\alpha}+\frac{\alpha S}{(1-\alpha)^2}.
$$
特别地，在 $0<\alpha\le\beta<1$ 时，
$$
 \mathbb E V_B\le
 H_B:=\min\left(1,\frac{g_B}{1-\beta}
                +\frac{\beta}{(1-\beta)^2}\sum_{D\ne B}g_D^2\right)
 \le \min(1,h/(1-\beta)^2).
 \tag{2}
$$
此处 $H_B$ 是确定的上界。另由凸性 $\mathbb E(1/V_B)\ge1/H_B$。

## 2　任意固定正阶矩

任取固定 $0<\beta<1$ 和 $q>0$。有有限常数 $C_{\beta,q}$ 使
$$
            \boxed{\quad\mathbb E V_B^q\le C_{\beta,q} h^q
                       \qquad(0<\alpha\le\beta).\quad} \tag{3}
$$
取 $1<r<1/\beta$，$\delta=1-\beta r>0$。令
$$
       U(t)=\sum_{D\ne B} U_D(t),\qquad
       U_D(t)=\sum_{i\in D}w_i\mathbf1_{\{p_i\le t\}} .
$$
各 $U_D(t)$ 相互独立，范围在 $[0,h]$，期望为 $g_D t$（$0\le t\le1$）。对 $0<u\le1$，事件 $u\le V_B\le ru$ 蕴含 $U(\beta r u)\ge u-h$。这是因为入选的其余成员都达到该 p 值门槛。

选 $\theta>0$ 足够小使
$$
       k=\theta(1-\delta/2)-\beta r(e^\theta-1)>0 .
$$
括号对应的差在零处导数为 $\delta/2>0$。以指数函数在 $[0,1]$ 上的弦为上界，再用 $1+x\le e^x$，
$$
       \mathbb E e^{\theta U(\beta r u)/h}
        \le \exp\big((e^\theta-1)\beta r u/h\big).
$$
故当 $u\ge 2h/\delta$ 时，由指数 Markov 不等式，
$$
          \Pr(u\le V_B\le ru)\le e^{-ku/h}.
$$
用 $u_j=(2h/\delta)r^j$，$j=0,1,\ldots$ 覆盖 $V_B\ge2h/\delta$，超过 1 的起点略去。较小部分直接用 $(2h/\delta)^q$。所以 (3) 可取常数
$$
 C_{\beta,q}=(2/\delta)^q+\sum_{j\ge0}
        (2r^{j+1}/\delta)^q\exp(-2kr^j/\delta)<\infty.
$$
整个证明没有使用待证的 Simes 结论。这里控制的是强制后的总权重。[924](../924-929/924-forced-increments.md) 控制的是两次强制之间的增量，两种量需要区分。
