# 371　小排名的泊松计数及剩余积分

2026-12-13。局部草稿，待独立复核。沿用 [370](370-continuous-prefix.md) 全部条件。这里直接采用 [366 第 2 节](../362-369/366-random-labels.md) 两种抽样之间的泊松分布。它有一个好处，固定共同因素后，不相交区间的计数相互独立。

## 1　多加一个点

给定 $Y$，取独立于 $Y$ 的单位强度泊松过程 $N(u)$。令
$$
 \lambda_k=(k/h)M_k^\circ,\qquad
 L_*=\max\{k\le J:N(\lambda_k)\ge k-1\},\qquad
 S_k=\mathbf1_{\{Y\in K,\ L_*<k\}}\quad(2\le k\le J).
$$
$\lambda_k$ 随 $k$ 不减，由 370 第 2 节 $G(s)M_s$ 的单调性可知。$L_*$ 至少为 1。记 $\psi_k(Y)=\mathbb E_N S_k$。则
$$
 h\Pr(K,F_J^{\rm ind})\le
 \mathbb E[\mathbf1_K A_J]-\sum_{k=2}^J \mathbb E[\psi_k (A_k-A_{k-1})]+o(\epsilon). \tag{1}
$$

**证明。** 给定 $Y$ 时原来的独立残差系统在前 $J$ 箱的计数，按 366 第 2 节可以换成累计均值 $kA_k/h$ 的泊松计数。只需其中第一次替换。按该篇第 3 节，概率乘 $h$ 的误差至多 $C_b(1+T)J^2m^{-(1-b^2)/(1+b^2)}=o(\epsilon)$。这些累计均值逐点不超过 $\lambda_k$，所以用同一个泊松过程比较后，拒绝概率只会增大。

设 $R_*$ 是 $N(\lambda_k)\ge k$ 的最大成功排名，失败时为 0。成功时按每个不超过 $\lambda_{R_*}$ 的点支付 $1/R_*$，总额至少为 1。对任意一个被支付的点，把它移除后，用剩下的点计算 $L_*$，得到的值恰好为 $R_*$。反之，给一组点再加一点 $u\le\lambda_{L_*}$，它即被支付 $1/L_*$。两句都因在更大的排名处添加一个点至多增加 1 个计数。最后一档支付之和可以大于 1。

对固定 $Y$，支付总额的期望等于
$$
 \mathbb E_N\int_0^{\lambda_J}\mathbf1_{\{u\le\lambda_{L_*}\}}\,du/L_*
 =\mathbb E_N[\lambda_{L_*}/L_*].
$$
为直接验证，把 $[0,\lambda_J]$ 分成 $J$ 个小区间，长度 $b_l=\lambda_l-\lambda_{l-1}$，$\lambda_0=0$。若第 $l$ 区间点数 $n_l\sim\mathrm{Pois}(b_l)$，则对非负函数有 $\mathbb E[n_l g(n_l-1)]=b_l\mathbb E g(n_l)$，由级数移一项即可。给定其余区间后对该区间应用此式，再对 $l$ 求和，即得上面等式。长度为零的区间贡献为零。

乘 $h$ 后得到 $\mathbb E[\mathbf1_K M_{L_*}^\circ]$。由 370 式 (3)，换成 $\mathbb E[\mathbf1_K A_{L_*}]$ 的损失至多 $O_b(Jm^{-\gamma})=o(\epsilon)$。恒等式
$$
 \mathbf1_K A_{L_*}=\mathbf1_K A_J+
 \sum_{k=2}^J S_k (A_{k-1}-A_k)
$$
证明 (1)。

## 2　凸性和一个固定的正概率

令 $E_1,E_2,\ldots$ 为独立单位指数变量，$\Gamma_j=\sum_{l=1}^j E_l$ 为到达时刻。于是
$$
 S_k=\mathbf1_K\prod_{l=k}^J\mathbf1_{\{\Gamma_{l-1}>\lambda_l\}} .
$$
严格不等式与计数约定一致。所有这些约束在 $(Y,E_1,\ldots,E_{J-1})$ 上为凸集，因为右侧是 $Y$ 的凸函数。指数密度在正正交象限对数凹，故由 Prékopa 边际定理，$\psi_k$ 是 $Y$ 的偶对数凹函数，取值在 $[0,1]$。设 $p_k=\mathbb E\psi_k$。存在常数 $p_*>0$，对所有参数范围内的 $k,m,h$（$m$ 充分大）有
$$
 p_k\ge p_2\ge p_* .\tag{2}
$$
确实，在 370 的 $K_0$ 上 $\lambda_l\le d l$，其中 $d=1-\kappa/2<1$。有 $\Pr(\Gamma_j>d(j+1)\ \forall j\ge1)>0$。取小的 $\theta>0$ 使 $q=e^{\theta d}/(1+\theta)<1$。给定 $E_1\ge L>2d$，某 $j\ge2$ 未达标的概率至多 $e^{-\theta(L-2d)}q^{j-1}$，由指数矩得到。选固定 $L$ 使这些上界之和小于 $1/2$，则 (2) 可取 $p_*=\kappa e^{-L}/2$，用到了 370 式 (7)。

## 3　逐行分解

对每个 $i$ 和 $2\le k\le J$，定义
$$
 p_{ik}(x)=\mathbb E[\psi_k(Y)\mid Z_i=x],\qquad
 a_{ik}(t)=\mathbb E[\psi_k(Y)\mid |Z_i|\ge z(t)] .
$$
使用逐点高斯条件分布
$$
 Y\mid Z_i=x\ \sim\ Y_{0i}+x v_i,\qquad
 Y_{0i}\sim N(0,I-v_iv_i^\top).
$$
$Z_i$ 是原始检验，条件化不涉及辅助投影 $X_i$。由同一边际定理，$p_{ik}(x)$ 是偶对数凹函数，故在正半轴不增。它处处为正，因为 $p_k>0$ 且条件协方差正定。并且
$$
 |p_{ik}(x)-p_{ik}(y)|\le(b/\sigma)|x-y|.\tag{3}
$$
这是沿平移方向微分高斯密度再取绝对值积分，导数的 $L^1$ 范数至多 $\|(I-v_iv_i^\top)^{-1/2}v_i\|\le b/\sigma$。

对 $t>0$，
$$
 a_{ik}(t)=\int_0^\infty e^{-u}p_{ik}(z(t+u))\,du,\qquad
 -a'_{ik}(t)=p_{ik}(z(t))-a_{ik}(t)\ge0.
$$
第一式由 $-\log G(|Z_i|)$ 的单位指数分布可知，第二式改写积分下限后求导。用
$\mathbb E[\psi_k A(t)]=m^{-1}\sum_i a_{ik}(t)$ 及 $p_{ik}(0)\ge p_k\ge a_{ik}(t)$，定义非负量
$$
 D_i=\sum_{k=2}^J\big(a_{ik}(t_k)-a_{ik}(t_{k-1})\big),\qquad
 C_i=p_2-a_{i2}(t_2).
$$
则
$$
 \frac1m\sum_i C_i=\mathbb E[(1-A_2)\psi_2],\qquad
 h F_R(\alpha)\le1-\frac1m\sum_i(P_i+D_i)+E_{\rm start}+O(\epsilon).\tag{4}
$$
第二式将 (1) 与 370 式 (4)、(8) 合并。后文将分别估计 $C_i$ 的平均以及 $P_i+D_i$ 与 $C_i$ 的关系。
