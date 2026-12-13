# 135　允许固定个数的分散线性约束，充分大项数下的全部水平

2026-12-13。**局部证明草稿，未经独立审查或形式验证。** 这里试将 [129](129-bounded-spectrum.md) 的结论推到一部分奇异相关矩阵。依赖 [131](131-projected-noise.md) 至 [134](134-singular-small.md) 及 129 指出的基本估计。一般猜想仍在研究。

## 1　命题与例子

固定 $0<\ell<1<L<\infty$，正整数 $h$ 和 $B\ge1$。允许 $m$ 维相关阵 $R$ 满足
$$
\boxed{\qquad \ell(I-P)\preceq R\preceq L I,\qquad
P=P^\top=P^2,\qquad \operatorname{rank} P\le h,\qquad
\max_i P_{ii}\le B^2/m.\qquad}\tag{1}
$$
则存在只依赖 $\ell,L,h,B$ 的 $c>0$ 和 $M<\infty$，使每个 $m\ge M$、每个满足 (1) 的 $R$、每个 $0<\alpha<1$ 都有
$$
\boxed{\quad
\alpha-P_R\{\exists j:p_{(j)}\le j\alpha/m\}
\ \ge\ c\,\mu\frac{\alpha^2(1-\alpha)}{1+m(1-\alpha)^2},
\qquad
\mu=\frac1m\sum_{i<l}R_{il}^2 .
\quad}\tag{2}
$$
仍为 $Z\sim N(0,R),\,p_i=2\Phi(-|Z_i|)$。非独立时严格。秩零为 129 的情形。对每个固定正秩取 $P=UU^\top$，列为标准正交向量，假设与 131 式 (1) 相同。秩只有有限种，故可固定秩证明。

例如取独立标准正态 $X_i$，令
$$
Z_i=(X_i-\overline X)/\sqrt{1-1/m}.
$$
此时 $\sum Z_i=0$，$R=m(I-P)/(m-1)$，$P=\mathbf1\mathbf1^\top/m$，每对相关为 $-1/(m-1)$。取 $h=B=1,\ell=1/2,L=2$。有 $\mu=1/[2(m-1)]$，(2) 给出充分大项数后全部水平的严格余量。更一般地，令 $U$ 由归一化 Walsh 阵的任意固定 $h$ 列组成，每个投影对角为 $h/m$，则 $R=(I-UU^\top)/(1-h/m)$ 同样适用。还可允许正交补上不相同的有界正特征值，只要保持相关阵对角和 (1)。

门槛没有数值化。一个只涉及少数坐标的精确约束，例如 $Z_1=Z_2$，通常不满足这里的投影对角上界。实际上任何 $R$ 的零特征向量必须属于 $\operatorname{range}(P)$。不能仅凭零特征值个数少就套用 (2)。

## 2　固定支撑和极小参数

沿用 [129](129-bounded-spectrum.md) 的 $\delta,t,w,F_R,D_2,\mathcal L(w)$。依照该篇的反证，若 (2) 失败，可取一列 $m\to\infty$、$\mu>0$ 使左侧除以 $\mu\alpha^2\delta/(1+m\delta^2)$ 的上极限不超过零。由 [134 第 4 节](134-singular-small.md)，只需考虑 $w\to0$。当 $\|R-I\|_{\rm op}\le1/2$ 时直接用 [118](118-spectral-all-levels.md)，故可设 $\mu\ge1/(8m)$。

取 $\ell'=\ell/2,\ \kappa=\ell'/100$。给定任意固定 $K$，当 $m$ 足够大后所有大小至多 $K$ 的主子阵谱都在 $[\ell',L]$。每行平方和至多 $L^2$。对 $D_I$ 使用 [131 式 (6)](131-projected-noise.md) 所述的点质量差分，不要求整个阵有密度。于是由 [116 第 1 节](116-many-positions.md) 和 [124](124-physical-projection.md)，
$$
D_2\ge c'\delta\alpha w^\kappa\mathcal L(w)\ge c'\delta\alpha\mu w^{1+\kappa},
\qquad
\sum_{3\le |I|<K}|D_I|\le C_K\delta\alpha w^{2\kappa}\mathcal L(w).
\tag{3}
$$
这里 124 的复密度微扰只涉及支撑本身，强边计数和弱边图求和只用行平方和，均符合上述条件。

取 $A>3$ 使 $A\lambda_0>3$，其中 $\lambda_0$ 为 134 式 (1) 的参数。若 $\mu\le w^A$，则 $\alpha\ge1/2$，否则 $w\le2/m$ 与 $\mu\ge1/(8m)$ 矛盾。由 134 式 (1) 得 $\alpha-F_R\ge(1-o(1))D_2$。若 $\alpha\le m^{-P_0}$，$P_0=2L+2$，则由 [125 第 2 节](125-two-small-regimes.md) 的点质量耦合及高斯乘积界，同样得到该估计。该处的 $4^k\alpha^{k/L}$ 不要求高斯密度存在。于是仅剩
$$
\mu>w^A,\qquad w\to0,\qquad w\ge m^{-(P_0+1)},\qquad
\delta\ge c'/\sqrt m,\qquad \alpha\ge w/2 .
\tag{4}
$$

## 3　频率球内的有限支撑逼近

对任意固定 $D_0>0$，证明在 (4) 时存在固定 $K$ 使
$$
\alpha-F_R\ge \sum_{1\le |I|<K} D_I-C\delta w^{D_0} .\tag{5}
$$
参照 [128](128-truncate-support.md)，下面列出引入频率后的全部估计。

在 131 的表示中，把 $X$ 固定在 [132](132-complex-features.md) 的基础事件 $\mathcal C$ 上。异常标签为 $E$，$l=|E|\le m/4$，普通标签为 $G$，个数 $n=m-l$。取球 $\mathcal B_m$ 为 $\rho\le T_0\sqrt{\log m}$，$T_0$ 待最后选。对固定的异常位置 p 值向量 $\boldsymbol p$，普通位置上恰用 $k$ 个差 $Q_i^y-\mathsf U$ 的积分之和为
$$
H_k(X,y;\boldsymbol p)=
\sum_{\boldsymbol k:\ \sum k_j=k}
 b_{\boldsymbol k}(\boldsymbol p)\,a^d\,P_{\boldsymbol k,n}(z_G(y)),
$$
其中 $b_{\boldsymbol k}(\boldsymbol p)$ 是 [127](127-fixed-outsiders.md) 未除以 $\delta$ 的独立接受投影。与 128 式 (2) 一样，这是逐个固定 $X,y$ 的平方可积展开，复系数由 131 式 (2) 得到。虽有 $l$ 个异常点，$b$ 的上界对它们的取值一致。

先由 132 式 (3) 和 (4) 的 $w$ 下界选固定整数 $J$ 与常数 $B_1$，使
$$
\mathcal E=\mathcal C\cap\{l\le J,\ T\le B_1\sqrt{\log(1/w)}\},
\qquad P(\mathcal E^c)\le C w^{2D_0+2}.
$$
这一步不依赖 $K,T_0$。在 $\mathcal E$ 上，132 式 (5) 给出的次数代价为 $(a/q)^d\exp(C\sqrt d\log(2+d))w^{-B_2}$，其中 $B_2$ 是固定常数。取 $a/q<s<1,\ \beta=(1-s)/(1+s)$，再选 $k_0\ge4$ 使 $k_0\beta/4>D_0+B_2+1$。在 $k_0\le k\le w^{-\beta/16}$ 用 127 式 (2)，$(C_{J,s} k)^{2k}w^{k\beta/2}\le w^{k\beta/4}$，再按 $a/(qs)<1$ 求和。更大的 $k$ 用 127 式 (1) 和 $d\ge k$ 的几何尾界。由此
$$
\sup_{\boldsymbol p}\sum_{k\ge k_0}|H_k(X,y;\boldsymbol p)|\le C\delta w^{D_0}.
$$

令 $K=k_0+J$。球上每个异常位置的复差总变差至多 $1+e^{B^2\rho^2/(2m)}\le3$。对异常子集分别取差或均匀测度，原支撑至少 $K$ 时普通位置至少有 $k_0$ 个。因此在 $\mathcal E$ 上
$$
\left|J_X(y)-\sum_{|I|<K} d_I(X,y)\right|\le 4^J C\delta w^{D_0}.
\tag{6}
$$
$4^J$ 为按所有异常子集加总后的代价。

在 $\mathcal C$ 上对固定 $k<K$ 用 132 式 (5) 中的 $\sqrt k(1+T)$ 和 127 式 (1)，得到 $|H_k|\le C_K (1+l)\delta e^{C_K T}$。补回的异常子集大小小于 $K$，每项变差代价至多 $3^K$。故
$$
\left|\sum_{|I|<K}d_I(X,y)\right|\le C_K(1+l)^{K+1}\delta e^{C_K T}.
$$
由 132 式 (3) 和 Cauchy，除 $\delta$ 后有一致二阶矩上界。于是 $\mathcal C\setminus\mathcal E$ 上的绝对积分至多 $C_K\delta w^{D_0+1}$。在 $\mathcal C^c$ 上直接取 $C_K m^K$，因其概率小于任意固定负幂，(4) 保证仍为 $o(\delta w^{D_0})$。这些界对球上一致。

现在 $K$ 已固定，可取 $D>(P_0+1)D_0+1$，再取 $T_0$ 足够大，同时满足 131 式 (3) 及该篇第 3 节的有限支撑尾积分要求。先取真实的 $P(A)\ge E[\mathbf1_{\mathcal E} P(A\mid X)]$，用 131 式 (3) 转成球内积分，应用 (6) 并在例外集上补回有限支撑和，得到
$$
P(A)\ge E_X\int_{\mathcal B_m}\sum_{|I|<K}d_I(X,y)\,\Phi_h(dy)-C\delta w^{D_0}.
$$
最后用 131 式 (6) 补回整个频率空间。扣除空集贡献 $\delta$ 即得 (5)。截断阶数的选择独立于球半径常数，故没有用增加半径后失效的界。

## 4　结束合并

取 $D_0=A+4$，由 (3)、(4)、(5)，三元以上固定支撑绝对值和为 $O(w^\kappa D_2)$，截断误差为 $O(w^{2-\kappa}D_2)$。所以全部 $w\to0$ 的剩余序列都满足 $\alpha-F_R\ge(1-o(1))D_2$。再用 [129 第 4 节](129-bounded-spectrum.md) 的粗二元下界，该处仅需每对 $|R_{il}|\le1-\ell'$，得到与反证假设的矛盾。这给出 (2)。

**还缺什么。** (1) 要求坏方向总数有界、每个坐标在这些方向上的投影足够小。若约束集中在少数几个坐标，131 的傅里叶高频估计和 133 的小主子阵论证都可能失去依据。若约束数量随 $m$ 增长，还需同时控制频率空间的维数和公共部分的迹。全体任意大小的相关矩阵仍未解决。
