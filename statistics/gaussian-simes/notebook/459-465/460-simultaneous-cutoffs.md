# 460　为所有检验同时选出截止时间

2026-12-14。解析证明草稿，待独立复核。给任意相关矩阵选出一组确定性时间，既能控制过晚的贡献，又能控制较早时刻的成对相关。没有要求先知道如何分组。

## 1　结论

沿用 [459](459-retained-pairs.md) 的记号。令 $W_i=-\log(2\bar\Phi(|Z_i|))$，$z(t)=\Phi^{-1}(1-e^{-t}/2)$，则每个 $W_i$ 为均值 1 的指数变量。对任意下标集 $I$ 令
$$
 H_I(t)=e^t\sum_{i\in I}w_i\mathbf1_{\{W_i\ge t\}},\qquad
 \beta_I=\sum_{i\in I}w_i,\qquad
 v=\sum_{i,j}w_iw_j r_{ij}^2 .
$$
固定 $0<\delta<1/2,\ K>e^2/(1-\delta)$。存在确定性实数 $1\le s_i\le\log(K/w_i)$ 同时满足
$$
 \boxed{\quad
 \sum_{i,j}w_iw_j \exp\{z(s_i)z(s_j)r_{ij}/4\}\le5K/\delta^2,\qquad
 \Pr\left(\sup_{t\ge0} H_{\{i:s_i+1\le t\}}(t)\ge l\right)
       \le e/K+e\delta/l\quad(l>0).
 \quad}\tag{1}
$$
还可保证对每个 $B\ge1$，
$$
 \boxed{\quad
 \beta_{\{i:s_i\le B\}}\le
 \frac{\sqrt{e^B v}}{1-e/K-\delta} .
 \quad}\tag{2}
$$
所以当 $v\to0$ 时，对固定 $K,\delta$，任意有界时间段内截止的检验总权重趋零。式 (1) 的指数系数只有 $1/4$，不够直接代入 [448 式 (1)](../448-458/448-variable-neighbours.md)。

## 2　同时指定条件概率

对长方体 $\prod_i[1,\log(K/w_i)]$ 中的 $s$ 定义
$$
 D_s(Y)=\sum_i w_i e^{s_i}(W_i-s_i+1)_+,\qquad
 C_s=\{Y:D_s(Y)<K\},\qquad
 \psi_i(s)=\Pr(C_s\mid W_i\ge s_i).
$$
$W_i$ 是连续偶凸函数。事实上 $T(x)=-\log(2\bar\Phi(x))$ 在非负轴递增且凸，由 $T''(x)=T'(x)(T'(x)-x)\ge0$ 得到，后一步用 Mills 界。因此 $C_s$ 是中心对称开凸集。逐项积分给出 $\mathbb E D_s=e$，故 $\Pr(C_s^c)\le e/K$。

每条从原点出发的射线上，$D_s$ 一旦为正就严格递增，因至少一项的投影非零且该项已开始增加。因此 $\Pr(D_s=K)=0$，一维情形也成立。又 $\Pr(W_i=s_i)=0$，利用支配收敛及分母 $e^{-s_i}>0$ 可知 $\psi_i$ 连续。

在下端面 $s_i=1$ 有 $\psi_i\ge1-e^2/K>\delta$。在上端面 $s_i=\log(K/w_i)$，单独第 $i$ 项在 $W_i\ge s_i$ 时已使 $D_s\ge K$，故 $\psi_i=0$。将 $s+\psi(s)-\delta\mathbf1$ 逐坐标投影回长方体，这是连续自映射。由 Brouwer 不动点定理有一个不动点，上述严格符号排除所有边界面。所以存在
$$
 \psi_i(s)=\delta\qquad\text{对每个 }i .\tag{3}
$$
下文固定任意这样的解，记 $C=C_s$。无需唯一性或计算一个高维不动点的算法。

## 3　指数界与过晚项

取 $f_i=e^{s_i}\mathbf1_{\{W_i\ge s_i\}}$，$d_i=f_i\mathbf1_C$。有 $\mathbb E f_i=1$，$\sum_iw_i d_i\le\mathbf1_C D_s\le K$，$\lambda_i=\delta w_i$。现在用 459 式 (1) 得第一界。

对第二界，按 [449 第 4 节](../448-458/449-median-schedule.md) 的方法，令 $S_i(u)=e^u(W_i-u)_+$。在 $C$ 内按 $u$ 递增检查
$$
 \sum_{i:s_i\le u}w_i S_i(u)\ge l/e .
$$
每项在 $u=s_i$ 加入。[380 第 1 节](../377-382/380-quadratic-tail.md) 表明对任何中心对称开凸集 $A$，$\mathbb E[\mathbf1_A S_i(u)]$ 不随 $u$ 增加而增加，且在加入时至多为 $\Pr(A\mid W_i\ge s_i)$。每次检查后的继续区域是 $C$ 与已检查的凸函数严格下水平集的交。因此在继续区域更新旧项不会增大积分，加入新项最多增加 $w_i\delta$。以任意 $q<l/e$ 且 $q>0$ 作为停止门槛，在包含全部加入时刻的有限网格上，停止概率乘 $q$ 至多为 $\sum_i w_i\delta=\delta$。

若某时刻过晚项得分至少为 $l$，取 $u=t-1$ 就有上述和至少为 $l/e$。有正得分时 $t\ge2$。网格在各段加密并延伸到无穷，凸函数和在每个加入时刻右连续。令 $q\uparrow l/e$ 并加回 $\Pr(C^c)$ 得证。原始计数在有限个跳点之间递增或为零，向上跳点及向下跳点的界值都按包含端点计入，故正的最大值可取到。

## 4　小时间的总权重

令 $I=\{i:s_i\le B\}$，$U=\sum_{i\in I}w_i f_i$。对标准高斯投影的两个偶函数，其协方差的绝对值至多为 $r_{ij}^2$ 乘两个标准差。将中心化函数在标准正态正交归一 Hermite 基上展开，首个可能的次数为 2，同次 $n$ 的协方差因子是 $\langle a_i,a_j\rangle^n$，不同次为零。这由两个生成函数 $e^{tZ_i-t^2/2}$、$e^{uZ_j-u^2/2}$ 的乘积期望 $e^{tu\langle a_i,a_j\rangle}$ 得到。对系数使用柯西不等式即可，包括完全相关情形。

这里 $\operatorname{Var} f_i=e^{s_i}-1\le e^B$，所以 $\operatorname{Var} U\le e^Bv$。另一方面 $\mathbb E U=\beta_I$，$\mathbb E[\mathbf1_C U]=\delta\beta_I$。比较这两式，
$$
 (1-e/K-\delta)\beta_I
 \le (\Pr(C)-\delta)\beta_I
 \le \mathbb E|U-\beta_I|\le \sqrt{e^B v}.
$$
这给出 (2)。
