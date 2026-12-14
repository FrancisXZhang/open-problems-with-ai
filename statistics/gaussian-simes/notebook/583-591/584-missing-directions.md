# 584　若中心投影处处没有增益，相关项至少有多少

2026-12-14。解析证明草稿，待独立复核。用 [583](583-projection-equality.md) 的 $H_i,L_i,J_i$。假设 $m$ 项等权，合并相同 p 值得 $g$ 条不同直线，重数 $n_i\ge1$，$w_i=n_i/m$。令 $d$ 为相关阵的秩，$H=m-d$ 为零空间维数。假设至少有一对不同直线不正交。

## 1　必要条件

设每条直线都满足 $J_i=0$。以不同直线为顶点，把不正交的不同直线相连。记 $N(i)$ 为邻点集，$\Delta$ 为最大度，$x$ 为最大的非对角绝对相关。则
$$
 \Delta\le g-d,\qquad
 2H-1\ \ge\ mG(\kappa z_{1/m}),\qquad
 \kappa=\sqrt{(\sqrt5-1)/2}. \tag{1}
$$
第一式来自 [583 式 (4)](583-projection-equality.md)，每个顶点至少有 $d-1$ 个正交方向。为证第二式，取 $|\rho_{ij}|=x$，在 [583 式 (5)](583-projection-equality.md) 的点 $y=v_{ij}$ 得
$$
 w(S)\ge G(\kappa z_{w_j})\ge G(\kappa z_{1/m}).
$$
由 (6)，$S$ 只能含有 $N(i)\cup N(j)$ 中除 $i$ 外的顶点，至多 $2\Delta-1$ 个。总重数至多
$$
 2\Delta-1+(m-g)\le 2(g-d)-1+(m-g)\le 2H-1 .
$$
故 (1) 成立。若未合并前就没有重复项，直接得到 $2\Delta-1\ge mG(\kappa z_{1/m})$，即使秩很低也适用。

还能按实测相关细化。对任一有向边 $i\to j$ 必须存在 $k\in N(j)\setminus(\{i\}\cup N(i))$，令 $b=|\rho_{jk}|$，则
$$
 b\le1-\rho_{ij}^2,\qquad
 \sum_{\substack{l\ne i\\|\rho_{jl}-\rho_{ij}\rho_{il}|\ge b}}w_l
 \ \ge\ G\left(\frac{b}{s_{ij}}z_{w_j}\right). \tag{2}
$$
这是 (5)、(6) 的直接合并，允许不等权。特别地，每条边的两端分别还有另一个邻点，且它与原边另一端正交。非孤立顶点的度至少为 2。仅有三角形而没有外部邻点的分量不可能出现。

## 2　不含分位数的下界

记 $a=1-\kappa^2=(3-\sqrt5)/2$。令 $b=z_{1/m}$，写 $g_0(t)=2\phi(t)$，其中 $\phi$ 为标准正态密度。对 $m\ge3$，
$$
 mG(\kappa b)\ge m^a\left(\frac{g_0(0)b}{1+b^2}\right)^a
 \ \ge\ \frac{c\,m^a}{(1+\log m)^{a/2}} \tag{3}
$$
其中 $c>0$ 是绝对常数。事实上在 $t>0$ 有 $g_0(t)/G(t)\ge t$，在 $[\kappa b,b]$ 上积分得 $G(\kappa b)/G(b)\ge e^{a b^2/2}$。分部积分给出 $G(b)\ge g_0(b)b/(1+b^2)$，结合 $G(b)=1/m$ 得第一式。再由 $z_{1/3}\le b\le\sqrt{2\log m}$ 即得第二式。

因此，若一列非独立组的模型满足 $H=o(m^a/(\log m)^{a/2})$，则在每个充分大的模型中至少有一项 $J_i>0$。这是逐表结论。没有给出 $J_i$ 对这些表一致的正下界，不能据此直接选取一段对所有 $m$ 通用的显著性水平。

## 3　一个可计算的几何判据

若 (2) 对某条边没有可选的 $k$，则沿 $v_{ij}$ 已有 $H_i(v_{ij})>L_i(v_{ij})$。具体地，若在该点相等，直接把 [583 第 2、3 节](583-projection-equality.md) 的论证限于这一个点就得到 (2)。故无需遍历整个正交补便能定位严格方向。

[下一篇](585-projection-alternative.md) 继续考察 $\Delta\le2$ 的边界。上面的限制针对投影等号情形。若未知 $\sum_i(1-w_i-P_i)$ 的下界，单独一个正增益尚不能决定原不等式。
