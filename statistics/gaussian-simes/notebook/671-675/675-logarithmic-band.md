# 675　用单位方向附近的质量检验集中条件

2026-12-15。条件定理与解析例子，待独立复核。续 [674](674-concentration-obstruction.md)。固定单位向量 $u$，写
$$
 d_u(w)=\sqrt{1-\langle u,w\rangle^2},\qquad
 V_u(r)=\mu\{w:d_u(w)\le r\}.
$$
这一定义同时计入方向角度和 $w$ 自身未达到单位长度的部分。

## 1　一个允许负半次矩发散的排除条件

若存在 $C<\infty$ 使对所有充分小的 $r>0$，
$$
 \boxed{\qquad V_u(r)\le C\,\sqrt{\frac{r}{\log(e/r)}},\qquad} \tag{1}
$$
则对任意固定的 $D<\infty$，所选最小元中不能有内部范数支撑点 $x_n\to u$ 且
$$
 \|x_n-u\|\le D\sqrt{1-\|x_n\|^2}.
$$
特别地沿同一射线至多有有限个范数支撑长度。这里只需要 $u$ 满足 (1)，没有要求它附近每个单位方向都满足同一上界。

证明。写 $x=x_n$，$\tau=\sqrt{1-\|x\|^2}$，$\hat x=x/\|x\|$。则 $\|\hat x-u\|\le(D+1)\tau$。将 $w$ 扩充为单位向量 $(w,\sqrt{1-\|w\|^2})$，将 $u,\hat x$ 扩充末坐标零。$d_u(w)$ 是扩充后的 $w$ 到 $u$ 所张直线的距离。用投影差的算子范数至多为 $2\|\hat x-u\|$ 可得
$$
 d_u(w)\le d_{\hat x}(w)+2(D+1)\tau,\qquad
 1-\langle x,w\rangle^2=\tau^2+\|x\|^2 d_{\hat x}(w)^2 .
$$
于是对 $\|x\|\ge1/2$，
$$
 M(x)\le C_D\int (d_u(w)\vee\tau)^{-1/2}\,d\mu(w)
   = C_D\left(1+\tfrac12\int_\tau^1 V_u(r)r^{-3/2}\,dr\right).
$$
最后一步用水平集积分。由 (1)，积分至多为 $C'(1+\sqrt{\log(e/\tau)})$，与 [674 式 (1)](674-concentration-obstruction.md) 矛盾。沿射线时 $1-\|x\|\le\tau$，再用 [638](../636-649/638-radial-support.md) 即得有限性。

若 (1) 在一族单位方向上以同一常数和同一小半径起点成立，则在该族中选 $\hat x$ 直接计算上界，跳过与 $u$ 比较的步骤。由此只要 $\hat x_n$ 在该族中且有一个强收敛子列，就不可能同时有 $\|x_n\|\to1$ 的内部范数支撑点。

## 2　两组可直接计算的序列

取 $\tau_j=2^{-4j}$、$x_j=\sqrt{1-\tau_j^2}\,u$，$j\ge1$。第一组在 $x_j$ 放质量 $c_0\,2^{-2j}/\sqrt{j}$，其中 $c_0$ 为归一化常数。$d_u(x_j)=\tau_j$，故
$$
 V_u(\tau_n)\asymp 2^{-2n}/\sqrt n,\qquad
 \int d_u(w)^{-1/2}d\mu(w)=c_0\sum_{j\ge1}j^{-1/2}=\infty .
$$
在相邻半径之间用单调性即得 (1)。因此单独要求负半次矩有限的推论不能用于此例，本篇的条件却可以排除它。也可直接代入
$$
 1-\langle x_n,x_j\rangle^2
     =\tau_n^2+\tau_j^2-\tau_n^2\tau_j^2
     \in[\tau_n^2\vee\tau_j^2,2(\tau_n^2\vee\tau_j^2)]
$$
得到 $M(x_n)\asymp\sqrt n$，与 $\sqrt{\log(1/\tau_n)}$ 同阶。

第二组仍放在相同的位置，改用质量 $3\cdot 2^{-2j}$。这次 $M(x_n)\asymp n$，所以通过了 [674 式 (1)](674-concentration-obstruction.md) 这一项必要条件。这里的比较只检验该集中条件的分辨能力，不能推出第二组是最小元。这两组也没有给出违反 Simes 不等式的模型。
