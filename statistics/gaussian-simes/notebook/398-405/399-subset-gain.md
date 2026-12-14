# 399　用部分检验的波动取得全体检验的余量

2026-12-14。局部解析证明草稿，待独立复核。目标是在一批检验中获得余量，而对其余检验仅使用 [394](../390-397/394-uniform-ratio.md) 的相对误差条件。全篇 $\alpha$ 位于 $(0,1)$ 内给定的非退化闭区间，$h=1/\alpha\in[h_-,h_+]$。

## 1　条件和得分

令 $m\to\infty$，$T=\log m$，$w_i=1/m$，$r_{ij}=|R_{ij}|$。假设
$$
 M=\sum_{i,j}w_iw_j\,m^{2r_{ij}/(1+r_{ij})},\qquad \log M=o(T).
 \tag{1}
$$
取 $s\to\infty,\ s\le T$，用 [398 式 (1)](398-retained-labels.md) 中任意可保留权重 $\lambda_i$，$K$ 固定，$\beta=\sum_i\lambda_i$。在 [392](../390-397/392-rotation.md)、[393](../390-397/393-moving-noise.md) 中取
$$
 B=T+\log h,\quad
 d=\max\left\{2\left(\frac{\log M+\log(2+T)}T\right)^{1/8},s^{-1/8}\right\},
 \quad V=(1-d^3)B,\quad l=(1-10d)h .
$$
由 [394 第 2 节](../390-397/394-uniform-ratio.md) 可知 392 式 (1) 满足，且 $d\to0$。用 $H_t,B_t,C_t$ 表示全体检验的计数、平滑得分和凸延长，换成权重 $\lambda_i$ 时加上标 $\lambda$。重述平滑式
$$
 B_t^\lambda=\int_0^\infty P_{b_t} H_{u(t,v)}^\lambda\,d\nu(v),\quad
 u(t,v)=\max(t/2,t-dv),\quad d\nu(v)=(1-d)e^{-(1-d)v}\,dv ,
$$
其中 $b_t$ 如 392 第 1 节。各个得分对权重都线性。$C_t^\lambda\le C_t$ 且 $\mathbb E(C_t^\lambda-B_t^\lambda)\le d^4$，后一界直接来自 [393 第 3 节](../390-397/393-moving-noise.md) 的单项积分。

选 392 的确定网格 $t_j$，同时对两套权重满足该篇式 (2)，失败概率合计为 $O(d)$。确实在 392 式 (4) 中对两套权重的失败概率之和用同一个偏移量取平均，且对部分权重的指数平均只会变小。若 $\beta=0$，相应比较自动成立。

## 2　只需一个时刻的正部期望

给定固定 $0<\theta<1,\ \xi>0$。假定网格中存在 $t_*\le\theta s$ 使得
$$
 \mathbb E(C_{t_*}^\lambda-h_+)_+\ge\xi .\tag{2}
$$
则对充分靠后的系统，有依赖 $\theta,\xi,K,h_-,h_+$ 的固定 $c>0$，使
$$
 \boxed{\quad h F_R(1/h)\le1-c .\quad}\tag{3}
$$
若只在某子列上有 (2)，则在该子列上应用结论。以下使用全体检验的凸得分决定停止。

## 3　用高斯相关不等式保留部分得分的差

令 $D_j=\{C_{t_k}<l,\ 0\le k\le j\}$，$p_j=\Pr(D_j)$。用 [395 第 2 节](../390-397/395-strict-ratio.md) 的积分记账，有
$$
 p_j\ge p_0>0,\quad J_j=\mathbb E[\mathbf1_{D_j}(B_{t_j}-B_{t_{j+1}})]\ge0,
 \qquad hF_R(1/h)\le1-\sum_j J_j+O(d) .\tag{4}
$$
这里只用 (1) 和 $h_->1$，没有用第 395 篇的矩假设。因 $w_i-\lambda_i\ge0$，按 393 式 (2) 对每个坐标分别比较，有 $J_j\ge J_j^\lambda\ge0$。

若 $t_j\ge t_*$，则 $D_j\subset\{C_{t_*}^\lambda\le h_+\}$。由 [Royen 的高斯相关不等式，Latała 与 Matlak 定理 1](https://arxiv.org/pdf/1512.08776#page=1)，
$$
 \mathbb E[\mathbf1_{D_j}\min(C_{t_*}^\lambda,h_+)]
 \le p_j\,\mathbb E\min(C_{t_*}^\lambda,h_+) .
$$
实际应用时，对 $D_j$ 与每个 $\{C_{t_*}^\lambda\le y\}$ 使用相关不等式，再对 $0\le y\le h_+$ 积分补事件。它们都是中心对称凸集，开条件可先把每个门槛减少 $1/n$ 用闭条件，再递增取极限。于是由 393 式 (2)
$$
 \begin{aligned}
 \mathbb E[\mathbf1_{D_j}B_{t_j}^\lambda]
 &\le\mathbb E[\mathbf1_{D_j} B_{t_*}^\lambda]\\
 &\le p_j(\beta+d^4-\xi).
 \end{aligned}
$$
因此从 $t_*$ 起的每个检查点都有
$$
 \beta p_j-\mathbb E[\mathbf1_{D_j}B_{t_j}^\lambda]\ge p_0\xi/2=:c_1 .\tag{5}
$$
这一步使其他检验也能触发停止。没有要求仅由所选部分决定 $D_j$。

## 4　累积一个固定长度比例上的减项

置 $\theta'=(1+\theta)/2$。只取 $\theta s\le t_j<t_{j+1}\le\theta's$，其总长度至少 $(\theta'-\theta)s-2d$，因为 $V\ge\theta' s+d$ 最终成立。固定一段及 $b=b_{t_j}$，令
$$
 q_i(x)=\Pr(D_j\mid X_i=x),\quad
 a_i(y)=\Pr(D_j\mid |X_i|\ge z(y)),\qquad
 X_i=bZ_i+\sqrt{1-b^2}N_i .
$$
这里 $a_i(y)$ 仅表示条件概率。$q_i$ 偶且对数凹，$a_i$ 不增，$a_i(y)\le p_j$，$-a_i'(y)=q_i(z(y))-a_i(y)$。对 $\theta s/2\le y\le\theta' s$，若 $q_i(z(y))\ge\eta$，则
$$
 -a_i'(y)\ge (c_2\eta/s)(p_j-a_i(y)).
$$
此式是 [395 第 5 节](../390-397/395-strict-ratio.md) 对补事件的同一比较。由 $z(y+1)/z(y)\ge1+c_3/s$ 和 $q_i(0)\ge p_j$，将 $q_i$ 从 $0,z(y)$ 外推到 $z(y+1)$，用指数平均中增量至少为 1 的部分，得到 $-a_i'\ge(c_4\eta/s)(p_j-q_i(z(y)))$，移项即可。

用 398 式 (2) 在 $\theta'$ 下取 $\varepsilon=c_1/2$。每个 $y$ 处例外下标的 $\lambda$ 权重小于 $\varepsilon$。对 $0\le x\le(t_{j+1}-t_j)/2$ 取 $y=u(t_j,v)+x$，由 (5) 和 $a_i$ 不增，
$$
 \int\sum_i\lambda_i[-a_i'(y)]\,d\nu(v)
 \ge(c_2\eta/s)\big(\beta p_j-
 \mathbb E[\mathbf1_{D_j}B_{t_j}^\lambda]-\varepsilon\big)
 \ge c_5/s .
$$
随 $t$ 增大，$u(t,v)$ 至少按一半速度增大。因此先固定 $b$ 只用每段开头的这部分增量，再增大 $b$，由 393 式 (2) 得 $J_j^\lambda\ge c_5(t_{j+1}-t_j)/(2s)$。对这些段求和，在 (4) 中留下固定正余量，得到 (3)。
