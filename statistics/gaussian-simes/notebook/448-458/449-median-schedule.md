# 449　同向邻项与不同的最晚检查时间

2026-12-14。解析推导，待独立复核。取 [448](448-variable-neighbours.md) 的记号、$v$ 条件和 $1+10P^{-1/8}\le h\le P$。所有未指定的正常数可依赖固定的 $\theta,\gamma$。写
$$
 \Delta(t)=t^{1/2+\theta+\gamma/4}.
$$

## 1　按投影选取中位点

固定 $i$，将 $a_j$ 逐个翻号为 $a_j'$，使 $\langle a_j',a_i\rangle=r_{ij}$。将整个样本按 $Z_i$ 的符号翻正，写 $Y_x=V+x a_i$，$x=|Z_i|$，$V$ 为独立的正交补标准高斯。对整数 $n\ge1$，记
$$
 E_i(n,V)=\left\{\exists\,0\le s\le n:\quad
 e^s\sum_{j:r_{ij}\ge n^{-\theta}}w_j
 \mathbf1_{\{\langle a_j',V\rangle+r_{ij}z(n)\ge z(s)\}}\ge h
 \right\}.
$$
候选见证只需取非空子集质量 $q$ 给出的 $\log(h/q)$。当 $n$ 增大时允许的邻项增加，已有入选项的投影不减，故事件扩大。令 $T_i^0$ 为事件概率至少一半的最小整数。则
$$
 4A<T_i^0\le U_i^0=\lceil\log(P/w_i)\rceil .
$$
右边只用自身。左边用 $\|\sum_j w_j a_j a_j^\top\|_{\rm F}=\sqrt v$，故 $n\le4A$ 时邻项总重至多 $n^{2\theta}\sqrt v$，乘 $e^n$ 仍小于 1。

在 448 式 (1) 中可将 $U_i^0$ 换成任意不小于 $T_i^0$ 的确定上界。若要同时处理所有 $h$，可取 $h=P$ 时的中位点。另一种选择是对 $n\ge1$ 令 $b_i(n)=\sum_{j:r_{ij}\ge n^{-\theta}}w_j$，只要
$$
 n\ge\log(2P/b_i(n)),\qquad
 n^{-\theta}z(n)\ge z(\log(2P/b_i(n)))+3 ,
$$
就有 $T_i^0\le n$。因为每个邻项在指定档位未通过的概率至多 $1/9$，按权重用 Markov 不等式，超过一半概率可保留至少一半的 $b_i(n)$。

## 2　早于中位点的局部质量

给定本段端点 $a\ge A$ 和 $a<e_0\le a+C a^{1/2+\theta+\gamma/2}$。若 $T_i^0-\Delta(T_i^0)\ge e_0$，则对任意固定 $D>0$、全部 $a/3\le s\le e_0$ 有
$$
 \Pr\left(
 e^s\sum_{j:r_{ij}\ge a^{-\theta}}w_j\mathbf1_{\{W_j\ge s\}}\ge s^{-D}
 \ \bigg|\ W_i\ge s\right)\le C_D s^{-D} .\tag{1}
$$
与 [440 第 3 节](../439-447/440-median-time.md) 相比，此处条件中的邻域按 $a$ 确定。除去 $W_i>s+\log^2s$，条件概率损失 $e^{-\log^2s}$。翻号后投影低于 $-z(s)$ 的各项得分总条件期望至多 $\exp(-c s a^{-\theta})$，因为 $x\ge z(s)$、残差方差至多 1。其贡献超过 $s^{-D}/2$ 的概率用 Markov 不等式。

若同向贡献达到 $s^{-D}/2$，取 $n=T_i^0-1$，$s'=s+\log(2P s^D)$。此时 $n\ge a$，入选邻项满足 $r_{ij}\ge n^{-\theta}$，而 $s'\le n$。由 $z'(t)\asymp1/\sqrt t$ 及前述间距，
$$
 z(n)-x\ge c (T_i^0)^{\theta+\gamma/4},\qquad
 z(s')-z(s)\le C_D(\log s)/\sqrt s .
$$
因此使 $V$ 在半径 $c'(T_i^0)^{\gamma/4}$ 内变化，仍能由同一批邻项在 $s'$ 见证 $E_i(n,\cdot)$。其补集有大于一半的高斯概率。由 440 式 (2) 的高斯距离界，这种 $V$ 的概率至多 $2\exp(-c''(T_i^0)^{\gamma/2})$。这就给出 (1)。

## 3　原始中位点后的首次越界

写 $B_i=\{\sup_{0\le t\le T_i^0}H(t)<h\}$。对任意固定 $D>0$，
$$
 \mathbb E\big[e^{W_i}\mathbf1_{\{W_i\ge T_i^0+\Delta(T_i^0)\}}
                  \mathbf1_{B_i}\big]\le C_D (T_i^0)^{-D} .\tag{2}
$$
事实上置 $u=T_i^0$。给定 $W_i=t\ge u+\Delta(u)$，在 $B_i$ 上，$V$ 到 $E_i(u,\cdot)$ 的距离至少为 $u^{-\theta}(z(t)-z(u))$。否则原见证仍在 $[0,u]$ 有效。由 440 式 (2) 可将左侧界为
$$
 2\int_{u+\Delta(u)}^\infty
   \exp[-c u^{-2\theta}(\sqrt t-\sqrt u)^2]\,dt .
$$
这里 $W_i$ 的指数密度正好消去 $e^{W_i}$。以 $y=u^{-\theta}(\sqrt t-\sqrt u)$ 积分，下限至少 $c' u^{\gamma/4}$，雅可比为 $2u^\theta(\sqrt u+u^\theta y)$，故有 (2)。

## 4　允许每项另有截止时间

可选取整数 $V_i\ge5A$ 或 $V_i=\infty$。设有同一个中心对称开凸集 $K_0$，使
$$
 \boxed{\quad \Pr(K_0^c)\le P^{-3},\qquad
 \sum_{i:V_i<\infty}w_i\Pr(K_0\mid W_i\ge V_i-1)\le P^{-3} .\quad}\tag{3}
$$
不作额外截断时取全空间和全部 $V_i=\infty$。现在用 $T_i=\min(T_i^0,V_i)$，相应上界 $U_i$ 也可与 $V_i$ 取较小值。448 式 (1) 只需对这些新上界检查。第 2 节的结论对 $T_i-\Delta(T_i)\ge e_0$ 仍成立，因 $t-\Delta(t)$ 在该区间递增。第 3 节只在 $T_i=T_i^0$ 时使用。

其余晚到项有以下统一估计，对任意 $l>0$，
$$
 \Pr\left(K_0,\ \exists t\ge0:\ e^t
 \sum_{i:V_i\le t} w_i\mathbf1_{\{W_i\ge t\}}\ge l\right)
 \le e P^{-3}/l .\tag{4}
$$
证明采用 [380 第 1 节](../377-382/380-quadratic-tail.md) 的凸函数 $S_i(s)=e^s(W_i-s)_+$。对任意中心对称开凸集 $D$，$\mathbb E[\mathbf1_D S_i(s)]$ 随 $s$ 不增，且至多 $\Pr(D\mid W_i\ge s)$。在 $K_0$ 内按时间依次检查
$\sum_{V_i-1\le s}w_i S_i(s)\ge l/e$。对有限网格，每一项在加入时的积分至多 $w_i\Pr(K_0\mid W_i\ge V_i-1)$，因为此时继续区域包含于 $K_0$。以后继续区域是凸函数严格下水平集的交，更新旧项时积分不增加。每次停止至少消耗 $l/e$ 乘停止概率。相加用 (3)。原事件在 $s=t-1$ 保证该检查成功。将所有加入时刻列入网格，在各段上加密并从下方逼近 $l/e$ 即得 (4)。各项加入时刻不必相同。
