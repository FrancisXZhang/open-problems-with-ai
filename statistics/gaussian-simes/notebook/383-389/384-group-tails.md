# 384　不同截止时刻的近似和尾部误差

2026-12-14。局部证明草稿，待独立复核。沿用 [383](383-group-stopping.md)。组的个数不预先限定。文中的幂次选得很小，只为展示量词。

## 1　条件

设有非空有限组族 $\mathcal G$，另允许一组 $W$（可空）。这些组将全部检验分割。记 $r_{ij}=|\langle a_i,a_j\rangle|$。固定 $C\ge2$ 并令
$$
 c=\frac1{1000 C},\qquad P=10^9 C,\qquad
 p_0=\frac{c^2}{4096},\qquad q=\frac{p_0}{100P}.
$$
每个 $g\in\mathcal G$ 有尺度 $n_g>1$。令 $n=\min_g n_g$，只考虑 $n$ 充分大。要求
$$
 \begin{aligned}
 &\beta_g\ge n_g^{-q},\quad
 D_g\succeq0,\quad \operatorname{tr}(D_g^2)=1,\quad
 \|D_g\|_{\rm op}\le C/\sqrt{\log n_g},\quad
 a_i^\top D_g a_i\ge1/n_g\quad(i\in g),\\
 &\mathcal A_g(x):=\sum_{i,j\in g}
 \frac{w_iw_j}{\beta_g^2} e^{x r_{ij}}
 \le C\exp(C x^2/n_g^2)
 \qquad(0\le x\le n_g\sqrt{\log n_g}).
 \end{aligned}\tag{1}
$$
$D_g$ 是可为各组分别选择的二次型。相关平均包括组内对角。这里没有任何跨组的平均要求。令
$$
 T_g=c n_g\sqrt{\log n_g},\qquad
 R=\log(1/\min_i w_i),\quad V=R-R^{49/50},\quad
 \delta=n^{-p_0}.
$$
若有 $W$，要求
$$
 \sum_{i,j\in W} w_iw_j e^{R f(r_{ij})}\le R^{1/10},\qquad
 f(r)=2r/(1+r).\tag{2}
$$
这里按原权重计算。即使 $W$ 为空，也用同一 $R,V$ 作为统一的时间上限。每个 $T_g<V$ 最终都成立。确实 $\sum_{i\in g}(w_i/\beta_g)^2\ge e^{-R}$，又
$$
 e^{96T_g-R}\le\mathcal A_g(96T_g)
 \le C n_g^{96^2 C c^2}\le T_g^{1/10},
$$
故 $R\ge96T_g-(\log T_g)/10$。以下均取 $1<h\le n^q$。正误差中 $O(\cdot)$ 的常数可以依赖 $C$。

## 2　每个组单独平滑

对 $g$ 使用 [377 第 2、3 节](../377-382/377-free-horizon.md) 的 $T=T_g$，按组内归一化权重计算，再乘 $\beta_g$。即 $\epsilon_g=T_g^{-1/200}$，从 $U_g=T_g^{3/5}$ 开始改用平滑计数，$b_g=1-T_g^{-59/100}$。在 $[0,U_g]$ 和 $[U_g,T_g]$ 分别取等距网格，间距不超过 $\epsilon_g$，段数取长度除以 $\epsilon_g$ 后向上取整。允许在后段添加两个确定的点。上文的 $\mathcal A_g(96T_g)$ 界保证该篇两个方差估计都适用。其近似步骤使用误差门槛 $\epsilon_g$，无需 377 中对显著性水平的限制。

在前段使用常数 $\beta_g$。在后段用左边最近的本组网格点上的 $C_g$，在 $T_g$ 更新后删组。除去概率 $O(T_g^{-1/20})$ 的失败事件，删组前的每个时刻都有
$$
 H_g(t)\le e^{\epsilon_g}(C_g^{\rm current}+\beta_g\epsilon_g).\tag{3}
$$
这是由 $e^{-t}H_g(t)$ 不增得到的。首档以下的网格只用于近似，不必实际更新。各组在 383 式 (1) 中的延长误差为 $\beta_g$ 乘超多项式小量。

$W$ 用 [332](../331-339/332-smoothed-count.md) 及 [333 第 2 节](../331-339/333-window-bound.md) 的网格与延长，$T=R$，末点为 $V$。取 $\epsilon_W=R^{-1/200}$。该处的等权 $m^{-2}$ 换为 $w_iw_j$，因为两种方差都是相同二元核的加权和，且只用 (2) 作平均。故除去概率 $O(R^{-1/40})$ 的失败事件，$W$ 满足 (3) 直到 $V$，但括号中使用 $\epsilon_W$ 取代 $\beta_W\epsilon_W$。并且
$$
 \mathbb E|H_W(V)-B_W(V)|=O(R^{-13/25})
$$
由 332 第 3 节末的方差界得。不能在 (2) 中随意改成组内归一化。

令 $\epsilon_{\max}$ 表示上述各间距上界的最大值。$\epsilon_{\max}=o(\delta)$。由 $\sum_{g\in\mathcal G}n_g^{-q}\le1$，对任意固定 $b>q$ 有
$$
 \sum_{g\in\mathcal G}n_g^{-b}\le n^{-b+q}.\tag{4}
$$
所以所有近似失败概率合计再乘 $h$ 为 $O(n^{-1/20+2q}+n^{-1/40+q})=o(\delta)$。383 的 $e_*$ 也为 $o(\delta)$，因为各组延长误差含权重。

## 3　删组后的贡献

由 [380 第 1、2 节](../377-382/380-quadratic-tail.md)，对任意 $l>0$ 及充分大的 $s\le T_g$ 有
$$
 \Pr\{\exists t\ge s:H_g(t)\ge\beta_g l\}
 \le (1+2e/l)\exp\big(-s^2/(256 n_g^2)\big).\tag{5}
$$
这里先按组内权重除以 $\beta_g$。380 式 (1) 的斜坡证明对所有正门槛都有效，只要求开始时间至少为 1。在该篇第 2 节的证明中，选定的凸集外概率至多 $\exp(-s^2/(256n_g^2))$，凸集内的条件尾平均至多其两倍，因为 $s/n_g\le1/\|D_g\|_{\rm op}$。故有 (5)，包括 $l<1$ 的情形。

使用 $s=T_g,\ l=\delta h$。在所有组上取并后，失败概率乘 $h$ 至多为
$$
 (h+2e/\delta)\sum_g n_g^{-16p_0}
 \le(n^q+2e n^{p_0})n^{-16p_0+q}=o(\delta).
$$
因此按通常时刻删去的组，之后对任意时刻的贡献合计至多为 $\delta h$，只需排除上述事件。

## 4　最后一组

在 $V$ 时只有 $W$ 可以还在。令 $K_*$ 是通过 383 所有检查而尚未过线的区域，可依赖所有组。对 $1<l\le h$，
$$
 l\Pr(K_*,\exists t\ge V:H_W(t)\ge l)
 \le\mathbb E[\mathbf1_{K_*} B_W(V)]+o(\delta).\tag{6}
$$
若有更晚的过线，只看 $[V,R+\log h]$ 即可，因为在右端点一项的最小权重已足以过线。使用 [331 式 (1)](../331-339/331-terminal-window.md)，取 $A=V,\ B=R+\log h,\ d=R^{-1/200}$，宽度至多 $2R^{49/50}$，误差为 $O(R^{-1/200})$。再用第 2 节的绝对均值误差得到 (6)。$W$ 为空时两边主项均为零。
