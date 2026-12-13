# 316　共同因素维数任意、解释方差不超过 60% 的极大不等式

2026-12-13。局部证明草稿，待独立复核。下述结论控制条件尾概率的加权平均。转回实际过线人数需要另行论证，见 [317](317-dense-shift.md)。

## 1　结论

令 $Y$ 为任意有限维标准正态，$w_j>0$ 合计 1，$v_j$ 为同一空间中的向量且 $\|v_j\|^2\le3/5$。对独立标准正态 $N$ 写
$$
 B_t(Y)=\frac{1}{G(t)}\sum_j w_j
 \Pr_N\{|\langle v_j,Y\rangle+\sqrt{1-\|v_j\|^2}\,N|\ge t\}.
$$
取 $h\ge20$，$a=1.95$，$e_t=0.02t^{-3}e^{-t^2/3}$。令 $A_s$ 是存在 $a\le t\le s$ 使 $B_t\ge h-e_t$ 的事件，$A_\infty$ 是这些事件的并。则对任意有限 $s\ge a$，
$$
 \boxed{\quad h\Pr(A_\infty)+e_s\Pr(A_s)\le1.\quad} \tag{1}
$$
特别地，$\Pr\{\exists t\ge a:B_t\ge h\}<1/h$。若 $A_\infty$ 有正概率，则某个有限 $s$ 已有 $\Pr(A_s)>0$，否则结论直接成立。

## 2　逐项积分

取 $b=\sqrt{3/5}$ 和 $u_j=v_j/b$。用 [315](315-shift-transfer.md) 的 $X_j,M_t,E_s,K_s$，以及 [313](313-signed-score.md) 的 $C_t,F_t,U_t$。给定 $Y$ 后，$bX_j+\sigma N'$ 在另加独立标准正态 $N'$ 后恰有本篇第 1 节所需的条件分布。因此
$$
 B_t=\sum_j w_j\mathbb E[F_t(X_j)\mid Y]\le M_t,
 \qquad A_s\subseteq E_s .
$$
令 $V_t=\sum_j w_j\mathbb E[U_t(X_j)\mid Y]$，$\mathbb E V_t=1$。我们要证明在每个有限 $S\ge a$ 上，
$$
 \int_a^S \mathbb E[\mathbf1_{E_t}\dot V_t]\,dt\ge0. \tag{2}
$$
这里没有假设被积函数处处非负。

固定 $i$，记 $q_{i,t}(x)=\Pr(E_t\mid X_i=x)$，使用 315 给出的版本。由该篇式 (3)，$\mathbb E q_{i,t}(X_i)\le0.051$。约定 $T=5.6$，$\lambda=0.90$，令
$$
 J_i(t)=\mathbf1_{\{t\ge\lambda T,\ q_{i,t}(t)\ge0.14\}},\qquad
 L_i(t)=\mathbf1_{\{t\ge T,\ q_{i,t}(0.34t)>0.80\}}.
$$
这是关于 $t$ 的可测函数，因为有限时段上的最大值可按连续函数的最大值求取，截面由高斯积分给出。[314 式 (1)](314-log-slices.md) 给出
$$
 \mathbb E[\mathbf1_{E_t}\dot U_t(X_i)]
 \ge d(t)(0.18J_i(t)-1.20L_i(t)).
$$
[315 式 (1)](315-shift-transfer.md) 给出 $L_i(t)\le J_i(\lambda t)$，$t\ge T$。两者都只比较同一个 $i$。又因 $\lambda T>4$，在 $t\ge T$ 有
$$
 \frac{d(t)}{\lambda d(\lambda t)}
 =\lambda e^{-(1-\lambda^2)t^2/3}<0.13 .
$$
若 $S\ge T$，以 $v=\lambda t$ 代换得
$$
 \int_a^S d(t)L_i(t)\,dt
 \le 0.13\int_{\lambda T}^{\lambda S}d(v)J_i(v)\,dv
 \le 0.13\int_a^S d(v)J_i(v)\,dv .
$$
若 $S<T$，左边为零。由于 $1.20\cdot0.13<0.18$，各项积分均非负。按 $w_i$ 相加得到 (2)。不同的晚期时刻经此代换对应不同的早期时刻，代换的雅可比已计入比值中。

## 3　首次过线与终值

令 $\tau$ 为首次使 $M_t\ge h-e_t$ 的 $t\ge a$，未发生时取无穷。由于路径连续，$E_t=\{\tau\le t\}$。逐路径积分并取期望，
$$
 \mathbb E V_{\min(\tau,S)}
 =1+\int_a^S\mathbb E[\mathbf1_{K_t}\dot V_t]\,dt
 =1-\int_a^S\mathbb E[\mathbf1_{E_t}\dot V_t]\,dt\le1 .
$$
有限时间内各导数的可积控制见 313 第 1 节。以上只用微积分，未将过程假设为鞅。

若 $\tau\le S$，由 313 式 (2) 得 $V_\tau\ge h+e_\tau$。否则
$$
 V_S\ge -l_S(D_S+\delta_S/(h-1)).
$$
故固定 $a\le s\le S$ 有
$$
 h\Pr(E_S)+e_s\Pr(E_s)\le1+l_S(D_S+\delta_S/(h-1)).
$$
令 $S\to\infty$，右端趋于 1，再用 $A_s\subseteq E_s$，得到 (1)。此处特意保留了有限终点的负下界，不能套用要求 $V_t$ 全程非负的停止比较。
