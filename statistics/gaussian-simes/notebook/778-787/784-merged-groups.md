# 784　至少选中一条采用合并基准的强边

2026-12-15。解析证明草稿，待独立复核。继续 [780](780-star-groups.md) 的展开，$k\ge g\ge2$。本篇只要求在一个参与组 $G$ 中，选中了采用合并基准的强边标签 $j$。任选这样一个组。写
$$
 K=K_G,\quad m=|K|,\quad r=r_j,\quad
 \sigma=\sqrt{1-r^2},\quad X=X_j,\quad
 w=s_G+t_j,\quad d=\sigma z_w\le1,\quad P_G=s_G d.
$$
其他组可含任意边。固定消去独立项后的质量表，以及 $G$ 外部坐标。

## 1　一个过线估计

设 $X$ 是标准正态，$z$ 为固定实数。对于 $0<u\le b$，比较 $|rX+\sigma z|$ 和 $|X|$ 是否至少为 $z_u$。记判断不一致为 $E_u(z)$。有
$$
 \Pr_X(p_X\le b,\ E_u(z))\le
 C b(\sigma^2 z_b^2+\sigma z_b |z|)\le C b d(1+|z|). \tag{1}
$$
先将 $X$ 变成 $rX$，所需区间为 $z_u\le |X|\le z_u/r$，概率至多 $C\sigma^2 z_u\phi(z_u)$。函数 $x\phi(x)$ 在 $x\ge z_b>1$ 递减。再平移 $\sigma z$，两侧端点在 $X$ 轴上各移动 $\sigma |z|/r$，在限定区域上密度至多 $\phi(z_b)\le C b z_b$。最后用 $\sigma z_b\le\sigma z_w=d$。若不要求 $p_X\le b$，同一计算用全轴密度上界，给出
$\Pr_X(E_u(z))\le C(\sigma^2+\sigma |z|)$。

设 $\Psi(Y)= I^\Delta_{\mathcal T}$，仅显出中心变量，其他变量固定。它只会在中心 p 值穿越某个子集质量时变化，候选数及指示差的上界均至多 $C^k$。此外，若任一其他变量的 p 值大于 $b$，则 $\Psi$ 恒为零。

## 2　与复制值作差

若 $m=1$，本组积分为
$\mathbb E[\Psi(rX+\sigma Z)-\Psi(X)]$，$Z$ 为独立标准正态。对各切点用 (1)，其绝对值至多 $C^k b d$。

若 $m\ge2$，取 [782 第 2 节](782-group-variation.md) 的 $R=K\setminus\{j\}$、归一化中心 $Z$ 和独立标准正态 $N'$。在有符号测度 $\widetilde\Delta_R$ 下，积掉 $Z$ 后得零测度。故在 782 式 (2) 的差中可以分别减去两个复制值，写成
$$
 [\Psi(rX+\sigma Z)-\Psi(X)]
 -[\Psi(rN'+\sigma Z)-\Psi(N')].
$$
第一项对 $X$ 用 (1)。第二项用 $p_X\le b$ 和不限制 $N'$ 的过线估计。两项在给定 $Z$ 后对 $X,N'$ 的积分绝对值至多 $C^k b d(1+|Z|)$，且需所有 $R$ 中的 p 值不超过 $b$。由 782 第 1 节，剩余积分至多再乘
$$
 C^m A_G(K) (bL_b)^{m-1}\sqrt{L_b},\qquad L_b=1+\log(1/b).
$$
因此两种情形合起来给出
$$
 \left|\int I^\Delta_{\mathcal T}\,d\Delta_K\right|
 \le C^k A_G(K)(b/s) P_G b^{(m-1)/2}. \tag{2}
$$
吸收对数时仅用 $m\ge2$ 的部分。合并基准的二元差若先取全变差，会丢掉趋于零的 $d$，故这里先比较两个拒绝决定。

## 3　其余组和求和

其余每组 $H$ 由 782 式 (3) 得全变差至多
$C^{m_H}A_H(K_H)b^{1+(m_H-1)/2}$，其中 $m_H=|K_H|$。乘上 (2) 得
$$
 C^k\left(\prod_H A_H(K_H)\right) (b/s)P_G b^{g-1+(k-g)/2}
$$
乘积包括 $G$。对同一 $G$ 和各组大小，按 782 第 3 节求和所有标签选择，再用 [779 式 (2)](779-growing-moments.md) 与 [783 第 4 节](783-regular-groups.md) 的计数，固定 $k,g$ 的绝对值和至多
$$
 C^k \alpha^{g-1+(k-g)/2}\sum_{G\text{ 采用合并基准}} P_G .
$$
因 $g\ge2$，对 $k,g$ 求和后由 780 式 (4) 得 $C\alpha\sum_G D_G$。
