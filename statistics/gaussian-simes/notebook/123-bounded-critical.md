# 123　水平趋近 1 时，允许任意固定正谱下界和有限谱上界

2026-12-13。**局部证明草稿。** 将 [112](112-critical-spectrum.md) 的谱区间放宽，使用 [119](119-conditional-spectrum.md) 至 [122](122-conditional-coefficients.md)。没有独立审查或形式验证。

## 1　结论

任意固定 $0<\ell<1<L<\infty$ 和 $B_0>0$。存在只依赖这些参数的 $c>0,M$，当 $m\ge M$，$\ell I\preceq R\preceq L I$，$0<\alpha<1,\ \delta=1-\alpha,\ m\delta^2\le B_0$ 时，
$$
\boxed{\qquad
\alpha-F_R(\alpha)\ \ge\ c\,\delta\mu,\qquad
\mu=\frac1m\sum_{i<j}R_{ij}^2 .
\qquad}\tag{1}
$$
这里 $F_R$ 仍为等权双侧高斯 Simes 拒绝概率。$L$ 可以大于 2，例如固定 10。没有把 $L$ 取成随 $m$ 增长的序列。充分大门槛尚未数值化。

## 2　平均相关平方和趋零时，分离二元余量

下面证明一个不需要 $m\delta^2$ 有界的单侧估计。设 $m\to\infty,\ \mu\to0,\ \mu>0,\ \alpha\ge1/2$，保持同一谱条件。保留 $R_{ij}$ 单对相关、其他各项独立时的误报概率写为 $F_{ij}$，设 $D_2=\sum_{i<j}(\alpha-F_{ij})$。则
$$
\frac{\alpha-F_R}{\delta}\ \ge\ \frac{D_2}{\delta}-o(\mu).\tag{2}
$$
注意这里没有对整个 $R$ 的高斯似然比作平方可积假设。

沿用 119 和 121 的表示。令 $\mathcal E=\{\overline D\le\eta_0,H\le1\}$ 为 122 的事件，$Y$ 是公共平移，$X$ 给定 $Y$ 后仍保留标准化协方差 $P$ 的噪声。原始 $Z$ 在 $X$ 之外还有独立方差 $1-a$ 的噪声。在给定 $Y$ 后，$Z$ 的协方差为 $a\Sigma+(1-a)I$，严格正定，谱上界至多 $2a+1-a=1+a<2$，因为 $\Sigma\preceq 2\operatorname{diag}(d_i)\preceq2I$。给定 $Y$ 的平移密度比对标准独立正态平方可积。因此和 119 式 (1) 同样有
$$
\delta^{-1}P(A\mid Y)
=\sum_{\boldsymbol k} b_{\boldsymbol k}^{(m)} a^d E[P_{\boldsymbol k}(X)\mid Y].
\tag{3}
$$
$A$ 为接受事件，$b_{\boldsymbol k}^{(m)}$ 为 119 定义的归一化独立投影。由条件概率非负，
$$
\frac{\alpha-F_R}{\delta}
\ge -P(\mathcal E^c)
 +E\left[\mathbf1_{\mathcal E}
 \sum_{d\ge1} b_{\boldsymbol k}^{(m)}a^d E[P_{\boldsymbol k}(X)\mid Y]\right].\tag{4}
$$
现在对右边逐组估计。

**异常概率和单个位置。** [121 式 (7)](121-sparse-conditioning.md) 给出某个 $\lambda>0$ 使 $P(\mathcal E^c)=O(\mu^{1+\lambda})$。当 $k=1$，条件系数即 $M_d$，其无条件均值为零，二阶矩至多 $C\mu$。由 [108 式 (5)](108-poisson-ballot.md)，在式 (4) 中所有单位置项的绝对贡献之和至多
$$
C\sum_{d\ge1} a^d e^{Cd^{3/4}}\sqrt{\mu P(\mathcal E^c)}
=o(\mu).
$$

**至少两个位置的尾项。** 由 [122 式 (1)](122-conditional-coefficients.md) 和 121 式 (3)、(4)，任意 $J$ 以后且 $k\ge2$ 的绝对值之和乘 $\mathbf1_{\mathcal E}$ 再取期望，至多
$$
C\mu\sum_{d>J}(a/q)^d e^{C'd^{3/4}}=:\mu e_J,\qquad e_J\to0.
\tag{5}
$$
这里分拆数已经计入指数。可在好事件上交换无穷求和和积分。

**固定次数上补回异常部分。** 对固定 $J$，$d\le J$ 的每个 $P_{\boldsymbol k}(X)$ 在任一固定有限 $p$ 阶范数中有只依赖 $J,p,\ell,L$ 的界。验证如下。用 119 第 4 节的形式对数。一次系数 $T_j$ 的二阶矩由 $S$ 的谱界控制，(6) 的多项式矩界见 121 第 3 节，反复应用于平方可控制任意固定阶矩。二次及以上的固定系数直接由 $m^{-l/2}\sum_i$ 形式和单变量矩控制，$l\ge2$。指数还原时每个固定系数仅需有限次乘法，归一化因子 $\sqrt{N_{\boldsymbol k}}m^{-k/2}$ 对固定分拆趋向正数。故由 Hölder，取 $p$ 足够大使 $(1+\lambda)(1-1/p)>1$，
$$
|E[\mathbf1_{\mathcal E^c}P_{\boldsymbol k}(X)]|
\le C_{J,p} P(\mathcal E^c)^{1-1/p}=o_J(\mu).
$$
因此固定次数可用无条件系数，乘 $a^d$ 后即为 $E_R P_{\boldsymbol k}(Z)$。

**固定次数中的 $k\ge3$。** 取 $c_0\ge1$ 为 $\|R-I\|_{\rm op}$ 的一个固定上界。将 $D=(R-I)/c_0$，在 $I+uD,\ 0\le u\le1$ 上用 [109 第 3 节](109-separated-coefficients.md) 的分部积分，$\nu=2\mu/c_0^2$。该节的求导和系数估计只用 $\|D\|_{\rm op}\le1$。原阵的每个固定系数由生成函数的齐次性，等于 $I+D$ 的相应系数乘 $c_0^d$。由于暂时只用 $d\le J$，得到
$$
|E_R P_{\boldsymbol k}(Z)|\le C_{J,\ell,L}\mu(\mu+m^{-1/2})=o_J(\mu).
$$
这里并未在 $c_0\ge1$ 时对该式按 $d$ 求无穷和。

**固定次数中的 $k=2$。** 每个单对的密度比平方可积，因 $|R_{ij}|\le1-\ell$。所以按全部次数求和时，二元部分严格等于 $D_2/\delta$。具体地只有两个位置使用同一个 $h_{2j}$ 时才非零，该分拆的密度系数为
$$
\binom m2^{-1/2}\sum_{i<l} R_{il}^{2j}\le C\mu(1-\ell)^{2j-2}.
$$
乘 108 的投影界，遗漏的 $2j>J$ 项绝对值和至多 $\mu e'_J$，其中 $e'_J\to0$。这与 (5) 是两种不同的尾界。

将以上估计代回 (4)，先取固定 $J$ 沿序列求下极限，再令 $J\to\infty$，即得 (2)。没有把一个仅为 $o(1)$ 的绝对误差直接除以 $\mu$。

## 3　统一严格性

若 (1) 失败，独立情形等号成立，故可取 $m\to\infty$、$\mu>0$ 的序列使 $(\alpha-F_R)/(\delta\mu)$ 上极限不大于零。$\mu$ 有界，抽子列使其收敛，且 $\alpha$ 最终不低于 $1/2$。

- 若 $\mu$ 有正极限，按 [119](119-conditional-spectrum.md) 取收敛子列，由 [120 式 (1)](120-real-mixture.md) 得 $\liminf(\alpha-F_R)/\delta\ge 2c_{\ell,L,B_0}\lim\mu>0$，矛盾。
- 若 $\mu\to0$，则 (2) 适用。[109 第 2 节](109-separated-coefficients.md) 的二元下界只要求每对的绝对相关有统一上界 $1-\ell<1$，不要求完整矩阵的谱偏差小于 1。故 $D_2/\delta\ge c_\ell\mu/(1+B_0)$。再次矛盾。

这证明 (1)。本结论仍要求 $m\delta^2$ 有界。若无此项要求，(2) 中的 $o(\mu)$ 可能淹没更小的二元余量。也还没有将 $\ell$ 降至零。
