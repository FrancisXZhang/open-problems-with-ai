# 765　小表接近奇异时，按全表排序选择求导对象

2026-12-15。解析证明草稿，待独立复核。继续 [764](764-star-comparison.md)。取 $0<\kappa<1/2$，所有旧项变号使 $0\le r_i\le1-\kappa$。先设全表 $\sum r_i^2<1$，最后用连续性。对固定 $k\ge2$，按系数从大到小将全表旧标签排序，并列固定次序。记
$$
 B_k=\{\text{前 }\lceil 4k/\kappa\rceil\text{ 个标签，不足则全取}\},\qquad
 P_k=\sum_{i\notin B_k} r_i^2.
$$
取任意 $k$ 元集 $K$。把其外部独立项按 [758 第 2 节](../744-761/758-star-logarithms.md) 消去后，表中只留 $K$ 和中心。随机质量不参与排序。写
$$
 d_K^2=1-\sum_{i\in K}r_i^2,\qquad J=K\setminus B_k,\quad m=|J|.
$$
只需处理
$$
 0<d_K^2<\kappa/4 . \tag{1}
$$
其余集可用 764，取 $d_0=\sqrt{\kappa/4}$。

## 1　排序的两个推论

在 $K$ 中有两个不同标签 $a_1,a_2\in B_k$ 满足
$$
 r_{a_l}^2\ge\kappa/(2k),\quad l=1,2 . \tag{2}
$$
事实上去掉最大的一个，剩余平方和大于 $1-\kappa/4-(1-\kappa)^2\ge\kappa/2$。且全表达到此单项门槛的至多 $2k/\kappa$ 个。

此外，有
$$
 \sum_{i\in J}r_i^2\le d_K^2,\qquad P_k\le 2d_K^2. \tag{3}
$$
若 $J$ 非空，在 $B_k$ 内至少有 $k$ 个标签不在 $K$ 中，系数均不小于 $J$ 内的最大系数。它们的平方和至多是 $d_K^2$，而 $|J|\le k$。这证明第一式。再加 $B_k$ 外不属于 $K$ 的项即得第二式。$J$ 为空时结论直接成立。

## 2　只对小系数用 Taylor 公式

用 $I^\Delta$ 表示 [756 第 2 节](../744-761/756-pivotal-bands.md) 中关于全部 $k+1$ 个 p 值的差分，$p_u(x,y)$ 为相关取 $u$ 时的联合密度。任何小表的 $C_K$ 都有表示
$$
 C_K=\int I^\Delta\sum_{I\subseteq K}(-1)^{k-|I|}p_{r^I}\,dx\,dy . \tag{4}
$$
因为密度的交错和对每个单坐标积分都为零。对中心积分只留独立边际，对某个旧项积分则结果不含该相关，可配对抵消。

在 (4) 内可以先按任意仅依赖绝对值的固定事件分区。对每一区域分别选择 $J'\subseteq J$，记 $m'=|J'|$。把 $K\setminus J'$ 的开关直接展开，对 $J'$ 的开关用各参数的二阶 Taylor 积分余项。每张表在每个区域上仍对单个相关取反不变，因为同时反转相应的 $x_i$。故该区域的贡献绝对值至多
$$
 2^k \left(\prod_{i\in J'} r_i^2\right)
 \sup_u\left|\int_{\rm 区域} I^\Delta D_{J'}p_u\,dx\,dy\right|, \tag{5}
$$
$D_{J'}=\prod_{i\in J'}\partial_{u_i}^2$，$i\in J'$ 取 $0\le u_i\le r_i$，其余 $u_i$ 为 0 或 $r_i$。$J'$ 为空时取恒等算子。所有微分只在 $d_K>0$ 时做。无论选择哪条路径，
$$
 d^2=1-\sum_{i\in K}u_i^2\ge d_K^2,\qquad
 \sum_{i\in J'}u_i^2/d^2\le1 . \tag{6}
$$

## 3　精确记录噪声的负幂

写 $v=y-u\cdot x$，
$P_{J'}(x)=\prod_{i\in K}\phi(x_i)\prod_{i\in J'}(1+x_i^2)$。则
$$
 |D_{J'}p_u|\le C^k m'!\,d^{-2m'} P_{J'}(x)d^{-1} e^{-v^2/(4d^2)} . \tag{7}
$$
为便于后面分部积分，若 $m'\ge1$ 还定义
$$
 G_{J'}=\left(\prod_{i\in J'}\partial_{x_i}^2\right)
                 \partial_y^{2m'-2}p_u .
$$
由 [755 第 2 节](../744-761/755-star-density.md) 有 $\partial_y^2 G_{J'}=D_{J'}p_u$，并有
$$
 |G_{J'}|\le C^k m'!\,d^{-2m'+2} P_{J'}(x)d^{-1} e^{-v^2/(4d^2)} . \tag{8}
$$

证明。对 $m'\ge1$，用 [762 第 1 节](762-star-noise.md) 的正态导数上界，把其中的 $k$ 换成 $m'$。将每个落在残差密度上的额外空间导数产生的 $1/d$ 和 $|u_i|$ 配对，额外因子的和至多
$$
 \prod_{i\in J'}(1+\sqrt{m'} |u_i|/d)^2\le e^{2m'}
$$
由 (6)。初始 $2m'$ 或 $2m'-2$ 次 $y$ 导数产生相应的 $d$ 负幂和至多 $(m')^{m'}\le e^{m'}m'!$。密度自带一个 $1/d$。这就证明 (7)、(8)。$m'=0$ 时 (7) 是原密度的直接界。
