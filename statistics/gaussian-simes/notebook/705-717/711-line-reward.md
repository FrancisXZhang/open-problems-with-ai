# 711　给单位直线上的原子加一个小奖励

2026-12-15。条件定理，解析证明草稿待独立复核。本篇和[下一篇](712-finite-minimum.md)研究一个新的辅助最小化问题。参数趋于零时，它逼近 [650](../650-652/650-one-point-increment.md) 的最小值。这里不要求原来的最小元只含单位向量。

## 1　定义和结论

假定有某个有限严格反例。用 [622](../615-629/622-critical-minimum.md) 选 $A_0>0$ 使 $b(A_0)<1$，设
$$
 \kappa=\frac{1-b(A_0)}{2A_0},\qquad M=2/\kappa .
$$
令 $a=A\mu$ 为 [621](../615-629/621-bridge-compactness.md) 的弱闭单位球上的有限正测度，总量 $0\le A\le M$。令 $c\ge0$，记
$$
 Q(a,c)=\Psi(A,c;\nu_\mu),\qquad F_0=Q(a,c)+\kappa A,
 \qquad m_0=\inf F_0<1 .
$$
零测度的 $Q$ 定义为 1。因 $A>M$ 时线性代价已大于 2，$m_0$ 也是不截断的最小值。

对每条单位直线 $L=\{u,-u\}$，$\|u\|=1$，只数球面上这两个点的总质量 $a_L=a(L)$。不同的 $L$ 至多可数条带正质量。内部点的质量不计。固定 $D>0$，对 $0<\epsilon<1$ 置
$$
 \begin{aligned}
 g_\epsilon(t)&=\epsilon t^2+D\big(t^2-(t-\epsilon)_+^2\big),\quad t\ge0,\\
 T_\epsilon(a)&=\sum_L g_\epsilon(a_L),\\
 F_\epsilon&=Q(a,c)+\kappa A-T_\epsilon(a),\qquad m_\epsilon=\inf F_\epsilon .
 \end{aligned} \tag{1}
$$
$D$ 在[下一篇](712-finite-minimum.md)选为足够大的固定数。$g_\epsilon$ 从零起、非负、凸且连续可微，导数为 $2\epsilon t+2D\min(t,\epsilon)$。故
$$
 0\le T_\epsilon(a)\le\epsilon(M+2D)A,\qquad
 m_0-\epsilon(M+2D)M\le m_\epsilon\le m_0 .
$$

**结论。** 存在由原问题和 $\kappa$ 确定、与 $D$ 无关的紧矩形
$\mathcal K\subset(0,M)\times(0,\infty)$，对每个固定 $D$ 和所有充分小的 $\epsilon$，$m_\epsilon$ 能取到，每个最小元都有 $(A,c)\in\mathcal K$，$F_0<1$。在 $\epsilon\downarrow0$ 时这些最小元都能按下述方式抽子列趋于原问题的最小元。

## 2　能同时保留哪些极限

对一列 $a_n=A_n\mu_n$，将各自的正算子
$$
 S_n=\int x\otimes x\,da_n(x)
$$
按特征值递减对角化。其迹至多 $M$。测度集中在核的正交补上，由对核的可数正交基逐项积分知此事。在正交补上选坐标，有限秩时补零。这个等距变换不改变 $T_\epsilon$，也不改变 $Q$，后者只依赖独立抽样的不同抽次间的内积。零测度可用 $\mu_n=\delta_0$。

抽子列使 $A_n\to A$，且 $\mu_n$ 在弱球上依分布收敛到 $\mu$，写 $a=A\mu$。若 $A>0$，由 [621 第 2 节](../615-629/621-bridge-compactness.md) 的证明，
$\operatorname{Law}(\nu_{\mu_n})\to\operatorname{Law}(\nu_\mu)$。该证明只用归一化算子的迹至多 1 和不同抽次间内积的二阶尾界，不要求 $\mu_n$ 具有有限支撑。

对每个固定 $\epsilon$，还有
$$
 \limsup_n T_\epsilon(a_n)\le T_\epsilon(a). \tag{2}
$$
先沿达到上极限的子列，将正质量直线按质量递减列出，必要时以零质量补齐。再抽子列，使每个固定名次的质量 $b_{n,j}$ 都趋于 $b_j$。若 $b_j>0$，该直线上的单位代表 $u_{n,j}$ 沿子列有**范数**极限。事实上若 $P_r$ 投影到前 $r$ 个坐标，则
$$
 b_{n,j}\|(I-P_r)u_{n,j}\|^2
 \le\|(I-P_r)S_n(I-P_r)\|\le M/(r+1).
$$
第一步把 $b_{n,j}u_{n,j}\otimes u_{n,j}$ 从 $S_n$ 中取出，余项半正定。用可数次对角选取让所有正极限名次同时收敛。因此这些极限都在球面上。

任意有限组名次若趋于同一条直线，极限测度在该直线上的质量至少是它们极限质量的和。可对直线的任意弱闭邻域应用闭集上界，再令邻域缩小。由凸性和 $g_\epsilon(0)=0$，合并只会增加奖励。最后 $b_{n,j}\le M/j$，且 $g_\epsilon(t)\le(\epsilon+D)t^2$，故第 $r$ 名以后的总奖励至多 $(\epsilon+D)M^2/(r+1)$。先对前 $r$ 名取极限再令 $r$ 增大，即得 (2)。此论证不要求对任意未校正坐标的弱收敛列都有 (2)。

## 3　参数不靠近端点

先考虑所有趋近 $m_0$ 的序列。由 [622 第 3、4 节](../615-629/622-critical-minimum.md)，$A$ 不可趋于 0，$c$ 不可趋于无穷。$A$ 也不可趋于 $M$，因 $\kappa M=2$。若有 $c\to0$ 的子列，第 2 节与 [622 第 1 节](../615-629/622-critical-minimum.md) 的下半连续性给出 $c=0$ 处的一个最小元。此时必有 $Q=b(A)<1$，与 [625 式 (2)](../615-629/625-endpoint-exclusion.md) 矛盾。故存在上述 $\mathcal K$ 和 $\xi>0$，使 $F_0\le m_0+\xi$ 时参数必在 $\mathcal K$ 中，且 $m_0+\xi<1$。否则逐个扩大紧矩形取趋近序列，至少有一个端点会被逼近。

取 $\epsilon(M+2D)M<\xi/2$，则趋近 $m_\epsilon$ 的序列最终都在这个矩形内。固定 $\epsilon$ 用第 2 节和 $Q$ 在正参数处的连续性，就得到最小元。若让 $\epsilon$ 趋于零，直接用 $F_0$ 和 $F_\epsilon$ 的一致差界，任一这样的极限都达到 $m_0$。这最后一步并不要求奖励随 $\epsilon$ 的极限保留直线原子。
