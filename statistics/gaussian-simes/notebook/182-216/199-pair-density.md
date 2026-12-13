# 199　小水平下仅用相关矩阵条目的质量分布给出一个严格判据

2026-12-13。证明草稿，未独立核验。依赖 [198 第 2 节](198-free-outliers.md)。这里不要求事先给定低维子空间、秩上界或方向分组。后续 [204](204-pair-bound.md) 通过另一条论证将下端点改到 $1/2$，仍要求所用区间严格高于该端点。

## 1　命题

独立按权重 $w_i$ 抽取两个下标 $I,J$，总权重为 1，允许抽到同一项。记 $R_{ij}=\langle u_i,u_j\rangle$。固定
$$
3/4<r_0<r_1<1,\qquad p>0 .
$$
则存在只依赖这三个数的 $\alpha_0>0$，当
$$
P\{r_0\le |R_{IJ}|\le r_1\}\ge p
$$
时，任意 $0<\alpha<\alpha_0$ 都有 $F(\alpha)<\alpha$。等权下左边正是相关矩阵满足条件的条目数除以 $m^2$，上下三角均计。允许其余条目任意，允许奇异相关矩阵。

因而若沿 $\alpha\downarrow0$ 反复出现 $F\ge\alpha$，每个固定闭子区间 $[r_0,r_1]\subset(3/4,1)$ 上的绝对相关质量都必须趋零。该结论允许大量相关系数趋近 1，也不限制落在 $[0,3/4]$ 的质量。数值 $3/4$ 仅是这一判据的界限。

## 2　先投影，保留许多内积

选取
$$
\frac{1-r_0}{r_0}<\lambda<\frac13 .
$$
这是使用 $r_0>3/4$ 的位置。对 $r_0\le r\le r_1$，
$$
r+\sqrt{\lambda r(1-r)}>1.
$$
在这个紧区间上令其超过 1 的最小值为 $4\tau>0$。可取固定 $\epsilon>0$ 充分小，使 $r_0\le r\le r_1$ 且 $|r-r'|\le\epsilon$ 时，$0<r'<1$ 且
$$
r+\sqrt\lambda\left(\sqrt{r'(1-r')}-\frac{\epsilon}{\sqrt{r'(1-r')}}\right)\ge 1+3\tau. \tag{1}
$$

令 $M=\sum_i w_i u_i u_i^\top$，则 $\operatorname{tr} M=1$。取整数 $d$ 使 $1/((d+1)\epsilon^2)\le p/2$。用 $P$ 表示 $M$ 最大 $d$ 个特征值所对应的子空间的正交投影，若空间维数较小则用恒等算子。由独立抽取，
$$
\mathbb E|R_{IJ}-\langle Pu_I,Pu_J\rangle|^2
=\operatorname{tr}(((I_{\rm op}-P)M)^2)
=\sum_{\ell>d}\lambda_\ell(M)^2
\le1/(d+1),
$$
因为第 $d+1$ 个特征值至多为 $1/(d+1)$。故至少 $p/2$ 的有序对满足原相关限制且内积改变至多 $\epsilon$。按两项投影长度的大小排列，由交换对称性，至少 $p/4$ 的有序对还满足 $\|Pu_j\|\ge\|Pu_i\|$。

## 3　同一参考项的辅助方向可以归到有限多个球内

对上一节保留的有序对 $(i,j)$，固定 $u_i$，给 $u_j$ 调号为 $v$ 使 $r=\langle u_i,v\rangle=|R_{ij}|$。记 $r'=\langle Pu_i,Pv\rangle$，$h=\|Pv\|$。则 $|r-r'|\le\epsilon$，且 $r'\le\|Pu_i\|h\le h^2$。设
$$
f_{ij}=\frac{Pv-r'u_i}{\sqrt{h^2-(r')^2}} .
$$
分母至少为 $\sqrt{r'(1-r')}>0$。这是 $u_i^\perp$ 内的单位向量，且
$$
\langle v,f_{ij}\rangle
=\sqrt{h^2-(r')^2}+\frac{r'(r'-r)}{\sqrt{h^2-(r')^2}}
\ge\sqrt{r'(1-r')}-\frac{\epsilon}{\sqrt{r'(1-r')}}.
$$
由 (1)，$\langle v,u_i+\sqrt\lambda f_{ij}\rangle\ge1+3\tau$。

固定 $i$ 后，全部 $f_{ij}$ 都在 $(I_{\rm op}-u_i u_i^\top)\operatorname{ran} P$ 内，维数至多为 $d$。其单位球面可用至多 $N=(1+2/\xi)^d$ 个欧氏距离半径 $\xi=\min(1,\tau/\sqrt\lambda)$ 的球覆盖，球心均为单位向量。取极大 $\xi$ 分离集，半径 $\xi/2$ 的开球互不相交并包含于半径 $1+\xi/2$ 的球，比较体积即可。

令 $b_i$ 为第 $i$ 行保留的伙伴权重和。因 $\sum_i w_i b_i\ge p/4$ 且 $b_i\le1$，满足 $b_i\ge p/8$ 的行的总质量至少为 $p/8$。对每个满足 $b_i\ge p/8$ 的行任选一个容纳伙伴质量至少为 $p/(8N)$ 的球，取其球心为 $e_i$。用 $\sqrt\lambda\xi\le\tau$，该球中的每个伙伴满足
$$
|\langle u_j,u_i+\sqrt\lambda e_i\rangle|\ge1+2\tau .
$$
因此 [198 式 (2)](198-free-outliers.md) 成立，参数 $\lambda,2\tau,p/(8N),p/8$ 都只依赖 $r_0,r_1,p$。该篇给出结论。

注意不能由 $|R_{ij}|>3/4$ 的单个条目推出这里所用的一致严格余量。证明同时需要总质量下界和所选区间上端严格小于 1。
