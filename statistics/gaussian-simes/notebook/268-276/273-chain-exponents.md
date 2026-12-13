# 273　用同时达到各自门槛的指数控制带符号系数

2026-12-13。证明草稿，待独立复核。沿用 [272](272-sparse-windows.md) 的条件与记号。设 $T$ 含 $2\le k<K$ 个不同位置，$\mathcal L=\log(1/\alpha)$，
$$
 t_i=\alpha w_i=\alpha^{x_i},\qquad 1\le x_i\le U=1+L .
$$
定义
$$
 \mathcal J_T(x)=\sup_{v_i\ge0}
 \left\{2\sum_{i\in T}v_i\sqrt{x_i}
 -\sum_{i\in T}v_i^2-2\sum_{\{i,j\}\subseteq T}r_{ij}v_iv_j\right\},
 \qquad r_{ij}=|\rho_{ij}|.
$$
全体绝对相关构成的矩阵未必半正定。本篇只对非负系数作倾斜。最大值可在 $0\le v_i\le\sqrt{x_i}$ 取得，故 $\mathcal J_T$ 连续，且 $\max x_i\le\mathcal J_T\le\sum_i x_i$。对每个 $x_i$ 都不减且为 1-Lipschitz。固定其他系数时先对 $v_i$ 极大化，相关项给出 $(\sqrt{x_i}-\sum_{j\ne i}r_{ij}v_j)_+^2$，其斜率在 $[0,1]$，再取上确界即可。

## 1　主估计

一致有
$$
 \left|\mathbb E B_T\right|\le\alpha^{\mathcal J_T(x)-o(1)},\qquad
 \Pr(\forall i\in T:\ p_i\le t_i)\le\alpha^{\mathcal J_T(x)-o(1)} . \tag{1}
$$
第二式在各符号支上直接以 $\sqrt{2\mathcal L}v_i$ 为参数，对相应带符号坐标作指数倾斜。因实际带符号相关不超过绝对相关，逆似然的上界正给出所需指数。用到一致分位数近似 $G^{-1}(\alpha^u)/\sqrt{2\mathcal L}=\sqrt u+o(1)$，$1\le u\le U$。

第一式需要在积分中保留抵消。记 $C(q)$ 为 $p_i\le q_i$ 全成立的概率，$D_i=q_i\partial_{q_i}$，$0<q_i\le\alpha$。在 $|\nu|\le k$ 时，
$$
 \left|\prod_i D_i^{\nu_i} C(q)\right|
 \le \alpha^{\mathcal J_T(x)-o(1)}
       \prod_{i\in T}\max(1,q_i/t_i). \tag{2}
$$
确实，按 [270 第 2 节](270-weak-coefficients.md) 对 $p_i=q_i y_i$ 的矩形积分求导。这次直接对实际 p 值密度求导，保留正态密度本身。因 $\lambda_{\min}(R_T)\ge\kappa$，对数导数展开后只需在各符号矩形上积分 $(1+\|Z_T\|)^{C_K}$ 乘原正态密度。这里用到了 $G/(2\phi)$ 及其导数在 $[1,\infty)$ 有界。交换求导与积分可先限制在任一正 $q$ 的紧邻域。密度比乘多项式由 $C\prod_i p_i^{-1+1/(2k)}$ 控制，因为最大特征值至多 $k$，其余高斯衰减可吸收多项式。

将矩形放宽到门槛 $\alpha^{x'_i}=\max(q_i,t_i)$。在每个符号支上按 $x'$ 选倾斜，平移后多项式的期望至多是 $\mathcal L$ 的固定次幂。由第二式的证明可用 $\alpha^{\mathcal J_T(x')-o(1)}$。最后由逐变量 Lipschitz 性得到 (2)。

现在像 270 一样对链上每个质量 $s_i$ 各求一次导数。每个 $q_i$ 是最先包含 $i$ 的集合的质量和。普通偏导产生的负幂合计至多 $\prod_i q_i^{-1}$。在 $s_i\le t_i$ 时，
$$
 \prod_i \max(1,q_i/t_i)\,q_i^{-1}
 =\prod_i\frac1{\min(t_i,q_i)}
 \le\prod_i s_i^{-1}.
$$
为处理零端点，在 $s_i\in[t_i\alpha^{N},t_i]$ 的盒上积分，取 $N=k(1+L)+2$。代价至多 $(N\mathcal L)^k$。混合导数积分恢复顶角值和其余各角的带符号和。每个其余角至少一项质量为 $t_i\alpha^N$。将这一项改为 0 后 $B_T$ 恒为零（几乎处处）。改动只会使有限个集合门槛移动至多 $t_i\alpha^N$，按边际均匀性，期望变化至多 $C_K\alpha^N$。因 $N>\mathcal J_T$，得第一式。这里并没有估计 $\mathbb E|B_T|$。

## 2　固定一条强边

若 $x_i\ge x_j$，双项最优值为
$$
 J_{ij}=x_i+\frac{(\sqrt{x_j}-r_{ij}\sqrt{x_i})_+^2}{1-r_{ij}^2}.
$$
由 [225 第 1 节](../225-triangle-cost.md) 的单对下界，在 $r_{ij}\ge\delta$ 时有
$$
 P_{ij}=\alpha(w_i+w_j)-F_{ij}\ge\alpha^{J_{ij}+o(1)} . \tag{3}
$$
这里分位数上限可以改为 $2\sqrt{1+L}\,a$，因 $r_{ij}\le1-\kappa$，单对证明中 $b/r-z_{\ell(t_i+t_j)}$ 仍至少为常数倍 $a$，$3/4\le\ell\le1$。截到 $b/r$ 的导数积分仍可取长 $c_L/a$ 的区间。故 (3) 对固定 $\delta,\kappa,L$ 一致。

此外 $J_{ij}\le x_i+\lambda(r_{ij})x_j$，其中 $\lambda(r)=(1-r)/(1+r)$，因为 $x_i\ge x_j$。所以 $x_i+x_j-J_{ij}\ge2\delta/(1+\delta)>0$。与 270 式 (1) 的弱边估计合并，
$$
 D_2=\sum_{i<j}P_{ij}\ge c_L a^2\alpha^2 T_2 . \tag{4}
$$

## 3　图不连通时的求和

若 $T$ 内没有强边，仍可在该子阵上使用 270 式 (2)，因 $K\delta\le\epsilon/8$。对全部弱集 $3\le k<K$，期望的绝对值之和为 $o(D_2)$。

若 $T$ 含强边但诱导图不连通，先在其中一个分量固定强边 $ij$，其余每个分量选一个根，集合为 $W$，$l=|W|\ge1$。仅在 $ij$ 上使用双项最优系数，在每个根上使用 $\sqrt{x_r}$，其他位置系数为零。任意两个不同分量间的相关小于 $\delta$，故
$$
 \mathcal J_T\ge J_{ij}+\sum_{r\in W}x_r- U K^2\delta.
$$
在 272 的选择中再令 $U K^2\delta\le1/2$。固定分量的树形以及根后，所有其余下标可沿强边依次选出，每步至多 $H_0/\delta^2$ 种。因每个根按位置求和有 $\sum_i\alpha^{x_i}=\alpha$，由 (1)、(3) 得这部分期望的绝对值之和至多 $D_2\alpha^{1/2-o(1)}$。全部隐藏常数只依赖预先固定的参数。

剩下的连通情形中，三项同时过各自门槛的成本有可能与单对完全同阶。[274](274-hub-correction.md) 给出须保留的项及其系数。
