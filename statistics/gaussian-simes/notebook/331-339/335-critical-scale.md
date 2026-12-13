# 335　相关系数在 $1/\log m$ 量级时的严格界

2026-12-13。局部证明草稿，待独立复核。条件只涉及原相关矩阵。允许奇异、正负混合、重叠邻域。一般有限维猜想仍未解决。

## 1　结论与例子

令 $T=\log m,\ \ell=\log T,\ r_{ij}=|\rho_{ij}|$。对 $Z\sim N_m(0,R)$ 写 $p_i=2\bar\Phi(|Z_i|)$，记
$$
 F(\alpha)=\Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}.
$$
固定 $c_0,\nu>0,\ C_0\ge1$。假设
$$
 \frac{T^2}{m^2}\sum_{i,j}r_{ij}^2\ge c_0,\qquad
 \max_i\frac1m\sum_j e^{\nu T r_{ij}}\le C_0,\qquad
 \frac1{m^2}\sum_{i,j}e^{2Tr_{ij}/(1+r_{ij})}\le T^{1/10} .\tag{1}
$$
则对充分大的 $m$，
$$
 \boxed{\quad F(\alpha)<\alpha\qquad
 e^{-\ell^{1/3}}\le\alpha\le(1+\ell^{-1/3})^{-1} .\quad} \tag{2}
$$
对任意固定闭区间 $[u,v]\subset(0,1)$，在该区间上还有 $F(\alpha)\le(1-c)\alpha$，其中 $c>0$ 可依赖 $c_0,\nu,C_0,u,v$。维数起点和 $c$ 尚未数值化。

**简单特例。** 保留第一条，若所有非对角绝对相关至多 $C/T$，其中 $C$ 固定，则后两条最终自动成立，取 $\nu=1,\ C_0=1+e^C$ 即可。第一条是实质下界，独立矩阵不满足它。若每行都有固定正比例的指标满足 $r_{ij}\ge c'/T$，当然足够，但这里只有全局下界。

例如令 $m$ 为 6 的倍数。取三个成 $120^\circ$ 的单位向量，每个出现 $m/3$ 次，组成 Gram 矩阵 $D$。将位置分成两个等大块，块内均匀包含三个方向。令 $S$ 为两个大小 $m/2$ 的正单纯形 Gram 矩阵的直和。取
$$
 R=T^{-1}D+(1-T^{-1})S .
$$
两个块各自的常数向量都在核内。非对角相关绝对值在 $(1/2-o(1))/T$ 与 $(1+o(1))/T$ 之间，三个不同方向的相关符号乘积为负。因此即使逐个变号也不能使相关全部非负。这个例子适用 (2)，其中的最大绝对相关超过 [139](../101-141/139-weak-pair-expansion.md) 的 $O(T^{-2})$ 条件，而每行相关平方平均值低于 [329](../325-330/329-vanishing-energy.md) 的下界。

## 2　沿经验二阶矩提高方差

按 [332](332-smoothed-count.md) 至 [334](334-slice-gain.md) 的定义取 $W$ 为全体，$K$ 为全空间，$h=1/\alpha,\ \gamma=\min(1,h-1),\ s=s_0\gamma$。取 $t=t_{j_*}\in[sT,sT+\epsilon]$，$x=z(t)$。写 $Z_i=\langle a_i,Y\rangle$，$Y$ 为有限维标准高斯，原概率为 $P$。令
$$
 A=\frac1m\sum_i a_i a_i^\top,\qquad
 v_i=T^2\langle a_i,Aa_i\rangle=\frac{T^2}{m}\sum_j r_{ij}^2 .
$$
由 (1) 前两条有
$$
 0\le v_i\le C_1,\qquad
 c_0\le\frac1m\sum_i v_i=T^2\operatorname{tr}(A^2)\le C_1 .
$$
这里用 $y^2\le C_\nu e^{\nu y}$。下文常数只依赖固定参数，可逐次改变。

只为估计事件概率，暂将 $Y$ 的分布改为
$$
 Q=N(0,I+\theta T A),\qquad
 \theta=\frac{16(1+\log(2h))}{s c_0}+1 .
$$
由于 $h\le2$ 时 $\gamma\ge\ell^{-1/3}$，而 $h>2$ 时 $\gamma=1$，总有 $1\le\theta=O(\ell^{1/3})$。

取独立标准正态 $N_i$，仍与 $Y$ 独立，写 $X_i=b Z_i+\sigma N_i$。在 $Q$ 下，$X_i$ 方差为 $1+u_i$，其中 $u_i=b^2\theta v_i/T=o(1)$。由 $R_{\rm haz}(y)=2\phi(y)/G(y)\ge y$，
$$
 \frac{G(x/\sqrt{1+u_i})}{G(x)}
 \ge\exp\left(\frac{x^2 u_i}{2(1+u_i)}\right)
 \ge \exp(s\theta v_i/8),
$$
使用 $x^2\ge t\ge sT,\ b^2\ge1/2,\ 1+u_i\le2$。故由 Jensen 不等式
$$
 \mathbb E_Q B(t)\ge\exp(s\theta c_0/8)\ge2h .\tag{3}
$$

## 3　倾斜后的二阶矩

$B(t)^2$ 的每项都用两个独立的新增噪声，包含相同下标的情形。由 Cauchy，
$$
 T|\langle a_i,Aa_j\rangle|\le \sqrt{v_i v_j}/T\le C_1/T .
$$
因此两项在 $Q$ 下标准化后的绝对相关 $r'$ 至多 $r_{ij}+C_1\theta/T$，共同可用的门槛下界为 $x'=x/\sqrt{1+C_1\theta/T}$。

若 $r_{ij}\le1/4$，最终 $r'\le1/2$。对绝对相关不超过 $r'$ 的两个标准正态，绝对值同时超过 $x'$ 的概率至多
$$
 C(1+x')^{-2}\exp[-(x')^2/(1+r')] .
$$
事实上在每个符号象限，二元密度的负对数除常数外为凸二次式，在 $(x',x')$ 的值至少是 $(x')^2/(1+r')$，两偏导至少是 $x'/(1+r')$。积分其支撑平面给出的指数上界即可，这里 $x'\ge1$。除以 $G(x)^2$，用 Mills 下界，得到
$$
 C\exp\{x^2-(x')^2/(1+r')\}
 \le C\exp(4sT r_{ij}+C_2\theta).
$$
因为 $x^2\le2t\le4sT$ 且 $1-1/[(1+a)(1+b)]\le a+b$ 对非负 $a,b$ 成立。由 (1) 和 $4s<\nu$，这些项的平均至多 $C e^{C_2\theta}$。

其余位置的有序对比例至多 $C_0 e^{-\nu T/4}$，每项直接用 $e^{2t}\le e^{4sT}$。因 $4s<\nu/4$，其总贡献趋零。故 $\mathbb E_Q B(t)^2\le C e^{C_2\theta}$。由 (3) 及 Cauchy，
$$
 Q(B(t)\ge h)\ge e^{-C_3\theta} .\tag{4}
$$

## 4　回到原概率

令 $\lambda_k$ 是 $T A$ 的特征值，故 $\sum_k\lambda_k^2\le C_1$。在 $Q$ 下，用独立标准正态 $G_k$ 表示各主轴坐标，得到
$$
 \log\frac{dQ}{dP}
 =\tfrac12\sum_k\{\theta\lambda_k-\log(1+\theta\lambda_k)\}
 +\tfrac{\theta}{2}\sum_k\lambda_k(G_k^2-1).
$$
第一项至多 $C_1\theta^2/4$。取固定 $a>0$ 满足 $2a\sqrt{C_1}\le1/2$，则
$$
 \log\mathbb E_Q\exp\{a\sum_k\lambda_k(G_k^2-1)\}
 =\tfrac12\sum_k[-\log(1-2a\lambda_k)-2a\lambda_k]\le2a^2 C_1 .
$$
因此可取固定 $C_4$ 足够大使 $Q(\log(dQ/dP)>C_4\theta^2)\le e^{-C_3\theta}/2$。与 (4) 取交并按似然比换回，得
$$
 P(E_{j_*})\ge P(B(t)\ge h)\ge e^{-C_5\theta^2} . \tag{5}
$$
第一步由 $M(t)\ge B(t)$ 且 $h_0<h$。这里的似然比在底层高斯空间内计算，未对可能奇异的 $R$ 求逆。

## 5　合并

334 式 (2) 与 (5) 给出 $J\ge c\gamma^3 e^{-C_5\theta^2}-O(T^{-1})$。正项至少为 $c\ell^{-1}e^{-C_6\ell^{2/3}}$，它与 $\epsilon=T^{-1/200}$ 之比趋于无穷。因 $h_0>1$，由 [333 式 (5)](333-window-bound.md) 得到 (2)。在固定闭子区间内，$\gamma$ 有正下界，$\theta$ 有固定上界，故余量可取为正常数。

## 6　固定显著性水平允许更小的平均相关平方

在固定闭区间 $[u,v]\subset(0,1)$ 内，若把 (1) 第一条右侧换成 $c_0\ell^{-1/3}$，仍有 $F(\alpha)<\alpha$。在这种放宽下，本文不给与 $m$ 无关的余量。证明只需在 $\theta$ 的定义里用 $c_0\ell^{-1/3}$ 替代 $c_0$。此时 $s$ 有固定正下界，故仍有 $\theta=O(\ell^{1/3})$，(3) 的指数下界也不变，第 3、4 节只用 $v_i$ 的统一上界，故第 5 节的比较仍成立。

例如同一例子中用 $T^{-1}\ell^{-1/6}$ 替代 $T^{-1}$，即使所有非对角相关都是 $o(1/\log m)$，也能在任意固定显著性水平给出严格不等式。
