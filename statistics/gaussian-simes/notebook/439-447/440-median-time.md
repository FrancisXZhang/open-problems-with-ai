# 440　沿一个投影确定检查时间

2026-12-14。解析推导，待独立复核。取 [439](439-neighbour-times.md) 的条件及 $1+10P^{-1/8}\le h\le P$。称 $r_{ij}\ge1/P$ 为强相关，含自身。

## 1　条件概率的中位点

对每个 $i$ 单独把 $a_j$ 翻号为 $a_j'$，使 $\langle a_i,a_j'\rangle=r_{ij}$。写 $Y_x=V+x a_i$，$V$ 为正交补上的标准高斯。对实际样本按 $Z_i$ 的符号整体翻正，$x=|Z_i|$，$V$ 仍服从上述分布且与 $x$ 独立。定义事件
$$
 E_i(n,V)=\left\{\exists\,0\le s\le n:\quad
 e^s\sum_{j:r_{ij}\ge 1/P} w_j
 \mathbf1_{\{\langle a_j',V\rangle+r_{ij} z(n)\ge z(s)\}}\ge h\right\}.
$$
它只检查一个方向，每个 $j$ 的方向由 $i$ 确定。$n$ 增大时事件扩大。取 $T_i$ 为使 $\Pr_V(E_i(n,V))\ge1/2$ 的最小非负整数 $n$。见证 $s$ 可限于非空子集质量 $q$ 对应的 $\log(h/q)$，故事件可测。若事件发生，将 $x=z(n)$ 增大后原见证仍然有效。

有
$$
 4A\le T_i\le U_i .\tag{1}
$$
确实 $b_i\le P^2\sqrt v\le P^2 e^{-5A}$，故 $n\le4A$ 时单用质量也达不到 $h$。只用自身有 $T_i\le\lceil\log(P/w_i)\rceil$。另取 $s=\log(2P/b_i)$，$n=\lfloor100P^2\log(4P/b_i)\rfloor$。由充分大 $t$ 时 $\sqrt t\le z(t)\le\sqrt{2t}$，有 $z(n)/P\ge z(s)+3$。每个强邻项未通过此门槛的概率至多 $1/9$，由方差至多 1 得到。故剩余质量至少 $b_i/2$ 的概率超过一半，证明 (1)。

下文用 $R(x)=T'(x)=\phi(x)/\bar\Phi(x)$。由 [390 第 2 节](../390-397/390-count-energy.md)，$z'(t)=1/R(z(t))$ 在充分大 $t$ 时介于 $c/\sqrt t$ 和 $C/\sqrt t$。上面的 $z$ 的界也可由正态尾的基本估计得到。

## 2　高斯距离估计

设 $D$ 在标准高斯下的概率至少一半。对 $u>0$ 有
$$
 \Pr(\operatorname{dist}(V,D)\ge u)\le2e^{-2u^2/\pi^2} .\tag{2}
$$
令 $f$ 为距离函数，$V'$ 为独立副本，$X_\theta=V\cos\theta+V'\sin\theta$。对光滑 1-Lipschitz 函数沿 $0\le\theta\le\pi/2$ 积分，用 Jensen 不等式和 $X_\theta,\dot X_\theta$ 独立标准正态，得
$\mathbb E\exp(l(f(V)-f(V')))\le\exp(l^2\pi^2/8)$。对距离函数可先用光滑紧支撑概率核卷积，再用 Fatou 引理。指数 Markov 不等式取 $l=4u/\pi^2$，再用 $V'\in D$ 有至少一半概率，即得 (2)。零维时直接成立。

## 3　早于检查时间的聚集

置 $\Delta(t)=t^{1/2+\gamma/4}$。记
$$
 N_i(s)=e^s\sum_{j:r_{ij}\ge1/P}w_j\mathbf1_{\{W_j\ge s\}} .
$$
对每个固定 $D>0$，在 $A/3\le s\le T_i-\Delta(T_i)$ 上，一致有
$$
 \boxed{\quad
 \Pr(N_i(s)\ge s^{-D}\mid W_i\ge s)\le C_D s^{-D} .
 \quad}\tag{3}
$$
先去掉 $W_i>s+\log^2 s$，其条件概率为 $e^{-\log^2 s}$。对 $x\ge z(s)$，翻号后投影落到 $-z(s)$ 以下的条件概率至多 $\bar\Phi(z(s)+z(s)/P)$。故这类反向项的条件期望得分至多 $e^{-c s/P}$。它们贡献至少 $s^{-D}/2$ 的条件概率由 Markov 不等式控制。

若剩下同向强邻项的得分至少为 $s^{-D}/2$，以同一批邻项在 $n=T_i-1$ 时检查
$s'=s+\log(2P s^D)$。此时 $s'\le n$，且
$$
 z(n)-x\ge c T_i^{\gamma/4},\qquad
 z(s')-z(s)\le C_D(\log s)/\sqrt s .
$$
第一式用 $n-s-\log^2s\ge\Delta(T_i)/2$ 及 $z'$ 下界。因此即便把 $V$ 改动范数小于 $c' T_i^{\gamma/4}/P$ 的量，每个入选项的投影也足以达到新门槛，得分至少 $P$。原来的 $V$ 与 $E_i(n,\cdot)^c$ 的距离至少为该半径。而这个补集的概率大于一半。由 (2) 得概率界 $2\exp(-c T_i^{\gamma/2}/P^2)$。因 $s\ge A/3$，各误差对固定 $D$ 都是 $o(s^{-D})$，得到 (3)。

## 4　晚于检查时间的首次越界

设 $B_i=\{\sup_{0\le u\le T_i}H(u)<h\}$，用全部原权重。对任意固定 $D>0$ 有
$$
 \boxed{\quad
 \mathbb E[e^{W_i}\mathbf1_{\{W_i\ge T_i+\Delta(T_i)\}}\mathbf1_{B_i}]
 \le C_D T_i^{-D} .\quad}\tag{4}
$$
给定 $W_i=t\ge T_i+\Delta(T_i)$，若 $V$ 离 $E_i(T_i,\cdot)$ 小于 $(z(t)-z(T_i))/P$，增加的投影足以补偿每个强邻项的位移，原有见证与 $B_i$ 矛盾。由 (2)，$B_i$ 的条件概率至多
$2\exp[-c(\sqrt t-\sqrt{T_i})^2/P^2]$。$W_i$ 为单位指数，乘 $e^{W_i}$ 后直接对 $dt$ 积分。变量 $u=\sqrt t-\sqrt{T_i}$ 的下限至少 $c T_i^{\gamma/4}$，积分至多
$C(P^2+P\sqrt{T_i})\exp(-c' T_i^{\gamma/2}/P^2)$。这证明 (4)。

(4) 仅在此前尚未过线时有用。这正是后文选取原始计数首次越界的原因。

## 5　三个等权检验的小算例

本节只演示 $T_i$ 的定义，不要求三个检验满足 439 式 (1)。取独立标准高斯 $X,V$，令
$$
 Z_1=X,\qquad Z_2=r X+\sqrt{1-r^2}\,V,\qquad
 Z_3=r X-\sqrt{1-r^2}\,V .
$$
取 $h=20$，$r=1/2$ 或 $3/4$，强邻域包含全部三项。固定 $X=z(4)$。单靠第一项成功需要 $4\ge\log 60$，不成立。若连同两个邻项一起成功，则需 $r z(4)\ge z(\log20)$，两种 $r$ 都不满足。因此 $E_1(4,V)$ 等价于较大的那个邻项达到 $z(\log30)$，条件概率为
$$
 G\left(\frac{z(\log30)-r z(4)}{\sqrt{1-r^2}}\right).
$$
用实球区间计算得到

| $r$ | $\Pr_V(E_1(4,V))$ 的严格包围 | $T_1$ |
| --- | --- | --- |
| $1/2$ | $(0.273435,0.273436)$ | 5 |
| $3/4$ | $(0.587646,0.587647)$ | 4 |

这是给定一项的正向邻域过线概率。原始双侧 Simes 误报率还需要对 $X$ 积分，并且包含反向尾部。复算命令见 [复算说明](../../REPRODUCE.md)。
