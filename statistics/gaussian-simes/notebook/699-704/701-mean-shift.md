# 701　私有噪声有统一正下界时的高斯平移

2026-12-15。解析证明草稿待独立复核。固定 [650](../650-652/650-one-point-increment.md) 的最小元，**本篇假设球面质量为零**。由 [688](../676-689/688-uniform-interior-gap.md)，有 $\rho<1$ 使 $\mu$ 几乎处处 $\|w\|\le\rho$。写 $\xi(Y)=A\nu_\mu$，$\nu_\mu$ 为给定公共正态序列 $Y$ 的条件测度。由 [664 开头](../653-670/664-distributed-variation.md) 和 $B<\infty$ 几乎必然有 $|\xi|_1<\infty$，按 [699](699-positive-derivative.md) 的范数记号。这里没有断言这个范数的期望有限。

## 1　单个均值方向的导数

令 $0<\|x\|<1$，$\tau_x=\sqrt{1-\|x\|^2}$，$X_x=\langle x,Y\rangle$。取独立标准正态 $N$，写 $P_x=G(|X_x+\tau_xN|)$。定义三个随机测度
$$
 \begin{aligned}
 R_x(E)&=\mathbb E_N \mathbf1_{\{P_x\in E\}},\\
 U_x(E)&=\tau_x^{-1}\mathbb E_N[N\mathbf1_{\{P_x\in E\}}],\\
 V_x(E)&=\tau_x^{-2}\mathbb E_N[(N^2-1)\mathbf1_{\{P_x\in E\}}].
 \end{aligned}
$$
$R_x$ 的累积函数就是先前的 $R_x(t)$。$U_x,V_x$ 是固定方差时分别对均值求一阶和二阶导数，二者总质量都为零。它们几乎必然有有限的负一次矩，给定 $Y$ 后由 $\tau_x<1$ 和 $G(|z|)\ge c_\epsilon e^{-(1+\epsilon)z^2/2}$ 得到，取 $(1+\epsilon)\tau_x^2<1$。

对单位向量 $a$，记 $\partial_a$ 为将公共序列改为 $Y+h a$ 的导数。则
$$
 \partial_a R_x=\langle a,x\rangle U_x,\qquad
 \partial_a U_x=\langle a,x\rangle V_x .
$$
另外，令 $D_x[a]$ 为保持 $Y$ 不动而把 $x$ 改为 $x+h a$ 的导数，$Y_a=\langle a,Y\rangle$。由正态密度对方差的导数等于对均值二阶导数的一半，
$$
 D_x[a]R_x=Y_a U_x-\langle a,x\rangle V_x . \tag{1}
$$

## 2　对零附近权重的控制

固定 $0<r<1$。当 $\|x\|\le r$ 时，对 $R_x,U_x,V_x$ 的 $|\cdot|_{1/2}$ 范数有一致有界的 $2+\epsilon_r$ 次矩，对平移 $Y+h a,\ |h|\le1$ 也成立。这里的范数上界允许 $x=0$。只须考虑
$$
 \mathbb E_N[(1+N^2)P_x^{-1/2}] .
$$
先平方，用独立的 $N_1,N_2$，两个相应的未平移正态方差为 1，相关为 $\|x\|^2\le r^2$。由上面的高斯尾下界及均值偏移有界，任意小的 $\delta>0$ 都允许将两个 p 值的负半次幂之积放大到
$$
 C_\delta\exp\left[\frac{1+\delta}4
       \left((X_x+\tau_x N_1)^2+(X_x+\tau_x N_2)^2\right)\right] .
$$
因为最大协方差特征值至多 $1+r^2<2$，可取 $\delta,\epsilon_r>0$ 充分小，使这个上界的 $1+\epsilon_r/2$ 次幂仍有严格的指数可积余量。两个私有正态的多项式因子可由 Hölder 处理。对平方后的条件期望用 Jensen 不等式即可。相同论证适用于任意固定次幂的多项式因子，也允许再乘 $Y_a$ 的固定次幂而适当减小 $\epsilon_r$。

因此第 1 节的导数均可在 $|\cdot|_{1/2}$ 范数的均方意义下使用。具体地，给定公共数据，对正态密度的参数使用微积分基本定理，再把测度送到 p 值坐标。沿固定小线段，密度及导数在加权总变差下逐样本连续，因方差在紧正区间内且至多为 1，权重只增长如 $C_\delta e^{(1+\delta)z^2/4}$。用第 2 节的高于二次的矩界得到均方连续，故差商也在均方下收敛。

## 3　混合测度的导数和有界近似

由 Jensen 不等式和上节对 $r=\rho$ 的一致界，
$$
 \frac{\xi(Y+h a)-\xi(Y)}h
 \longrightarrow M_a(Y)=A\int\langle a,w\rangle U_w\,d\mu(w)
 \quad\text{在 }|\cdot|_{1/2}\text{ 的均方下}. \tag{2}
$$
这里的收敛指差的加权总变差范数的平方期望趋零。对每个固定 $h$，平移后的 $\xi$ 也几乎必然有有限负一次矩，因为平移只改变 $Y_a$ 的分布，且与原分布等价。

将 $M_a$ 的定义中 $\langle a,w\rangle N/\tau_w$ 换为其截在 $[-b,b]$ 的值，得到 $M_{a,b}$。则
$$
 |M_{a,b}|\le b\xi,\qquad (M_{a,b})_*=0,\qquad
 \mathbb E |M_{a,b}-M_a|_{1/2}^2\to0\quad (b\to\infty). \tag{3}
$$
零总量由奇对称性，最后一步用第 2 节的可积支配。这里只在截断后使用负一次矩，未把 $M_a$ 本身当成由固定倍数的 $\xi$ 支配的测度。
