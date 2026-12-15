# 925　把外部增量系数降到 40/29

2026-12-15。解析证明草稿，待独立复核。写 $G(x)=2\bar\Phi(x),\ g(x)=2\phi(x)$，$z_q=G^{-1}(q)$，其中 $\phi$ 是标准正态密度。设 $0<\alpha\le1/10$，$z_0=41/25=1.64$ 在本篇及下文表示固定数值，$G(z_0)>1/10$。

## 1　只需检查二元边界

在 [924](924-forced-increments.md) 中，令各组至多三项，$p_i=G(|Z_i|)$，每一对为标准高斯边际的联合高斯，相关绝对值不超过 $1/2$。对 $|A|\ge2$、$0\le a<b\le\alpha$，若 $\max_{i\in A}p_i\in(a,b]$，必有某个 $i$ 使 $a<p_i\le b$ 且所有其他 $p_j\le p_i$。

每个 $i$ 只取一个 $j\in A\setminus\{i\}$。给定 $p_i=q$，写 $x=z_q\ge z_0$，$r=|\operatorname{Corr}(Z_i,Z_j)|$。由二元条件正态公式，
$$
 \begin{aligned}
 \Pr(p_j\le q\mid p_i=q)
 &=\bar\Phi\left(\sqrt{\frac{1-r}{1+r}}x\right)
   +\bar\Phi\left(\sqrt{\frac{1+r}{1-r}}x\right)\\
 &\le\bar\Phi(z_0/\sqrt3)+\bar\Phi(z_0)<1/4 .
 \end{aligned}
$$
在 $a<q\le b$ 对均匀边际积分，再对 $i$ 求和，故可取
$$
                   c_A=|A|/4\quad (|A|\ge2),\qquad c_{\{i\}}=1.
$$
此处没有要求三元组的三条相关相等，也没有要求三元阵正定。

## 2　任意正权重

三元组中每个 $t_i$ 在 [924](924-forced-increments.md) 的 $W_D$ 中的系数为
$$
                      1+2(2/4)+3/4=11/4 .
$$
二元组和单项的系数更小。因此 $W\le(11/4)t(I)\le11/40$，由 924 式 (1) 得
$$
           \boxed{\quad
           \mathbb E[Q_I(s+h)-Q_I(s)]\le (40/29)h
                \qquad(s,h\ge0,\ s+h+t(I)\le\alpha).
           \quad}
$$
上面的两个正态尾常数与 [926](926-uniform-two-gaps.md) 的常数一并核验，见[程序](../checks/check_forced_increments.py)和[输出](../results/forced-increments-checks.txt)。
