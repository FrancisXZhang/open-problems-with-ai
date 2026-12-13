# 84　合并一整组后，它作为门槛的总贡献改变量

2026-12-13。证明草稿。接 [79](79-boundary-shares.md)、[80](80-incoming.md)、[81](81-boundary-cancellation.md)。以下估计在所有 $0<\alpha<1$、所有正权重下使用同一常数，维数 $m$ 固定。与 81 的末端条带估计相互独立。

## 1　命题

设 $Z_i=u_i^\top Y$，$Y$ 为标准高斯向量，各 $u_i$ 为单位向量。不失一般性，先合并完全相同或反号的方向。写 $R_{ij}=u_i^\top u_j$，$\sigma_{ij}=\sqrt{1-R_{ij}^2}$，$t_i$ 为正质量，和为 $\alpha<1$。记
$$
T_{ij}=t_i R_{ij} B_{ij},\qquad
C_j=\sum_{i\ne j}T_{ij},\qquad D_i=\sum_{j\ne i}T_{ij}=t_i-EH_i ,
$$
其中 $H_i$ 为拒绝份额，$B_{ij}$ 由 80 式 (1) 给出。

取非空组 $S$，下标 $e\in S$。将整组用 $e$ 代替，质量相加，其他方向不变。在合并模型中记代表作为门槛时的总贡献为 $\widetilde C_e$，仅剩一个方向时取零。若
$$
\max_{i\in S}\sigma_{ie}\le\eta,\qquad
\min_{i\in S,\ j\notin S}\sigma_{ij}\ge\kappa>0 ,
$$
其中空补集时取 $\kappa=1$，则
$$
\boxed{
\left|\sum_{j\in S} C_j-\widetilde C_e\right|\le C_m\,\frac{\eta}{\kappa}.
}\tag{1}
$$
$C_m$ 只依赖 $m$。不要求 $\eta$ 和 $1-\alpha$ 满足任何先后关系。单个 $C_j$ 不满足向其合并权重比例连续分摊的结论，见 80。

## 2　几乎平行的有序对自身代价小

有一致界
$$
|T_{ij}|\le C 2^m\,|R_{ij}|\,\sigma_{ij} .\tag{2}
$$
证明。沿用 80 式 (1) 中的 $U,W$。在 $W=w$ 上，核只在 $p=G(|Z_i|)<w$ 时非零。此时
$$
t_i[A_U(|Z_i|)-A_w(|Z_i|)]
=t_i p\left(\frac1{\max(p,U)}-\frac1w\right)
\le p\,\frac{w-p}{w}
$$
因为 $U\ge t_i$。$p/\phi(Z_i)\le\sqrt{2\pi}$，又 $w-p\le g(z_w)(|Z_i|-z_w)_+$。$\phi(z_w)g(z_w)/w$ 在 $0<w\le1$ 有绝对上界，由正态风险率界可见。给定 $Z_j=z_w$，$Z_i$ 的条件均值绝对值不超过 $z_w$，故
$$
E[(|Z_i|-z_w)_+\mid Z_j=z_w]\le \sigma_{ij} E|N|
$$
其中 $N$ 为标准正态。至多 $2^m$ 个 $w$，相加得 (2)。在组内选取与 $e$ 同向的代表向量，不改变各 $T_{ij}$。此时 $\|u_i-u_e\|\le\sqrt2\eta$，且 $\sigma_{ij}\le2\sqrt2\eta$ 对组内各对成立。因此所有 $i,j\in S$ 的项都可按 $O_m(\eta)$ 计。

## 3　在另一组的门槛上改变一个方向

对固定 $j\notin S$ 和 $k\in S$，以 $u_e$ 替代 $u_k$，同时在相同的 $Y$ 上计算。对任意实数 $y$ 和任意一个门槛 $z$，有
$$
\phi(y)\,P\left(\mathbf1_{\{u_k^\top Y\ge z\}}\ne
\mathbf1_{\{u_e^\top Y\ge z\}}\mid Z_j=y\right)
\le C\eta/\kappa. \tag{3}
$$
若 $\sqrt2\eta\ge\kappa/2$，取足够大常数即可。否则在给定 $Z_j=y$ 的正交残差空间中，连接两个向量 $u(v)=u_k+v(u_e-u_k)$，$0\le v\le1$。令 $X_v=u(v)^\top Y,\ L=(u_e-u_k)^\top Y$。条件标准差 $\sigma_v$ 至少 $\kappa/2$，因为投影到 $u_j$ 的正交补后长度改变量至多 $\sqrt2\eta$。设条件均值为 $\mu_v$。再给定 $X_v=x$，由正交高斯回归，
$$
E[|L|\mid Z_j=y,X_v=x]\le C\eta(1+|y|+|x-\mu_v|/\sigma_v).
$$
这个量乘 $X_v$ 在给定 $Z_j=y$ 下的密度，一致不超过 $C\eta(1+|y|)/\kappa$。若端点跨过 $z$，则
$$
\lim_{\epsilon\downarrow0}\int_0^1
\frac{|L|}{2\epsilon}\mathbf1_{\{|X_v-z|<\epsilon\}}\,dv=1
$$
几乎必然成立，因为路径是仿射且端点无原子。对条件期望用 Fatou 不等式和上述密度界，再乘 $\phi(y)$，得到 (3)。此证明不要求给定 $Z_j$ 后两个端点有联合密度。

## 4　只用组外的有序对比较组内总量

对 $i,j\notin S,\ i\ne j$，在 80 式 (1) 中，$Z_j=y$ 和 $Z_i$ 本身不变。合并模型可先按原始下标计算，把 $S$ 的投影全部换成 $u_e^\top Y$。因为相同的 p 值在最大可达集合里只能整组取或整组不取，$U,W$ 与正式合并后相同。若组内任一 p 值相对所有原质量子集构成的网格都不改判定，则这两个门槛也不变。对每个 $w$ 在 $y=z_w$ 下用 (3)，将所有组内项和所有带符号的门槛求并集。因为
$$
\frac{t_i |A_U(|Z_i|)-A_w(|Z_i|)|}{\phi(Z_i)}
\mathbf1_{\{W=w\}}\le \sqrt{2\pi},
$$
式 (3) 中的 $\phi(y)$ 正好由 80 式 (1) 提供，故有
$$
|T_{ij}-\widetilde T_{ij}|\le C_m\eta/\kappa .\tag{4}
$$
对不再出现的 $w$ 可以用零项补齐原网格。

对每个 $i\notin S$，另有 $|D_i-\widetilde D_i|\le C_m\eta$。事实上若所有组内成员相对于原网格的判定不变，则复制模型的最大成功集逐项不变，组外份额也不变。未条件化的任意一个门槛改变概率至多 $C\eta$，由给定二维投影半径后的旋转弧长界，或直接对上节的无条件版本积分得到。份额至多 1，取并集即可。

最后用每行的精确求和，
$$
\sum_{j\in S}T_{ij}-\widetilde T_{ie}
=D_i-\widetilde D_i-\sum_{j\notin S,\ j\ne i}(T_{ij}-\widetilde T_{ij}),
\qquad i\notin S .
$$
相加并用第 2 节控制全部组内对，即得 (1)。对于 $S$ 等于全集的情况，第 2 节直接给出结论。

**用途和限制。** 81 给出高水平下整组绝对值的上界，这里得到所有水平下整组与合并代表之间的比较。误差可与合并后的余量比较，但当合并模型恰好独立时没有正余量可直接利用。两项界都依赖 $m$，不决定符号。

## 5　有限样本交叉检查

[check_coarsened.py](../checks/check_coarsened.py) 对三项平面模型，用 80 的积分求前两项作为门槛的总贡献，另用独立编写的二元联合概率积分求合并代表的贡献。水平取 $0.05,0.5,0.998$，共 36 个配置。[输出](../results/coarsened-checks.txt)中的归一化差值只反映这些浮点配置，不提供通用常数，也不证明 (1)。
