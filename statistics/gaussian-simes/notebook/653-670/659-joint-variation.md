# 659　多个实际 p 值的单侧联合二阶展开

2026-12-14。解析证明草稿，待独立复核。沿用 [658](658-last-prefix.md) 的模型，以及 $a_i=m(P_i)$、$N_i=N_{P_i}$、$\ell_{ij}$、$\lambda(s)=1/(\sqrt{2\pi}s^{3/2})$。全部二阶系数都在新增以前的模型上计算。

## 1　公式

给定一对指标 $i,j$，在原路径通过事件 $D$ 上写 $a=a_i\wedge a_j,\ b=a_i\vee a_j$。令
$$
 \begin{aligned}
 D_{ij}&=\mathbb E\left[\mathbf1_D\int_a^b\lambda(s)
               \int_{b-s}^{y-s}\lambda(v) k_c(y-s-v)\,dv\,ds\right],\\
 L_{ij}&=\mathbb E\left[\mathbf1_D\int_a^b\lambda(s)
           \left(\frac1c-\frac c{y-s}\right) k_c(y-s)\,ds\right].
 \end{aligned}
$$
空区间贡献为零，端点按极限或零测集处理。$D_{ij}$ 由 [657](657-two-margins.md) 有限。$L_{ij}$ 绝对收敛，因为括号与 $k_c$ 的乘积有界，且由 [644 式 (3)](../636-649/644-insertion-mass.md)，$\mathbb E[\mathbf1_D a_i^{-1/2}]<\infty$。

定义实对称矩阵
$$
 \boxed{\quad
 M_{ij}=Q''(c)+2Q'(c)/c-H(N_i+N_j)
              +2\ell_{ij}+D_{ij}-L_{ij}.
 \quad} \tag{1}
$$
对固定有限个实际试探项，有
$$
 Q_{\boldsymbol h}(c)=Q(c)-\sum_i h_i J(x_i)
      +\frac12\sum_{i,j}h_i h_j M_{ij}+o(h^2),
 \qquad h_i\ge0,\quad h=\sum_i h_i\downarrow0 . \tag{2}
$$
特别地，$i=j$ 时退化为 [656 式 (1)](656-curvature-jumps.md)。这一定义允许 $P_i=P_j$，此时两项的系数和合并它们以后相符。

## 2　给定前一段新增质量

在 [658 式 (1)](658-last-prefix.md) 中，先固定数据、原通过路径和 $s\in(0,y)$。只需考虑 $I_s$ 及其补集都非空的情形。对每个后续项 $j\notin I_s$，门槛差为 $a_j-s>0$。记这些差的最小值为 $d>0$。写 $z=y-s$、$u=\sum_{j\notin I_s} h_j$。则在此固定条件下
$$
 \begin{aligned}
 G_{\boldsymbol h}(s)-k_c(z)
 = \sum_{j\notin I_s} h_j
 \left[\left(\frac1c-\frac c z\right)k_c(z)
    -\int_{a_j-s}^{z}\lambda(v)k_c(z-v)\,dv\right]+o(h).
 \end{aligned} \tag{3}
$$

先不限制后续前缀。后续总量的高度为 $u$，由 [646 第 3 节](../636-649/646-density-moment.md) 的卷积，所得值是
$$
 (1+u/c) e^{H^2/2} z^{-3/2} e^{-(c+u)^2/(2z)}.
$$
此处总归一因子 $e^{H^2/2}$ 固定。对 $u$ 的零点导数就是 (3) 方括号内第一项，且在 $u\in[0,1], z\in(0,1]$ 上导数一致有界。

再减去后续有前缀失败的贡献。若有失败，至少一项 $v_j\ge d/n$。任意两项同时超过该常数的概率为 $O_d(h^2)$，由独立性及反射上尾得到。故在一阶精度内可以分别限制 $v_j\ge d/n$ 后对 $j$ 求和。在这一项中，$h_j=0$ 时贡献为零，否则将积分除以 $h_j$，密度变成 $\lambda(v)e^{-h_j^2/(2v)}$，在 $v\ge d/n$ 上可积支配。其余后续质量依概率趋于零。除 $v=a_j-s$ 外，判定趋于单独这一项造成失败的条件 $v\ge a_j-s$。因为包含它的最早后续前缀具有相应的最小门槛。权重趋于 $k_c(z-v)$。故这部分得到 (3) 方括号内第二项，完成逐点展开。

## 3　去掉给定条件

对 (3) 左端除以 $h$，有与路径和 $s$ 无关的常数 $C$ 使其绝对值至多为
$$
 C(1+d^{-1/2}).
$$
第一项来自有界导数，第二项来自失败要求后续总质量至少为 $d$，而高度 $u$ 的时间超过 $d$ 的概率至多为 $u/\sqrt d$。若没有后续项，差为零。

将此式乘 $h_{I_s}\lambda(s)e^{-h_{I_s}^2/(2s)}/h$。所得上界在 $D$ 上对 $ds$ 和原数据及路径联合可积。事实上对每个非空 $I_s$，$s\ge\min_i a_i$，不带 $d$ 的部分可积。带 $d$ 的部分，选取一个 $i\in I_s$ 和门槛差达到 $d$ 的 $j\notin I_s$，则 $a_i\le s<a_j$，$d=a_j-s$。对全部有序对求和放大，由 [657 式 (2)](657-two-margins.md) 及该篇第 3 节可积。

由支配收敛，在 [658 式 (1)](658-last-prefix.md) 的差 $B_{\boldsymbol h}-B^0_{\boldsymbol h}$ 中可以使用 (3) 并去掉 $e^{-h_{I_s}^2/(2s)}$，总误差为 $o(h^2)$。具体地，将误差除以 $h^2$，由 (3) 的逐点余项及 $h_{I_s}/h\le1$ 知逐点趋零，主项的上界也为上述可积函数的常数倍。对每一无序对 $i,j$，正好在 $\min(a_i,a_j)\le s<\max(a_i,a_j)$ 时有一项位于 $I_s$ 内且另一项在外。于是
$$
 B_{\boldsymbol h}-B^0_{\boldsymbol h}
       =\sum_{i<j}h_i h_j(L_{ij}-D_{ij})+o(h^2).
$$
代入 [658 式 (1)、(3)](658-last-prefix.md)，展开 $(1+h/c)Q(c+h)$ 以及 $e^{Hh+h^2/2}$，用 [650 式 (1)](../650-652/650-one-point-increment.md) 即得 (1)、(2)。式 (1) 的 $D_{ij}-L_{ij}$ 对每个无序对只计了一次，因为 (2) 的有序求和外有因子 $1/2$。
