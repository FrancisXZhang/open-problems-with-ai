# 716　决定接受概率的前缀与二阶导数的恒等式

2026-12-15。解析证明草稿待独立复核。沿用 [714](714-tie-derivative.md) 的 $U(p)$，下标 $U_i$ 对 p 值求导。对 $Q$ 的下标则按 [713](713-weight-curvature.md) 对参数 $a_i$ 求导，$a_0=c$。令
$$
 R_a(t)=\sum_{i=1}^n a_i\mathbf1_{\{P_i\le t\}},\qquad H=A+c .
$$
这里 $R_a$ 记录累计参数，不是相关矩阵。对任意有限个几乎必然互异的随机 p 值，分布不随参数变化且落在 $(0,1)$，均有
$$
 \boxed{\quad
 2\,\mathbb E\sum_{j=1}^n \big(R_a(P_j)-H P_j\big)U_j(P)
   =\sum_{i=0}^n a_i(Q_{ii}-H Q_i)+2Q_0 .
 \quad} \tag{1}
$$
特别地，在 [712](712-finite-minimum.md) 的最小元处，
$$
 2\,\mathbb E\sum_j \big(R_a(P_j)-H P_j\big) U_j(P)
 \ \ge\ 2\epsilon A+H\sum_{i>0} a_i J_i
 \ \ge\ 2\epsilon A+\kappa H A/2. \tag{2}
$$
因为 [713 式 (1)](713-weight-curvature.md) 给出 $Q_0=0$ 和各个对角二阶导数的下界。固定 $\kappa$ 时 (2) 有不随修正量趋零而消失的正下界。这里没有推出这个量在所有高斯表上都非正。

## 1　移动质量的两个积分

固定一份互异的 $p$，记 $w$ 为 [714](714-tie-derivative.md) 的单纯形密度，$D_p$ 为按这些 $p$ 接受的质量集。在前缀坐标中对导数积分，得到
$$
 \begin{aligned}
 \int_{D_p}\partial_{v_i} w\,dv
     &=\sum_{j:p_j\ge p_i} U_j(p) \qquad(i>0),\\
 \int_{D_p}\sum_{i>0}\partial_{v_i}(v_i w)\,dv
     &=\sum_j p_j U_j(p).
 \end{aligned} \tag{3}
$$
第一式中增加 $v_i$ 会移动从其名次开始的全部前缀，导数是相应 $\partial_{s_k}$ 的和。第二式中 $v$ 的整体缩放也是前缀的整体缩放，散度不变。在 $s_k=p_{\pi(k)}$ 上，系数正好是该阈值。两式中的 $v_0=1-\sum_{i>0}v_i$ 随 $v_i$ 改变。密度在单纯形外光滑补零，故没有其他面项。

## 2　直接校验被积函数

在单纯形内部写
$$
 q_i=\frac{\partial_{a_i}w}{w}
     =H+\frac{\mathbf1_{\{i>0\}}}{a_i}-\frac{a_i}{v_i},
 \qquad
 h_i=\frac{\partial_{a_i}^2 w}{w}
     =q_i^2+1-\frac{\mathbf1_{\{i>0\}}}{a_i^2}-\frac1{v_i}.
$$
另令 $d_i=2\partial_{v_i}\log w$，则
$$
 d_i=-3/v_i+a_i^2/v_i^2+3/v_0-c^2/v_0^2 .
$$
由 $q_i,h_i$ 的显式式子或作下列整理，
$$
 \begin{aligned}
 d_i&=h_i-h_0-2Hq_i+2(H-1/c)q_0+2H/c ,\\
 2n+\sum_{i>0}v_i d_i
 &=2A/c-\sum_{i>0}a_i q_i+(2H-c-2/c)q_0-h_0 .
 \end{aligned}
$$
第二行用 $\sum_{i>0}a_i^2/v_i=AH+n-\sum_{i>0}a_i q_i$ 和 $c/v_0=H-q_0$。第一行乘 $a_i$ 求和，减去 $H$ 倍第二行，得到
$$
 \sum_{i>0}a_i d_i-H\left(2n+\sum_{i>0}v_i d_i\right)
   =\sum_{i\ge0}a_i(h_i-Hq_i)+2q_0 .
$$
乘 $w$ 在 $D_p$ 上积分再对数据平均，左边用 (3)，右边在积分下求导，得到 (1)。所有参数正，固定阶导数的支配同 [713 第 1 节](713-weight-curvature.md)。

## 3　两个特例

若各检验相互独立，$Q$ 恒等于 1，故左侧为零，尽管每个 $U_j$ 严格为正。这个抵消用到了 $R_a(P_j)$ 中包含第 $j$ 项本身。若只有一个检验，$P$ 的边际仍均匀，则 $\mathbb E U_1(P)=H/c$ 以及 $\mathbb E[P U_1(P)]=A/c$，再次得到零。由一般正号条件走到矛盾，仍需利用高斯依赖和最小性。
