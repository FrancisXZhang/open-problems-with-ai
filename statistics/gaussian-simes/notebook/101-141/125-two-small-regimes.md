# 125　平均相关特别小和水平特别小时的两个补充

2026-12-13。证明草稿。与 [124](124-physical-projection.md) 的记号相同，固定 $0<\ell<1<L$，$\ell I\preceq R\preceq L I$。本篇所有幂次常数允许依赖这两个固定谱界。设 $w=\alpha/(m\delta^2)\to0,\ m\to\infty$，$\delta=1-\alpha$，$\mu=m^{-1}\sum_{i<j}R_{ij}^2$。定义 $D_2$ 为所有只留单对相关得到的余量之和。

对任意 $w$ 充分小，因 $|R_{ij}|\le1-\ell$，[116 式 (1)](116-many-positions.md) 仍给出
$$
D_2\ge c\,\delta\alpha w^\kappa\mathcal L(w)
\ge c\,\delta\alpha\mu w^{1+\kappa},\qquad \kappa=\ell/100.\tag{1}
$$
116 第 1 节仅使用两两上界。以下排除 $\|R-I\|_{\rm op}\le1/2$，这一部分已经由 [118](118-spectral-all-levels.md) 处理。于是
$$
\mu=\|R-I\|_F^2/(2m)\ge1/(8m) .\tag{2}
$$

## 1　把 123 的绝对误差量化

存在 $c_0>0$，当 $\alpha\ge1/2$ 且 $\mu$ 充分小时，
$$
\alpha-F_R\ge D_2-C\delta\,\mu^{1+c_0} .\tag{3}
$$
这不是直接将 [123](123-bounded-critical.md) 的 $o(\mu)$ 换成幂次。下面给出所需对次数一致的界。

沿用 119 至 123 的条件表示和 $b_{\boldsymbol k}^{(m)}$。对任意预先固定的 $p\ge2$，任意非空分拆有
$$
\|P_{\boldsymbol k}(X)\|_{L^p}\le C_{p,\ell,L}^d.\tag{4}
$$
写 $D\ge 1$ 为 $X$ 相关阵的固定谱上界，$u=pD$。取 $|z_j|=C_0^{-j}\sqrt{k_j/m}$，$j\ge1$，$f=\sum z_j h_{2j}$。由 [121 式 (6)](121-sparse-conditioning.md) 反复用于平方，或用生成函数在半径 $\sqrt{2j}$ 取系数，$\|h_{2j}\|_u\le C_u^j$。取 $C_0\ge2C_u$，得 $\|f\|_u\le C\sqrt{k/m}$。由
$$
|1+x|^u\le1+u\Re x+C_u(|x|^2+|x|^u)
$$
和 $E f=0$ 得 $\|1+f\|_u\le1+C_u k/m$。高斯乘积界 [91 第 2 节](../051-100/91-count-explicit.md) 施于 $|1+f|^p$，给出 $\|\prod_i(1+f(X_i))\|_p\le\|1+f\|_{pD}^m\le e^{C_u k}$。取系数并按 103 归一化即得 (4)。

令 $\lambda$ 如 121 式 (7)，固定 $p$ 使 $(1+\lambda)(1-1/p)\ge1+\lambda/2$。按 123 第 2 节的证明取任意 $J\ge2$。

- 异常概率及单位置项为 $O(\mu^{1+\lambda/2})$。
- 两个位置以上在好事件的尾部 (5)，以及单对的完整尾部，都至多 $C\mu e^{-c J}$。这是因为 $a/q<1,\ 1-\ell<1$ 均固定，次指数因子可吸收到几何衰减中。
- 对 $d\le J$ 补回异常事件，误差按 (4)、Hölder、108 式 (5) 和分拆计数合计至多 $C_1^J\mu^{1+\lambda/2}$。
- 对 $d\le J$ 的 $k\ge3$ 无条件系数，109 第 3 节按 123 的缩放给出合计至多 $C_1^J\mu(\mu+m^{-1/2})$。

由 (2) 有 $m^{-1/2}\le\sqrt{8\mu}$。取 $J=\lfloor c_2\log(1/\mu)\rfloor$，先固定 $c_2$ 充分小以使 $c_2\log C_1<\min(\lambda/4,1/4)$。于是得到 (3)。该节没有使用 $m\delta^2$ 有界。

因此可固定 $A>3$ 使 $A c_0>3$。当 $\mu\le w^A$ 时必有 $\alpha\ge1/2$，否则 $w\le2/m$ 与 (2) 矛盾（对充分大 $m$）。由 (1)、(3)，此时 $\alpha-F_R\ge(1-o(1))D_2$。

## 2　水平极小时直接估计大支撑

固定 $P_0=2L+2$。若 $\alpha\le m^{-P_0}$，对 [124 式 (1)](124-physical-projection.md) 的单个支撑 $I$，大小为 $k$，按如下方式估计。将原 p 值向量与独立均匀副本耦合，对 $I$ 中每个位置取原值和独立副本之间的差，其余位置取独立副本。若某位置两个取值都超过 $\alpha$，全部含该位置的差分为零。若每个位置至少有一个不超过 $\alpha$ 的取值，展开的每一项绝对值至多 1。由此得到粗上界
$$
|D_I|\le 2^k P(\text{每个位置至少有一个候选值}\le\alpha)
\le 4^k\alpha^{k/L}.\tag{5}
$$
最后按 $2^k$ 种选择取并集。每种选择是部分高斯边际和若干独立副本，高斯乘积界给出 $\alpha^{k/L}$。下文只使用 (5) 的 $4^k$ 版本。

取固定 $K>8L$，按位置集合求和，因 $m\alpha^{1/L}\le \alpha^{1/(2L)}$，$k\ge K$ 的绝对值和至多 $C_K\alpha^{K/(2L)}$。由 (1)、(2)，$D_2\ge c(\alpha/m)^{2+\kappa}$，且 $m\le\alpha^{-1/P_0}$，所以前式为 $o(D_2)$。$3\le k<K$ 由 124 式 (2) 总共为 $O(w^\kappa D_2)$。这就得到极低水平下的结论。

## 3　还需处理的参数

以下只需考虑 $w\to0$ 且
$$
\mu>w^A,\qquad \alpha>m^{-P_0},\qquad
w\ge m^{-(P_0+1)},\qquad \delta\ge c/\sqrt m .
$$
最后一式因 $\alpha\ge1/2$ 时 $m\delta^2=\alpha/w$，其余时显然。由 $\alpha=m\delta^2 w$ 和 $\alpha<1/2$ 时 $\delta\ge1/2$ 可得 $\alpha\ge w/2$。因而只要大支撑总误差在 $\delta w^{A+4}$ 量级以内，就足以与 (1) 比较。
