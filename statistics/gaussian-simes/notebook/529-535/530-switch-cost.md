# 530　两个方向的入选状态不同时，最优性如何限制分界

2026-12-14。解析推导，待独立复核。沿用 [529](529-finite-extremizer.md) 的模型。以下 $d\ge2$，$\alpha\in[\alpha_0,\alpha_1]\subset(0,1)$。

## 1　条件拒绝概率

写 $Y=R\theta$，$\theta$ 在单位球面上服从均匀概率 $\sigma$，$R$ 独立，密度和尾函数分别为 $f_d,S_d$，其中 $f_d(r)$ 正比于 $r^{d-1}\exp(-r^2/2)$。写 $g=2\phi=-G'$，$z_p=G^{-1}(p)$。给定方向 $\theta$，一组检验 $A\ne\varnothing$ 能触发拒绝，当且仅当半径至少为 $z_{\alpha q_A}/c_A$，其中
$$
 q_A=\sum_{i\in A}w_i,\qquad
 c_A(\theta)=\min_{i\in A}|\langle u_i,\theta\rangle|.
$$
分母为零时门槛为无穷大。设
$$
 K_\alpha(q,c)=S_d(z_{\alpha q}/c),\qquad
 V(\theta)=\max_{A\ne\varnothing}K_\alpha(q_A,c_A(\theta)),\qquad
 F=\int V\,d\sigma .
$$
在 $qc=0$ 处置 $K_\alpha=0$。因为 $c\le1$ 且 $z_{\alpha q}\ge z_{\alpha_1}>0$，这是关于 $\alpha,q,c$ 的联合连续延拓。称达到 $V$ 的集合为入选集。

正参数处记 $z=z_{\alpha q},\,r=z/c$。直接求导得
$$
 K_q=\frac{\alpha f_d(r)}{c g(z)},\quad
 K_{qq}=K_q\frac{\alpha(r^2-z^2-(d-1))}{z g(z)},\quad
 K_c=\frac{r^2 f_d(r)}{z}.
$$
取 $L=\sup_{r>0}r^2 f_d(r)/z_{\alpha_1}$，它有限且严格正。各分支与 $V$ 关于球面测地距离均为 $L$-Lipschitz，因为 $c_A$ 是 1-Lipschitz。

## 2　从最优性得到分界附近的概率上界

先假定 $V(\theta)\ge v_0>0$ 对所有 $\theta$ 成立。[532](532-rank-reduction.md) 将验证这个条件。取 $B=S_d^{-1}(v_0)$。对每个入选集都有 $r\le B$，从而
$$
 q_A\ge q_0=G(B)/\alpha_1,\qquad c_A\ge c_0=z_{\alpha_1}/B .
$$
在 $\alpha\in[\alpha_0,\alpha_1],\ q\in[q_0/2,1],\ c\in[c_0,1]$ 上选取统一常数 $K_q\ge k>0$ 及 $K_{qq}\ge-C$，$C\ge1$。只需二阶导数的下界。

固定一个允许项数上限。取其中达到最大 $F$ 的表，并在所有这样的表中取项数最少者。去掉零权重和合并重合直线后，设还剩 $n\ge2$ 项。几乎处处各绝对投影互异。因为增大 $q$ 严格增加正分支的值，每个入选集必含全部绝对投影至少为其 $c_A$ 的项。因此它是降序排列的前若干项。不同前缀的门槛相等只可能发生在有限多个真超平面上，因为确定最小投影的两条直线不同。故入选集几乎处处唯一。

固定 $i\ne j$，将每个集合 $A$ 标记为 $s_A=\mathbf1_{i\in A}-\mathbf1_{j\in A}$。令 $E_+$ 是所有入选集的标记都等于 1 的点集，$E_-$ 类似地取标记 $-1$。二者是开集。记 $E=E_+\cup E_-$，$p=\sigma(E)$。**必有 $p>0$**。否则几乎处处有一个入选集同时含或同时不含 $i,j$。把 $j$ 的权重全部移给 $i$ 并删除 $j$，这些集合保留原质量，最小投影只能增大，违背项数最少。

将两项权重改为 $w_i+h,w_j-h$，所得条件概率记为 $V_h$。取 $0<h<h_0=\min(w_i,w_j,q_0/2)$。在 $E$ 上保持原入选集并用二阶导数下界，得到
$$
 V_h+V_{-h}-2V\ \ge\ -Ch^2.
$$
在 $E$ 外几乎处处可保持标记为零的入选集，故左边非负。

令 $\tau=k/(4L)$。对 $\theta\in E_+$ 且到 $E_+^c$ 的距离不超过 $\tau h$ 的点，取最近的补集点。那里有一个标记非正的入选集。回到 $\theta$，该分支距 $V(\theta)$ 至多 $2L\tau h$，且沿 $-h$ 一侧权重不减。沿 $+h$ 一侧，原入选集至少增益 $kh$。故上式左边至少 $kh/2$。$E_-$ 有对称结论。特别地，这个增益覆盖 $E$ 内到 $E^c$ 的距离至多 $\tau h$ 的全部点。

两个扰动的无条件拒绝概率都至多为 $F$。积分，代入 $t=\tau h$，得到
$$
 \boxed{\quad \sigma\{\theta\in E:\operatorname{dist}(\theta,E^c)\le t\}
   \le B_0 t\,p,\qquad B_0=\frac{8LC}{k^2},\quad 0<t<\tau h_0 .\quad}
$$
若补集为空，距离按正无穷计。此处 $h_0$ 可以任意小。下一步只用 $B_0$ 统一，见 [531](531-membership-count.md)。整个比较允许任意多个分支在分界上相交。
