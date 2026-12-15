# 715　相关矩阵的一阶条件与接受后的协方差

2026-12-15。条件定理，解析证明草稿待独立复核。采用 [712](712-finite-minimum.md) 的有限最小元及 [714](714-tie-derivative.md) 的记号。令 $u_i$ 为不同单位直线的代表，张成 $\mathbb R^r$，$Z_i=\langle u_i,Y\rangle$，$Y\sim N_r(0,I)$。

## 1　方向可以任意换，包括合并

固定 $a_i,c$ 后，当前的 $R$ 在所有同阶相关矩阵中使 $Q$ 取全局最小。确实，只改变方向时，如果出现同一直线上的新合并，[711](711-line-reward.md) 的奖励不减；没有合并则不变。$F_\epsilon$ 的全局最小性要求新 $Q$ 至少和旧值一样大。更精确地，对任意新方向 $v_i$ 及其 Gram 矩阵 $S$，
$$
 Q(S)-Q(R)\ge 2\epsilon\sum_{\substack{i<j\\ v_i=\pm v_j}}a_i a_j .
$$
这是仅保留奖励中的平方项得到的。合并的检验有共同 p 值，接受只看总质量；同组的独立时间可以按 [615 式 (3)](../615-629/615-critical-density.md) 卷积，故无论按合并前后哪种表计算都给出同一个 $Q(S)$。

## 2　对任意新坐标的比较

用 [714 式 (3)](714-tie-derivative.md) 的 $C_{ij}$ 定义实对称矩阵
$$
 L_{ij}=C_{ij}\quad(i\ne j),\qquad
 L_{ii}=-\sum_{j\ne i}\rho_{ij} C_{ij}.
$$
则
$$
 \boxed{\qquad L\succeq0,\qquad LR=0,\qquad
 \operatorname{rank} L\le n-r .\qquad} \tag{1}
$$
任取实向量 $b$。在垂直于所有 $u_i$ 的一个新单位方向 $e$ 上，令
$$
 v_i(t)=\sqrt{1-tb_i^2}\,u_i+\sqrt t\, b_i e
$$
对充分小的 $t>0$ 定义。将 [714 式 (4)](714-tie-derivative.md) 用于连接 $R$ 和 $S(t)=\operatorname{Gram}(v_i(t))$ 的线段。此时端点附近无重复直线，公式可由连续性取到整条线段。除以 $t$ 取极限得
$$
 0\le\sum_{i<j} C_{ij}
 \left(b_i b_j-\frac{b_i^2+b_j^2}{2}\rho_{ij}\right)=\frac12 b^\top L b.
$$
而 $\operatorname{tr}(LR)=0$ 由对角定义成立。两者半正定，故 $\|L^{1/2}R^{1/2}\|_{\rm HS}^2=0$，得到 (1)。特别是满秩时每个 $C_{ij}=0$。一般情形不能据此逐项置零。

对任意指标子集 $T$，在 (1) 中用只保留 $T$ 行列的 $R$ 与 $L$ 取迹，内部项相消，得到
$$
 \sum_{i\in T,\ j\notin T}\rho_{ij} C_{ij}\le0 . \tag{2}
$$
这个符号也可用把 $T$ 与其余方向改成独立两组的线段得到。

## 3　不用二阶分布导数的另一种必要条件

记
$$
 D_i=\operatorname{sgn}(Z_i)g(|Z_i|)U_i(P),\qquad
 T_i=\mathbb E[Z_i D_i]>0 .
$$
若将一个 $u_i$ 沿球面以速度 $h\perp u_i$ 转动，$Q$ 的导数为 $-\mathbb E[D_i\langle h,Y\rangle]$。各 p 值几乎必然互异且对应的投影非零，[714 第 1 节](714-tie-derivative.md) 中的 Lipschitz 界给出可积支配。两侧均可转动，故
$$
 \mathbb E[Y D_i]=T_i u_i,\qquad
 \mathbb E[Z_j D_i]=\rho_{ij} T_i. \tag{3}
$$
令 $\mathbb E_\circ$ 表示以 $U(P)/Q$ 为密度相对于标准高斯的平均，中心对称性使均值仍为零。用高斯分部积分得到
$$
 \boxed{\qquad
 Q\operatorname{Cov}_\circ(Y)
   = Q I_r-\sum_i T_i u_i u_i^\top\ \succ0 .
 \qquad} \tag{4}
$$
实际上 $\nabla_Y U=-\sum_i D_i u_i$ 几乎处处，将其代入
$\mathbb E[(YY^\top-I_r)U]=\mathbb E[Y(\nabla_Y U)^\top]$ 后用 (3) 即得。对 Lipschitz 函数可逐坐标按绝对连续性积分。正定性因 $U>0$ 几乎处处成立，取足够小的全部正质量即可通过。由 (4) 得
$$
 \sum_j \rho_{ij}^2 T_j<Q\quad\text{对每个 }i,\qquad
 \sum_i T_i<rQ .
$$
这里 (4) 描述按辅助接受权重重新加权的高斯协方差。它与 [713 式 (2)](713-weight-curvature.md) 中在单纯形上求逆质量的协方差是两个不同的矩阵。
