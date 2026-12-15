[English](README.md)　|　**中文**

# 607–614 · 一个相关分块与独立检验

[中文定理与证明](614-all-level-sparse.md) · [复算](../../REPRODUCE.zh-CN.md) · [课题](../../README.zh-CN.md)

$$
 V_k=\frac{1}{k^2}\sum_{i<j\le k} r_{ij}^2\sqrt{1-r_{ij}^2}.
$$
**全部显著性水平。** 前 $k$ 项的相关阵为 $R_k$，其余项彼此独立且独立于前 $k$ 项。定义 $r_{ij}=|(R_k)_{ij}|$ 和上式的 $V_k$。对每个 $\mu>0$，草稿给出一个常数 $\kappa(\mu)>0$。若 $m\ge16$、$V_k\ge\mu$ 且 $k\le\kappa(\mu)\sqrt m$，则双侧高斯 Simes 拒绝概率在所有 $0<\alpha<1$ 上都严格小于 $\alpha$。同一个常数适用于所有水平，其具体数值未知。

特别地，对任意固定的有限高斯分块，加入足够多的独立检验后，全部水平的不等式都成立。[此前的归约](../603-606/README.zh-CN.md)允许 $\sqrt m$ 前的常数任意大，本篇要求该常数充分小且依赖分块。一般猜想仍未解决。

| 编号 | 内容 |
| --- | --- |
| [607](607-two-retained.md) · [608](608-secondary-mass.md) | 归一化超额的两条上界 |
| [609](609-basin-sizes.md) · [610](610-sparse-error.md) | 随机质量与无需 $V_k$ 下界的一致误差估计 |
| [611](611-sparse-gain.md) | 接近 1 时两项较大质量带来的严格增益 |
| [612](612-random-pair-moments.md) · [613](613-moving-band.md) | 矩估计与多对同时增益 |
| [614](614-all-level-sparse.md) | 全部水平及尚存的限制 |

[有限精确核对](../checks/audit_basin_sizes.py) · [输出](../results/basin-sizes-audit.txt) · 解析证明草稿待独立复核。
