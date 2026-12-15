# 691　相近单位方向的加权区间和一组必需的正态样本

2026-12-15。条件定理，解析证明草稿待独立复核。续 [690](690-spherical-transfer.md)。设
$$
 \rho=\langle u,v\rangle\ge0,\qquad \sigma=\sqrt{1-\rho^2}>0,\qquad
 Z=\rho X+\sigma W,\quad X,W\text{ 独立标准正态}.
$$
写 $d=-\log I(u,v)$，$l=\log(1/\sigma)$。以下常数可依赖最小模型，与两个方向无关。对充分小的 $\sigma$，
$$
 \boxed{\quad c_0\sigma^{-2/3} l^{-1/3}\le d\le C_0/\sigma .\quad} \tag{1}
$$
而且存在概率至少 $e^{-C_1d}$ 的数据集合，满足
$$
 \boxed{\quad B\le C_2\sqrt d,\qquad |X|\le C_2\sqrt{\log d},\qquad
 \frac{c_2}{\sigma d\sqrt{\log d}}\le |W|\le C_2\sqrt d .\quad} \tag{2}
$$

## 1　区间内部的下界

记 $d_u(w)=\sqrt{1-\langle u,w\rangle^2}$，
$M=\int(\sigma\vee d_u(w))^{-1/2}\,d\mu(w)$。有
$$
 I(u,v)\ge c_3\sigma e^{-C_3M^2} . \tag{3}
$$
在 $1\le X\le3/2,\ -2\le W\le-1$ 上，充分小的 $\sigma$ 给出 $0<Z\le X-\sigma$。故 $p=G(X)$ 且 $q-p\ge2\phi(3/2)\sigma$。选固定小的 $b_0>0$，令 $t=G(X)+b_0\sigma U$，其中 $U$ 独立均匀于 $[1,2]$，使得 $p<t<q$ 且 $t$ 在固定紧子区间。

同 [677 第 2 节](../676-689/677-offset-interval.md)，对 $d_u(w)\le\sigma$ 的方向，用区间平均将 $L_+(t)$ 的单方向贡献控制在 $C/\sqrt\sigma$。其余方向放掉对 $W$ 的限制，只给定 $X,U$，此时方向 $w$ 的投影标准差为 $d_u(w)$，相应上界为 $C/\sqrt{d_u(w)}$。故限制到上述事件的 $L_+(t)$ 的期望至多 $C M$。$\mathbb E L_-=2$。用 [677 第 3 节](../676-689/677-offset-interval.md) 的同一 Markov 估计和密度下界得到 (3)。因 $M\le1/\sqrt\sigma$，有 (1) 的上界。

## 2　第一轮概率限制

先令 $D=1+l+\max(d,0)$，则 $I(u,v)\ge e^{-D}$。由 [690 式 (1)](690-spherical-transfer.md) 和其权重的 $1+\eta$ 次矩界，存在固定的 $C_4$ 使
$$
 \Pr\{q-p\ge\delta p/(1+B)^2,\ B\le C_4\sqrt D,\
                     |X|,|W|\le C_4\sqrt D\}\ge e^{-C_4 D} . \tag{4}
$$
具体地，先将 $B>C_4\sqrt D$ 处的指数分一半取出。另一半所需的 $\mathbb E[p^{-1-\eta}e^{-B^2/32}]$ 一致有限，因 [655 第 1 节](../653-670/655-gaussian-boundary.md) 中指数常数减半只改变乘法常数。再由正态尾概率和 Hölder 不等式扣掉两个正态超界部分。取 $C_4$ 充分大，扣除部分的加权积分至多 $e^{-D}/(2C)$，$C$ 为 [690 式 (1)](690-spherical-transfer.md) 中的常数。余下再用 Hölder 得到概率下界，允许增大 $C_4$。

在 (4) 上，用 [678](../676-689/678-narrow-levels.md) 的 $-(\log G)'(z)\le1+z$，
$$
 c_4/D\le\log(q/p)\le(1+|X|+|Z|)|X-Z|\le C_5\sigma D .
$$
故 $D\ge c_5/\sqrt\sigma$。因此充分小的 $\sigma$ 有 $d\ge c_6/\sqrt\sigma$，$D\le2d$，$\log d$ 与 $l$ 同阶。

## 3　把一个正态分量降到对数尺度

由 (3) 有 $M\ge c_7\sqrt d$，因为 $l=o(d)$。取充分大的固定 $K_0$，在 $d_u(w)>K_0/d$ 上对 $M$ 的贡献至多 $\sqrt{d/K_0}$。于是
$$
 m=\mu\{w:d_u(w)\le K_0/d\}\ge c_8\sqrt{\sigma d}\ge c_9/\sqrt d .
$$
最后一步用了 $d\ge c_6/\sqrt\sigma$。选择 $v_0=d^{-4}$。若 $B\le C_4\sqrt{2d}$，则 $\nu([0,v_0])\le C d^{-3/2}<m/2$。

给定 $|X|>K_1\sqrt{\log d}$ 的具体取值，组内每个正态的均值绝对值至少 $\sqrt{1-K_0^2/d^2}\,|X|$，标准差至多 $K_0/d$。因 $z_{v_0}\le\sqrt{8\log d}$，固定 $K_1$ 充分大，则每个方向产生 $P_w>v_0$ 的条件概率至多 $e^{-c_{10} d^2\log d}$。如 [680 第 1 节](../676-689/680-no-strong-contact.md) 对组内平均，(4) 中 $|X|>K_1\sqrt{\log d}$ 的部分概率至多该界两倍。扣除后仍有至少 $e^{-C_6d}$ 的概率。

在保留的样本上，$\sigma|W|\le C\sigma\sqrt d=o(1)$，故 $|Z|\le C\sqrt{\log d}$。重新比较，
$$
 c_{11}/d\le\log(q/p)
 \le C_7\sqrt{\log d}\,\big(\sigma^2 K_1\sqrt{\log d}+\sigma|W|\big).
$$
由 $d\le C_0/\sigma$，第一项贡献为 $o(1/d)$。这证明 (2) 的下界。与 $|W|\le C_2\sqrt d$ 合并，得到 $d^{3/2}\sqrt{\log d}\ge c_{12}/\sigma$，完成 (1)。
