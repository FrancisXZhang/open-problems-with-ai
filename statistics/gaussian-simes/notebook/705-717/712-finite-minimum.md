# 712　修正后的最小元只含有限条单位直线

2026-12-15。条件定理，解析证明草稿待独立复核。用 [711](711-line-reward.md) 的 $\kappa,M,\mathcal K$ 和 $F_\epsilon$。给定公共序列 $Y$，球内向量 $x$ 对应
$$
 P_x=2\bar\Phi\left(\left|\langle x,Y\rangle+\sqrt{1-\|x\|^2}\,N\right|\right),
 \quad N\sim N(0,1)
$$
其中 $N$ 独立。$J(x)$ 是 [634](../630-635/634-active-directions.md) 的方向分数。取固定 $D$ 足够大。若一般猜想存在有限严格反例，则所有充分小的 $\epsilon>0$ 都给出以下结论。

**定理。** 每个 $F_\epsilon$ 最小元都集中在有限条不同的单位直线上。任意选其代表 $u_1,\ldots,u_n$，合并同一直线的质量为 $a_1,\ldots,a_n$，则
$$
 \boxed{\begin{aligned}
 &a_i\ge\epsilon,\quad n\le M/\epsilon,\quad
 m_0\le Q+\kappa A\le m_0+\epsilon M(M+2D)<1,\\
 &J(u_i)=\kappa-2D\epsilon-2\epsilon a_i,\qquad
 J(x)\le\kappa-\epsilon
   \quad(\|x\|\le1,\ x\notin\{\pm u_1,\ldots,\pm u_n\}).
 \end{aligned}} \tag{1}
$$
允许高斯相关矩阵奇异。这里的方向数上界依赖于修正量。没有证明 $\epsilon=0$ 时能选出有限支撑的最小元。尤其不能用 (1) 给任意原始反例的阶数设上界。

## 1　一个统一的单点估计

对 $\mathcal K$ 中的任意参数和任意 $a=A\mu$，若 $J(x)\ge\kappa/2$，则存在只依赖 $\mathcal K,\kappa$ 的 $C$ 使
$$
 Q(a+h\delta_{\hat x},c)-Q(a,c)\le-hJ(x)+C h^2,\qquad 0<h\le1. \tag{2}
$$
这里 $\hat x=x\oplus\sqrt{1-\|x\|^2}\,e$，$e$ 是额外的单位向量，加入公共坐标。旧的 $a$ 一同等距嵌入，新的方向给出一个实际的随机 p 值。对内部 $x$ 这与增加一个仍含独立私有噪声的参数不同。

先由 [641 式 (1)](../636-649/641-explicit-score.md) 得 $e_\mu(x)\ge\lambda>0$ 一致成立。于是至少 $\lambda/2$ 的方向质量满足 $|\langle x,w\rangle|\ge\sqrt{\lambda/2}$。[655 式 (2)](../653-670/655-gaussian-boundary.md) 给出
$\mathbb E[e^{-B^2/4}/P_x]\le C_1$，其中 $B=\sup_t A\nu_\mu([0,t])/\sqrt t$。按 [654 式 (1)](../653-670/654-conditional-boundary.md) 先给定数据和 $P_x$，再取期望，得到
$$
 \Pr\{D_{\rm pass},\ m(P_x)\le s\}\le128 C_1s.
$$
$D_{\rm pass}$ 是 [650](../650-652/650-one-point-increment.md) 中的通过事件，与本篇常数 $D$ 区分。于是该篇定义的 $R_{P_x}(h)$ 至多为
$$
 C_2\int_0^1 s^{-1/2}\min(1,h^2/s)\,ds\le4C_2 h .
$$
在 [650 式 (2)](../650-652/650-one-point-increment.md) 中，$k_c$ 和前两阶 $c$ 导数在所用紧正参数区间有共同上界，这由指数 $e^{-c^2/(2z)}$ 直接得到。$N_{P_x}$ 也有一致上界。故将精确公式在 $h=0$ 展开即得 (2)，一次项由该篇式 (1) 确定。此处只需要上界，不需要依方向一致的二阶极限。

## 2　沿已有质量缩小，沿任意方向增加

固定 $D>C+1$，其后只取充分小的 $\epsilon$，使 [711](711-line-reward.md) 成立、$A+\epsilon<M$ 且 $2(M+D)\epsilon<\kappa/2$。记
$$
 b_x=\begin{cases} a(\{x,-x\}),&\|x\|=1,\\0,&\|x\|<1.\end{cases}
$$
增加 $h\delta_{\hat x}$ 只改变质量为 $b_x$ 的那条单位直线的奖励，包括从零开始的情形。由 [650](../650-652/650-one-point-increment.md) 的右导数，最小性给出
$$
 J(x)+g_\epsilon'(b_x)\le\kappa \qquad(\|x\|\le1). \tag{3}
$$
反方向将 $a$ 整体变为 $(1-t)a$。按 [634 第 3 节](../630-635/634-active-directions.md) 的一阶公式和独立项重新分组，$Q$ 关于 $t$ 在零点的右导数是 $\int J\,da$。该导数公式对任意起始测度成立。奖励的导数为 $-\int g_\epsilon'(b_x)\,da(x)$，因 $g_\epsilon'(0)=0$ 且导数有界。故
$$
 \int\big(J(x)+g_\epsilon'(b_x)-\kappa\big)\,da(x)\ge0 .
$$
与 (3) 合用得 $a$ 几乎处处取等。到这里不需要把等式延伸至整个拓扑支撑。

## 3　曲率排除小质量

若 (3) 取等，则 $J(x)\ge\kappa/2$。假如 $b_x<\epsilon$，取 $0<h\le\epsilon-b_x$，有
$$
 g_\epsilon(b_x+h)-g_\epsilon(b_x)
   =h g_\epsilon'(b_x)+(D+\epsilon)h^2 .
$$
由 (2) 代入 $F_\epsilon$，一次项完全抵消，变化量至多 $(C-D-\epsilon)h^2<0$，矛盾。这同时排除了球内点、球面上单条直线质量为零的点和小原子。因为几乎处处取等，全部质量只能落在 $a_L\ge\epsilon$ 的直线上，条数至多 $M/\epsilon$。在每条正质量直线上分数与符号无关，(3) 取等给出 (1) 的等式。

若 $b_x=0$ 且 $J(x)\ge\kappa/2$，改取 $h=\epsilon$。同一计算给出
$0\le\epsilon(\kappa-J(x))+(C-D-\epsilon)\epsilon^2$，故 $J(x)\le\kappa-\epsilon$。若分数较低，这个界自动成立。最小值误差由 [711](711-line-reward.md) 直接得到。

本结论对辅助模型保留了与任意新增方向比较的条件。原问题的最小值能用有限表逼近，单凭这件事并不能保证逼近表满足这些变分条件。
