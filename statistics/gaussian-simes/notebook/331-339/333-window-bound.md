# 333　把实际排名接到平滑过程的末端

2026-12-13。解析草稿，待独立复核。沿用 [332](332-smoothed-count.md) 的全部记号与条件 (1)，并取 $Z_i=\langle a_i,Y\rangle$，$Y$ 为有限维标准高斯，$\|a_i\|=1$。$K$ 是底层空间中任意中心对称开凸集。下式不要求 $K$ 与 $W$ 中的投影独立。

## 1　保留凸集的上界

对充分大 $m$ 和 $1\le h\le e^\Delta$，有
$$
 \boxed{\quad h\Pr\{Y\in K,\ \exists t\ge0:\ H(t)\ge h\}
 \le\omega\Pr(K)+O(\epsilon) .\quad} \tag{1}
$$
对全集 $W$ 和全空间 $K$，这是在 $A_W\le(\log m)^{1/10}$ 下的统一近似上界。取 $h=1/\alpha$，$H$ 过线恰为原 Simes 事件。这里的误差为正，[334](334-slice-gain.md) 和 [335](335-critical-scale.md) 给出一类可以去掉它的条件。

若 $h_0=(1-4\epsilon)h\le\omega$，(1) 由左侧至多 $h\Pr(K)$ 直接得到。余下设 $h_0>\omega$。由 332 式 (2)，除去概率 $O(h^{-2}T^{-1/40})$，$[0,U]$ 上始终 $H<h$，而 $[U,V]$ 上的过线必使后一网格上某个 $B(t)\ge h_0$。

## 2　凸比较与剩余积分

在后一网格 $U=t_0<\cdots<t_n=V$ 上，用 [319](../319-324/319-thin-noise.md) 的切线延长
$$
 L(u)=\begin{cases}\Phi(u)&u\le0,\\1/2+\phi(0)u&u>0,\end{cases}
 \qquad
 C_y(v)=\frac{L((bv-y)/\sigma)+L((-bv-y)/\sigma)}{G(y)} ,
$$
$$
 M(t)=m^{-1}\sum_{i\in W} C_{z(t)}(Z_i)\ge B(t).
$$
每个 $M(t)$ 都是 $Y$ 的非负偶凸函数。对标准正态 $X$，
$$
 0\le D_y:=\mathbb E C_y(X)-1
 =\int_0^\infty(\phi(0)-\phi(s))\frac{G((y+\sigma s)/b)}{G(y)}\,ds
 \le\phi(0)(\sigma y)^{-3}e^{-\sigma^2 y^2/(2b^2)} .
$$
等式由对正轴延长误差积分得到，上界用 $\phi(0)-\phi(s)\le\phi(0)s^2/2$ 和 $R(x)\ge x$。对 $t\ge U$，$\sigma^2 z(t)^2\ge\lambda U=T^{1/100}$，所以
$$
 d_*:=\sum_{j=0}^n\mathbb E(M(t_j)-B(t_j))=O(T^{-N})
 \quad\text{对每个固定 }N>0 .\tag{2}
$$

对任意中心对称开凸集 $D$，$t\mapsto\mathbb E[\mathbf1_D B(t)]$ 不增。事实上给定 $\widetilde Z_i=bZ_i+\sigma N$，$Y$ 的条件均值是 $b a_i\widetilde Z_i$，协方差固定。故截面概率是偶且在正半轴不增的函数，见 [306 第 1 节](../305-309/306-smoothed-maximal.md)。条件 $|\widetilde Z_i|\ge z(t)$ 随 $t$ 增大使绝对值随机增大。

记 $K_j=K\cap\bigcap_{l\le j}\{M(t_l)<h_0\}$。每次对仍在 $K_j$ 中的样本把 $B(t_j)$ 改为 $B(t_{j+1})$，其余样本在首次离开时保留当时的 $B$。记
$$
 J=\sum_{j<n}\mathbb E[\mathbf1_{K_j}\{B(t_j)-B(t_{j+1})\}]\ge0 .
$$
退出 $K$ 内的比较时，$B$ 至少为 $h_0$ 减当时的 $M-B$。因此
$$
 h_0\Pr(K\setminus K_n)+\mathbb E[\mathbf1_{K_n} B(V)]
 \le\mathbb E[\mathbf1_K B(U)]-J+d_*
 \le\omega\Pr(K)-J+d_* .\tag{3}
$$
最后一个不等式比较 $U$ 和零，$B(0)=\omega$。

## 3　接回真实的最小 p 值

若 $t> T+\log h$ 能过线，此时至少有一个指标过线，它在 $T+\log h$ 时就足够。因此剩下只需控制 $[V,T+\log h]$。用 [331 式 (1)](331-terminal-window.md)，$d=\epsilon$，宽度至多 $2\Delta$，且 $\Delta/(T\epsilon^2)=T^{-1/100}$，得到
$$
 h\Pr(K_n,\exists t\ge V:H(t)\ge h)
 \le\mathbb E[\mathbf1_{K_n} H(V)]+O(\epsilon)
 \le\mathbb E[\mathbf1_{K_n} B(V)]+O(\epsilon). \tag{4}
$$
第二步可直接用 332 第 3 节末式及 Cauchy 不等式。这里 $K_n$ 可以依赖所有指标。

将 (4) 与 (3) 相加，注意 $h\Pr(K\setminus K_n)\le(1-4\epsilon)^{-1}(\omega+d_*)$，再计入 332 的失败概率，得到更精细的结论
$$
 h\Pr\{Y\in K,\ \exists t\ge0:\ H(t)\ge h\}
 \le \omega\Pr(K)-J+O(\epsilon)\qquad(h_0>\omega). \tag{5}
$$
这个减项只用平滑过程。真实排名和经过凸延长的过程可以在不同时间过线。

## 4　全空间时补齐所有正水平

取 $K$ 为全空间，$W$ 为全体。$h>e^\Delta$ 时，[206 式 (1)](../182-216/206-row-scales.md) 中 $L_i\le1+\log h+T$，因自身已给出质量 $1/m$。舍去减项，用 $G^{-1}(1/h)^2\le2\log h$，得到
$$
 h\Pr(\exists t:H(t)\ge h)
 \le 1+O\big(h^{-1}(1+T+\log h)^7\big)=1+o(\epsilon).
$$
故在 332 式 (1) 下，对所有 $0<\alpha<1$ 一致有 $F(\alpha)\le\alpha(1+O((\log m)^{-1/200}))$。这一步用到较早的小水平草稿，固定水平及式 (5) 均不需要它。
