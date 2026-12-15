# 961　整组删除给出强制质量的一阶和二阶矩

2026-12-15。解析证明草稿，待独立复核。本篇只需要等权、边际均匀以及至多三项的组之间独立。后面用它处理任意接近零的组内相关。与 [924](../924-929/924-forced-increments.md) 不同，以下两个矩的估计无需给同组的联合分布加条件。

## 1　两个递推

取 $m$ 项等权检验，$t=\alpha/m,\ 0<\alpha\le1/20$。记 $I$ 是若干完整组的并。以 $t$ 为单位，给定强制质量 $bt$，令
$$
 T_I(b)=b+\max\{|S|: S\subseteq I,\ p_i\le t(b+|S|)\ \text{对所有 } i\in S\}.
$$
空集可取。最大集合唯一，因为两可选集的并仍可选。对 $b\ge0$ 定义即可，即使数值门槛超过 1 也无妨。$T_I(b)-b$ 随 $b$ 不减。

对任意 $i\in I$，记其所在组为 $B_i$，令 $V_i=T_{I\setminus B_i}(b+3)$。删除这组、强制加入三项，原来最大集合剩下的成员仍满足门槛，所以 $T_I(b)\le V_i$。若 $i$ 原已入选，则 $p_i\le tV_i$。由于 $p_i$ 与 $V_i$ 独立，写 $T=T_I(b)$，可得
$$
 \mathbb E T\le b+t\sum_{i\in I}\mathbb E V_i,\qquad
 \mathbb E T^2\le b\,\mathbb E T+t\sum_{i\in I}\mathbb E V_i^2 .
$$
第二式用 $T^2=bT+\sum_i T\mathbf1_{\{i\text{ 入选}\}}$，对每个加数先用 $V_i$ 代替 $T$。这里只用到 $\Pr(p_i\le tV_i\mid V_i)\le tV_i$。

令 $p=1/20$。由 $t|I|\le p$，第一式每次使强制项数增加 3，故
$$
 \mathbb E T\le\sum_{j\ge0}p^j(b+3j)
            =\frac b{1-p}+\frac{3p}{(1-p)^2}=:\mu_b .
$$
第二式同理给出
$$
 \mathbb E T^2\le\sum_{j\ge0}p^j(b+3j)\mu_{b+3j}
          =\frac{b^2}{(1-p)^2}+\frac{9bp}{(1-p)^3}
                                  +\frac{9p(1+2p)}{(1-p)^4}.
$$
两式均可按组数归纳，空集时左边为 $b,b^2$，无限级数只是非负上界。

## 2　两项对数的代价

取一个三元组，以 $I$ 表示其余所有组。沿用 [955](../955-960/955-positive-edge.md) 的记号，
$$
 u=tT_I(1),\quad v=tT_I(2),\quad d=tT_I(3),\qquad
 z_*=G^{-1}(3t),\quad z=G^{-1}(d),\quad y=G^{-1}(v).
$$
其中 $G=2\bar\Phi,\ g=2\phi,\ \lambda=g/G$。有 $d\le\alpha$，$u\ge t$，$v-u,d-v\ge t$。置 $a=1.95$，则 $a<z\le z_*$，$z<y$。由 $\lambda(x)\ge x$ 积分，
$$
                y^2\le z_*^2+2\log(3/2)<1.214z_*^2.
$$
记 $T=d/t,\ V=v/t$。第 1 节给出 $\mathbb E T<3.325,\ \mathbb E T^2<12.155,\ \mathbb E V^2<6.1$。由 $\log x\le\log c-1+x/c$，
$$
 \begin{aligned}
 \mathbb E[T\log T]
   &\le(\log 3.65-1)\mathbb E T+\mathbb E T^2/3.65<4.32,\\
 \mathbb E[V\log V]
   &\le 2(\log 2-1)+\mathbb E V^2/2<3.10/1.214.
 \end{aligned}
$$
第二行对负系数使用 $\mathbb E V\ge2$。因此
$$
 \boxed{\quad
 \mathbb E[d z^2\log(d/u)]\le4.32\,t z_*^2,\qquad
 \mathbb E[v y^2\log(v/u)]\le3.10\,t z_*^2 .
 \quad} \tag{1}
$$

## 3　保留一个确定门槛的事件

设 $E=\{v\ge d/4\},\ E_0=\{d=3t\}$。$T$ 取整数值，$\mathbb E(T-3)<0.325$。因此
$$
       \Pr(E_0)\ge0.675,\qquad \Pr(E^c)\le0.325/6<0.055.
$$
这里 $E^c$ 蕴含 $T>8$，而 $E_0$ 上必有 $u=t,\ v=2t$，故 $E_0\subseteq E$。又 $z_*^2-z^2\le2\log(T/3)\le2(T-3)/3$，从而
$$
        \mathbb E[z^2\mathbf1_E]\ge0.887z_*^2 . \tag{2}
$$
所有有限常数见[核验程序](../checks/check_full_cube.py)与[日志](../results/full-cube-checks.txt)。未使用任何外部检验的 Simes 结论。
