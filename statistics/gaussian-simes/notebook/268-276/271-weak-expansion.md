# 271　弱相关、权重不等时的两项展开

2026-12-13。解析证明草稿，待独立复核。一般双侧高斯 Simes 猜想仍未解决。未给出显式起始水平，也未核定文献优先权。

## 1　命题

固定 $L\ge1,\ 0\le\gamma<2$。设 $Z\sim N_m(0,R)$，$R$ 为任意半正定相关矩阵，允许奇异及任意相关符号。置 $p_i=2\Phi(-|Z_i|)$，取正权重 $w_i$ 合计为 1。记
$$
 F=\Pr\{\exists C\ne\varnothing:\ \max_{i\in C}p_i\le\alpha w(C)\},\qquad
 w(C)=\sum_{i\in C} w_i .
$$
设 $F_{ij}$ 是只允许在 $i,j$ 中选非空集的概率，保留原权重。再置
$$
 D_2=\sum_{i<j}[\alpha(w_i+w_j)-F_{ij}],\qquad
 T_2=\sum_{i<j}w_iw_j\rho_{ij}^2,\qquad a=\Phi^{-1}(1-\alpha/2).
$$
若 $m=1$，最大非对角绝对相关 $\mu$ 记为 0。主张存在只依赖 $L,\gamma$ 的常数 $\delta,\alpha_0,c_L>0$，使得在
$$
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma},
 \qquad \mu=\max_{i\ne j}|\rho_{ij}|\le\delta
 \tag{1}
$$
下，沿 $\alpha\downarrow0$ 一致有
$$
 \boxed{\quad\alpha-F=D_2+o(D_2),\qquad
 D_2\ge c_L a^2\alpha^2 T_2.\quad} \tag{2}
$$
因此对全部 $0<\alpha\le\alpha_0$ 有 $F\le\alpha$，且等号当且仅当 $R=I$。$D_2=0$ 时 (2) 第一式按恰好相等理解。

**等权原问题的用法。** 若原有 $n$ 项可合并为 $m$ 组，每组内绝对相关为 1，组间绝对相关至多 $\delta$，令 $w_i$ 为各组人数占比。组内双侧 p 值相同，补齐组员只增大门槛，故合并后概率不变。对于任意固定 $1\le\gamma<2$，只要 $n\le\alpha^{-\gamma}$，取 $L=\gamma$，任意组大小都满足两个权重条件。更一般地，$n\le\alpha^{-L}$ 时，只需最大组人数与平均组人数之比至多 $\alpha^{-\gamma}$。允许任意多的重复也可以直接检查 (1)。

**一个有区别的例子。** 取 $n=2\lfloor\alpha^{-3/2}/2\rfloor$。一半检验共用一个 p 值，另一半各用一条不同的方向，所有不同方向之间满足 (1) 的相关限制。合并后 $w_{\max}=1/2$，$w_{\min}=1/n$，$m=1+n/2$，可用 $L=\gamma=3/2$。此时 $\mathbb E|\{i\le m:p_i\le\alpha\}|=m\alpha\longrightarrow\infty$。还可令全部不同方向组成正单纯形，相关为 $-1/(m-1)$，相关矩阵的秩为 $m-1$。上述方向存在，例如对标准基向量减去它们的平均后归一化。也可用固定 $0<r<\delta$，每个不同方向由共同标准正态乘 $\sqrt r$ 加独立标准正态乘 $\sqrt{1-r}$ 得到。

[267](../262-267/267-two-pass.md) 对任意相关矩阵适用，其等权维数指数为 $19/20$，该篇的邻域条件也覆盖一些更大的系统。这里单独处理合并后相关较弱的情形。对于原始等权且各对相关已经很小的模型，[229](../229-growing-order.md) 允许任意固定维数幂次。本篇的用处在于极不等重的混合及 (2) 的相对误差。不能把等权例子中组内的完全重合直接放宽为近似重合。

## 2　截断及选取相关上界

取 $M=8L+10$。在 [268](268-light-mass.md) 和 [269](269-window-integral.md) 中依次选 $K,D,J,k_0$，再取足够小的 $\delta$，同时满足 [270](270-weak-coefficients.md) 两节的限制。所有选择仅依赖 $L,\gamma$。对
$$
 H_K=I_{[m]}-\sum_{|T|<K}B_T
$$
及任意至多四次的单项式 $P$，有 $|\mathbb E P(Z) H_K|\le C\alpha^M$。关键是只截去主要位置和门槛附近位置都已单独列出之后的高次项。其余坐标即使很多，在每条成功链里只通过几个质量和改变门槛。换元时一同移动分类系数，展开后对指示变量应用容斥。这是 269 式 (3) 所控制的误差。

若 $\mu\ge\alpha^{L+1}$，至少一对给出
$$
 D_2\ge c_L a^2 \alpha^{2+2L}\mu^2
 \ge c_L a^2\alpha^{4+4L}.
$$
所以 $\mathbb E H_K=o(D_2)$。这里尚未用到 $P$ 的非常数项。

## 3　余量可以任意小

令 $0<\mu<\alpha^{L+1}$，写 $E=R-I,\ Q_s=I+sE$，$0\le s\le1$。因 $m\mu\le\alpha$，整段严格正定，$A_s=Q_s^{-1}$ 的算子范数至多 2。记 $\varphi_s$ 为全阵高斯密度，$\ell_s=\log\varphi_s$。有
$$
 \begin{aligned}
 \ell_s'&=-\tfrac12\operatorname{tr}(A_s E)+\tfrac12 x^\top A_s E A_s x,\\
 \ell_s''&=\tfrac12\operatorname{tr}(A_s E A_s E)-x^\top A_s E A_s E A_s x,\\
 \partial_s^2\varphi_s&=\varphi_s[(\ell_s')^2+\ell_s''] .
 \end{aligned}
$$
方括号是至多四次的多项式，系数绝对值之和至多 $C m^6\mu^2$。确实，$\|E\|\le m\mu$，每项迹可用 $m$ 倍算子范数，二次型可用 $m^2$ 倍算子范数控制系数和。对每个固定维数与权重可在积分内求导，有界的 $H_K$ 不依赖 $s$。268 式 (2) 在整个线段上一致，逐单项式使用后得到
$$
 \left|\partial_s^2\mathbb E_s H_K\right|
 \le C m^6\mu^2\alpha^M .
$$
在独立点 $\mathbb E_0 H_K=0$，因为所有非空子系统的拒绝概率都是质量之和乘 $\alpha$。一阶导数也为零，因 $H_K$ 对各坐标分别为偶函数，而 $\ell'_0$ 是不同坐标乘积的线性组合。积分两次得
$$
 |\mathbb E H_K|\le C\mu^2\alpha^{M-6L}=o(D_2)
$$
由 $D_2\ge c_L a^2\alpha^{2+2L}\mu^2$ 及 $M-6L=2L+10$。因此不要求 $\mu$ 有任何正下界。

## 4　合并

单项期望之和为 $\alpha$，两项系数的期望之和为 $-D_2$。由 270 第 3 节，三项到 $K-1$ 项的期望绝对值之和是 $o(D_2)$。结合以上截断余项和 270 式 (1)，得到 (2)。若 $\mu=0$ 直接用独立等号。

## 5　复核范围

* [确定性分解](../checks/audit_window_sets.py) 与 [有限记录](../results/window-sets-checks.txt) 检查 268 式 (4)、投影后的链公式和布尔变量的消去。
* [有理数检查](../checks/audit_window_bounds.py) 与 [输出](../results/window-bounds-checks.txt) 核对若干参数选择、幂次余量及低侧权重线性式的 Taylor 次数。
* [实代数查询](../window-lemmas.smt2) 与 [输出](../results/window-lemmas-checks.txt) 核对选定的不等式。

这些复算均未形式化光滑分类、回归换元、支撑求和或极限。优先核查 269 第 2 节中在各模式分别取上确界时的唯一性和导数计数，以及极小相关时对多项式插入的使用。对固定 $0.05$ 水平、任意强相关或任意增长的权重比，本篇没有一般结论。
