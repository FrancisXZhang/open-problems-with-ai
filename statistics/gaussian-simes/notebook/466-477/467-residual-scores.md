# 467　其他组投影到正交补后的得分

2026-12-14。解析证明草稿，待独立复核。采用 [466](466-rare-union.md) 的记号。后面为区分当前组和其余组，在当前组中使用下标 $i$，其余组称为外部各组。

## 1　单项与最大值

对一批实数 $X_i$，记 $M=\sup_{x\ge0}G(x)^{-1}\sum_i w_i\mathbf1_{\{|X_i|\ge x\}}$。由层集积分，对于任何非负递增函数 $h$，
$\sum_i w_i h(|X_i|)\le M\mathbb E h(|N|)$，其中 $N$ 为一维标准高斯。$T$ 递增且凸，$T(|N|)$ 服从单位指数分布。于是
$$
 f_{\eta,z}(x)\le e^{T(z)+g_\eta(T(|x|)-T(z))},\qquad
 \sup_z\sum_i w_i f_{\eta,z}(X_i)\le C_\eta M,\qquad
 C_\eta=\frac{1+\eta}{1-\eta} .\tag{1}
$$
确实，第一式右边在 $T(|N|)\ge T(z)$ 和低于 $T(z)$ 两处的期望分别至多为 $1/(1-\eta)$ 和 $\eta/(1-\eta)$。若各 $X_i$ 为联合中心高斯且方差不超过 1，则 [306 式 (4)](../305-309/306-smoothed-maximal.md) 给出 $\Pr(M>u)\le e\sum_iw_i/u$。只需标准化非零变量，常零项可另配标准高斯作上界。

以下还用到
$$
 \mathbb E\sup_{s\le z\le A s} f_{\eta,z}(N)
 \le C_\eta+T(A s)\le C_A(C_\eta+s^2),\qquad s\ge1 .\tag{2}
$$
在 $T(|N|)\le T(A s)$ 上用 $e^{T(|N|)}$，以上用 $e^{T(A s)+\eta(T(|N|)-T(A s))}$。末步由 $x\le R(x)\le x+1/x$ 对 $x>0$ 成立，直接积分即可。

## 2　外部得分的下降

外部各组的向量参数分别为 $y_k$，每个组只用自己的参数。令
$$
 U_\eta((y_k))=\left(\sum_k S_{k,\eta}(y_k)^p\right)^{1/p},
 \qquad M_\eta=1+U_\eta ,\qquad p>1 .
$$
外部各组权重合计至多 1。无外部组时取 $U_\eta=0$。若各投影为中心高斯且方差不超过 1，则
$$
 \Pr(U_\eta>u)\le C_p C_\eta/u .\tag{3}
$$
先排除任一 $S_{k,\eta}>u$，用 (1) 和并集界。再对 $\sum_k\min(S_{k,\eta},u)^p$ 用 Markov 不等式，每项期望至多 $e C_\eta\beta_k p u^{p-1}/(p-1)$。不要求各组独立。

在任意直线 $y_k(v)=y_k(0)+v h_k$ 上，$v>0$ 时，几乎处处有
$$
 v[-U_\eta'(v)]_+\le
 \eta^{-2}U_\eta(v)(1+\log_+(U_\eta(0)/U_\eta(v))) .\tag{4}
$$
零函数单独处理。式 (4) 对 $M_\eta$ 也成立。证明如下。在取到最大值的门槛 $z$，只有投影的绝对值在下降时，单项才贡献负导数。记 $q=v R(z)|\langle a_i,h_k\rangle|$。在这些项中，位置 0 的绝对投影比当前位置大 $q/R(z)$，所以当前位置的单项至多为位置 0 的相应得分乘 $e^{-\eta q}$，其下降速率乘 $v$ 至多为本身乘 $q/\eta$。将 $q$ 按层积分，对每一层 $q\ge t$，组 $k$ 的贡献至多为
$\min\{S_{k,\eta}(v),e^{-\eta t}S_{k,\eta}(0)\}$。按 $p$ 范数的导数合并，Hölder 不等式给出
$$
 v[-U_\eta'(v)]_+\le
 \eta^{-1}\int_0^\infty \min\{U_\eta(v),e^{-\eta t}U_\eta(0)\}\,dt .
$$
将两个 $U$ 都换成 $M$ 仍为上界。积分即得 (4)。所有门槛集有限，沿直线局部绝对连续，并列时可在可导点使用任一活动门槛的导数。

## 3　允许递推的输入

取有限维欧氏空间 $H$ 及其子空间 $E$，$Y$ 为 $E$ 上标准高斯。当前组的单位向量 $a_i\in E$，权重合计 $\beta\le1$，门槛为 $[s,A s]$ 中一个非空有限集。外部各组的方向只须在 $H$ 中，门槛为任意非空有限集，均不小于 1。两批权重分别合计至多 1。取 $1/2\le b<1$，$\tau=1-b$，令
$$
 B_k=\sqrt{b\tau}\,G_0+\sqrt{\tau}\,G_k,
 \qquad m_\eta(y)=M_\eta((b y+B_k)_k),
$$
其中 $G_0,G_k$ 为 $H$ 中相互独立的标准高斯，独立于 $Y$。$m_\eta$ 仍含 $B$ 的随机性。对任意子空间 $F\subseteq E$，写 $P_F$ 为正交投影。$m_\eta(P_FY)$ 的每项投影方差至多 $b^2+b\tau+\tau=1$，故 (3) 适用。沿直线 (4) 对固定 $B$ 成立。

对 $i$ 记 $P_i$ 为投影到 $E\cap a_i^\perp$，定义
$$
 D_i(y)=\mathbb E_B\min\{L,m_\eta(P_i y)^\lambda\},\qquad L\ge e,\quad 0<\lambda\le1/4 .
$$
这里 $D_i$ 是辅助乘数，与 466 中的组函数不同。$1\le D_i\le L$，$D_i$ 沿 $a_i$ 恒定，且
$$
 \mathbb E D_i(Y)^2\le C_p C_\eta,\qquad
 \|\nabla\log D_i\|\le\sqrt{2\log L/\tau} .\tag{5}
$$
第一式用 Jensen 及 (3)。第二式仅用共同噪声 $G_0$。沿任一单位向量 $h$ 对其平移密度微分，得到 $\partial_h\log D_i$ 等于 $\sqrt{b/\tau}$ 乘 $\langle P_i h,G_0\rangle$ 在新密度 $\min\{L,m_\eta^\lambda\}/D_i$ 下的均值。新密度至多为 $L$。对任意 $u>0$，此均值的绝对值由 Jensen 和高斯矩母函数界为 $\log(L)/u+u/2$。优化即得。联合高斯 $B$ 不需要在外部各组的全空间中求逆。
