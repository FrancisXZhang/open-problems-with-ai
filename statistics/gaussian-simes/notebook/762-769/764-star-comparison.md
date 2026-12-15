# 764　远离逐项复制时，对任意条相关的差分作比较

2026-12-15。解析证明草稿，待独立复核。用 [762](762-star-noise.md) 的小表与 [757](../744-761/757-charging-pair.md) 的混合差分 $C_K$，$|K|=k\ge2$。固定 $0<\kappa<1/2$，要求 $\max_i|r_i|\le1-\kappa$。有仅依赖 $\kappa$ 的 $e_0,\gamma>0$，当 $e\le e_0$、$b$ 充分小时，可选一个 $j\in K$，使
$$
 \boxed{\quad
 |C_K|\le C^k k! d_0^{-5k}\,b^{\gamma(k-1)}
 D(t_j,s;|r_j|)\prod_{i\ne j} r_i^2 .
 \quad} \tag{1}
$$
$D$ 是二元余量，乘积只取小表中的其他旧项。若存在零相关，左端为零。下设所有相关均非零。为简明，所有 $r_i$ 已变号取正。

## 1　任意相关强度的二元下界

在 [763](763-two-coefficients.md) 允许的范围内，先固定 $\theta$ 足够小，也满足 757 第 1 节的要求。对 $a=\min(t,s),\ M=\max(t,s)$，$0<r\le1-\kappa$，存在 $r_0>0,\ \delta>0$ 使
$$
 D(t,s;r)\ge
 \begin{cases}
 c a M r^2\ell(a),&r<r_0,\ r^2\ell(a)\le\theta\ell(M),\\
 c a M^{1-\delta},&\text{其余情况}.
 \end{cases} \tag{2}
$$
$r<r_0$ 时由 757。取 $r_0$ 更小，使 $2r_0^2(1+1/8)$ 不超过 757 式 (2) 的 $\epsilon_0$，然后固定。

当 $r_0\le r\le1-\kappa$ 时，沿用 757 第 1 节的 $z,x_0,x_1,H$。在 $1/2\le v\le1$ 时，$x_0=z+O(1/z)$，且 $x_1\ge x_0+c/z$，后一条由 $x_1^2-x_0^2\ge\log2$ 得到。在 $x_0$ 起长度 $c/z$ 的区间内，$0\le z-rx\le(1-r)z$，因此
$$
 H'(x)\ge c'\exp\left(-\frac{1-r_0}{1+r_0}\,\frac{z^2}{2}\right).
$$
用 [754 第 2 节](../744-761/754-star-range.md) 的导数公式即可。积分后取充分小的正 $\delta$，使 $(1-r_0)/(1+r_0)<1-\delta$，即可吸收 $1/z$ 的因子并与原来的 $\delta$ 取小值。下文可设 $\delta<1/4$。

## 2　至少三条相关

固定某个最小质量。若是旧项 $t_j=h$，用它作指定标签。若 (2) 第一行适用，按 757 第 2 节的 Taylor 公式对所有相关取二阶导数，套 [762 式 (2)](762-star-noise.md)，用下界 $c h s r_j^2\ell(h)$。若 (2) 第二行适用，对 $j$ 只作差，套 762 的另一行，用下界 $c h s^{1-\delta}$，这里放宽到 $c h s$ 就足够。两种情况下，去掉
$$
 C^k k! d_0^{-5k} D(t_j,s;r_j)\prod_{i\ne j} r_i^2
$$
后，剩余量至多
$$
 L_b^k\left(\frac{b^k}{s^2}+\frac{b^{k-1}}s\right)
 \le 2 L_b^k b^{k-2-2e}. \tag{3}
$$

若最小的是 $s$，任选 $j$，有 $D(t_j,s;r_j)\ge c s^2 r_j^2$。对全部参数取二阶导数，$h=s$，$\ell(h)\le(1+e)L_b$，仍得 (3)。$k\ge3$ 时 $k-2-2e\ge 3(k-1)/8$，取 $b$ 足够小吸收 $L_b^k$ 即得 (1)。

## 3　恰好两条相关

先设最小质量是旧项 $t_j=h$。若 (2) 第一行适用，[763 式 (1)](763-two-coefficients.md) 把 (3) 进一步乘 $C b^\eta$。若第二行适用，对 $j$ 只作差，保留 $c h s^{1-\delta}$ 的全部增益，可把 (3) 乘 $C s^\delta\le C b^\delta$。

再设最小质量为 $s$。若有 $r_j\ge r_0$，选它，则 $D(t_j,s;r_j)\ge c s^{2-\delta}$。仍对全部参数取二阶导数，保留 $s^\delta$ 的增益，即得同一改进。若两个 $r_i<r_0$，用
$$
 (r_1^2+r_2^2)\ell(s)\le2r_0^2(1+e)L_b
$$
直接套 757 式 (2)，得到 $C b^{\gamma_0}\ell(s)$ 的剩余量，$\gamma_0>0$。这一步不需要 $d_0$ 的损失。

固定 $e_0\le\min(1/8,\eta/8,\delta/8)$。上述正幂均能吸收 $L_b^2$。再取充分小的 $\gamma>0$，统一得到 (1)。
