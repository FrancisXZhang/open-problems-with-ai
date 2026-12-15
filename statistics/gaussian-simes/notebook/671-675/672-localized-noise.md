# 672　把共享噪声的二阶条件集中到单个内部方向

2026-12-15。条件定理，证明草稿待独立复核。设 $(A,c,\mu)$ 是 [650](../650-652/650-one-point-increment.md) 的全局斜率最小元，$u$ 为单位弱支撑点或其相反数。原模型的公共标准正态序列记为 $Y$，另取一个独立的标准正态 $N$。沿用 [671](671-near-unit-tail.md) 的 $\Pi,t_s,z$。在 $\|x\|<1$ 处令
$$
 Z_x=\langle x,Y\rangle+\sqrt{1-\|x\|^2}\,N,\quad
 F_x(t)=\mathbf1_{\{G(|Z_x|)\le t\}}-R_x(t),\qquad
 v_x(t)=R_x(t)(1-R_x(t)).
$$
特别地给定 $Y$，有 $\mathbb E_N F_x(t)=0$、$\mathbb E_N F_x(t)^2=v_x(t)$。

## 1　单方向的必要条件

在 $u$ 的某个范数邻域内，对 $\mu$ 的每个内部范数支撑点 $x$，有
$$
 \boxed{\qquad
 \mathbb E\mathcal E_\nu(F_x/T)
 \le\int\left(H+\frac1c-\frac c z\right)
               \frac{v_x(t_s)}{t_s}\,d\Pi .
 \qquad} \tag{1}
$$
$T(t)=t$，左边含对 $N$ 的期望，使用 [667 式 (2)](../653-670/667-square-difference.md) 的非负积分。右边绝对可积。范数支撑是指每个范数开球都有正质量。$\ell^2$ 可分，故它包含几乎所有方向。这里没有要求 $\mu$ 在 $x$ 处有原子。

## 2　先改变一小片有正质量的方向

取 [671 式 (3)](671-near-unit-tail.md) 中 $N$ 所代表的幂次为 1，在对应邻域内选上述 $x$。令 $B_j$ 为中心 $x$、半径趋于零的范数开球，包含在该邻域和开单位球内，$b_j=\mu(B_j)>0$。定义
$$
 F_j(t)=\frac1{b_j}\int_{B_j}
 \left[\mathbf1_{\{G(|\langle w,Y\rangle+\sqrt{1-\|w\|^2}\,N|)\le t\}}
       -R_w(t)\right] d\mu(w).
$$
所有 $w\in B_j$ 共用同一个 $N$。这正是 [665 第 3 节](../653-670/665-signed-directions.md) 中把 $B_j$ 内的私有噪声全部改为一个新公共坐标、其余方向不变时的变化，再除以 $b_j$。该篇和二次型的齐次性给出 $\mathbb E\mathcal A_\nu(F_j,F_j)\ge0$。

由 [667 第 4 节](../653-670/667-square-difference.md)，逐样本平方差恒等式适用。局部项的绝对可积性使用
$$
 \mathbb E_N F_j(t)^2\le b_j^{-1}\int_{B_j}v_w(t)\,d\mu(w)
 \le b_j^{-1}\int_{B_j}R_w(t)\,d\mu(w)
$$
和 [671 式 (3)](671-near-unit-tail.md)。这还给出 $t_s\le a$ 那部分绝对积分对 $j$ 一致为 $O(a)$。用 [666 式 (2)](../653-670/666-uniform-calibration.md) 的表示，得到 (1) 中 $F_x,v_x$ 分别换成 $F_j,\mathbb E_N F_j^2$ 的版本。

## 3　集中到一个点

设 $P_w$ 与 $P_x$ 使用同一个 $N$。由正态投影的均方连续性及 $G$ 的 Lipschitz 界，
$$
 \int_0^1\mathbb E|F_j(t)-F_x(t)|\,dt
 \le 2\sup_{w\in B_j}\mathbb E |P_w-P_x|\longrightarrow0 .
$$
这里用到两个阈值指示量的差的绝对值对 $t$ 积分恰为两位置的距离，及条件期望的压缩性。取子列得到关于数据、$N$ 和时间的几乎处处收敛。[668 式 (2)](../653-670/668-three-intervals.md) 的核相对于两时刻的 Lebesgue 测度有密度，故非负的左侧可用 Fatou 不等式。局部项在 $t_s\ge a>0$ 上以 [671 式 (2)](671-near-unit-tail.md) 的有限权重作支配，时间边际有密度，且 $|F_j|\le1$。也可直接用 [666 式 (3)](../653-670/666-uniform-calibration.md) 的有符号密度和 [671 式 (2)](671-near-unit-tail.md)。先令子列趋于极限，再由统一的 $O(a)$ 界去掉截断，得到 (1)。

## 4　对同一个指示量的两个时间点

若 $0<t<r<1$，同一个 $P_x$ 的两个阈值事件嵌套，所以
$$
 \mathbb E_N F_x(t)F_x(r)=R_x(t)(1-R_x(r)).
$$
若 $1-R_x(r)\le(1-R_x(t))/2$，则由 Cauchy 不等式
$$
 \mathbb E_N\big(F_x(t)/t-F_x(r)/r\big)^2
 \ge \frac{v_x(t)}{t^2}
      \left(1-\frac{t(1-R_x(r))}{r(1-R_x(t))}\right)^2
 \ge\frac{v_x(t)}{4t^2}. \tag{2}
$$
内部方向在 $0<t<1$ 时有 $0<R_x(t)<1$。这一步比较的是同一份新增噪声，不能把两个时刻的指示量独立抽取。
