# 607–614 · One dependent block and independent tests / 一个相关分块与独立检验

[English proof](proof.md) · [中文定理与证明](614-all-level-sparse.md) · [Reproduction / 复算](../../REPRODUCE.md) · [Project / 课题](../../)

**All levels.** Suppose $k$ Gaussian tests have correlation matrix $R_k$, and the other $m-k$ tests are independent of each other and of this block. Put $r_{ij}=|(R_k)_{ij}|$ and
$$
 V_k=\frac{1}{k^2}\sum_{i<j\le k} r_{ij}^2\sqrt{1-r_{ij}^2}.
$$
For each $\mu>0$ the draft gives a constant $\kappa(\mu)>0$. If $m\ge16$, $V_k\ge\mu$ and $k\le\kappa(\mu)\sqrt m$, the two-sided Gaussian Simes rejection probability is strictly below $\alpha$ for every $0<\alpha<1$. The same constant works for all levels. Its numerical value is unknown.\
**全部显著性水平。** 前 $k$ 项的相关阵为 $R_k$，其余项彼此独立且独立于前 $k$ 项。定义 $r_{ij}=|(R_k)_{ij}|$ 和上式的 $V_k$。对每个 $\mu>0$，草稿给出一个常数 $\kappa(\mu)>0$。若 $m\ge16$、$V_k\ge\mu$ 且 $k\le\kappa(\mu)\sqrt m$，则双侧高斯 Simes 拒绝概率在所有 $0<\alpha<1$ 上都严格小于 $\alpha$。同一个常数适用于所有水平，其具体数值未知。

In particular, adding sufficiently many independent tests to any fixed finite Gaussian block gives the inequality at every level. The [earlier reduction](../603-606/) permits an arbitrarily large constant multiplying $\sqrt m$. The present estimate requires a small constant depending on the block. The general conjecture remains open here.\
特别地，对任意固定的有限高斯分块，加入足够多的独立检验后，全部水平的不等式都成立。[此前的归约](../603-606/)允许 $\sqrt m$ 前的常数任意大，本篇要求该常数充分小且依赖分块。一般猜想仍未解决。

| Notes / 编号 | Result / 内容 |
| --- | --- |
| [607](607-two-retained.md) · [608](608-secondary-mass.md) | Two bounds for the excess after normalizing by $1-\alpha$ / 归一化超额的两条上界 |
| [609](609-basin-sizes.md) · [610](610-sparse-error.md) | Random masses and a uniform error bound with no lower bound on $V_k$ / 随机质量与无需 $V_k$ 下界的一致误差估计 |
| [611](611-sparse-gain.md) | Strict gain from two large masses near level one / 接近 1 时两项较大质量带来的严格增益 |
| [612](612-random-pair-moments.md) · [613](613-moving-band.md) | Moments and simultaneous gains for many pairs / 矩估计与多对同时增益 |
| [614](614-all-level-sparse.md) | All levels and the remaining restriction / 全部水平及尚存的限制 |

[Exact finite check](../checks/audit_basin_sizes.py) · [Recorded output](../results/basin-sizes-audit.txt) · The analytic proofs await independent review.\
[有限精确核对](../checks/audit_basin_sizes.py) · [输出](../results/basin-sizes-audit.txt) · 解析证明草稿待独立复核。
