# 256　用允许删去少量权重的半径度量一组投影

2026-12-13。证明草稿，待独立复核。本篇及后续几篇尝试把 [250](../250-fourteen-fifteenths.md) 中每个坐标的最小权重改为固定邻域的总权重。为避免按组内人数估计最大的投影差，本篇使用一个随机量。它同时控制偏移幅度和超出此幅度的总权重。

## 1　确定性半径与高斯矩

一组内的归一化权重 $\mu_j>0$ 合计为 1。给实向量 $v$ 定义
$$
 L(v)=\min_{0\le t\le1}\{t+\mu\{j:|v_j|>t\}\},\qquad 0\le L\le1.
$$
只需在 0、1 和不超过 1 的各绝对值上取最小。取到最小的 $t$ 至多为 $L(v)$，故超过 $L(v)$ 的质量至多为 $L(v)$。还有
$$
 \sum_j\mu_j\min(1,|v_j|)\le L(v),\quad
 L(v+w)\le L(v)+L(w),\quad
 L(cv)\le\max(1,|c|)L(v). \tag{1}
$$
第一式对定义中的任意 $t$ 都成立。第二式用两阈值之和及集合的并，若阈值和超过 1 则直接用 $L\le1$。第三式用放大的阈值，缩小时用逐项单调性。

设 $Y$ 为任意有限维标准高斯，$T$ 为线性映射，$R=\mathbb E L(TY)$。对任意单位向量 $u$，写 $Y=xu+Y^\perp$。则
$$
 L(Tu)\le C R,\qquad \mathbb E L(TY^\perp)\le C R . \tag{2}
$$
确实，把 $x$ 换成 $-x$ 不改分布。两个像相减在 $|x|\ge1/2$ 时控制 $L(Tu)$，相加控制 $L(TY^\perp)$，由 (1) 得到 (2)。

还有绝对常数 $c,C>0$ 使
$$
 \Pr(L(TY)>v R)\le C e^{-c v^2}\quad(v\ge1). \tag{3}
$$
若 $R=0$ 直接成立。取独立副本 $Y'$ 和 $t_0=4R,\ t_{k+1}=\sqrt2 t_k+4R$。若 $L(TY)>t_{k+1}, L(TY')\le4R$，则 $L(T(Y\pm Y')/\sqrt2)>t_k$ 同时成立。右边两个高斯向量独立且各为标准高斯。记 $p_k=\Pr(L(TY)>t_k)$，有 $p_0\le1/4,\ p_{k+1}\le(4/3)p_k^2$。于是 $p_k\le(3/4)3^{-2^k}$，结合 $t_k\le C2^{k/2}R$ 及相邻端点即得 (3)。

特别地，给定 $Y^\perp$，
$$
 \sup_{|x|\le2a}L(T(xu+Y^\perp))\le L(TY^\perp)+2a L(Tu)=:L^* .
$$
由 (2)、(3)，当 $a\to\infty$ 时有 $\|L^*\|_2\le C a R$ 且 $\Pr(L^*>a^2 R)\le C e^{-c a^4}$。对正交补用 (3) 时把投影复合入线性映射。这些结论不要求残差坐标相互独立。

## 2　单组的概率余量

以下 $G=2\bar\Phi,\ g=2\phi,\ a=G^{-1}(\alpha),\ \gamma=14/15$。取一组总权重 $W\ge\alpha^\gamma$ 的单位投影 $Z_j=u_j^\top Y$，组内任意两条无向直线的距离 $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}$ 至多 $3\cdot10^{-4}$。调号使各方向都靠近同一组员，此时两两内积为正。取 $\mu_j=w_j/W,\ \beta=\alpha W,\ b_0=G^{-1}(\beta)$。记
$$
 L_i(Y)=L\big((a(Z_j-Z_i))_j\big),\qquad R_i=\mathbb E L_i(Y).
$$
设 $A$ 表示仅靠该组即可拒绝，即某非空子集的所有 p 值至多为 $\beta$ 乘该子集的 $\mu$ 质量。则当 $\alpha$ 充分小时，
$$
 \boxed{\quad \Pr(A)\le\beta\left(1-\alpha^{1/1000}\sum_i\mu_i R_i\right).\quad} \tag{4}
$$
整个证明不使用 $\min_j \mu_j$。此外由 (1) 和 $\|u_j-u_i\|\ge\sigma_{ij}$，
$$
 R_i\ge c\sum_j\mu_j\min(1,a\sigma_{ij})\ge c\sum_j\mu_j\sigma_{ij}. \tag{5}
$$

**逐项证明。** 以 $i$ 为参考，给定 $x=|Z_i|$ 后作整体调号，写 $Y_j(x)=r_j x+V_j,\ r_j=\rho_{ij}$，残差独立于 $x$，方差 $\sigma_{ij}^2$。使用 [176 第 1 节](../142-181/176-band.md) 的正向局部规则，水平和权重换为 $\beta,\mu$，斜率截点为 $1/2$，因此所有组员都允许参与。含 $i$ 的局部最大质量为 $Q(x)$，无则置零，首次为正的位置记为 $X\ge b_0$。令
$$
 p=G(X)/\beta,\qquad
 \Delta=1-\int_X^\infty\frac{g(x)}{\beta Q(x)}\,dx,\quad D_i=\mathbb E\Delta.
$$
若 $y\ge X$，则 $\Delta\ge G(y)(1-p/Q(y))/G(X)$。由 $b_0\le1.4a$，在 $x=2a$ 各成员的均值至少为 $1.99a$，失败于 $G^{-1}(\beta/2)$ 的概率一致趋零。按未达标质量用 Markov 不等式，$X$ 的中位数至多为 $2a$。因此 176 式 (3) 给出
$$
 D_i\ge c a^{-2}\alpha^{1/10000}\sum_j\mu_j\sigma_{ij}. \tag{6}
$$
这里用 $(1-r_j)/(1+r_j)\le\sigma_{ij}^2\le9\cdot10^{-8}$，$a^2\le2\log(1/\alpha)$。该引用的中位数估计和窄带估计只要求局部正向斜率有下界。

取 $y=b_0+1/b_0$，在这一位置记未达到稍高门槛的质量为
$$
 N'=\mu\{j:Y_j(y)<b_0+1/(2b_0)\}.
$$
当 $N'\le1/4$ 时，达标质量至少为 $3/4$ 且包含 $i$，由 $G(b_0+1/(2b_0))/G(b_0)\le e^{-1/2}<3/4$ 得 $Q(y)\ge1-N'$ 并有 $X\le y$。故
$$
 1-p\le C\Delta+4N'.
$$
确实，$1-p\le (1-p/Q(y))+(1-Q(y))$ 且 $G(y)/G(X)\ge c$。若 $N'>1/4$ 直接成立。对 $\sigma_{ij}\ge a^{-4}$ 的项用 $1\le a^4\sigma_{ij}$，对更小的非零距离用 $r_jy-(b_0+1/(2b_0))\ge1/(4b_0)$ 及正态尾界。于是 $\mathbb E N'\le C a^4\sum_j\mu_j\sigma_{ij}$。

在 $X$ 时已入选质量至少为 $p$，入选者满足 $V_j\ge b_0-X$。若 $p\ge1/2$，风险率下界给 $a(X-b_0)\le\log(1/p)\le2(1-p)$。故 $L((a(-V_j)_+)_j)\le3(1-p)$，在 $p<1/2$ 时也显然成立。由对称性和 (1)，
$$
 \mathbb E L((aV_j)_j)\le6\mathbb E(1-p).
$$
最后还需加回方向斜率差。为此取确定量
$$
 q=L((a\sigma_{ij})_j).
$$
若 $q=0$，斜率差为零。否则对每个 $0<s<q/2$，$\mu\{a\sigma_{ij}>s\}>q/2$。令 $u=\mu\{a\sigma_{ij}>s\}$。这些项中满足 $a|V_j|>s$ 的质量介于 $0$ 和 $u$ 之间，期望至少为 $G(1)u$，故以至少 $G(1)/2$ 的概率超过 $G(1)u/2$。取 $s=q/4$ 可知 $\mathbb E L((aV_j)_j)\ge c q$。这里使用 $L(v)\ge\min(s,\mu\{|v_j|>s\})$，无需独立性。由 $1-r_j\le\sigma_{ij}$，
$$
 \mathbb E L((a(1-r_j)x)_j)\le\mathbb E\max(1,|x|)\,q
 \le C\mathbb E L((aV_j)_j).
$$
由 (1)、(6) 得 $R_i\le C a^6\alpha^{-1/10000} D_i$。

最后由 176 式 (1)、(4)，原双侧规则第 $i$ 项的期望份额除以 $\beta\mu_i$ 至多为
$$
 1-D_i+C\beta\sum_j\mu_j\sigma_{ij}\le1-D_i/2\le1-\alpha^{1/1000}R_i
$$
对充分小的 $\alpha$ 一致成立。乘回并相加即得 (4)。
