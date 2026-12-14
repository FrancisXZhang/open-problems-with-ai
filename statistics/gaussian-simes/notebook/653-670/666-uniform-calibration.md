# 666　用均匀背景的精确不变性校准混合项

2026-12-14。解析证明草稿，待独立复核。$A,c>0$ 固定。给定 $\nu$，以 $Q$ 表示 $Q_\nu(A,c)$，$Q',Q''$ 为关于空余参数的导数。这里 $\nu$ 来自任意期望测度均匀的随机测度。以下结论对几乎所有这样的原表同时适用于每个位置 $p\in(0,1]$。证明中不对已经固定的 $\nu$ 平均。

## 1　记号与结论

记 $T(t)=t$，$E_p(t)=\mathbf1_{\{p\le t\}}$。若 $F$ 是有限有符号测度 $dF$ 在 $(0,1]$ 上的累积函数，记
$$
 \begin{aligned}
 N(F)&=\int_0^1 F(t)K_\nu(t)\,dt,\\
 S(F)&=(\partial_c+1/c) N(F),\\
 W(F)&=S(F)-H N(F),\qquad H=A+c .
 \end{aligned} \tag{1}
$$
求导时保持 $F$ 不变。由 [645](../636-649/645-split-density.md) 的积分分解，设 $D$ 上
$$
 t_s=\max\{t\in[0,1]:m(t)\le s\},\qquad 0<s<y .
$$
则 $m(p)\le s$ 当且仅当 $p\le t_s$，因为 $m$ 连续不减。故
$$
 \begin{aligned}
 N(F)&=\mathbb E\left[\mathbf1_D\int_0^y\lambda(s)k_c(y-s) F(t_s)\,ds\right],\\
 W(F)&=\mathbb E\left[\mathbf1_D\int_0^y\lambda(s)w_c(y-s) F(t_s)\,ds\right],
 \qquad w_c(z)=(1/c-c/z) k_c(z).
 \end{aligned} \tag{2}
$$
$z\le0$ 时 $w_c$ 也置零。此处和下文 $\lambda(s)=1/(\sqrt{2\pi}s^{3/2})$。由 [654 第 1 节](654-conditional-boundary.md)，只要 $\int p^{-1/2}\,|dF|(p)<\infty$，就可对正负部分使用 Fubini，并在 $c$ 的紧正邻域内对有界权重求导。这也给出 $S$ 的有符号密度
$$
 S(F)=\int_0^1 F(t)\,(\partial_c+1/c)K_\nu(t)\,dt . \tag{3}
$$
具体地在 [645 第 3 节](../636-649/645-split-density.md) 的左右期望中只改变右侧余量因子和总高度，在紧邻域上其导数可由共同常数控制。左侧因子几乎处处有限。可由 [647 第 2 节](../636-649/647-density-positive.md) 右侧因子几乎处处为正及原密度几乎处处有限得到。对时间积分的支配用 (2) 中将 $k_c$ 放大到常数的相同论证。

把 [665 式 (1)](665-signed-directions.md) 极化并延拓至任意总质量，定义
$$
 \mathcal A(F,G)=\int FG\,d\Lambda_\nu+
 \tfrac12\iint(D_\nu(p,q)-L_\nu(p,q))\,dF(p)dG(q)
 +\tfrac12\{F(1)W(G)+G(1)W(F)\}. \tag{4}
$$
这是方便计算的双线性型，$F(1)=0$ 时其对角值仍为原式。本篇证明
$$
 \boxed{\qquad 2\mathcal A(T,F)=S(F).\qquad} \tag{5}
$$
在 (5) 中允许所有 $\int p^{-1/2}|dF|(p)<\infty$ 的 $F$。交叉积分由 [657](657-two-margins.md) 的 $C/\sqrt{pq}$ 及 [654](654-conditional-boundary.md) 的负矩界控制。$\int t\,d\Lambda_\nu(t)<\infty$ 可由 [654 式 (1)、(3)](654-conditional-boundary.md) 的第二类上界对 $p$ 积分得到，详见下一节。这里不对任意两个总质量非零的函数断言 (4) 必有限。

## 2　条件于确定数据时的二阶式

考虑新增分布为 $\eta=T$、$E_p$ 或 $(T+E_p)/2$，此处用累积函数表示分布。对固定 $p>0$ 的三种情形，[664 式 (2)](664-distributed-variation.md) 在 $\beta=1$ 时的计算对给定的 $\nu$ 仍然适用，需核查以下几处。

* 固定 $\nu$ 几乎必然有 $\int t^{-1/2}d\nu(t)<\infty$。在 [663 第 3 节](663-many-increments.md) 中将 $\eta$ 抽成经验测度时，原表固定且新增位置的条件分布不必均匀。在去起点截断时，只需要求期望累计高度 $R_*(t)$ 满足 $\sum_{j\ge0} R_*(2^{-j})2^{j/2}<\infty$。由 [617 第 4 节](../615-629/617-bridge-maximum.md) 的逐段反射估计，其尾和控制早期失败概率，给定的 $\nu$ 和这里三种新增分布都满足。正空余下也可直接使用 [644 式 (1)](../636-649/644-insertion-mass.md) 的有界权重，避免分母截断。固定正时间截断后，选避开极限原子的网格，按 [618 第 3 节](../615-629/618-growing-core.md) 的夹逼和 [630 第 2 节](../630-635/630-bridge-stability.md) 的零概率等号论证即可。等价地直接在 [644 式 (1)](../636-649/644-insertion-mass.md) 的原布朗运动上用运行最大值连续及弱收敛，原障碍最大差由闭集上界和从右侧连续点逼近而收敛。
* 条件于数据，[657 式 (1)](657-two-margins.md) 的上界及 [654](654-conditional-boundary.md) 的负矩对三种新增分布均可积。对 $T$，$s^{-1}\int_0^1 F_p(s)\,dp$ 一致有界，其中 $F_p$ 用 [654](654-conditional-boundary.md) 的概率记号。在 $p\le2s$ 上贡献至多 2，其余部分用 $48\int_0^1 I_p p^{-1/2}dp\le192\int r^{-1/2}dR(r)<\infty$。同一积分和 Fatou 不等式给出 $\int t\,d\Lambda_\nu(t)<\infty$。$E_p$ 本身用第一界即可。
* 对 [664 式 (3)](664-distributed-variation.md) 的幂次 $j\ge2$，最大位置 $p_*$ 满足 $\mathbb E(1/p_*)<\infty$。两个均匀位置的最大值已足够，含固定位置时可用该位置作下界。故由 [654](654-conditional-boundary.md) 立即得该极限。$j=1$ 的极限可能多出起点项，这里仅使用有界性。该篇第 2 节实际需要逼近的函数是 $g(u)=1-e^{-u^2/(2v)}$，它满足 $g(0)=0$，故可取常数项为零的多项式一致逼近。乘以 $u$ 后只涉及 $j\ge2$。这样 $j=1$ 仍只用于控制逼近误差。

因此将新增高度记为 $h$，二阶系数乘 2 正是
$$
 \mathcal H(F,F)=Q''+2Q'/c-2S(F)+2\mathcal A(F,F)
 \quad(F=T,E_p,(T+E_p)/2).
$$
其一次系数为 $Q'+Q/c-N(F)$。这里 $F(1)=1$，代入 (4) 用 $S(F)=H N(F)+W(F)$ 可直接核对。把 $\mathcal H$ 极化时，常数项按 $F(1)G(1)$，线性项按 $-F(1)S(G)-G(1)S(F)$ 延拓。

## 3　加入均匀分布保持比值

由 [646 式 (2)](../636-649/646-density-moment.md)，加入纯均匀高度 $h$ 不改变条件值。对于一半固定位置、一半均匀的新增分布，所得条件值等于只在该固定位置增加 $h/2$ 的值。要得到同时适用于所有 $p>0$ 的版本，可先取可数多个 $h\downarrow0$，固定位置先用独立均匀变量代替，则原表与该位置的混合仍有均匀的期望测度。用 [646 式 (2)](../636-649/646-density-moment.md) 后由 Fubini 得对几乎所有 $\nu$、Lebesgue 几乎所有 $p$ 成立。两侧关于 $p>0$ 连续，因为将该位置作为最后增加的一个点，用 [644 第 2 节](../636-649/644-insertion-mass.md) 的条件公式，$m(p)$ 连续且新增时间有密度，权重有界。故等式对每个 $p>0$ 成立。

比较一次和二次系数，得 $\mathcal H(T,T)=0$，$\mathcal H(T,E_p)=0$。此外由 [646 式 (1)](../636-649/646-density-moment.md)，$N(T)=Q'+Q/c$。该式可先在 $c$ 的可数稠密子集取共同满概率事件，再用前述有界权重和负矩控制得到连续性，故 $S(T)=Q''+2Q'/c$。因此 $2\mathcal A(T,E_p)=S(E_p)$。对任意上述允许的 $F$，将此式对 $dF(p)$ 积分，利用第 1 节的绝对可积性，得到 (5)。
