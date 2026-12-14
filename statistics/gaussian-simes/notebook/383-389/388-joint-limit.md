# 388　多个高斯子空间的联合极限与严格上界

2026-12-14。局部解析证明草稿，待独立复核。本篇研究组数固定的情形。通过二次型的联合极限直接计算结果，独立于第 386 篇的短区间比较。下一篇将加入一组自身独立的检验。

## 1　单组条件和时间比例

在同一个有限维标准高斯空间中取固定有限个普通组，按组内权重归一化。沿系统序列，第 $j$ 组落在 $d_j$ 维子空间中，投影记为 $P_j$，$d_j\to\infty$。记 $n_j=\sqrt{d_j}$，组质量为 $\beta_j$，极限为 $b_j>0$。要求每组内满足 [382 式 (1)](../377-382/382-cube-limit.md)，即独立按组内权重抽两个方向，其绝对内积乘 $n_j$ 依分布趋向 $|N(0,1)|$，且每个固定正指数的指数矩一致有界。

取子列使所有 $n_j/n_k$ 在扩展实轴上收敛，且
$$
 \Sigma_{jk}=\lim\frac{\operatorname{tr}(P_jP_k)}{\sqrt{d_jd_k}}
$$
存在。正有限比值定义等价类，将其从小尺度到大尺度排为 $\mathcal C_1,\ldots,\mathcal C_s$。第 $r$ 类取一个代表的尺度 $N_r$，令 $\lambda_j=\lim N_r/n_j\in(0,\infty)$ 对 $j\in\mathcal C_r$。不同类的 $\Sigma_{jk}=0$，因为 $\operatorname{tr}(P_j P_k)=\|P_j P_k\|_F^2\le\min(d_j,d_k)$。同一类内 $\Sigma_{jk}$ 非负，可等于 1。

## 2　高斯长度如何共同变化

设 $Y$ 是底层标准高斯向量。定义
$$
 X_j=\frac{Y^\top P_jY-d_j}{\sqrt{2d_j}},\qquad
 X=(X_j)_j\ \Rightarrow\ Z\sim N(0,\Sigma).
$$
证明这个收敛。对任意固定实系数 $c_j$，矩阵 $A=\sum_j c_j P_j/\sqrt{2d_j}$ 满足
$$
 \|A\|_{\rm op}\le\sum_j |c_j|/\sqrt{2d_j}\to0,\qquad
 2\operatorname{tr}(A^2)\to c^\top\Sigma c .
$$
对 $A$ 对角化，记其特征值为 $\xi_i$。$\sum c_j X_j$ 等分布于独立的 $\xi_i(N_i^2-1)$ 之和。固定实数 $t$，其对数特征函数在零附近的分支为
$$
 \sum_i\{-it\xi_i-\tfrac12\log(1-2it\xi_i)\}
 =-t^2\sum_i \xi_i^2+O_t(\|A\|_{\rm op}\operatorname{tr}(A^2)).
$$
由特征函数收敛定理得到所需联合正态极限，包括奇异协方差。不同类的极限向量相互独立。有限维系统的子空间可以相交，甚至完全嵌套。$\Sigma$ 是投影矩阵按 Frobenius 范数归一化后的 Gram 矩阵的极限，所以它是半正定相关矩阵。

用 [383](383-group-stopping.md) 的 $H_j$ 表示按原始权重计的第 $j$ 组计数。由 382 式 (5)，每个固定 $B>0$ 有
$$
 \sup_{0\le t\le B n_j}
 \left|\frac{H_j(t)}{\beta_j}
   -\exp\left(\sqrt2\frac{t}{n_j}X_j-(t/n_j)^2\right)\right|
 \longrightarrow 0\quad\text{依概率}.\tag{1}
$$
组数固定，所以各式同时适用。令 $b_r^*=\sum_{j\in\mathcal C_r}b_j$，定义
$$
 M_r=\sup_{u\ge0}
 \sum_{j\in\mathcal C_r} b_j
    \exp(\sqrt2\lambda_j u Z_j-\lambda_j^2 u^2).
$$
不同 $M_r$ 相互独立。令 $\mathcal H_r(t)=\sum_{j\in\mathcal C_r}H_j(t)$。对于 $0<e_0<B<\infty$，(1) 及联合收敛给出 $\mathcal H_r(uN_r)$ 在 $e_0\le u\le B$ 上的上确界共同收敛到相应极限上确界。确实对 $X$ 在有界集上，参数替换误差一致趋零，上确界是连续映射。对同一个区间，后面各类由 (1) 一致趋向各自的总质量。前面各类则由 [380 式 (2)](../377-382/380-quadratic-tail.md) 在投影空间中取 $D=P_j/\sqrt{d_j}$，得到一致依概率趋零。这里用同一证明中的任意正常数门槛，见 [387 式 (2)](387-separate-scales.md) 后的说明。

## 3　一般指数和的极大不等式

设 $X\sim N(0,S)$ 是有限个标准高斯变量，所有 $S_{ij}\ge0$，可奇异。给定 $\pi_i>0,\sum_i\pi_i=1,\ \tau_i>0$，令
$$
 V(t)=\sum_i\pi_i\exp(\tau_i t X_i-\tau_i^2 t^2/2).
$$
则对每个 $y>1$，
$$
 \boxed{\quad \Pr(\sup_{t\ge0}V(t)\ge y)<1/y .\quad}\tag{2}
$$
且上确界在 $y>1$ 处没有原子。

**无原子。** 写 $X_i=\langle v_i,U\rangle$，其中 $U$ 是标准高斯，$v_i$ 为单位向量。沿 $\sum_i v_i$ 平移，所有 $X_i$ 都严格增加，因 $\sum_j S_{ij}\ge1$。每个样本上 $V(t)\to0$，最大值存在。只要最大值大于 1，它就在某个 $t>0$ 取得，因此沿该直线严格增加。对正交补条件化即知最大值等于任一指定 $y>1$ 的概率为零。这也适用于正时间的任意紧区间。

**上界。** 对任意坐标递减事件 $D$，有
$$
 \mathbb E[\mathbf1_{\{X\in D\}}\exp(\tau_i t X_i-\tau_i^2t^2/2)]
 =\Pr(X+\tau_i t S_{\cdot i}\in D).
$$
在底层空间沿 $v_i$ 平移高斯密度即可验证。右侧随 $t$ 不增。在含 $0,1,2$ 的任意有限有序网格上，在首次 $V\ge y$ 时停止。各步未过线区域均坐标递减，所以初始期望 1 至少支付 $y$ 乘过线概率和所有步的积分减少量。

**一致严格性。** 固定一个 $i$。对于网格中 $1\le s<t\le2$ 的相邻两档，记 $D$ 为截至 $s$ 仍未过线的区域。给定 $B=X-S_{\cdot i} X_i$，它独立于 $X_i$。在 $\max_j|B_j|\le(\log y)/[4(1+\max_j\tau_j)]$ 时，$B$ 自身在 $[0,2]$ 内的所有得分都小于 $y$。该事件有固定正概率。沿 $B+x S_{\cdot i}$，$D$ 对应的区间为 $x<z_B$，其中
$$
 0\le z_B\le \frac{\log(y/\pi_i)+\tau_i^2/2}{\tau_i}.
$$
上界只用 $t=1$ 的第 $i$ 项，且 $B_i=0$。故该次更新在第 $i$ 项上的概率减少至少为此事件上 $\Phi(z_B-\tau_i s)-\Phi(z_B-\tau_i t)$ 的积分。由有界区间上的正态密度有正下界，这至少为 $c(t-s)$，常数与网格无关。乘 $\pi_i$ 并求和得固定正余量。加密网格覆盖非负有理数，利用连续性及无原子性即得 (2)。

于是对 $u>b_r^*$ 有 $\Pr(M_r\ge u)<b_r^*/u$。若该类只有一组，则
$$
 \Pr(M_r<u)=\Phi\!\left(\sqrt{2\log(u/b_r^*)}\right)
$$
由直接对一元二次式求最大值得到。
