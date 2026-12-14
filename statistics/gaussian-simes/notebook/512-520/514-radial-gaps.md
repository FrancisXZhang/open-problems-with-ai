# 514　两张表的过线位置

2026-12-14。局部证明草稿，待独立复核。用 [513](513-disagreement.md) 的记号。这里无需条件独立。记 $a=z_{\alpha_1}>0$，$A_*=z_{\alpha_0\lambda}$。表的每个门槛都在 $[a,A_*]$ 内。各方向可先在组内调号使两两欧氏距离至多 $3\Delta$，以下只考虑 $\Delta$ 充分小。

## 1　从余量到径向距离

对固定两表 $T,B$，在含两表方向、维数 $d$ 有固定上界的空间中写 $Y=r\theta$。投影到该空间之外的部分无关。几乎每个方向上，两表各有唯一的首次拒绝半径 $R_T,R_B\in(0,\infty)$，此后一直拒绝。事实上每个非空子集都给出一个半径下界，取最小值即可。设 $t_T=\log(r/R_T)$。对固定常数 $c_0>0$ 有
$$
 c_0\min(1,|t_T|)\le|\psi_T|\le |t_T|,
 \qquad \operatorname{sign}(\psi_T)=\operatorname{sign}(t_T). \tag{1}
$$
对单个门槛 $z\in[a,A_*]$，$\alpha W(A)-G(ze^v)$ 在 $v=0$ 为零。在 $[-1,1]$ 上导数 $2ze^v\phi(ze^v)$ 有统一正下界 $c_0$，全实线上导数至多 1。在首次拒绝之后用当时达到门槛的子集，在首次拒绝之前用每个子集最后达到门槛的项，得到下界。上界来自最大和最小都保留同一 Lipschitz 常数。零投影的例外方向可忽略。

给定 $\theta$ 时，$\log r$ 的密度正比于 $w(r)=r^d e^{-r^2/2}$。因此
$$
 w(r_2)\le(r_2/r_1)^d w(r_1)\quad(r_2\ge r_1>0). \tag{2}
$$
以下比较均逐对成立，随后对独立抽取的两表平均。

## 2　余量相差很大的两张同为拒绝的表

设 $0<k<c_0/2$，$b>0$ 且 $k/b<c_0/2$。若某个 $0<x\le1$ 使
$$
 0\le\psi_T<kx,\qquad \psi_B\ge b x ,
$$
则 $0\le t_T\le kx/c_0$，$t_B\ge b x$。于是 $l=\log(R_T/R_B)\ge bx/2$。对每个方向，事件只可能在 $R_T$ 之后对数长度至多 $C_b k\min(l,1)$ 的区间上。紧挨 $R_T$ 之前对数长度 $\min(l,1)$ 的区间上，$B$ 拒绝而 $T$ 未拒绝。由 (2) 得
$$
 \Pr_Y\{\exists x\in(0,1]:0\le\psi_T< kx,\ \psi_B\ge b x\}
 \le C_b k\Pr_Y\{\psi_B\ge0>\psi_T\}. \tag{3}
$$
常数可取为对所有充分小的 $k$ 一致。

## 3　刚好未拒绝和有余量的拒绝

同样，若 $-kx\le\psi_B<0$ 而 $\psi_T\ge bx$，则在两表决定不同的区间 $[R_T,R_B)$ 中，$-t_B\le kx/c_0$ 且 $t_T\ge bx$。记 $l=\log(R_B/R_T)>0$。这只占最后至多 $C_b k\min(l,1)$ 的对数长度。将它与 $R_B$ 之前长度 $\min(l,1)$ 的整段比较，(2) 给出
$$
 \Pr_Y\{\exists x\in(0,1]:-kx\le\psi_B<0,\ \psi_T\ge b x\}
 \le C_b k\Pr_Y\{\psi_T\ge0>\psi_B\}. \tag{4}
$$
例如 $k$ 充分小时只需拿前半段与最后这小段比较。两式都没有把 $x$ 当作独立于数据的量。

## 4　过线已久却仍有分歧

可在上述空间中再指定含 $T$ 的子空间 $H_T$，记 $r_T$ 为投影长度。$t_T$ 不随选择的空间而变，因为把 $Y$ 乘以 $e^{-t_T}$ 就使 $T$ 刚好拒绝。对任何固定 $0<\gamma<1$，有
$$
 \Pr_Y\{\psi_T\ge0>\psi_B,\ t_T>\gamma/(1+r_T)\}
 \le o(1)\Pr_Y\{\psi_T\ge0>\psi_B\}. \tag{5}
$$
这里的 $o(1)$ 随 $\Delta\to0$，对表和允许的空间一致。确实，$r_T\le r$。由 (1) 及 $|\psi_T-\psi_B|\le3\Delta r$，事件迫使
$r(1+r)\ge c_0\gamma/(3\Delta)$。沿每个方向作代换
$$
 r'=r\exp\{-\gamma/[2(1+r)]\}.
$$
此时 $T$ 仍拒绝，$B$ 仍未拒绝，且 $d\log r'/d\log r\ge1$。原密度和新密度的比至多为 $\exp(C\gamma-c\gamma r^2/(1+r))$，在事件上趋于零。积分得 (5)。特别地，$\psi_T\ge h>0>\psi_B$ 的概率对固定 $h$ 也是分歧概率的 $o(1)$ 倍。
