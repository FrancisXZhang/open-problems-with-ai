# 253　少数相关项足以提供余量时，其余项可以和中心正交

2026-12-13。小水平的局部证明草稿，待独立复核。第一个版本只依赖 [252](252-anchor-integral.md) 中的初等积分。第二个版本另依赖 [197](../182-216/197-uniform-small.md) 的带事件得分估计。本文不解决任意系统。

## 1　结论

用 252 的记号。在合并中心的完全复制和反号项后，中心权重为 $L=1-V$，其他 $N$ 项权重为 $w_j$，合计 $V$。任意半正定相关阵均可，令 $r_j=|\rho_{0j}|$。固定
$$
 \nu>0,\qquad 0<\kappa\le r_*<1,\qquad \tau\ge0,\qquad
 e=\frac{(1-\kappa\sqrt{1+\nu})_+^2}{1-\kappa^2}.
$$
假设
$$
 0<V\le\alpha^\nu,\qquad
 \sum_{j:\ \kappa\le r_j\le r_*} w_j\ge V\alpha^\tau. \tag{1}
$$
未被计入左边的项允许与中心正交，或任意接近重合。任意两个非中心项之间没有额外条件。

下列两组条件任选一组，均推出对充分小的 $\alpha$ 有 $F<\alpha$。

| 版本 | 其他项数 | 指数条件 |
|---|---|---|
| 初等积分 | $\log N\le\alpha^{-\nu/2}$ | $e+\tau<1$ |
| 带事件得分 | 任意有限 $N$ | $e+\tau<\min(1,(1+\nu)/3)$ |

具体说，取 $p$ 为 $e+\tau$ 和所用版本的右端之间的任一固定数，则存在只依赖所给常数的 $\alpha_0>0$，使
$$
 0<\alpha\le\alpha_0\quad\Longrightarrow\quad
 \boxed{\quad \alpha-F\ge \alpha V\alpha^p.\quad} \tag{2}
$$
起点没有数值化。$V=0$ 时为单一方向，$F=\alpha$。在原始等权系统中，一个坐标出现许多次或以反号出现许多次，就会在合并后产生大权重。

例如，$\nu=1,\ \kappa=1/4,\ r_*=3/4,\ \tau=1/10$ 可用第二行。只需中心以外至多 $\alpha$ 的总权重中，有至少 $\alpha^{1/10}$ 的比例与中心的绝对相关在 $[1/4,3/4]$ 中。又如 $\nu=1/4,\ \kappa=1/10,\ r_*=3/4,\ \tau=1/10$ 可用第一行，允许 $N\le\exp(\alpha^{-1/8})$。指数见[有理数检查](../checks/audit_anchor_gap.py)。与 [177](../142-181/177-small-anchor.md) 相比，(1) 不要求其余每一项和中心都有绝对相关下界，但这里对中心自身的权重有更强的要求。

## 2　两种界共同需要的比较

沿用 252 的 $a,l,A,B_j,\sigma_j,\beta,v_j$，其中 $\beta=\alpha V,\ A=z_\beta$。令
$$
 y=A-1/A,\qquad
 C_j=\bar\Phi((l-r_j y)/\sigma_j).
$$
则对所有 $j$ 一致有
$$
 C_j-B_j\ge -K\alpha . \tag{3}
$$
对 $r_j\in[\kappa,r_*]$，有更强的
$$
 C_j-B_j\ge\alpha^{e+o(1)}. \tag{4}
$$
这里 (4) 的意思是对每个固定 $\epsilon>0$，最终均可用 $\alpha^{e+\epsilon}$ 作下界。

由风险率下界和 $V\le\alpha^\nu$，有 $0\le l-a\le-\log(1-V)/a\le2V/a$。又有 $A\ge z_{\alpha^{1+\nu}}$，所以 $y\ge(\sqrt{1+\nu}-o(1))a$。在 $r_j\ge a^{-2}$ 时，$r_j(y-l)\ge c_\nu/a\ge l-a$。于是 $l-r_jy\le a-r_jl$，正向那一尾已被 $C_j$ 控制。负向一尾至多 $\bar\Phi(a)=\alpha/2$。在 $r_j<a^{-2}$ 时，$(a-r_jl)/\sigma_j\ge a-2/a$，由风险率上界 $B_j\le K\alpha$。两种情形得到 (3)。

令 $e(r)=(1-r\sqrt{1+\nu})_+^2/(1-r^2)$，$\lambda(r)=(1-r)/(1+r)$。在 $[\kappa,r_*]$ 上，$e(r)$ 不增，因为截断前的 $(1-r\sqrt{1+\nu})/\sqrt{1-r^2}$ 导数为 $(r-\sqrt{1+\nu})/(1-r^2)^{3/2}$。并且 $\lambda(r)-e(r)$ 处处为正，紧性给出正下界。正态尾界一致给出
$$
 C_j\ge\alpha^{e(r_j)+o(1)},\qquad B_j\le\alpha^{\lambda(r_j)-o(1)} .
$$
第一式只用 $y$ 的下界，故也适用于 $V$ 比 $\alpha$ 的任何固定次幂都小的情形。两式相减得到 (4)。

## 3　初等积分版本

由 252 式 (1)、(2) 和 $A_j\ge C_j$，
$$
 \frac{F-\alpha}{\beta}\le-\sum_j v_j(C_j-B_j)+K\beta\sum_j v_j u_j^4,
 \qquad u_j=z_{\beta v_j}. \tag{5}
$$
若按 $v_j$ 抽一个下标 $J$，则 $\Pr(\log(1/v_J)>\log N+t)\le e^{-t}$ 对 $t\ge0$ 成立，直接把至多 $N$ 个小权重相加即可。由 $u_j^2\le2\log(1/(\beta v_j))$ 得
$$
 \beta\sum_j v_j u_j^4\le K\beta(1+\log^2(1/\beta)+\log^2 N)
 \le K_\nu\alpha .
$$
最后用 $\beta\le\alpha^{1+\nu}$，$x\log^2(1/x)$ 在零附近随 $x$ 增大而增大，且 $\log^2 N\le\alpha^{-\nu}$。由 (1)、(3)、(4)，(5) 右端至多 $K'\alpha-\alpha^{e+\tau+o(1)}$。先固定 $0<\epsilon<p-e-\tau$ 用于 (4)，再缩小 $\alpha$，得到 (2)。

## 4　不限制其他项数的版本

只需证明
$$
 \Pr(R\setminus I_0)\le\beta\left(1-\sum_j v_j C_j+O(\eta)\right),\qquad
 \eta=\{\beta(1+\log(1/\beta))^2\}^{1/3}. \tag{6}
$$
这里 $I_0=\{p_0\le\alpha L\}$，$R$ 是仅用其他项的拒绝。应用 [197 式 (2)、(3)](../182-216/197-uniform-small.md)，其中的水平改为 $\beta$，$B=1/\beta$，权重取 $v_j$，最小档位取 $A$。把这些坐标实现为含中心方向在内的同一有限维标准高斯的投影，正交残差允许使用整个正交补。所有子集门槛均纳入档位，并按该篇要求补点。

对每个 $j$ 以 $x=|Z_j|$ 为参考，把中心写成 $|r_j x+V_{0,j}|$。设纯残差事件 $E_j=\{V_{0,j}<l-r_j y\}$，其概率为 $1-C_j$。在 $I_0^c$ 且 $|Z_j|\ge y$ 时 $E_j$ 必成立。注意这里 $E_j$ 不需要在其他轻项上可测，只需关于参考方向的正交残差可测。若高斯表示中含额外独立方向，亦可先固定这些独立方向再把 197 的估计积分。

由 [196 第 1 节](../182-216/196-multi-record.md)，当 $|Z_j|<y$ 时，任意首次命中的档位 $z\ge A$ 上的分数 $J_j$ 至多为
$$
 \frac{\exp(-h(z)(z-y)/\eta)}{G(z)}\le B e^{-1/\eta},
 \qquad h(z)=-G'(z)/G(z).
$$
确实 $h$ 递增，$\log(G(A)/G(z))\le h(z)(z-A)$，而 $h(z)(A-y)\ge1$。未命中时分数为零。故在 $R\setminus I_0$ 上，197 的得分下界给出
$$
 \big((1-\eta)B-1-B e^{-1/\eta}\big)\mathbf1_{R\setminus I_0}
 \le\sum_j v_j J_j\mathbf1_{E_j}.
$$
此式也在该事件外成立。对样本及辅助高度取平均，用 197 的带事件上界即得 (6)。不能简单把条件分布视为原高斯系统。

由 252 式 (1) 和 (6)，(5) 右侧的正误差现可换为 $O(\eta)$。由于 $\eta\le\alpha^{(1+\nu)/3-o(1)}$ 且 (3) 仍损失 $O(\alpha)$，取 $e+\tau<p<\min(1,(1+\nu)/3)$ 即得 (2)。

第二行依赖第 197 篇及其前置解析估计。第一行可单独复核，不使用该链。两个版本都没有覆盖中心权重远离 1 的一般情形。
