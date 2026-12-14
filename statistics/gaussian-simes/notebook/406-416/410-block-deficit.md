# 410　组间平方平均不消失时必有严格余量

2026-12-14。局部解析证明草稿，待独立复核。接 [409](409-finite-mesh.md)。在 [406 条件 (1)](406-block-transition.md) 下证明
$$
 h F_R(1/h)\to1\quad\Longrightarrow\quad v\to0 .\tag{1}
$$
若 $v$ 有固定正下界，结合 409 的上界即可用子列反证得到固定严格余量。以下始终假设左侧成立。

## 1　很早消失的组不能占正比例

记 $r_g=q_g T/L_g$。先证
$$
 \lim_{M\to\infty}\limsup_{m\to\infty}\sum_{r_g>M}\beta_g=0 .\tag{2}
$$
否则可沿子列取 $M_m\to\infty$，使 $r_g>M_m$ 的组总质量至少 $\delta>0$。记这部分为 $J$，取 $s=T/\sqrt{M_m}$。由于存在这样的组，$M_m<T/\min_g L_g$，所以 $s\to\infty$ 且 $s=o(T)$。这些组均需截断，因为 $L_g<T/M_m$ 使 $n_g\ge T$ 最终成立。

由 [408 第 4 节](408-pair-path.md) 与 407 式 (1)，$\sup_{0\le t\le s}H_t\le1+o_{\Pr}(1)$。对全部 $i\in J$，$a_i z(s-1)-b_g^+\to+\infty$ 一致成立，因为 $q_g s>\sqrt{M_m}L_g$。于是 407 中的凸集 $K$ 满足 $\Pr(K^c)\to0$，且 $\mathbb E[\mathbf1_K H^J_{s-1}]\to0$。由 [380 式 (1)](../377-382/380-quadratic-tail.md)，$\sup_{t\ge s}H^J_t\to0$ 依概率。若原系统过线，则除去概率趋零的事件，剩余项须在门槛 $h-\epsilon$ 过线。用 409 式 (4) 去掉减项并令其中的近似参数趋零，得到
$$
 hF_R(1/h)\le\frac{h(1-\delta)}{h-\epsilon}+o(1).
$$
取固定 $\epsilon$ 充分小即矛盾，从而得到 (2)。

## 2　取一批有二阶矩上界的检验

若 (1) 不成立，沿子列设 $v\ge v_0>0$。由 (2) 和 $T|R_{ij}|\le C$ 对不同组成立，可固定 $M\ge1$，使取 $I=\bigcup_{r_g\le M}g$ 后，406 式 (2) 的组间平方和仍至少为 $v_0/2$。取
$$
 s=T/(16M),\qquad t_*=s/4 .
$$
对 $0\le t\le s$，未截断的 $H_t^I$ 二阶矩一致有界。不同组用 [332 式 (4)](../331-339/332-smoothed-count.md)，因 $(1+t)|R_{ij}|$ 有界。对同组不同项，332 式 (3) 给组贡献上界
$$
 C'\beta_g^2(1+T)\exp(2s(q_g+C/T))
 \le C''\beta_g(1+T)e^{-7L_g/8}.
$$
对角总贡献至多 $e^s/m$。因此可按 [398 式 (1)](../398-405/398-retained-labels.md)，取
$$
 f_i=e^s\mathbf1_{\{|Z_i|\ge z(s)\}}\mathbf1_{\{i\in I\}},
 \qquad d_i=f_i/\max(1,H_s^I/K_0'),\qquad
 \lambda_i=m^{-1}\mathbb E d_i .
$$
$K_0'\ge1$ 是充分大的固定数。损失的总权重为 $\mathbb E(H_s^I-K_0')_+\le C'/K_0'$。组间各项 $T^2R_{ij}^2$ 有界，故可保证
$$
 T^2\sum_{i,j}\lambda_i\lambda_j R_{ij}^2\ge v_0/4 .
 \tag{3}
$$
这里可以计入同组项与对角。记 $\beta'=\sum_i\lambda_i$。

## 3　出现非零的上尾

在 409 的网格增加 $t_*,s/2$。指数 $b$ 仍取 409 第 1 节的值。对 $B_t,C_t$ 改用权重 $\lambda$ 时记上标 $\lambda$。有固定 $\xi>0$ 使
$$
 \mathbb E(C^\lambda_{t_*}-h_+)_+\ge\xi .\tag{4}
$$
否则沿子列该正部期望趋零，由 [400 式 (3)](../398-405/400-early-counts.md) 的非负凸函数引理和 409 式 (1)，有 $\mathbb E|B^\lambda_{t_*}-\beta'|\to0$。而 $B^\lambda_{t_*}$ 的二阶矩由上一节和条件 Jensen 不等式一致控制。

写 $Z_i=\langle u_i,Y\rangle$，$Y$ 为标准高斯，$P=\sum_i\lambda_i u_i u_i^\top$，$D=P/\sqrt{\operatorname{tr}(P^2)}$，$X=Y^\top D Y-\operatorname{tr}D$。则 $\mathbb E X=0$，$\mathbb E X^4\le60$，由对角化后展开独立中心卡方变量的四阶矩可得。故先在 $|X|\le A$ 上用平均绝对误差，再在补集上用 Cauchy 不等式及 $\mathbb E[X^2;|X|>A]\le60/A^2$，得 $\mathbb E[B^\lambda_{t_*} X]\to0$。但按 $bZ_i+\sqrt{1-b^2}N$ 条件化，令 $z=z(t_*)$，标准正态分部积分给
$$
 \mathbb E[B^\lambda_{t_*} X]
 =b^2 z\frac{\phi(z)}{\bar\Phi(z)}
   \sqrt{\sum_{i,j}\lambda_i\lambda_jR_{ij}^2}
 \ge b^2 t_* \sqrt{v_0}/(2T) .
$$
这与趋零矛盾，证明 (4)。

## 4　把上尾变成不可消失的减项

对 $t_*\le t_j<t_{j+1}\le s/2$，用 409 中全体项的剩余区域 $K_j$，令 $p_j=\Pr(K_j)\ge p_0>0$。由 $K_j\subset\{C_{t_*}^\lambda\le h_+\}$ 和 [399 第 3 节](../398-405/399-subset-gain.md) 的高斯相关不等式积分，
$$
 \mathbb E[\mathbf1_{K_j} B_{t_j}^\lambda]
 \le p_j(\beta'-\xi+o(1)).
$$
因而 $\beta'p_j-\mathbb E[\mathbf1_{K_j} B_{t_j}^\lambda]\ge c_1=p_0\xi/2$，即使只在两个额外检查点之间比较也成立。

固定这一段及 $K_j$，写 $X_i'=bZ_i+\sqrt{1-b^2}N$，
$q_i(x)=\Pr(K_j\mid X_i'=x)$，$a_i(y)=\Pr(K_j\mid |X_i'|\ge z(y))$，这里 $a_i$ 是局部的函数记号。由 398 式 (2) 取 $\theta=1/2$，对每个 $t_j\le y\le t_{j+1}$，除去 $\lambda$ 质量小于 $c_1/2$ 的下标外，均有 $q_i(z(y))\ge\eta_0>0$。在其余下标上用 399 第 4 节从对数凹性得到的斜率界
$$
 -a_i'(y)\ge(c_2\eta_0/s)(p_j-a_i(y)).
$$
所有 $a_i$ 均非增且不超过 $p_j$。因而对所有下标加权求和，再对这一段积分，得到
$$
 J_{j+1}\ge
 \mathbb E[\mathbf1_{K_j}(B_{t_j}^\lambda-B_{t_{j+1}}^\lambda)]
 \ge c_3(t_{j+1}-t_j)/s .
$$
各常数对所有充分小的固定 $\epsilon$ 相同。总长度为 $s/4$，故 409 式 (4) 在取 $\epsilon$ 足够小时与 $hF_R(1/h)\to1$ 矛盾。这就证明 (1)。这里用到 398 的截面引理及 399 的局部积分论证，没有套用 399 对全体指数平均的假设。
