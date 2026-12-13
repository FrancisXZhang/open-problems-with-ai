# 118　谱偏差固定小于 1，充分大项数后覆盖全部水平

> 后续进展见 [129](129-bounded-spectrum.md) 和 [130 复核路线](130-audit.md)。后文尝试覆盖固定有界条件数、充分大项数时的全部水平。这里保留原阶段的适用范围与问题。

2026-12-13。**局部证明草稿，尚未独立审查或形式验证。** 本文将 [112](112-critical-spectrum.md) 的水平靠近 1 的结论和 [115](115-local-projection.md) 至 [117](117-cluster-projection.md) 的新估计合并。一般高斯 Simes 猜想仍在研究。

## 1　结论

固定任意 $0<r<1$。存在仅依赖 $r$ 的正数 $c_r$ 和整数 $M_r$ 使以下成立。

取任意 $m\ge M_r$ 和任意 $m$ 维相关矩阵 $R$，满足 $\|R-I\|_{\rm op}\le r$。令 $Z\sim N(0,R)$，$p_i=2\Phi(-|Z_i|)$，$F_R(\alpha)=P\{\exists k:p_{(k)}\le k\alpha/m\}$。写 $\delta=1-\alpha$，$\mu=m^{-1}\sum_{i<j}R_{ij}^2$。则对**全部** $0<\alpha<1$，
$$
\boxed{\quad
\alpha-F_R(\alpha)\ \ge\
c_r\,\mu\frac{\alpha^2\delta}{1+m\delta^2}.
\quad}\tag{1}
$$
特别地，若有非零相关就严格。若独立则等号。要求所有特征值在 $[1-r,1+r]$ 内，允许任意正负相关符号，允许每行与其他所有项都有相关。$M_r$ 尚未算出具体数值。不能让 $r$ 在证明中随 $m$ 趋向 1。

例如先取 $r=0.9$，只要特征值均在 $[0.1,1.9]$，对充分大的 $m$，5% 和其他全部水平都成立。此例的水平范围比 [112](112-critical-spectrum.md) 的例子大。未涵盖一般奇异阵、谱上界超过或等于 2 的阵、以及未达到门槛的任意有限维。[106](106-uniform-all-levels.md) 在更小的独立邻域内可直接用于全部项数。

## 2　当 $w=\alpha/[m(1-\alpha)^2]$ 很小时，二元近似给出误差阶

沿用 [116](116-many-positions.md) 的 $\mathcal L(w)$，置 $\kappa=(1-r)/100$。$F_{ij}$ 表示保留 $R_{ij}$ 这一对相关而断开所有其他不同坐标之间的相关，仍检验 $m$ 项。记
$$
D_2=\sum_{i<j}(\alpha-F_{ij}).
$$
对 $m\ge16$ 及充分小的 $w$，有一致估计
$$
\begin{aligned}
D_2&\ge c'_r \delta\alpha\,w^\kappa\mathcal L(w),\\
|\alpha-F_R-D_2|
&\le C_r\delta\alpha\, w^{2\kappa}\mathcal L(w)
\le C'_r w^\kappa D_2 .\tag{2}
\end{aligned}
$$

证明如下。由 [103 第 4 节](103-symmetric-hermite.md) 作用于接受事件的展开，支撑为一的项消失，支撑为二的所有项恰为 $D_2$。$r<1$ 确保密度比平方可积，分组无条件收敛。[116 式 (1)](116-many-positions.md) 取本篇 $\kappa$，按全部相关对求和得第一行。先由 116 第 2 节选出固定的 $K=K_r$，全部 $k\ge K$ 的项之和的绝对值至多 $C_r\delta\alpha\mu w^2$。因 $\mathcal L(w)\ge\mu w$ 且 $2\kappa<1$，此项至多 $C_r\delta\alpha w^{2\kappa}\mathcal L(w)$。再由 [117 式 (1)](117-cluster-projection.md) 处理 $3\le k<K$，得到第二行。独立时两边均为零，无需除以 $D_2$。

取固定 $w_0=w_0(r)>0$，充分小以满足上述全部门槛，并有 $C'_r w_0^\kappa\le1/2$。于是 $w\le w_0$ 时有 $\alpha-F_R\ge D_2/2$。这已包括 $\delta\to0$ 且 $m\delta^2\to\infty$ 的全部序列。

## 3　统一成 (1) 的下界

为保留最弱相关的量级，当 $w\le w_0$ 时另用不损失 $w^\kappa$ 的粗二元下界。若 $\alpha\ge1/2$，由 [109 第 2 节](109-separated-coefficients.md) 直接有 $D_2\ge c_r\delta\mu/(1+m\delta^2)$。若 $\alpha<1/2$，用 [105](105-independent-pair.md) 的 $W=2t,\ U=t$，该档概率至少为绝对正常数。用 109 第 2 节的积分区间即得 $\alpha-F_{ij}\ge c_r t^2 R_{ij}^2$，其中 $t=\alpha/m$。故 $D_2\ge c_r\mu\alpha^2/m$，亦足够。

若 $w>w_0$，则 $m\delta^2=\alpha/w\le1/w_0$。此时只用 112 式 (1) 取固定 $B=1/w_0$，它保证对某个只依赖 $r,B$ 的充分大项数门槛有 $\alpha-F_R\ge c_{r,B}\delta\mu$。两区间合并，取门槛最大值、正常数最小值即得 (1)。

## 4　证据与边界

这里的参数选择顺序为 $r$，再 $K_r$，再 117 的弱边截点 $\theta$，再 $w_0(r)$，最后是 112 的 $M_{r,1/w_0}$。这些参数不需要根据未知的 $m,\alpha,R$ 重选。具体数值可能很保守。本篇没有对数值上给定的 $m$ 声称其已经超过这一门槛。

[115](115-local-projection.md) 需要 [108 第 1 节](108-poisson-ballot.md) 的带漂移计数界和 [104 第 4 节](104-ballot-projection.md) 的反向鞅思路。[116](116-many-positions.md) 使用 [107 第 2 节](107-spectrum-audit.md) 的高斯侧系数和 108 式 (5) 控制很大次数。[117](117-cluster-projection.md) 对有限支撑保留强边的真实相关，估计其余弱边。$w>w_0$ 的比较需要 109、110、111 的独立复核。这里不依赖 71 至 74 的较早渐近草稿。
