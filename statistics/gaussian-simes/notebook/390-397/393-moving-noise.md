# 393　平滑强度改变时的停止上界

2026-12-14。局部解析证明草稿，待独立复核。接 [392](392-rotation.md)。使用 [306](../305-309/306-smoothed-maximal.md) 的凸集截面比较和 [331](../331-339/331-terminal-window.md) 的末段估计。

## 1　保留一项条件积分

满足 392 式 (1) 时，对任意中心对称开凸集 $K$ 有
$$
 \boxed{\quad
 h\Pr\{Y\in K,\ \exists\,0\le t\le B:H_t\ge h\}
 \le\omega\Pr(K)+Cd .\quad}\tag{1}
$$
这里 $C$ 是绝对常数，$\omega=\sum_iw_i\le1$，$h\ge1$。无需对 $\Pr(K)$ 设下界。证明的第一部分也可与 [383](../383-389/383-group-stopping.md) 中其他组的更新穿插使用。

## 2　两个单调性

给定中心对称开凸集 $D$。在 $0\le b\le1,\ s\ge0$ 上
$$
 (b,s)\longmapsto\mathbb E[\mathbf1_D P_b H_s]
 \quad\text{分别不增}.\tag{2}
$$
固定 $b$ 后，按单个投影 $X=bZ_i+\sqrt{1-b^2}N$ 条件化，$N$ 为独立标准高斯。由 [306 第 1 节](../305-309/306-smoothed-maximal.md) 的高斯截面比较，$\Pr(D\mid X=x)$ 偶且随 $|x|$ 不增。故尾部条件平均随 $s$ 不增。

固定 $s$ 后，改用 $\Pr(D\mid Z_i=x)$。它是取值在 $[0,1]$ 的偶函数，随 $|x|$ 不增，故只要对每个 $r>0$ 检查 $\Pr(|Z_i|\le r, |X|\ge z(s))$ 随 $b$ 不增。对 $b<1$，将二元密度恒等式 $\partial_b\phi_b=\partial_{xy}\phi_b$ 在矩形上积分，有
$$
 \partial_b\Pr(|Z_i|\le r, |X|\le z(s))
 =2[\phi_b(r,z(s))-\phi_b(r,-z(s))]\ge0 .
$$
在 $b=1$ 处由连续性取极限。由层集积分得 (2)。因而 392 中 $b_t$ 不减，且每个 $s(t,u)$ 不减，$\mathbb E[\mathbf1_D B_t]$ 不增。若 $v\le V$，也有
$$
 \mathbb E[\mathbf1_D H_V]\le\mathbb E[\mathbf1_D B_v] .\tag{3}
$$
即使网格末点早于 $V$，也可用它支付末段。

## 3　把延长的误差一次控制

在 $b=b_t>0$ 时，写 $\sigma^2=1-b^2$。将 $B_t$ 的被积函数 $P_b H_s$ 中每个
$$
 e^s\big[\Phi((b Z_i-z(s))/\sigma)+\Phi((-b Z_i-z(s))/\sigma)\big]
$$
的两个 $\Phi$ 都在正半轴用 $1/2+\phi(0)x$ 代替，其余不动。所得加权积分记为 $C_t$。当 $b_t=0$ 时令 $C_t=B_t=\omega$。它们满足 $C_t\ge B_t$，且 $C_t$ 是连续非负偶凸函数。对有限 $t$，积分中 $s$ 落在紧区间内，局部有界和连续性直接成立。

令 $M=\sup_{t\ge0}H_t$。对于任意递增非负的连续函数 $l$，
$$
 \sum_i w_i l(|Z_i|)\le M\,\mathbb E\,l(|N|).
$$
用层集积分即可，因全部经验尾概率都不超过 $M$ 乘标准正态双侧尾概率。延长的差是 $|Z_i|$ 的递增非负函数，由 [333 第 2 节](../331-339/333-window-bound.md) 得
$$
 0\le C_t-B_t\le M\sup_{t/2\le s\le t}
 \phi(0)(\sigma z(s))^{-3}\exp\left(-\frac{\sigma^2 z(s)^2}{2b^2}\right)
 \le d^4 M .\tag{4}
$$
确实当 $b>0$ 时，$A(t)>L=1000\log(1/d)$，$t>L/2-1$。故 $z(s)^2\ge s\ge t/2$，且 $\sigma^2=L/A(t)\ge L/(2+2t)$，所以 $\sigma^2 z(s)^2\ge L/8$。式 (4) 对每个时刻同时成立，$b=0$ 时左侧为零。由 [306 式 (4)](../305-309/306-smoothed-maximal.md)，$\Pr(M>h/d)\le e\omega d/h$。这样无需把每一档的延长误差相加。

## 4　首次过线和末段

用 392 的网格，按顺序在 $K$ 内检查 $C_v\ge l$，其中 $l=(1-10d)h$。把首次过线的事件记成互不相交的 $E_v$，其并为 $E$，记 $D_*=K\setminus E$。每次检查前的剩余区域 $D$ 都是中心对称开凸集。由 (2)，在 $D$ 上把之前的 $B$ 得分换成新得分，积分不会增加。由 $B_0=\omega$ 和 (3)，
$$
 \sum_v\mathbb E[\mathbf1_{E_v}B_v]+\mathbb E[\mathbf1_{D_*}H_V]
 \le\omega\Pr(K).
$$
除去 $M>h/d$，每次首次过线时 $B_v\ge l-d^3h$，故
$$
 (1-11d)h\Pr(E)+\mathbb E[\mathbf1_{D_*}H_V]\le\omega\Pr(K)+e\omega d .
$$
另一方面在 $D_*$ 上，除去 392 中的失败事件，$0\le t\le V$ 时
$H_t\le e^{4d}l+4dh<h$。末段 $[V,B]$ 用 [331 式 (1)](../331-339/331-terminal-window.md)，以 $D_*$ 为初始区域，参数仍为 $d$。因为 $V\ge20,\ B\le2V,\ (B-V)/(Vd^2)\le 2d$ 且 $e^{-V}\le d$，得到
$$
 h\Pr(D_*,\exists t\in[V,B]: H_t\ge h)
 \le\mathbb E[\mathbf1_{D_*}H_V]+C\omega d .
$$
合并并除以 $1-11d$，即得 (1)。注意只在结束检查时把 $B_v$ 换成未平滑的 $H_V$，没有假定实际计数的下水平集为凸集。
