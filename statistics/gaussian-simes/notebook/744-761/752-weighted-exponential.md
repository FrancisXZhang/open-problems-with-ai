# 752　用强制成功质量加权，线性投影仍有一致的指数矩

2026-12-15。解析证明草稿，待独立复核。用 [746](746-forced-membership.md) 的独立旧表。旧项质量和为 $L$，强制加入质量 $h$，$L+h\le G(4)$。设
$$
 Z=\sum_j c_j X_j+\tau N,\qquad \sum_j c_j^2+\tau^2=1,
 \qquad d\nu_h=\mathbf1_A\frac{Q_h}{h}\,d\Pr .
$$
这里 $X_j,N$ 相互独立标准正态，$p_j=G(|X_j|)$。$Z$ 可以完全由旧表决定。$\nu_h$ 是概率测度。

## 1　总变差与指数矩

任意固定 $\lambda>0$，有与 $h,L$、旧项个数、系数均无关的常数 $C_\lambda$，使
$$
 \boxed{\qquad
 \|\nu_h-\Pr\|_{\rm TV}=L,\qquad
 \int e^{\lambda |Z|}\,d\nu_h\le C_\lambda .
 \qquad} \tag{1}
$$
总变差距离取事件概率差的上确界。第一式因为密度在 $A$ 上至少为 1，在 $A^c$ 上为零，且 $\Pr(A^c)=L$。它单独不能控制无界函数。

为证第二式，给定 $A,S_h=S$，令 $w=Q_h$，$z=z_w$。按 [747 第 1 节](747-conditional-tail.md) 的符号平均和向下封闭条件，可把 $\exp(\lambda Z)$ 的期望控制为独立外部正态和独立内部截断正态下的期望。外部因子至多为 $e^{\lambda^2/2}$。对每个内部项，利用 $\cosh$ 级数及 $|c_j|\le1$，
$$
 \mathbb E[\cosh(\lambda c_j X_j)\mid |X_j|\ge z]
 \le 1+c_j^2\,K_\lambda e^{\lambda z}.
$$
事实上 $\Pr(|X_j|-z>u\mid |X_j|\ge z)\le e^{-u^2/2}$ 对 $u\ge0$ 成立，由风险率下界积分。因此某个有限 $K_\lambda$ 即足够。

把内部因子的乘积展开为不同标签集合 $J$ 的和。对 $k=|J|\ge1$，由 746 式 (4)，
$$
 \mathbb E_{\nu_h}[\mathbf1_{\{J\subseteq S_h\}} e^{k\lambda z_{Q_h}}]
 \le \left(\sup_{0<w\le L+h} w e^{\lambda z_w}\right)^k .
$$
另一方面 $\sum_{|J|=k}\prod_{j\in J}c_j^2\le1/k!$。定义 $B_\lambda(a)=\sup_{0<w\le a}w e^{\lambda z_w}$。于是
$$
 \int e^{\lambda Z}\,d\nu_h
 \le e^{\lambda^2/2}\exp(K_\lambda B_\lambda(L+h)).
$$
$B_\lambda(a)$ 有界且在 $a\downarrow0$ 时趋零，因为 $G(z)\le e^{-z^2/2}$。对 $-Z$ 重复即证。逐项平方的求和约束在这里防止了指数矩随项数增长。

## 2　还可用两个门槛之差加权

当 $0<u<h$ 时，$d\nu=\mathbf1_A (Q_h-Q_u)/(h-u)\,d\Pr$ 也满足 (1)。总变差同理。给定 $A,S_h=S$，内部 p 值除以 $w$ 后为独立均匀变量条件于按质量 $a_j/w$ 接受。由于 $S_u\subseteq S_h$，$Q_u/w$ 只用内部项，偏移为 $u/w$。由 746 式 (1)，
$$
 \mathbb E[Q_u\mid A,S_h=S]=uw/h .
$$
因此上述新测度与 $\nu_h$ 给 $S_h$ 的分布相同。内部条件还多了非负权重 $w-Q_u$，它对内部绝对值不增，故同一向下封闭比较仍适用。重复乘积展开即可。

## 3　一个用于稀有样本的推论

在任一上述测度下，若事件 $E$ 的原概率趋零，且 $L\to0$，则对固定 $\lambda$，
$$
 \int_E (1+|Z|)e^{\lambda|Z|}\,d\nu=o(1)
$$
一致成立。用 $\nu(E)\le\Pr(E)+L$ 和两倍以上参数的指数矩作 Cauchy–Schwarz 即可。与门槛选中的变量之间不需要独立。
