# 840　用组外总质量与两个条件副本控制误差

2026-12-15。解析证明草稿，待独立复核。沿用 [837](837-pair-decision.md) 的 $B,\mathcal A,p,\mathcal D$ 及 [838 式 (1)](838-private-variance.md) 的条件。设 $s\le1/10$，记
$$
 \kappa=\tau^2/16,\quad a=z_p,\quad b=z_\alpha .
$$
令 $p-F_2$ 为 [839](839-two-test-gain.md) 的二元余量。证明
$$
 \boxed{\qquad |\mathcal D-(p-F_2)|\le
                32(1+a)\alpha^{1+\kappa} .\qquad} \tag{1}
$$
这里没有用全表项数或组外最小权重。允许 $B$ 的任意两个坐标重合。

## 1　以质量计算外部扰动

记 $D_0$ 为只用两项比较的指示量差，即两种合并的拒绝指示按 $\lambda_\pm$ 加权，再减去原来两项的拒绝指示。故 $\mathbb E D_0=p-F_2$。取
$$
 S=\sum_{j\in B}t_j\mathbf1_{\{p_j\le\alpha\}},\qquad
 u=\alpha^{1+\kappa},\qquad \mathcal B=\mathcal A^c\cup\{S>u\}.
$$
由均匀边际 $\mathbb E S\le\alpha^2$，以及 $\Pr(\mathcal A^c)\le\alpha-p$，
$$
 \Pr(\mathcal B)\le2\alpha^{1-\kappa}. \tag{2}
$$
对 $h=t_+,t_-,p$ 均有 $0\le Q_h-h\le S$，因为能被带入的每个外部项必须达到 $\alpha$。

在 $\mathcal B$ 外，若 $D\ne D_0$，则至少有一个 $p_i$（$i\in\{+,-\}$）落入 $(t_i,t_i+u]$ 或 $(p,p+u]$，由 837 第 2 节的决策规则即知。两个合并指示的加权平均及原拒绝指示随门槛上升都不减，增量均在 $[0,1]$ 内，故此处 $|D-D_0|\le1$。这部分对误差至多贡献 $4u$。

## 2　例外事件与一项同时出现

给定 $B$，记 $P_i(B)=\Pr(p_i\le\alpha\mid B)$。在 $\mathcal B$ 上仍有
$$
 |D-D_0|\le2\sum_{i\in\{+,-\}}\mathbf1_{\{p_i\le\alpha\}},
$$
因为两项均不过 $\alpha$ 时 $D$ 和 $D_0$ 都为零。

条件于 $B$ 独立地抽取两次同一个 $Z_i$，所得二元边际是标准正态，相关系数为
$$
 r=\operatorname{Var}(\mathbb E[Z_i\mid B])
   \le1-c^2\tau^2\le1-\tau^2/2 .
$$
事实上进一步给定 $V$ 后，条件方差仍至少为 $c^2\tau^2$，条件均值是线性的。二元绝对值都达到 $b$ 时，某种符号下的和至少达到 $2b$。因此
$$
 \mathbb E P_i(B)^2\le4\exp[-b^2/(2-\tau^2/2)] .
$$
由 $e^{-b^2/2}\le 2(1+b)\alpha$ 及 $1/(1-\tau^2/4)\ge1+\tau^2/4$，先对 $e^{-b^2/2}\le1$ 的幂次降阶再代入，得到
$$
 \|P_i(B)\|_2\le4(1+b)\alpha^{1/2+\tau^2/8}.
$$
用 (2) 及 Cauchy–Schwarz 不等式，$\mathcal B$ 对误差的贡献至多为
$$
 16\sqrt2(1+b)\alpha^{1+3\kappa/2}.
$$
因 $b\le a$，再加上第 1 节的 $4u$ 即得 (1)。

## 3　很小的显著性水平

若
$$
 s\le\tau/32,\qquad K=\log(1/\alpha)\ge
 \frac{1024}{\tau^2} B_0,\qquad B_0=L+\log(1/s),\quad L=\log(e/w),
 \tag{3}
$$
则
$$
 \mathcal D\ge\tfrac12(p-F_2)>0. \tag{4}
$$
确实 $a\ge z_\alpha\ge1$，$a^2\le 2(K+L)\le4K$。由 (1) 和 839 式 (1)，只需验证
$$
 4s^2a^2+\log(256000)+3\log(1+a)+\log(1/w)+\log(1/s)\le \kappa K .
$$
第一项至多为 $\tau^2 K/64$。其余项之和至多为 $17+B_0+\tfrac32\log K$。置 $K_0=1024B_0/\tau^2$，有 $\log K_0\le7+3B_0$，因为 $s\le\tau$ 及 $B_0\ge1$。因此在 $K_0$ 处上述其余项之和小于 $48B_0=3\tau^2 K_0/64$。而 $3\tau^2 K/64-\tfrac32\log K$ 在 $K\ge K_0$ 递增，故比较对整个区间有效。
